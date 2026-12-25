// Marcas de tempo do roteiro: a mesma linguagem em gráficos, animações, elementos e poses.
//
//   palavra      quando a narração diz a palavra (ou a primeira que começa assim)
//   palavra#2    2ª vez que ela aparece na cena
//   palavra>     quando a palavra termina
//   palavra+0.3  deslocamento em segundos (também palavra-0.2)
//   1.5s         tempo fixo, contado do início da cena
//   inicio, fim  começo da cena e fim da última palavra falada
import { norm, warn } from "../lib/common.mjs";

/** Palavra sem acentos, maiúsculas ou pontuação, para comparar fala e roteiro. */
export const simple = (s) => norm(s).replace(/[^a-z0-9]/g, "");

const num = (v) => parseFloat(String(v).replace(",", "."));

/** "texto @ marca" → { value, cue }. */
export function parseCue(v) {
  const s = String(v ?? "");
  const i = s.lastIndexOf("@");
  return i < 0 ? { value: s.trim(), cue: undefined } : { value: s.slice(0, i).trim(), cue: s.slice(i + 1).trim() || undefined };
}

/**
 * Procura a marca na cena: { t, index } com o tempo relativo ao início da cena e o índice da
 * palavra (-1 quando a marca não é uma palavra), ou null se a palavra não foi falada.
 * `from` começa a busca numa palavra adiante; `end` é o valor de "fim".
 */
export function locateCue(cue, { scene, words }, { from = 0, end } = {}) {
  const inScene = (t) => Math.max(0, Math.min(scene.duration, t));
  if (typeof cue === "number") return { t: cue, index: -1 };
  const c = String(cue).trim();
  if (norm(c) === "inicio") return { t: 0, index: -1 };
  if (norm(c) === "fim") return { t: end ?? (words.length ? words.at(-1).end - scene.start : scene.duration), index: -1 };
  const seconds = c.match(/^(-?\d+(?:[.,]\d+)?)\s*s$/i);
  if (seconds) return { t: inScene(num(seconds[1])), index: -1 };
  const [, word, nth, atEnd, sign, offset] = c.match(/^(.+?)(?:#(\d+))?(>)?\s*(?:([+-])\s*(\d+(?:[.,]\d+)?))?$/) ?? [null, c];
  const target = simple(word);
  if (!target) return null;
  const hits = (test) => words.map((w, index) => ({ w, index })).filter((x) => x.index >= from && test(simple(x.w.text)));
  const k = parseInt(nth ?? "1", 10) - 1;
  const hit = hits((w) => w === target)[k] ?? hits((w) => w.startsWith(target))[k];
  if (!hit) return null;
  const shift = sign ? (sign === "-" ? -1 : 1) * num(offset) : 0;
  return { t: inScene((atEnd ? hit.w.end : hit.w.start) - scene.start + shift), index: hit.index };
}

/** Tempo (s, relativo à cena) de uma marca; sem marca, ou se a palavra não foi falada, `fallback`. */
export function cueTime(cue, ctx, fallback = 0, { where = "", end } = {}) {
  if (cue === undefined || cue === null || cue === "") return fallback;
  const hit = locateCue(cue, ctx, { end });
  if (hit) return hit.t;
  warn(`Cena ${ctx.scene.id}: "${cue}" não aparece na fala da cena${where ? ` (${where})` : ""}; usando ${fallback.toFixed(2)}s.`);
  return fallback;
}

/** Trocas de pose marcadas no roteiro (`reacao: pose @ palavra` ou `{pose: … | em: palavra}`) → poseBeats. */
export function cuedPoseBeats(poseCues, ctx, poseIds) {
  const beats = [];
  for (const { pose, cue } of poseCues ?? []) {
    const hit = poseIds.has(pose) ? locateCue(cue ?? "inicio", ctx) : null;
    if (!poseIds.has(pose)) warn(`Cena ${ctx.scene.id}: a pose "${pose}" não existe no catálogo; troca ignorada.`);
    else if (!hit) warn(`Cena ${ctx.scene.id}: "${cue}" não aparece na fala da cena; troca para "${pose}" ignorada.`);
    else beats.push({ at: +Math.max(0, hit.t - 0.1).toFixed(2), pose }); // a pose chega um pouco antes da palavra
  }
  return beats.sort((a, b) => a.at - b.at);
}
