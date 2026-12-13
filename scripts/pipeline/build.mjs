// Etapa 4 — montagem: combina plano + narração em productions/<slug>/video.json
// (lido pelo Remotion), com trocas de pose sincronizadas à fala, efeitos sonoros,
// trilha e créditos (CREDITOS.md para a descrição do vídeo).
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { ROOT, log, norm, paths, readJson, warn, writeJson } from "../lib/common.mjs";

const SFX = {
  whoosh: "audio/sfx/whoosh.wav",
  impact: "audio/sfx/impact.wav",
  riser: "audio/sfx/riser.wav",
  parchment: "audio/sfx/parchment.wav",
  blade: "audio/sfx/blade.wav",
  pop: "audio/sfx/ember-pop.wav",
};
const MUSIC = { src: "audio/music/trilha-fogueira-sombria.mp3", volume: 0.07 };
const AMBIENCE = { src: "audio/music/fogueira-ambiente.mp3", volume: 0.1 };

/** Poses de reação que podem entrar no meio de uma cena, na palavra certa. */
const REACTION_POSES = ["surpreso", "defesa-bracos-abertos", "joinha", "sinal-de-vitoria", "apontando-direita"];

/** Emoções da voz que pedem uma reação do corpo quando surgem no meio da cena. */
const EMOTION_POSES = {
  surprised: "surpreso",
  excited: "sinal-de-vitoria",
  happy: "joinha",
  confident: "joinha",
  angry: "apontando-direita",
  sarcastic: "descanso-com-caneca",
  amused: "descanso-com-caneca",
};

/**
 * Efeitos sonoros dos gráficos animados (src/graphics): grupo de textos → efeito tocado
 * quando cada texto entra. Grupos: title, items, labels, stamp; "start" toca no início da cena.
 */
const GRAPHIC_SFX = {
  comparacao: { items: ["whoosh", 0.22], stamp: ["impact", 0.5] },
  feed: { labels: ["pop", 0.32], items: ["impact", 0.22] },
  explosao: { start: ["riser", 0.2], title: ["impact", 0.5], items: ["pop", 0.26] },
  pergaminho: { start: ["parchment", 0.45], labels: ["impact", 0.3], stamp: ["blade", 0.25] },
  laboratorio: { labels: ["whoosh", 0.18], items: ["pop", 0.34], stamp: ["impact", 0.42] },
  clima: { start: ["riser", 0.16], title: ["impact", 0.36] },
  dejavu: { start: ["whoosh", 0.3], title: ["impact", 0.32] },
  cartas: { items: ["blade", 0.2] },
  escolha: { start: ["blade", 0.22], items: ["pop", 0.34] },
};

const simple = (s) => norm(s).replace(/[^a-z0-9]/g, "");

/** Índice da palavra da cena que corresponde ao gatilho "@palavra" (a partir de `from`). */
function findCue(cue, sceneWords, from = 0) {
  const target = simple(cue);
  if (!target) return -1;
  for (let i = from; i < sceneWords.length; i++) {
    const w = simple(sceneWords[i].text);
    if (w === target || (target.length >= 4 && w.startsWith(target))) return i;
  }
  return -1;
}

/**
 * Converte "@palavra" em segundos desde o início da cena. Textos sem gatilho ficam
 * espalhados entre os vizinhos que têm gatilho; numa lista sem nenhum, entram em sequência
 * logo no começo da cena.
 */
function resolveBeats(list, sceneWords, scene, label) {
  if (!list?.length) return undefined;
  let from = 0;
  const at = list.map((b) => {
    if (!b.cue) return null;
    const i = findCue(b.cue, sceneWords, from);
    if (i < 0) {
      warn(`Cena ${scene.id}: "@${b.cue}" (${label}) não aparece na narração da cena; tempo automático.`);
      return null;
    }
    from = i + 1;
    return Math.max(0, sceneWords[i].start - scene.start);
  });
  const n = at.length;
  // Nenhum gatilho: entram em sequência logo no começo da cena.
  if (at.every((x) => x === null)) return list.map((b, k) => ({ text: b.text, at: +(0.15 + k * 0.3).toFixed(2) }));
  for (let k = 0; k < n; k++) {
    if (at[k] !== null) continue;
    let a = k - 1;
    while (a >= 0 && at[a] === null) a--;
    let b = k + 1;
    while (b < n && at[b] === null) b++;
    const t0 = a >= 0 ? at[a] : 0.15;
    const t1 = b < n ? at[b] : Math.max(t0 + 0.3, scene.duration * 0.6);
    const span = (b < n ? b : n) - a;
    at[k] = t0 + ((t1 - t0) * (k - a)) / span;
  }
  return list.map((b, k) => ({ text: b.text, at: +at[k].toFixed(2) }));
}

function buildGraphic(plan, sceneWords, scene) {
  const g = plan.graphic;
  if (!g) return undefined;
  const one = (b, label) => (b ? resolveBeats([b], sceneWords, scene, label)[0] : undefined);
  return {
    type: g.type,
    title: one(g.title, "titulo"),
    items: resolveBeats(g.items, sceneWords, scene, "itens"),
    labels: resolveBeats(g.labels, sceneWords, scene, "rotulos"),
    stamp: one(g.stamp, "carimbo"),
    note: g.note,
  };
}

/** Trocas de pose pedidas no roteiro (reacao: pose@palavra). */
function cuePoseBeats(plan, sceneWords, scene, catalog) {
  const ids = new Set(catalog.poses.map((p) => p.id));
  const out = [];
  for (const c of plan.poseCues ?? []) {
    if (!ids.has(c.pose)) {
      warn(`Cena ${scene.id}: pose "${c.pose}" não existe no catálogo; reação ignorada.`);
      continue;
    }
    const b = resolveBeats([{ text: c.pose, cue: c.cue }], sceneWords, scene, "reacao")[0];
    out.push({ at: +Math.max(0, b.at - 0.1).toFixed(2), pose: c.pose });
  }
  return out.sort((a, b) => a.at - b.at);
}

function poseBeats(scene, sceneWords, catalog, sceneSegments = []) {
  if (scene.poseLocked || scene.poseBeats?.length) return scene.poseBeats ?? [];
  // Encerramento: despedida com aceno na última frase.
  if (scene.layout === "outro" && scene.pose !== "aceno") {
    const ends = sceneWords.filter((w, i) => i > 0 && /[.!?]$/.test(sceneWords[i - 1].text));
    const last = ends[ends.length - 1];
    const at = last ? last.start - scene.start : scene.duration - 3;
    if (at > 1.2) return [{ at: +(at - 0.1).toFixed(2), pose: "aceno" }];
  }
  const minAt = 1.4;
  const maxAt = scene.duration - 1.4;
  if (maxAt <= minAt) return [];
  const byId = new Map(catalog.poses.map((p) => [p.id, p]));
  for (const w of sceneWords) {
    const at = w.start - scene.start;
    if (at < minAt || at > maxAt) continue;
    // janela de 3 palavras para expressões compostas ("ninguém esperava")
    const idx = sceneWords.indexOf(w);
    const windowText = " " + norm(sceneWords.slice(idx, idx + 3).map((x) => x.text).join(" ")) + " ";
    for (const id of REACTION_POSES) {
      if (id === scene.pose) continue;
      const kws = byId.get(id)?.keywords ?? [];
      if (kws.some((k) => windowText.startsWith(" " + norm(k) + " "))) {
        return [{ at: +Math.max(minAt, at - 0.1).toFixed(2), pose: id }];
      }
    }
  }
  // Sem palavra de reação: a pose acompanha uma virada de emoção forte da voz.
  let prev = sceneSegments[0]?.emotion;
  for (const seg of sceneSegments) {
    const at = seg.start - scene.start;
    const pose = EMOTION_POSES[seg.emotion];
    const turned = seg.emotion !== prev;
    prev = seg.emotion;
    if (!turned || !pose || pose === scene.pose || seg.intensity === "suave") continue;
    if (at >= minAt && at <= maxAt) return [{ at: +Math.max(minAt, at - 0.1).toFixed(2), pose }];
  }
  return [];
}

export function buildProduction(slug, { safeZones = false } = {}) {
  const P = paths(slug);
  const plan = readJson(P.plan);
  const voice = readJson(P.voice);
  if (!plan || !voice) throw new Error("Rode as etapas plan e voice primeiro.");
  const catalog = JSON.parse(readFileSync(join(ROOT, "public/assets/pose-catalog/catalog.json"), "utf8"));
  const timing = new Map(voice.scenes.map((s) => [s.id, s]));

  const sfx = [{ src: SFX.riser, at: 0, volume: 0.22 }, { src: SFX.impact, at: 0.55, volume: 0.35 }];
  const scenes = plan.scenes.map((s, i) => {
    const t = timing.get(s.id);
    if (!t) throw new Error(`Cena ${s.id} sem narração: rode a etapa voice novamente.`);
    const scene = {
      id: s.id,
      layout: s.media?.length || !["frame", "showcase"].includes(s.layout) ? s.layout : "host",
      background: s.background,
      start: t.start,
      duration: t.duration,
      text: s.text,
      title: s.title,
      pose: s.pose,
      media: s.media ?? [],
      headline: s.headline,
      fact: s.fact,
      quote: s.quote,
      keywords: s.keywords ?? [],
    };
    if (scene.layout === "host") scene.background = s.background === "frame" && !s.media?.length ? "open" : scene.background;
    const sceneWords = voice.words.filter((w) => w.start >= t.start && w.start < t.start + t.duration);
    const sceneSegments = (voice.segments ?? []).filter((g) => g.scene === s.id);
    if (s.graphic) scene.graphic = buildGraphic(s, sceneWords, scene);
    const cued = cuePoseBeats(s, sceneWords, scene, catalog);
    scene.poseBeats = cued.length
      ? cued
      : poseBeats({ ...scene, poseLocked: s.poseLocked, poseBeats: s.poseBeats }, sceneWords, catalog, sceneSegments);

    if (i > 0) sfx.push({ src: SFX.whoosh, at: Math.max(0, t.start - 0.12), volume: 0.28 });
    if (scene.layout === "headline") sfx.push({ src: SFX.parchment, at: t.start + 0.15, volume: 0.45 });
    if (scene.layout === "fact") sfx.push({ src: SFX.impact, at: t.start + 0.1, volume: 0.4 });
    if (scene.layout === "quote") sfx.push({ src: SFX.blade, at: t.start + 0.1, volume: 0.25 });
    if (scene.layout === "outro") sfx.push({ src: SFX.blade, at: t.start + 0.2, volume: 0.22 });
    for (const b of scene.poseBeats) sfx.push({ src: SFX.pop, at: t.start + b.at, volume: 0.3 });
    const gsfx = scene.graphic ? GRAPHIC_SFX[scene.graphic.type] ?? {} : {};
    for (const [group, [name, volume]] of Object.entries(gsfx)) {
      const list = group === "start" ? [{ at: 0.05 }] : [scene.graphic[group]].flat().filter(Boolean);
      for (const b of list) sfx.push({ src: SFX[name], at: +(t.start + b.at).toFixed(2), volume });
    }
    return scene;
  });

  const video = {
    slug,
    title: plan.title,
    durationInSeconds: voice.durationInSeconds,
    scenes,
    words: voice.words,
    narration: { src: voice.narration, volume: 1 },
    voiceEnvelope: voice.envelope,
    music: MUSIC,
    ambience: AMBIENCE,
    sfx,
    showSafeZones: safeZones,
  };
  writeJson(P.video, video);
  writeCredits(plan, readJson(P.research, {}), P.credits, join(P.dir, "fontes.md"));
  log(`Montagem: ${scenes.length} cenas, ${video.durationInSeconds.toFixed(1)}s → ${P.video}`);
  return video;
}

/**
 * CREDITOS.md: manchetes, fontes da checagem automática e do arquivo fontes.md (escrito à
 * mão, linhas "- "), imagens com licença e, se houver, os gráficos desenhados pelo estúdio.
 */
function writeCredits(plan, research, file, manualSources) {
  const media = plan.scenes.flatMap((s) => (s.media ?? []).map((m) => ({ scene: s.id, ...m })));
  const news = plan.scenes.filter((s) => s.headline?.title);
  const lines = [`# Créditos e fontes — ${plan.title}`, "", "Texto pronto para a descrição do vídeo.", "", "Fontes:"];
  for (const s of news) lines.push(`- ${s.headline.source}: "${s.headline.title}"${s.headline.date ? ` (${s.headline.date})` : ""}${s.headline.url ? ` ${s.headline.url}` : ""}`);
  for (const c of research.claims ?? []) for (const src of c.sources ?? []) lines.push(`- ${src.title} ${src.url}`);
  if (existsSync(manualSources)) lines.push(...readFileSync(manualSources, "utf8").split("\n").filter((l) => l.startsWith("- ")));
  lines.push("", "Imagens:");
  for (const m of media) lines.push(`- ${m.credit || m.src}${m.license ? ` — ${m.license}` : ""}${m.sourceUrl ? ` — ${m.sourceUrl}` : ""}${m.illustrative ? " (ilustrativa)" : ""}`);
  if (plan.scenes.some((s) => s.graphic)) lines.push("- Ilustrações e gráficos animados: produção própria do canal (imagens ilustrativas, sem capturas dos jogos).");
  lines.push("", "Trilha e efeitos sonoros: produção própria do canal. Narração: voz sintética.");
  writeFileSync(file, [...new Set(lines)].join("\n") + "\n");
}
