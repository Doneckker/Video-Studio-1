// Interpretação vocal do apresentador: cada frase recebe uma emoção, que vira
// entonação (velocidade, tom e volume) no edge-tts ou "audio tag" na ElevenLabs v3.
//
// Ordem de decisão para cada frase:
// 1. marcação no roteiro: (empolgado) no começo da frase, ou `emocao:` na cena;
// 2. palavras de reação do catálogo de poses ("calma", "inacreditável"...);
// 3. a pose da cena (a voz acompanha o corpo do personagem);
// 4. pontuação: pergunta sobe o tom, exclamação acelera.
import { norm } from "../lib/common.mjs";

/**
 * Donecker: aventureiro jovem, caloroso e enérgico, contando histórias na fogueira.
 * Valores relativos à voz base (rate em %, pitch em Hz, volume em %).
 */
export const EMOTIONS = {
  neutro: { rate: 6, pitch: 0, volume: 0, tag: "" },
  animado: { rate: 13, pitch: 7, volume: 6, tag: "[excited]" },
  empolgado: { rate: 17, pitch: 11, volume: 9, tag: "[very excited]" },
  surpreso: { rate: 10, pitch: 14, volume: 8, tag: "[surprised]" },
  enfatico: { rate: 7, pitch: 4, volume: 6, tag: "[emphatic]" },
  confiante: { rate: 8, pitch: 3, volume: 5, tag: "[confident]" },
  misterioso: { rate: -3, pitch: -6, volume: -4, tag: "[mysterious]" },
  calmo: { rate: -5, pitch: -4, volume: 0, tag: "[calm]" },
  serio: { rate: 0, pitch: -8, volume: 2, tag: "[serious]" },
  caloroso: { rate: 3, pitch: 3, volume: 2, tag: "[warmly]" },
  ironico: { rate: 2, pitch: 2, volume: 0, tag: "[sarcastic]" },
};

/** Ajuste fixo de personagem sobre a voz base (um pouco mais jovem e vivo). */
export const CHARACTER = { rate: 0, pitch: 3, volume: 0 };

const POSE_EMOTION = {
  "bem-vindo": "animado",
  "maos-abertas": "neutro",
  "apontando-direita": "enfatico",
  "sinal-de-vitoria": "empolgado",
  surpreso: "surpreso",
  "defesa-bracos-abertos": "calmo",
  joinha: "confiante",
  "avanco-de-combate": "empolgado",
  "descanso-com-caneca": "caloroso",
  aceno: "caloroso",
};

const ALIASES = {
  animada: "animado", empolgada: "empolgado", surpresa: "surpreso", enfatica: "enfatico", enfase: "enfatico",
  confiante: "confiante", misterio: "misterioso", misteriosa: "misterioso", calma: "calmo", seria: "serio",
  calorosa: "caloroso", ironia: "ironico", ironica: "ironico", normal: "neutro", tensa: "serio", tenso: "serio",
};

export const resolveEmotion = (name) => {
  const n = norm(name ?? "");
  if (EMOTIONS[n]) return n;
  return ALIASES[n] ?? null;
};

const LEAD_TAG = /^\(([a-zà-ú]+)\)\s*/i;

/** Divide em frases, preservando pontuação. */
export const sentences = (text) =>
  (text.match(/[^.!?…]+(?:[.!?…]+["”»]?|$)/g) ?? [text]).map((s) => s.trim()).filter(Boolean);

/**
 * Trechos falados da cena com emoção e pausa após cada um.
 * Retorna [{ text, emotion, pauseAfter }]. `text` já vem sem a marcação "(emoção)".
 */
export function performScene(scene, catalog) {
  const base = resolveEmotion(scene.emotion) ?? POSE_EMOTION[scene.pose] ?? "neutro";
  const reactions = catalog.poses
    // só poses de reação mudam a voz no meio da cena (palavras como "aqui" ou "veja" não)
    .filter((p) => ["surpreso", "defesa-bracos-abertos", "joinha", "sinal-de-vitoria", "avanco-de-combate"].includes(p.id))
    .map((p) => ({ emotion: POSE_EMOTION[p.id], keywords: (p.keywords ?? []).map(norm).filter((k) => k.length > 3) }));

  return sentences(scene.text).map((raw, i, all) => {
    let text = raw;
    let emotion = base;
    let explicit = false;
    const m = text.match(LEAD_TAG);
    if (m && resolveEmotion(m[1])) {
      emotion = resolveEmotion(m[1]);
      text = text.slice(m[0].length);
      explicit = true;
    }
    if (!explicit && !scene.emotion) {
      const t = " " + norm(text) + " ";
      const hit = reactions.find((r) => r.keywords.some((k) => t.includes(" " + k + " ")));
      if (hit) emotion = hit.emotion;
    }
    const last = i === all.length - 1;
    // despedida: a última frase do encerramento é calorosa, junto com o aceno
    if (scene.layout === "outro" && last && !explicit) emotion = "caloroso";
    const pauseAfter = last ? 0 : /…$/.test(text) ? 0.42 : /\?$/.test(text) ? 0.26 : /!$/.test(text) ? 0.16 : 0.2;
    return { text, emotion, pauseAfter };
  });
}

const sign = (n, unit) => `${n >= 0 ? "+" : ""}${Math.round(n)}${unit}`;

/** Prosódia do edge-tts para um trecho. `baseRate` em % (ex.: 6). */
export function prosody(seg, baseRate = 0) {
  const e = EMOTIONS[seg.emotion] ?? EMOTIONS.neutro;
  let rate = baseRate + e.rate + CHARACTER.rate;
  let pitch = e.pitch + CHARACTER.pitch;
  const volume = e.volume + CHARACTER.volume;
  if (/\?$/.test(seg.text)) pitch += 6;
  if (/!$/.test(seg.text)) rate += 5;
  // frases muito curtas ("Mas calma.") ficam mais lentas e marcadas
  if (seg.text.split(/\s+/).length <= 3) rate -= 8;
  return { rate: sign(rate, "%"), pitch: sign(pitch, "Hz"), volume: sign(volume, "%") };
}

/** Texto com "audio tags" para a ElevenLabs v3. */
export const elevenTagged = (segs) =>
  segs.map((s) => `${EMOTIONS[s.emotion]?.tag ?? ""} ${s.text}`.trim()).join(" ");
