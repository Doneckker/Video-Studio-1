// Etapa 1 — interpreta o roteiro e gera plan.json: cenas, layouts, cenário,
// poses do catálogo, palavras de destaque e consultas de imagem.
// O plan.json pode ser editado à mão; as etapas seguintes respeitam as edições.
import { existsSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { ROOT, log, norm, paths, readJson, warn, writeJson } from "../lib/common.mjs";
import { cleanScript, performScene } from "./emotion.mjs";
import { parseRoteiro } from "./roteiro.mjs";

const CATALOG = join(ROOT, "public/assets/pose-catalog/catalog.json");

/** Afinidade de cada layout com os "moods" das poses. */
const LAYOUT_MOODS = {
  hook: ["intro"],
  host: ["explain", "intro", "story", "calm"],
  frame: ["emphasis", "explain"],
  showcase: ["explain", "emphasis"],
  headline: ["reaction", "emphasis", "caution"],
  fact: ["reaction", "celebrate", "emphasis"],
  quote: ["caution", "explain", "emphasis"],
  outro: ["outro", "calm"],
  graphic: ["emphasis", "explain"],
  motion: ["emphasis", "explain", "reaction"],
  stage: ["story", "calm", "outro"],
};

const NUMBER_RE = /(R\$\s?)?\d[\d.,]*\s?(%|mil\b|milh(ão|ões)|bilh(ão|ões)|trilh(ão|ões)|anos?\b|horas?\b|dias?\b|pessoas\b|jogadores\b|cópias\b|vezes\b|reais\b|dólares\b)/i;
const ATTRIBUTION_RE = /\b(segundo|de acordo com|anunciou|publicou|reportou|divulgou|confirmou|revelou|informou)\b/i;
const STOP = new Set(["O", "A", "Os", "As", "E", "Mas", "Se", "Isso", "Esse", "Essa", "Ele", "Ela", "Um", "Uma", "No", "Na", "Em", "De", "Do", "Da", "Por", "Para", "Com", "Que", "Quando", "Hoje", "Agora", "Então", "Sim", "Não", "Você", "Eu", "Nós", "Olha", "Veja", "Calma", "Pois", "Segundo", "Conforme", "Nos", "Nas", "Foram", "Foi", "Era", "Mesmo", "Também", "Só", "Ainda", "Depois", "Antes", "Enquanto", "Assim", "Aqui", "Lá", "Ou", "Como", "Porque", "Quem", "Qual", "Onde", "Tudo", "Todos", "Cada", "Seu", "Sua", "Este", "Esta", "Isto", "Aquele", "Aquela", "Já", "Vai", "Vamos", "Conta"]);

const words = (s) => s.split(/\s+/).filter(Boolean);

/** Divide textos longos em pedaços de frases completas (cenas automáticas). */
function splitLong(text, maxWords = 42) {
  if (words(text).length <= maxWords) return [text];
  const sentences = text.match(/[^.!?…]+[.!?…]+["”]?|\S[^.!?…]*$/g) ?? [text];
  const chunks = [];
  let cur = "";
  for (const s of sentences) {
    if (cur && words(cur + " " + s).length > maxWords) {
      chunks.push(cur.trim());
      cur = s;
    } else cur += " " + s;
  }
  if (cur.trim()) chunks.push(cur.trim());
  return chunks;
}

/** Nomes próprios e termos com números (ex.: "GTA 6", "Rockstar Games"). */
export function extractEntities(text) {
  const out = [];
  const tokens = text.replace(/[“”"()]/g, " ").split(/\s+/);
  let cur = [];
  const push = () => {
    if (cur.length) out.push(cur.join(" "));
    cur = [];
  };
  tokens.forEach((raw, i) => {
    const t = raw.replace(/[.,!?:;…]+$/, "");
    const sentenceStart = i === 0 || /[.!?…:]$/.test(tokens[i - 1] ?? "");
    const isCap = /^[A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9]/.test(t) && !(sentenceStart && STOP.has(t)) && !STOP.has(t);
    const isNum = /^\d+$/.test(t) && cur.length > 0;
    if ((isCap && t.length > 1) || isNum) cur.push(t);
    else push();
    if (/[.,!?:;…]$/.test(raw)) push();
  });
  push();
  return [...new Set(out)].filter((e) => e.length > 2);
}

/** Clima de pose que combina com a emoção da voz (o corpo acompanha a interpretação). */
const EMOTION_MOODS = {
  excited: ["hype", "celebrate"],
  surprised: ["reaction"],
  angry: ["emphasis", "caution"],
  sad: ["calm"],
  disappointed: ["calm", "caution"],
  serious: ["explain", "emphasis"],
  dramatic: ["hype", "emphasis"],
  curious: ["explain", "story"],
  sarcastic: ["story", "calm"],
  happy: ["celebrate", "confirm"],
  fearful: ["caution", "reaction"],
  confident: ["confirm", "emphasis"],
  whispering: ["story", "explain"],
  amused: ["story", "calm"],
};
const HIGH_ENERGY = new Set(["excited", "surprised", "angry", "dramatic"]);
const LOW_ENERGY = new Set(["sad", "disappointed", "whispering"]);

/**
 * Emoção com que a cena abre, se vier do roteiro ou do texto (não da própria pose).
 * Viradas de emoção no meio da cena viram trocas de pose na montagem (build).
 */
function sceneEmotion(scene, index, total) {
  const first = performScene({ ...scene, pose: undefined }, { index, total })[0];
  return first && !/^(pose|cena)/.test(first.source) ? first.emotion : null;
}

function scorePoses(catalog, scene, role, usage, prevPose, nextPose, emotion = null) {
  const text = " " + norm(scene.text) + " ";
  const moods = LAYOUT_MOODS[role] ?? LAYOUT_MOODS[scene.layout] ?? [];
  const voiceMoods = EMOTION_MOODS[emotion] ?? [];
  return catalog.poses
    .map((p) => {
      let s = 0;
      for (const k of p.keywords ?? []) if (text.includes(" " + norm(k) + " ") || text.includes(" " + norm(k))) s += 2;
      for (const m of p.moods ?? []) if (moods.includes(m)) s += moods.indexOf(m) === 0 ? 3 : 1.5;
      for (const m of p.moods ?? []) if (voiceMoods.includes(m)) s += voiceMoods.indexOf(m) === 0 ? 3 : 2;
      if (HIGH_ENERGY.has(emotion) && p.energy === "low") s -= 3;
      if (LOW_ENERGY.has(emotion) && p.energy === "high") s -= 3;
      s -= (usage.get(p.id) ?? 0) * 1.6;
      if (p.id === prevPose || p.id === nextPose) s -= 4;
      if (role === "hook" && p.id === "bem-vindo") s += 2;
      if (role === "outro" && p.id === "aceno") s += 1;
      if (/\?\s*$/.test(scene.text) && (p.moods ?? []).includes("story")) s += 1;
      return { id: p.id, s };
    })
    .sort((a, b) => b.s - a.s);
}

export function planProduction(slug, { force = false } = {}) {
  const P = paths(slug);
  if (!existsSync(P.roteiro)) throw new Error(`Roteiro não encontrado: ${P.roteiro}`);
  if (existsSync(P.plan) && !force) {
    log(`plan.json já existe (use --force para refazer a partir do roteiro).`);
    return readJson(P.plan);
  }
  const catalog = JSON.parse(readFileSync(CATALOG, "utf8"));
  // Ao refazer o plano, reaproveita imagens e manchetes já pesquisadas (mesmo texto).
  const previous = new Map((readJson(P.plan, { scenes: [] }).scenes ?? []).map((s) => [s.text, s]));
  const poseIds = new Set(catalog.poses.map((p) => p.id));
  const r = parseRoteiro(P.roteiro);

  // Expande cenas automáticas longas.
  const raw = r.scenes.flatMap((s) =>
    s.layout === "auto"
      ? splitLong(s.script ?? s.text).map((script) => {
          const text = cleanScript(script);
          return text === script ? { ...s, text, script: undefined } : { ...s, text, script };
        })
      : [s],
  );
  const last = raw.length - 1;
  const usage = new Map();
  let prevPose = null;
  let altern = 0;

  const scenes = raw.map((s, i) => {
    const scene = { id: `c${String(i + 1).padStart(2, "0")}`, ...s };
    let role = scene.layout;
    if (scene.layout === "auto") {
      if (i === 0) {
        scene.layout = "host";
        role = "hook";
      } else if (i === last && /\?/.test(scene.text)) scene.layout = "outro";
      else if (NUMBER_RE.test(scene.text) && !ATTRIBUTION_RE.test(scene.text)) {
        scene.layout = "fact";
        const m = scene.text.match(NUMBER_RE);
        scene.fact = { value: m[0].trim(), label: "" };
      } else if (ATTRIBUTION_RE.test(scene.text)) scene.layout = "headline";
      else scene.layout = ["frame", "showcase"][altern++ % 2];
      if (role === "auto") role = scene.layout;
    } else if (scene.kind === "gancho" || scene.kind === "abertura") role = "hook";
    delete scene.kind;

    if (scene.layout === "host" && role === "hook" && !scene.title) scene.title = r.title;
    if (scene.layout === "outro" && !scene.title) {
      const q = scene.text.match(/[^.!?]*\?/g);
      scene.title = q ? q[q.length - 1].trim() : scene.text;
    }
    // `fundo:` no roteiro fixa o cenário; sem ele, manchete e citação podem ir para o quadro no render.
    scene.backgroundLocked = Boolean(scene.background);
    scene.background ??= scene.layout === "frame" ? "frame" : "open";

    // Pose
    if (scene.pose && !poseIds.has(scene.pose)) {
      warn(`Cena ${scene.id}: pose "${scene.pose}" não existe no catálogo; escolhendo automaticamente.`);
      delete scene.pose;
    }
    scene.poseLocked = Boolean(scene.pose);
    // Trocas marcadas no roteiro (`troca: pose @ palavra`) só com poses do catálogo.
    if (scene.poseCues?.length) {
      for (const pc of scene.poseCues) if (!poseIds.has(pc.pose)) warn(`Cena ${scene.id}: troca para a pose "${pc.pose}", que não existe no catálogo; ignorada.`);
      scene.poseCues = scene.poseCues.filter((pc) => poseIds.has(pc.pose));
    }
    // Evita repetir a pose vizinha, inclusive a pose fixada na cena seguinte.
    const nextPose = raw[i + 1]?.pose && poseIds.has(raw[i + 1].pose) ? raw[i + 1].pose : null;
    if (!scene.pose) scene.pose = scorePoses(catalog, scene, role, usage, prevPose, nextPose, sceneEmotion(scene, i, raw.length))[0].id;
    usage.set(scene.pose, (usage.get(scene.pose) ?? 0) + 1);
    prevPose = scene.pose;

    // Destaques nas legendas: números e nomes próprios.
    const entities = extractEntities(scene.text);
    const nums = scene.text.match(/\d[\d.,]*\s?(%|mil|milhões|milhão|bilhões|bilhão)?/g) ?? [];
    scene.keywords ??= [...new Set([...entities, ...nums.map((n) => n.trim())])].slice(0, 6);

    // Mídia: cenas que mostram imagens precisam de consultas.
    const needsMedia = ["frame", "showcase"].includes(scene.layout) || (scene.layout === "headline" && !scene.media);
    if (needsMedia && !scene.media?.length && !scene.imageQueries?.length) {
      // Manchetes citam veículos: a imagem deve ilustrar o assunto, não o veículo.
      const themed = extractEntities(r.tema);
      scene.imageQueries =
        scene.layout === "headline" ? (themed.length ? themed : [r.tema]) : entities.length ? entities.slice(0, 2) : [r.tema];
    }
    const old = previous.get(scene.text);
    if (old?.media?.length && !scene.media?.length) scene.media = old.media;
    if (old?.headline?.title && scene.layout === "headline" && !scene.headline?.title) scene.headline = old.headline;
    scene.media ??= [];
    return scene;
  });

  const plan = {
    slug,
    title: r.title,
    tema: r.tema,
    pesquisa: r.pesquisa,
    voice: r.voz || undefined,
    createdAt: new Date().toISOString(),
    scenes,
  };
  writeJson(P.plan, plan);
  log(`Plano: ${scenes.length} cenas → ${P.plan}`);
  for (const s of scenes) log(`  ${s.id} ${s.layout.padEnd(8)} ${s.background.padEnd(5)} pose=${s.pose.padEnd(22)} ${s.text.slice(0, 50)}…`);
  return plan;
}
