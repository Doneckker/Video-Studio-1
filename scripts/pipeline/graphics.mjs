// Cenas prontas, [grafico: …] (src/graphics): leitura no roteiro e tempos na montagem.
//
//   [grafico: tipo | titulo: TEXTO@palavra | itens: A@palavra; B@palavra | rotulos: X; Y |
//    carimbo: TEXTO@palavra | nota: crédito]
//
// "@palavra" faz o texto entrar quando a narração diz essa palavra (marcas em cues.mjs).
import { norm, warn } from "../lib/common.mjs";
import { locateCue } from "./cues.mjs";
import { SFX } from "./sfx.mjs";

/** "TEXTO@palavra" → { text, cue }. Um "@" no começo (@usuario) é texto, não marca. */
const beat = (v) => {
  const i = v.lastIndexOf("@");
  return i > 0 ? { text: v.slice(0, i).trim(), cue: v.slice(i + 1).trim() } : { text: v.trim() };
};
const beats = (v) => v.split(";").map((s) => s.trim()).filter(Boolean).map(beat);

/** Opções de `[grafico: tipo | …]` → textos com marcas. */
export function parseGraphic(type, o) {
  const g = { type: norm(type) };
  if (!GRAPHIC_SFX[g.type]) {
    throw new Error(`[grafico: ${type}] não existe. Tipos: ${Object.keys(GRAPHIC_SFX).join(", ")} (docs/ANIMACOES.md).`);
  }
  if (o.titulo) g.title = beat(o.titulo);
  if (o.itens) g.items = beats(o.itens);
  if (o.rotulos) g.labels = beats(o.rotulos);
  if (o.carimbo) g.stamp = beat(o.carimbo);
  if (o.nota) g.note = o.nota;
  return g;
}

/**
 * Efeitos sonoros: grupo de textos → som tocado quando cada texto entra. Grupos: title, items,
 * labels, stamp; "start" toca no início da cena.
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

/**
 * Marcas de uma lista de textos → segundos desde o início da cena. Cada marca é procurada depois
 * da anterior. Textos sem marca ficam espalhados entre os vizinhos que têm; numa lista sem
 * nenhuma, entram em sequência logo no começo da cena.
 */
function resolveBeats(list, ctx, label) {
  if (!list?.length) return undefined;
  const { scene } = ctx;
  let from = 0;
  const at = list.map((b) => {
    if (!b.cue) return null;
    const hit = locateCue(b.cue, ctx, { from });
    if (!hit) {
      warn(`Cena ${scene.id}: "@${b.cue}" (${label}) não aparece na narração da cena; tempo automático.`);
      return null;
    }
    if (hit.index >= 0) from = hit.index + 1;
    return hit.t;
  });
  if (at.every((x) => x === null)) return list.map((b, k) => ({ text: b.text, at: +(0.15 + k * 0.3).toFixed(2) }));
  const n = at.length;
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

/** Resolve o gráfico da cena: { graphic, sfx }. `ctx` = { scene, words } (tempos absolutos). */
export function timeGraphic(spec, ctx) {
  const one = (b, label) => (b ? resolveBeats([b], ctx, label)[0] : undefined);
  const graphic = {
    type: spec.type,
    title: one(spec.title, "titulo"),
    items: resolveBeats(spec.items, ctx, "itens"),
    labels: resolveBeats(spec.labels, ctx, "rotulos"),
    stamp: one(spec.stamp, "carimbo"),
    note: spec.note,
  };
  const sfx = [];
  for (const [group, [name, volume]] of Object.entries(GRAPHIC_SFX[spec.type] ?? {})) {
    const list = group === "start" ? [{ at: 0.05 }] : [graphic[group]].flat().filter(Boolean);
    for (const b of list) sfx.push({ src: SFX[name], at: +(ctx.scene.start + b.at).toFixed(2), volume });
  }
  return { graphic, sfx };
}
