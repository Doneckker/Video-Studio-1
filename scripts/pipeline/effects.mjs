// Animações com placa de título (src/effects): leitura no roteiro e tempos na montagem.
//
// No roteiro, cada animação é uma opção da cena; "@ palavra" amarra o momento principal
// à fala (a primeira palavra da cena que começa assim), "@ 1.5s" a um tempo fixo e
// "@ fim" ao fim da última palavra:
//   [gancho: TÁ SE AFOGANDO | enxurrada: STEAM | contador: 29.555 lançamentos @ afogando
//    | carimbo: EVENTO CANCELADO @ seus | legendas: nao]
//   [animacao: DEMOS GRÁTIS | estandes: 6 @ grátis]
//   [animacao: Lançamentos | barras: 2025 = 21.170 @ ano; 2026 = 29.555 @ saíram | nota: Fonte: SteamDB]
//   [animacao: Próxima chance | dev | calendario: FEV 2027 > MAR 2027 > JUN 2027 @ junho]
//
// A montagem (build) transforma as marcas em segundos (`at`, `marks`), define os
// impactos que tremem a tela (`hits`) e os efeitos sonoros de cada animação.
import { warn } from "../lib/common.mjs";

const SFX = {
  whoosh: "audio/sfx/whoosh.wav",
  impact: "audio/sfx/impact.wav",
  riser: "audio/sfx/riser.wav",
  parchment: "audio/sfx/parchment.wav",
  pop: "audio/sfx/ember-pop.wav",
};

/** "texto @ marca" → { value, cue }. */
export function parseCue(v) {
  const s = String(v ?? "");
  const i = s.lastIndexOf("@");
  return i < 0 ? { value: s.trim(), cue: undefined } : { value: s.slice(0, i).trim(), cue: s.slice(i + 1).trim() || undefined };
}

const yes = (v) => !v || /^(sim|yes)$/i.test(v);

/** Opção do roteiro → animação (na ordem em que aparecem na cena). */
const PARSERS = {
  enxurrada: (v) => {
    const c = parseCue(v);
    return { kind: "flood", text: yes(c.value) ? undefined : c.value, cue: c.cue };
  },
  pilha: (v) => ({ kind: "pile", cue: parseCue(v).cue }),
  contador: (v) => {
    const c = parseCue(v);
    const m = c.value.match(/^(\S*\d\S*)\s*(.*)$/);
    return { kind: "counter", text: m ? m[1] : c.value, label: m?.[2] || undefined, cue: c.cue };
  },
  carimbo: (v) => ({ kind: "stamp", text: parseCue(v).value, cue: parseCue(v).cue }),
  selo: (v) => ({ kind: "seal", text: parseCue(v).value, cue: parseCue(v).cue }),
  faixa: (v) => {
    const c = parseCue(v);
    const [text, label] = c.value.split(/\s+\/\s+/);
    return { kind: "banner", text, label, cue: c.cue };
  },
  estandes: (v) => {
    const c = parseCue(v);
    return { kind: "booths", count: parseInt(c.value, 10) || 6, cue: c.cue };
  },
  barras: (v) => ({
    kind: "bars",
    items: String(v)
      .split(";")
      .map((part) => {
        const c = parseCue(part);
        const [label, value] = c.value.split("=").map((x) => x.trim());
        return { label, value: value ?? label, cue: c.cue };
      })
      .filter((it) => it.label),
  }),
  mesa: (v) => ({ kind: "desk", text: yes(parseCue(v).value) ? "APROVADO" : parseCue(v).value, cue: parseCue(v).cue }),
  pergaminho: (v) => ({ kind: "scroll", label: yes(parseCue(v).value) ? undefined : parseCue(v).value, cue: parseCue(v).cue }),
  esteira: (v) => ({ kind: "conveyor", text: yes(parseCue(v).value) ? undefined : parseCue(v).value, cue: parseCue(v).cue }),
  calendario: (v) => {
    const c = parseCue(v);
    return { kind: "calendar", steps: c.value.split(">").map((x) => x.trim()).filter(Boolean), cue: c.cue };
  },
  dev: () => ({ kind: "lonelyDev" }),
  faiscas: (v) => ({ kind: "sparks", cue: parseCue(v).cue }),
};
PARSERS["dev-sozinho"] = PARSERS.dev;

/** Animações declaradas nas opções de uma cena do roteiro. */
export function parseEffects(opts) {
  return Object.entries(opts ?? {})
    .filter(([k]) => PARSERS[k])
    .map(([k, v]) => PARSERS[k](v));
}

const simple = (s) =>
  String(s)
    .toLowerCase()
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .replace(/[^a-z0-9]/g, "");

/** Tempo (s, relativo à cena) de uma marca: palavra falada, "1.5s", "inicio" ou "fim". */
export function cueTime(cue, ctx, fallback) {
  if (cue === undefined || cue === null || cue === "") return fallback;
  const { scene, words } = ctx;
  const m = String(cue).match(/^(\d+(?:[.,]\d+)?)\s*s$/);
  if (m) return parseFloat(m[1].replace(",", "."));
  const c = simple(cue);
  if (c === "inicio") return 0;
  if (c === "fim") return words.length ? words.at(-1).end - scene.start : fallback;
  const w = words.find((x) => simple(x.text).startsWith(c));
  if (!w) {
    warn(`Cena ${scene.id}: marca "@ ${cue}" não encontrada na fala; usando ${fallback.toFixed(2)}s.`);
    return fallback;
  }
  return w.start - scene.start;
}

/** Ordem embaralhada (determinística) para as lanternas apagarem "ao acaso". */
const shuffled = (n) => {
  const a = [...Array(n).keys()];
  let seed = 7;
  for (let i = n - 1; i > 0; i--) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    const j = seed % (i + 1);
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
};

const r2 = (x) => +x.toFixed(2);

/**
 * Resolve as marcas das animações em tempos e devolve { fx, sfx } da cena.
 * `scene` tem start/duration; `words` são as palavras faladas na cena (tempo absoluto).
 */
export function timeEffects(specs, scene, words) {
  const ctx = { scene, words };
  const D = scene.duration;
  const sfx = [];
  const cue = (at, src, volume) => sfx.push({ src, at: r2(scene.start + Math.max(0, at)), volume });
  const fx = (specs ?? []).map((spec) => {
    const { cue: mark, ...base } = spec;
    const e = { ...base };
    switch (spec.kind) {
      case "flood":
      case "lonelyDev":
        e.at = cueTime(mark, ctx, 0);
        break;
      case "sparks":
        e.at = cueTime(mark, ctx, 0);
        cue(e.at, SFX.pop, 0.25);
        break;
      case "pile":
        e.at = cueTime(mark, ctx, Math.max(0.8, D - 0.6));
        e.hits = [{ at: e.at, strength: 0.8 }];
        cue(e.at, SFX.impact, 0.45);
        break;
      case "counter":
        e.at = cueTime(mark, ctx, 0.3);
        e.duration = 0.6;
        e.hits = [{ at: e.at + e.duration, strength: 0.35 }];
        cue(e.at + e.duration, SFX.impact, 0.3);
        break;
      case "stamp":
        e.at = cueTime(mark, ctx, 0.5);
        e.hits = [{ at: e.at, strength: 1 }];
        cue(e.at, SFX.impact, 0.55);
        break;
      case "seal":
        e.at = cueTime(mark, ctx, 0.8);
        e.hits = [{ at: e.at, strength: 1 }];
        cue(e.at - 0.45, SFX.whoosh, 0.3);
        cue(e.at, SFX.impact, 0.6);
        break;
      case "banner":
        e.at = cueTime(mark, ctx, 0.6);
        cue(e.at, SFX.riser, 0.22);
        break;
      case "booths": {
        e.at = cueTime(mark, ctx, 0.8);
        const n = e.count ?? 6;
        const step = Math.min(0.3, Math.max(0.12, (D - 0.4 - e.at) / n));
        const order = shuffled(n);
        e.marks = order.map((k) => r2(e.at + k * step));
        for (const t of e.marks) cue(t, SFX.pop, 0.2);
        break;
      }
      case "bars": {
        // "@ a .. b": a barra começa a subir em `a` e chega ao valor (ou rasga o teto) em `b`.
        const num = (v) => parseFloat(String(v).match(/\d[\d.]*(?:,\d+)?/)?.[0]?.replace(/\./g, "").replace(",", ".") ?? "0");
        const items = spec.items ?? [];
        const tallest = items.reduce((b, it, i) => (num(it.value) > num(items[b].value) ? i : b), 0);
        let prev = 0.3;
        e.items = items.map((it, i) => {
          const [a, b] = String(it.cue ?? "").split("..").map((x) => x.trim());
          const at = cueTime(a || undefined, ctx, prev);
          const end = b ? cueTime(b, ctx, at + 1.4) : null;
          const peak = i === tallest ? 0.72 : 1;
          const duration = end !== null && end > at ? (end + (i === tallest ? 0.15 : 0.2) - at) / peak : 1.4;
          prev = at + 1.2;
          cue(at, SFX.whoosh, 0.2);
          return { label: it.label, value: it.value, at: r2(at), duration: r2(duration) };
        });
        const big = e.items[tallest];
        if (big) {
          const tear = r2(big.at + big.duration * 0.72);
          e.marks = [tear];
          e.hits = [{ at: tear, strength: 0.7 }];
          cue(tear, SFX.impact, 0.45);
        }
        e.at = e.items[0]?.at ?? 0;
        break;
      }
      case "desk":
        e.at = cueTime(mark, ctx, Math.max(0.5, D - 1.5));
        cue(e.at, SFX.whoosh, 0.3);
        break;
      case "scroll":
        e.at = cueTime(mark, ctx, 0.1);
        e.duration = 1.0;
        cue(e.at, SFX.parchment, 0.5);
        break;
      case "conveyor":
        e.at = cueTime(mark, ctx, 1.5);
        cue(e.at, SFX.pop, 0.4);
        break;
      case "calendar": {
        e.at = cueTime(mark, ctx, Math.max(1, D - 0.6));
        const flips = Math.max(0, (e.steps?.length ?? 1) - 1);
        const from = Math.max(0.3, e.at - 1.1);
        e.marks = [...Array(flips).keys()].map((i) => r2(from + (flips > 1 ? (i * (e.at - 0.15 - from)) / (flips - 1) : 0)));
        e.hits = [{ at: e.at, strength: 0.3 }];
        for (const t of e.marks) cue(t, SFX.whoosh, 0.16);
        cue(e.at, SFX.impact, 0.3);
        break;
      }
      default:
        warn(`Cena ${scene.id}: animação desconhecida "${spec.kind}".`);
        e.at = 0;
    }
    e.at = r2(e.at);
    if (e.duration) e.duration = r2(e.duration);
    if (e.hits) e.hits = e.hits.map((h) => ({ at: r2(h.at), strength: h.strength }));
    return e;
  });
  return { fx, sfx };
}

/** Tempo em que cada palavra do título é falada na cena (título do gancho). */
export function titleCues(title, scene, words) {
  let from = 0;
  return String(title ?? "")
    .split(/\s+/)
    .filter(Boolean)
    .map((tw) => {
      const k = words.findIndex((w, i) => i >= from && simple(w.text) === simple(tw));
      if (k < 0) return null;
      from = k + 1;
      return r2(words[k].start - scene.start);
    });
}

/** Trocas de pose marcadas no roteiro (`troca: pose @ palavra`) → poseBeats. */
export function cuedPoseBeats(poseCues, scene, words) {
  return (poseCues ?? [])
    .map((pc) => {
      const at = cueTime(pc.cue, { scene, words }, NaN);
      return Number.isFinite(at) ? { at: r2(Math.max(0.05, at - 0.05)), pose: pc.pose } : null;
    })
    .filter(Boolean);
}
