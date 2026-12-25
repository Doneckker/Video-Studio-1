// Elementos animados (src/elements): objetos soltos que o roteiro posiciona em qualquer cena, um por
// linha entre chaves. Leitura no roteiro e tempos na montagem.
//
//   {placa: TEXTO / SEGUNDA LINHA | estilo: queda | em: palavra}
//   {lupa | itens: SKINS?; PLACAS? | tempos: Skins; placas}
//   {pose: surpreso | em: milhões}          troca de pose na palavra
//   {tremor | em: guerra}                   tremor de tela
//
// `em` (entrada), `ate` (saída) e `tempos` (momentos internos) usam as marcas de cues.mjs.
import { norm } from "../lib/common.mjs";
import { cueTime } from "./cues.mjs";
import { SFX } from "./sfx.mjs";

/** Elementos animados: nome no roteiro → tipo no motor (+ estilo implícito). */
const ELEMENTS = {
  placa: ["sign"], carimbo: ["stamp"], balao: ["burst"], grito: ["burst"], onibus: ["bus"],
  calendario: ["calendar"], jogo: ["gameTitle"], titulo: ["gameTitle"], celular: ["phone"], lupa: ["magnifier"],
  selo: ["seal"], microfone: ["mic"], ficha: ["chip"], aposta: ["chip"], pincel: ["brush"],
  pensamento: ["thought"], comentarios: ["comments"], "abaixo-assinado": ["petition"], peticao: ["petition"],
  fogo: ["fireWord"], contador: ["counter"], botoes: ["choices"], escolha: ["choices"],
  texto: ["label"], nome: ["label", "nome"], data: ["label", "data"], fonte: ["label", "fonte"], alerta: ["label", "alerta"],
  escurecer: ["dim"], silencio: ["dim"],
};

const num = (v) => {
  const n = parseFloat(String(v).replace(",", "."));
  return isFinite(n) ? n : undefined;
};

const splitList = (v) => (v ?? "").split(";").map((s) => s.trim()).filter(Boolean);

/** Linha `{tipo: texto | opção: valor}` já separada → { element }, { pose } ou { shake }. */
export function parseElement({ kind, value, opts }) {
  const at = opts.em ?? "inicio";
  if (kind === "pose") return { pose: { pose: value, cue: at } };
  if (kind === "tremor") return { shake: { at, strength: num(opts.forca) ?? 16, duration: num(opts.duracao) ?? 0.45 } };
  const def = ELEMENTS[kind];
  if (!def) throw new Error(`Elemento desconhecido no roteiro: {${kind}} (veja a lista em docs/ANIMACOES.md)`);
  const el = { kind: def[0], at };
  if (value) el.text = value;
  const variant = opts.estilo ?? def[1];
  if (variant) el.variant = variant;
  if (opts.ate) el.until = opts.ate;
  if (opts.tempos) el.times = splitList(opts.tempos);
  if (opts.itens) el.items = splitList(opts.itens);
  if (opts.sub ?? opts.legenda) el.sub = opts.sub ?? opts.legenda;
  if (opts.valor) el.value = opts.valor;
  for (const [k, field] of [["x", "x"], ["y", "y"], ["escala", "scale"], ["rotacao", "rotate"]]) if (opts[k] !== undefined) el[field] = num(opts[k]);
  if (opts.camada) el.layer = /^(frente|topo|top)/.test(norm(opts.camada)) ? "top" : "base";
  if (opts.tremor) el.shake = opts.tremor === "sim" ? 16 : num(opts.tremor);
  return { element: el };
}

/** Duração da queda da placa (igual a SIGN_FALL em src/elements/Sign.tsx). */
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
function elementSfx(g) {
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

/**
 * Elementos e tremores de uma cena → { elements, shakes, ducks, sfx }. Tempos dos elementos são
 * relativos à cena; os de shakes, ducks e sfx são absolutos. `ctx` = { scene, words }.
 */
export function timeElements(planScene, ctx) {
  const { scene } = ctx;
  const r3 = (x) => +x.toFixed(3);
  const at = (cue, where, end) => r3(cueTime(cue, ctx, 0, { where, end }));
  const timed = (planScene.elements ?? []).map(({ shake, ...raw }) => {
    const where = `{${raw.kind}${raw.text ? `: ${raw.text}` : ""}}`;
    const el = { ...raw, at: at(raw.at, where) };
    if (raw.until !== undefined) el.until = at(raw.until, where, scene.duration);
    if (raw.times) el.times = raw.times.map((x) => at(x, where));
    return { el, shake };
  });
  const elements = timed.map((x) => x.el);
  const shakes = [
    ...timed.filter((x) => x.shake).map((x) => ({ at: impactTime(x.el), strength: x.shake, duration: 0.45 })),
    ...(planScene.shakes ?? []).map((s) => ({ ...s, at: at(s.at, "{tremor}") })),
  ].map((s) => ({ ...s, at: r3(scene.start + s.at) }));
  // {silencio}/{escurecer}: a trilha também baixa nesse trecho.
  const ducks = elements
    .filter((el) => el.kind === "dim")
    .map((el) => ({ from: r3(scene.start + el.at), to: r3(scene.start + (el.until ?? scene.duration)), level: 0.2 }));
  const sfx = elements.flatMap((el) =>
    elementSfx(el).map(([name, t, volume]) => ({ src: SFX[name], at: r3(scene.start + Math.max(0, t)), volume })),
  );
  return { elements, shakes, ducks, sfx };
}
