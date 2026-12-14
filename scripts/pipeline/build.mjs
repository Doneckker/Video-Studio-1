// Etapa 4 — montagem: combina plano + narração em productions/<slug>/video.json
// (lido pelo Remotion), com trocas de pose sincronizadas à fala, efeitos sonoros,
// trilha e créditos (CREDITOS.md para a descrição do vídeo).
import { readFileSync, writeFileSync } from "node:fs";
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

// ── Cenas animadas: âncoras na fala → segundos ─────────────────────────────

const simple = (s) => norm(s).replace(/[^a-z0-9]/g, "");

/**
 * Converte uma âncora do roteiro em segundos relativos ao início da cena:
 * "palavra", "palavra#2" (2ª ocorrência), "palavra>" (fim da palavra),
 * "palavra+0.3"/"palavra-0.2" (deslocamento), "1.2s", "inicio" ou "fim".
 */
export function anchorTime(anchor, scene, sceneWords, where = "") {
  if (anchor === undefined || anchor === null || anchor === "") return 0;
  if (typeof anchor === "number") return anchor;
  const a = String(anchor).trim();
  const n = norm(a);
  if (n === "inicio") return 0;
  if (n === "fim") return scene.duration;
  let m = a.match(/^(-?\d+(?:[.,]\d+)?)\s*s$/i);
  if (m) return Math.max(0, Math.min(scene.duration, parseFloat(m[1].replace(",", "."))));
  m = a.match(/^(.+?)(?:#(\d+))?(>)?\s*(?:([+-])\s*(\d+(?:[.,]\d+)?))?$/);
  const word = simple(m[1]);
  const nth = parseInt(m[2] ?? "1", 10);
  const hits = sceneWords.filter((w) => simple(w.text) === word);
  const hit = hits[nth - 1] ?? sceneWords.filter((w) => simple(w.text).startsWith(word))[nth - 1];
  if (!hit) {
    warn(`Cena ${scene.id}: palavra "${m[1]}" não encontrada na fala${where ? ` (${where})` : ""}; usando o início da cena.`);
    return 0;
  }
  const offset = m[4] ? (m[4] === "-" ? -1 : 1) * parseFloat(m[5].replace(",", ".")) : 0;
  const t = (m[3] ? hit.end : hit.start) - scene.start + offset;
  return +Math.max(0, Math.min(scene.duration, t)).toFixed(3);
}

/** Duração da queda da placa (igual a SIGN_FALL em src/components/graphics/Sign.tsx). */
const SIGN_FALL = 0.85;

/** Instante de impacto de cada elemento (tremor e som), relativo à cena. */
function impactTime(g) {
  switch (g.kind) {
    case "sign":
      return g.variant === "queda" ? g.at + SIGN_FALL : g.at;
    case "stamp":
      return g.at + 0.08;
    case "seal":
      return g.at + 0.7;
    case "chip":
      return (g.times?.[0] ?? g.at + 0.6) + 0.3;
    case "counter":
      return g.times?.[0] ?? g.at + 2;
    case "petition":
      return g.at + 1.7;
    default:
      return g.at;
  }
}

/** Efeitos sonoros de cada elemento: [som, instante relativo à cena, volume]. */
function graphicSfx(g) {
  const t0 = g.times ?? [];
  switch (g.kind) {
    case "sign":
      return g.variant === "queda"
        ? [["whoosh", g.at + 0.1, 0.3], ["impact", g.at + SIGN_FALL, 0.5]]
        : [["whoosh", g.at, 0.2]];
    case "stamp":
      return [["impact", g.at + 0.06, 0.45]];
    case "burst":
      return [["impact", g.at, 0.5]];
    case "bus":
      return [["whoosh", g.at, 0.15]];
    case "calendar":
      return [["parchment", g.at, 0.4], ...(t0[0] !== undefined ? [["pop", t0[0], 0.35]] : [])];
    case "gameTitle":
      return [["impact", g.at, 0.35], ["pop", g.at + 0.1, 0.3], ["pop", g.at + 0.45, 0.3], ["pop", g.at + 0.8, 0.3]];
    case "phone":
      return [["whoosh", g.at, 0.25], ...t0.map((t) => ["pop", t, 0.28])];
    case "magnifier": {
      const n = g.items?.length ?? 0;
      return [
        ...t0.slice(0, n).flatMap((t) => [["whoosh", t - 0.25, 0.18], ["pop", t + 0.3, 0.35]]),
        ...(t0[n] !== undefined ? [["impact", t0[n], 0.25]] : []),
      ];
    }
    case "seal":
      return [["whoosh", g.at, 0.25], ["blade", g.at + 0.7, 0.18], ...(t0[0] !== undefined ? [["pop", t0[0], 0.35]] : [])];
    case "mic":
      return [["blade", g.at, 0.18]];
    case "chip":
      return [["whoosh", t0[0] ?? g.at + 0.6, 0.25], ["impact", impactTime(g), 0.3]];
    case "brush":
      return t0[0] !== undefined ? [["whoosh", t0[0], 0.2]] : [];
    case "thought":
      return [["pop", g.at + 0.36, 0.3]];
    case "comments":
      return [["whoosh", g.at, 0.3], ["whoosh", g.at + 0.8, 0.2]];
    case "petition":
      return [["parchment", g.at, 0.45], ["impact", g.at + 1.7, 0.3]];
    case "fireWord":
      return [["impact", g.at, 0.4]];
    case "counter":
      return [["riser", g.at, 0.3], ["impact", impactTime(g), 0.55]];
    case "choices":
      return [["blade", g.at, 0.18], ...(g.items ?? []).map((_, i) => ["pop", t0[i] ?? g.at + 0.3 + i * 0.5, 0.35])];
    case "label":
      return g.variant === "alerta" ? [["impact", g.at, 0.3]] : g.variant === "fogo" ? [["pop", g.at, 0.25]] : [];
    default:
      return [];
  }
}

/** Resolve os elementos animados, trocas de pose e tremores de uma cena. */
function resolveMotion(planScene, scene, sceneWords) {
  const at = (a, where) => anchorTime(a, scene, sceneWords, where);
  const graphics = (planScene.graphics ?? []).map((raw) => {
    const where = `{${raw.kind}${raw.text ? `: ${raw.text}` : ""}}`;
    const g = { ...raw, at: at(raw.at, where) };
    if (raw.until !== undefined) g.until = at(raw.until, where);
    if (raw.times) g.times = raw.times.map((x) => at(x, where));
    delete g.shake;
    return { g, shake: raw.shake };
  });
  const shakes = [
    ...graphics.filter((x) => x.shake).map((x) => ({ at: impactTime(x.g), strength: x.shake, duration: 0.45 })),
    ...(planScene.shakes ?? []).map((s) => ({ at: at(s.at, "{tremor}"), strength: s.strength, duration: s.duration })),
  ].map((s) => ({ ...s, at: +(scene.start + s.at).toFixed(3) }));
  const poseBeats = (planScene.poseCues ?? [])
    .map((c) => ({ at: +Math.max(0, at(c.at, `{pose: ${c.pose}}`) - 0.1).toFixed(2), pose: c.pose }))
    .sort((a, b) => a.at - b.at);
  const sfx = graphics.flatMap(({ g }) =>
    graphicSfx(g).map(([name, t, volume]) => ({ src: SFX[name], at: +(scene.start + Math.max(0, t)).toFixed(3), volume })),
  );
  return { graphics: graphics.map((x) => x.g), shakes, poseBeats, sfx };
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

  // Abertura: subida + impacto (o gancho animado traz o próprio impacto).
  const sfx = [{ src: SFX.riser, at: 0, volume: 0.22 }];
  if (!plan.scenes[0]?.graphics?.length) sfx.push({ src: SFX.impact, at: 0.55, volume: 0.35 });
  const shakes = [];
  const ducks = [];
  const catalogIds = new Set(catalog.poses.map((p) => p.id));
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
    const motion = resolveMotion(s, scene, sceneWords);
    if (motion.graphics.length) scene.graphics = motion.graphics;
    shakes.push(...motion.shakes);
    // elemento "silencio"/"escurecer": a trilha também baixa nesse trecho
    for (const g of motion.graphics.filter((x) => x.kind === "dim")) {
      ducks.push({ from: +(t.start + g.at).toFixed(3), to: +(t.start + (g.until ?? t.duration)).toFixed(3), level: 0.2 });
    }
    sfx.push(...motion.sfx);
    for (const b of motion.poseBeats) if (!catalogIds.has(b.pose)) throw new Error(`Cena ${s.id}: pose "${b.pose}" não existe no catálogo.`);
    const manualBeats = motion.poseBeats.length ? motion.poseBeats : s.poseBeats;
    scene.poseBeats = poseBeats({ ...scene, poseLocked: s.poseLocked, poseBeats: manualBeats }, sceneWords, catalog, sceneSegments);

    if (i > 0) sfx.push({ src: SFX.whoosh, at: Math.max(0, t.start - 0.12), volume: 0.28 });
    if (scene.layout === "headline") sfx.push({ src: SFX.parchment, at: t.start + 0.15, volume: 0.45 });
    if (scene.layout === "fact") sfx.push({ src: SFX.impact, at: t.start + 0.1, volume: 0.4 });
    if (scene.layout === "quote") sfx.push({ src: SFX.blade, at: t.start + 0.1, volume: 0.25 });
    if (scene.layout === "outro") sfx.push({ src: SFX.blade, at: t.start + 0.2, volume: 0.22 });
    for (const b of scene.poseBeats) sfx.push({ src: SFX.pop, at: t.start + b.at, volume: 0.3 });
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
    sfx: sfx.sort((a, b) => a.at - b.at),
    shakes,
    ducks,
    showSafeZones: safeZones,
  };
  writeJson(P.video, video);
  writeCredits(plan, readJson(P.research, {}), P.credits);
  log(`Montagem: ${scenes.length} cenas, ${video.durationInSeconds.toFixed(1)}s → ${P.video}`);
  return video;
}

function writeCredits(plan, research, file) {
  const media = plan.scenes.flatMap((s) => (s.media ?? []).map((m) => ({ scene: s.id, ...m })));
  const news = plan.scenes.filter((s) => s.headline?.title);
  const lines = [`# Créditos e fontes — ${plan.title}`, "", "Texto pronto para a descrição do vídeo.", "", "Fontes:"];
  const before = lines.length;
  for (const s of news) lines.push(`- ${s.headline.source}: "${s.headline.title}"${s.headline.date ? ` (${s.headline.date})` : ""}${s.headline.url ? ` ${s.headline.url}` : ""}`);
  for (const c of research.claims ?? []) for (const src of c.sources ?? []) lines.push(`- ${src.title} ${src.url}`);
  if (lines.length === before) lines.push("- (nenhuma fonte automática: use a apuração do roteiro e o checagem.md)");
  lines.push("", "Imagens:");
  for (const m of media) lines.push(`- ${m.credit || m.src}${m.license ? ` — ${m.license}` : ""}${m.sourceUrl ? ` — ${m.sourceUrl}` : ""}${m.illustrative ? " (ilustrativa)" : ""}`);
  if (plan.scenes.some((s) => s.graphics?.length)) lines.push("- Elementos animados (placas, objetos, telas, comentários): ilustrações desenhadas pelo estúdio.");
  lines.push("", "Trilha e efeitos sonoros: produção própria do canal. Narração: voz sintética.");
  writeFileSync(file, [...new Set(lines)].join("\n") + "\n");
}
