// Etapa 4 — montagem: combina plano + narração em productions/<slug>/video.json
// (lido pelo Remotion), com trocas de pose sincronizadas à fala, efeitos sonoros,
// trilha e créditos (CREDITOS.md para a descrição do vídeo).
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { ROOT, log, norm, paths, readJson, warn, writeJson } from "../lib/common.mjs";
import { fitForMedia } from "../lib/media-fit.mjs";
import { cuedPoseBeats } from "./cues.mjs";
import { timeElements } from "./elements.mjs";
import { timeEffects, titleCues } from "./effects.mjs";
import { timeGraphic } from "./graphics.mjs";
import { SFX } from "./sfx.mjs";

const MUSIC = { src: "audio/music/trilha-fogueira-sombria.mp3", volume: 0.07 };
const AMBIENCE = { src: "audio/music/fogueira-ambiente.mp3", volume: 0.1 };

/**
 * Título da faixa do quadro: o FrameBanner reduz a fonte até caber (TYPE.banner → TYPE.bannerMin
 * em src/config/theme.ts, largura FRAME_BANNER em src/config/layout.ts) e, a partir de ~29
 * caracteres, quebra em duas linhas. Acima deste limite nem duas linhas bastam e sobra "…".
 */
const FRAME_TITLE_MAX_CHARS = 54;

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

/** Lê o plano e a narração da produção e grava video.json e CREDITOS.md. */
export function buildProduction(slug, { safeZones = false } = {}) {
  const P = paths(slug);
  const plan = readJson(P.plan);
  const voice = readJson(P.voice);
  if (!plan || !voice) throw new Error("Rode as etapas plan e voice primeiro.");
  const video = buildVideo(plan, voice, { slug, safeZones });
  writeJson(P.video, video);
  writeCredits(plan, readJson(P.research, {}), P);
  log(`Montagem: ${video.scenes.length} cenas, ${video.durationInSeconds.toFixed(1)}s → ${P.video}`);
  return video;
}

/** Plano + tempos da narração → dados do vídeo (VideoData em src/types.ts). */
export function buildVideo(plan, voice, { slug, safeZones = false }) {
  const catalog = JSON.parse(readFileSync(join(ROOT, "public/assets/pose-catalog/catalog.json"), "utf8"));
  const poseIds = new Set(catalog.poses.map((p) => p.id));
  const timing = new Map(voice.scenes.map((s) => [s.id, s]));

  // Abertura: subida + impacto (o gancho animado traz o próprio impacto).
  const sfx = [{ src: SFX.riser, at: 0, volume: 0.22 }];
  if (!plan.scenes[0]?.elements?.length) sfx.push({ src: SFX.impact, at: 0.55, volume: 0.35 });
  const shakes = [];
  const ducks = [];
  const scenes = plan.scenes.map((s, i) => {
    const t = timing.get(s.id);
    if (!t) throw new Error(`Cena ${s.id} sem narração: rode a etapa voice novamente.`);
    const scene = {
      id: s.id,
      layout: s.media?.length || !["frame", "showcase"].includes(s.layout) ? s.layout : "host",
      background: s.background,
      backgroundLocked: s.backgroundLocked || undefined,
      start: t.start,
      duration: t.duration,
      text: s.text,
      title: s.title,
      pose: s.pose,
      media: (s.media ?? []).map((m) => (m.fit ? m : { ...m, fit: fitForMedia(m) })),
      headline: s.headline,
      fact: s.fact,
      quote: s.quote,
      keywords: s.keywords ?? [],
    };
    if (scene.layout === "host") scene.background = s.background === "frame" && !s.media?.length ? "open" : scene.background;
    if (scene.layout === "frame" && [...(scene.title ?? "")].length > FRAME_TITLE_MAX_CHARS) {
      warn(`${s.id}: título do quadro longo demais ("${scene.title}"): vai terminar em reticências. Use até ${FRAME_TITLE_MAX_CHARS} caracteres.`);
    }
    const sceneWords = voice.words.filter((w) => w.start >= t.start && w.start < t.start + t.duration);
    const sceneSegments = (voice.segments ?? []).filter((g) => g.scene === s.id);
    const ctx = { scene, words: sceneWords };
    // Animações: marcas da fala → tempos, impactos e efeitos sonoros.
    if (s.graphic) {
      const timed = timeGraphic(s.graphic, ctx);
      scene.graphic = timed.graphic;
      sfx.push(...timed.sfx);
    }
    if (s.fx?.length) {
      const timed = timeEffects(s.fx, scene, sceneWords);
      scene.fx = timed.fx;
      sfx.push(...timed.sfx);
    }
    if (s.elements?.length || s.shakes?.length) {
      const timed = timeElements(s, ctx);
      if (timed.elements.length) scene.elements = timed.elements;
      shakes.push(...timed.shakes);
      ducks.push(...timed.ducks);
      sfx.push(...timed.sfx);
    }
    if (s.titleStyle) scene.titleStyle = s.titleStyle;
    if (s.titleStyle === "hook") scene.titleCues = titleCues(s.title, scene, sceneWords);
    if (s.note) scene.note = s.note;
    if (s.hideCaptions) scene.hideCaptions = true;
    // Trocas de pose marcadas no roteiro substituem as automáticas.
    const cued = cuedPoseBeats(s.poseCues, ctx, poseIds);
    scene.poseBeats = cued.length
      ? cued
      : poseBeats({ ...scene, poseLocked: s.poseLocked, poseBeats: s.poseBeats }, sceneWords, catalog, sceneSegments);

    if (i > 0) sfx.push({ src: SFX.whoosh, at: Math.max(0, t.start - 0.12), volume: 0.28 });
    if (scene.layout === "headline") sfx.push({ src: SFX.parchment, at: t.start + 0.15, volume: 0.45 });
    if (scene.layout === "fact") sfx.push({ src: SFX.impact, at: t.start + 0.1, volume: 0.4 });
    if (scene.layout === "quote") sfx.push({ src: SFX.blade, at: t.start + 0.1, volume: 0.25 });
    if (scene.layout === "outro") sfx.push({ src: SFX.blade, at: t.start + 0.2, volume: 0.22 });
    for (const b of scene.poseBeats) sfx.push({ src: SFX.pop, at: t.start + b.at, volume: 0.3 });
    return scene;
  });

  return {
    slug,
    title: plan.title,
    durationInSeconds: voice.durationInSeconds,
    scenes,
    words: voice.words,
    narration: voice.narration ? { src: voice.narration, volume: 1 } : undefined,
    voiceEnvelope: voice.envelope,
    music: MUSIC,
    ambience: AMBIENCE,
    sfx: sfx.sort((a, b) => a.at - b.at),
    shakes: shakes.length ? shakes : undefined,
    ducks: ducks.length ? ducks : undefined,
    showSafeZones: safeZones,
  };
}

/**
 * CREDITOS.md: manchetes, fontes da checagem automática, do arquivo fontes.md (linhas "- ") e dos
 * comentários do roteiro, imagens com licença e, se houver, as animações desenhadas pelo estúdio.
 */
function writeCredits(plan, research, P) {
  const media = plan.scenes.flatMap((s) => (s.media ?? []).map((m) => ({ scene: s.id, ...m })));
  const news = plan.scenes.filter((s) => s.headline?.title);
  const lines = [`# Créditos e fontes — ${plan.title}`, "", "Texto pronto para a descrição do vídeo.", "", "Fontes:"];
  const before = lines.length;
  for (const s of news) lines.push(`- ${s.headline.source}: "${s.headline.title}"${s.headline.date ? ` (${s.headline.date})` : ""}${s.headline.url ? ` ${s.headline.url}` : ""}`);
  for (const c of research.claims ?? []) for (const src of c.sources ?? []) lines.push(`- ${src.title} ${src.url}`);
  const manual = join(P.dir, "fontes.md");
  if (existsSync(manual)) lines.push(...readFileSync(manual, "utf8").split("\n").filter((l) => l.startsWith("- ")));
  // Fontes registradas nos comentários do roteiro (linhas "Veículo: título — URL" ou só a URL).
  const notes = existsSync(P.roteiro) ? [...readFileSync(P.roteiro, "utf8").matchAll(/<!--([\s\S]*?)-->/g)].map((m) => m[1]).join("\n") : "";
  for (const line of notes.split("\n")) {
    const url = line.match(/https?:\/\/\S+/)?.[0];
    if (!url) continue;
    const label = line.replace(url, "").replace(/^[\s-]+|[\s—-]+$/g, "");
    lines.push(label ? `- ${label} ${url}` : `- ${url}`);
  }
  if (lines.length === before) lines.push("- (nenhuma fonte automática: use a apuração do roteiro e o checagem.md)");
  if (media.length) lines.push("", "Imagens:");
  for (const m of media) lines.push(`- ${m.credit || m.src}${m.license ? ` — ${m.license}` : ""}${m.sourceUrl ? ` — ${m.sourceUrl}` : ""}${m.illustrative ? " (ilustrativa)" : ""}`);
  if (plan.scenes.some((s) => s.graphic || s.fx?.length || s.elements?.length)) lines.push("", "Animações: produção própria do canal (ilustrações, não registros dos fatos).");
  lines.push("", "Trilha e efeitos sonoros: produção própria do canal. Narração: voz sintética.");
  // sem linhas repetidas (mantém as linhas em branco entre as seções)
  const seen = new Set();
  writeFileSync(P.credits, lines.filter((l) => !l || (!seen.has(l) && seen.add(l))).join("\n") + "\n");
}
