// Etapa 4 — montagem: combina plano + narração em productions/<slug>/video.json
// (lido pelo Remotion), com trocas de pose sincronizadas à fala, efeitos sonoros,
// trilha e créditos (CREDITOS.md para a descrição do vídeo).
import { readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { ROOT, log, norm, paths, readJson, warn, writeJson } from "../lib/common.mjs";
import { fitForMedia } from "../lib/media-fit.mjs";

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

/**
 * Título da faixa do quadro: o FrameScene reduz a fonte até caber (TYPE.banner → TYPE.bannerMin
 * em src/config/theme.ts, largura FRAME_BANNER em src/config/layout.ts). No menor tamanho cabem
 * cerca de 29 caracteres (Cinzel 800 ≈ 0,64 em por letra); acima disso o título acaba em "…".
 */
const FRAME_TITLE_MAX_CHARS = 29;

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
    scene.poseBeats = poseBeats({ ...scene, poseLocked: s.poseLocked, poseBeats: s.poseBeats }, sceneWords, catalog, sceneSegments);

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
    sfx,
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
  for (const s of news) lines.push(`- ${s.headline.source}: "${s.headline.title}"${s.headline.date ? ` (${s.headline.date})` : ""}${s.headline.url ? ` ${s.headline.url}` : ""}`);
  for (const c of research.claims ?? []) for (const src of c.sources ?? []) lines.push(`- ${src.title} ${src.url}`);
  lines.push("", "Imagens:");
  for (const m of media) lines.push(`- ${m.credit || m.src}${m.license ? ` — ${m.license}` : ""}${m.sourceUrl ? ` — ${m.sourceUrl}` : ""}${m.illustrative ? " (ilustrativa)" : ""}`);
  lines.push("", "Trilha e efeitos sonoros: produção própria do canal. Narração: voz sintética.");
  writeFileSync(file, [...new Set(lines)].join("\n") + "\n");
}
