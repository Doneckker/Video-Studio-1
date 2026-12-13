// Interpretação vocal do apresentador (Donecker).
//
// O roteiro é analisado frase a frase e cada trecho recebe uma emoção (tags em inglês,
// ex.: [excited], [curious], [serious]). A emoção nunca é enviada ao TTS como texto:
// esta camada a converte no que cada serviço entende.
//
// - edge-tts (padrão): o serviço aceita só velocidade, tom e volume por pedido
//   (SSML com <break>, <emphasis>, prosódia aninhada e estilos é recusado). Por isso a
//   emoção vira: prosódia por trecho, pontuação falada (! … ?), divisão da frase em
//   trechos (suspense antes de uma revelação, ênfase), pausas sob medida e, no
//   sussurro, um filtro de áudio.
// - ElevenLabs v3: recebe "audio tags" próprias ([excited], [whispers]...), reticências
//   para pausas e palavras em MAIÚSCULAS para ênfase.
//
// Ordem de decisão de cada frase:
// 1. tag no roteiro: [excited] (vale até a próxima tag da cena), "(surpreso)" no começo
//    da frase, ou `emocao:` na cena;
// 2. análise com IA (`voice --ai`), se feita para o mesmo texto;
// 3. análise do texto: expressões em português, pontuação, posição na narrativa;
// 4. tipo da cena e pose do apresentador.
import { norm } from "../lib/common.mjs";

/**
 * Perfis de interpretação, relativos à voz base: rate (%), pitch (Hz), volume (%) vão
 * para o TTS; gain (dB) é aplicado depois no áudio (o volume do edge-tts muda pouco);
 * pause = respiro após a frase (s), before = expectativa antes da frase (s).
 * Valores contidos de propósito: a voz deve mudar de clima sem virar caricatura.
 */
export const EMOTIONS = {
  neutral: { label: "neutro", rate: 4, pitch: 0, volume: 0, gain: 0, pause: 0.24, eleven: "" },
  excited: { label: "empolgado", rate: 14, pitch: 9, volume: 8, gain: 1.5, pause: 0.14, eleven: "[excited]" },
  curious: { label: "curioso", rate: -5, pitch: 8, volume: 0, gain: 0, pause: 0.3, eleven: "[curious]" },
  surprised: { label: "surpreso", rate: 8, pitch: 15, volume: 10, gain: 2, pause: 0.24, before: 0.12, eleven: "[surprised]" },
  angry: { label: "indignado", rate: 5, pitch: -2, volume: 15, gain: 2.5, pause: 0.22, eleven: "[angry]" },
  sad: { label: "triste", rate: -14, pitch: -8, volume: -8, gain: -2.5, pause: 0.42, eleven: "[sad]" },
  serious: { label: "sério", rate: -3, pitch: -4, volume: 3, gain: 0.5, pause: 0.3, eleven: "[serious]" },
  dramatic: { label: "dramático", rate: -10, pitch: -5, volume: 4, gain: 0.5, pause: 0.46, before: 0.28, eleven: "[dramatic]" },
  sarcastic: { label: "irônico", rate: -10, pitch: 5, volume: 0, gain: 0, pause: 0.32, eleven: "[sarcastic]" },
  happy: { label: "alegre", rate: 8, pitch: 7, volume: 5, gain: 1, pause: 0.2, eleven: "[happy]" },
  fearful: { label: "apreensivo", rate: 12, pitch: 7, volume: -6, gain: -2, pause: 0.22, eleven: "[nervous]" },
  confident: { label: "confiante", rate: 3, pitch: -1, volume: 7, gain: 1.5, pause: 0.24, eleven: "[confident]" },
  whispering: { label: "sussurro", rate: -10, pitch: -3, volume: -12, gain: 0, pause: 0.34, eleven: "[whispers]", fx: "whisper" },
  amused: { label: "divertido", rate: 6, pitch: 8, volume: 3, gain: 0.5, pause: 0.22, eleven: "[amused]" },
  disappointed: { label: "decepcionado", rate: -12, pitch: -7, volume: -5, gain: -1.5, pause: 0.38, eleven: "[disappointed]" },
};

/** Ajuste fixo de personagem sobre a voz base: jovem, caloroso, nunca grave demais. */
export const CHARACTER = { rate: 0, pitch: 3, volume: 0 };

/** Intensidade: [excited-] suave, [excited] normal, [excited+] forte. */
export const INTENSITY = { suave: 0.6, normal: 1, forte: 1.35 };

/** Nomes em português (e os usados nas versões anteriores) → tag. */
const ALIASES = {
  neutro: "neutral", normal: "neutral", natural: "neutral",
  animado: "excited", animada: "excited", empolgado: "excited", empolgada: "excited", entusiasmo: "excited",
  curioso: "curious", curiosa: "curious", curiosidade: "curious", misterioso: "curious", misteriosa: "curious", misterio: "curious",
  surpreso: "surprised", surpresa: "surprised", espanto: "surprised",
  indignado: "angry", indignada: "angry", irritado: "angry", irritada: "angry", raiva: "angry", bravo: "angry",
  triste: "sad", tristeza: "sad",
  serio: "serious", seria: "serious", tenso: "serious", tensa: "serious", calmo: "serious", calma: "serious",
  dramatico: "dramatic", dramatica: "dramatic", suspense: "dramatic", expectativa: "dramatic",
  ironico: "sarcastic", ironica: "sarcastic", ironia: "sarcastic", sarcastico: "sarcastic", sarcasmo: "sarcastic",
  alegre: "happy", feliz: "happy", caloroso: "happy", calorosa: "happy", alegria: "happy",
  apreensivo: "fearful", apreensiva: "fearful", medo: "fearful", preocupado: "fearful", preocupada: "fearful", nervous: "fearful",
  confiante: "confident", enfatico: "confident", enfatica: "confident", enfase: "confident", conviccao: "confident",
  sussurro: "whispering", sussurrando: "whispering", segredo: "whispering", whisper: "whispering", whispers: "whispering",
  divertido: "amused", divertida: "amused", humor: "amused", engracado: "amused",
  decepcionado: "disappointed", decepcionada: "disappointed", decepcao: "disappointed", desapontado: "disappointed",
};

export const resolveEmotion = (name) => {
  const n = norm(name ?? "").replace(/\s+/g, "");
  if (EMOTIONS[n]) return n;
  return ALIASES[n] ?? null;
};

/** "excited", "excited+", "surpreso-", "angry:forte" → { emotion, intensity } ou null. */
export function parseTag(body) {
  const m = String(body).trim().match(/^([a-zA-ZÀ-ú]+)\s*(?:([+-])|:\s*(forte|suave|leve|normal))?$/);
  if (!m) return null;
  const emotion = resolveEmotion(m[1]);
  if (!emotion) return null;
  const mod = m[2] ?? m[3];
  const intensity = mod === "+" || mod === "forte" ? "forte" : mod === "-" || mod === "suave" || mod === "leve" ? "suave" : "normal";
  return { emotion, intensity };
}

const BRACKET_TAG = /\[([^\]\n]{2,24})\]/g;
const LEAD_PAREN = /^\(([a-zà-ú]+)\)\s*/i;
const EMPHASIS = /\*([^*\n]+)\*/g;
const HAS_EMPHASIS = /\*[^*\n]+\*/;

/** Texto limpo (legendas, pesquisa): sem tags de emoção e sem marcas de ênfase. */
export function cleanScript(text) {
  return String(text)
    .replace(BRACKET_TAG, (all, body) => (parseTag(body) ? " " : all))
    .replace(/(^|[.!?…]\s+)\(([a-zà-ú]+)\)\s*/gi, (all, pre, body) => (parseTag(body) ? pre : all))
    .replace(EMPHASIS, "$1")
    .replace(/\s+([,.!?…;:])/g, "$1")
    .replace(/\s+/g, " ")
    .trim();
}

/** Divide em frases, preservando pontuação (tags no meio não quebram a frase). */
export const sentences = (text) =>
  (String(text).match(/[^.!?…]+(?:[.!?…]+["”»]?|$)/g) ?? [text]).map((s) => s.trim()).filter(Boolean);

// ---------------------------------------------------------------------------
// Análise do texto
// ---------------------------------------------------------------------------

/**
 * Pistas em português (normalizadas, sem acento). Cada pista casa com o início de
 * uma palavra: "revolt" pega revolta, revoltados...
 */
const CUES = {
  surprised: [
    "nao vai acreditar", "inacreditavel", "acredite se quiser", "ninguem esperava", "do nada", "surpreendeu",
    "surpreendente", "chocou", "chocante", "uau", "olha so", "simplesmente", "de repente", "pasmem", "inesperad",
    "ainda pior", "ainda melhor", "voce acredita", "nem acredito", "pegou todo mundo",
  ],
  excited: [
    "finalmente", "chegou", "vem ai", "anunciad", "revelad", "trailer", "epico", "gigante", "incrivel",
    "sensacional", "imperdivel", "enfim", "agora sim", "bora", "vamos nessa", "lancamento", "estreia",
  ],
  curious: [
    "por que", "sera que", "misterio", "misterios", "segredo", "estranh", "curios", "perceberam", "descobriram",
    "pista", "intrigante", "como assim", "o que isso significa", "tudo comecou", "investig", "teoria",
  ],
  angry: [
    "absurd", "revolt", "indign", "inaceitavel", "furios", "vergonh", "boicot", "abuso", "abusiv", "nada satisfeit",
    "reclamar", "reclamac", "criticad", "criticas", "detonad", "ganancia", "descaso", "desrespeito", "irritad",
  ],
  sad: [
    "morreu", "faleceu", "falecimento", "luto", "triste", "tristeza", "perda", "adeus", "demiss", "demitid",
    "encerr", "fechou as portas", "fim de uma era", "despedida",
  ],
  disappointed: [
    "adiad", "adiamento", "decepc", "infelizmente", "ficou de fora", "atrasou", "atraso", "frustr", "cancelad",
    "nao vai rolar", "que pena", "deixou a desejar", "piorou",
  ],
  serious: [
    "oficial", "oficialmente", "confirmou", "confirmado", "comunicado", "de acordo com", "segundo o", "segundo a",
    "processo", "justica", "tribunal", "relatorio", "investigacao", "dados", "lei", "acordo", "rumor", "rumores",
    "nao confirmou", "nao comentou",
  ],
  dramatic: [
    "mas o que aconteceu depois", "e agora", "o futuro", "em duvida", "pode mudar tudo", "a verdade e",
    "o problema e que", "so que", "ate que", "e entao", "nada seria como antes", "o pior", "o mais estranho",
  ],
  sarcastic: [
    "claro, ne", "obvio, ne", "quem diria", "parabens", "que surpresa", "genial, ne", "como sempre", "nunca falha",
    "que coincidencia", "logico",
  ],
  happy: [
    "boa noticia", "felizmente", "de graca", "gratis", "comemor", "sucesso", "vitoria", "recorde", "otima noticia",
    "alegria", "presente", "valeu", "obrigado",
  ],
  fearful: [
    "perigo", "perigos", "risco", "medo", "ameaca", "golpe", "cuidado", "alerta", "assustador", "preocupa", "vazament",
    "invasao", "hacker",
  ],
  confident: [
    "com certeza", "sem duvida", "garantid", "pode apostar", "vale a pena", "fica tranquilo", "calma", "fato e",
    "e simples", "pode confiar", "o que importa",
  ],
  whispering: ["ca entre nos", "entre nos", "baixinho", "so entre a gente", "nao conta pra ninguem"],
  amused: [
    "piada", "meme", "memes", "engracad", "hilari", "rir", "risada", "kkk", "zoeira", "zoar", "brincadeira",
    "comedia", "ironicamente",
  ],
};

/** Pistas curtas que só valem como palavra inteira (evita "lei" em "leitores"). */
const WHOLE = new Set(["rumor", "lei", "rir", "uau", "medo", "luto", "risco", "perda", "dados", "pista", "acordo", "presente", "teoria", "logico", "valeu", "trailer", "chegou", "enfim", "bora", "segredo", "piada", "meme", "memes", "golpe", "perigo", "triste", "adeus", "calma"]);
const CUE_LIST = Object.entries(CUES).flatMap(([emotion, list]) =>
  list.map((cue) => {
    const c = norm(cue).trim();
    return { emotion, cue: WHOLE.has(c) ? c + " " : c };
  }),
);

/** Lê uma frase e diz qual emoção o texto pede. Retorna { emotion, score, cues } ou null. */
export function analyzeSentence(text) {
  const t = " " + norm(text).replace(/[^a-z0-9 ,]/g, " ").replace(/\s+/g, " ") + " ";
  const score = {};
  const cues = {};
  const add = (e, n, why) => {
    score[e] = (score[e] ?? 0) + n;
    (cues[e] ??= []).push(why);
  };
  for (const { emotion, cue } of CUE_LIST) {
    if (t.includes(" " + cue)) add(emotion, cue.trim().includes(" ") ? 3 : 2, cue.trim());
  }
  const raw = String(text).trim();
  if (/\?["”]?$/.test(raw)) add("curious", /(^|\s)voc[eê]s?(?=[\s?!.,]|$)/i.test(raw) ? 2 : 1, "?");
  if (/!["”]?$/.test(raw)) {
    add("excited", 1, "!");
    add("surprised", 1, "!");
  }
  if (/…|\.\.\./.test(raw.slice(0, -1))) add("dramatic", 1, "…");
  if (/\b\d{1,2} de [a-zç]+|\b\d{2,}\b/i.test(raw)) add("serious", 1, "número/data");
  const best = Object.entries(score).sort((a, b) => b[1] - a[1])[0];
  if (!best || best[1] < 2) return null;
  return { emotion: best[0], score: best[1], cues: cues[best[0]] };
}

/** Emoção de base pela pose do apresentador (a voz acompanha o corpo). */
const POSE_EMOTION = {
  "bem-vindo": "excited",
  "maos-abertas": "neutral",
  "apontando-direita": "confident",
  "sinal-de-vitoria": "excited",
  surpreso: "surprised",
  "defesa-bracos-abertos": "confident",
  joinha: "happy",
  "avanco-de-combate": "excited",
  "descanso-com-caneca": "amused",
  aceno: "happy",
  "bracos-cruzados": "confident",
  reflexao: "curious",
  gargalhada: "amused",
  irritado: "angry",
  "posicao-de-combate": "dramatic",
  "espada-sobre-ombro": "confident",
  leitura: "serious",
  meditacao: "neutral",
};

/** Emoção de base pelo tipo de cena. */
const LAYOUT_EMOTION = { headline: "serious", fact: "confident", quote: "serious", outro: "curious" };

/** Quanto duas emoções "distam": mudanças grandes ganham um respiro a mais. */
const energy = (e) => (EMOTIONS[e].rate + EMOTIONS[e].pitch + EMOTIONS[e].volume) / 3;

// ---------------------------------------------------------------------------
// Interpretação de uma cena
// ---------------------------------------------------------------------------

/** Quebra a frase em pedaços por tag no meio: "algo estranho, [surprised] e então…". */
function splitByTags(sentence) {
  const parts = [];
  let last = 0;
  let tag = null;
  const lead = sentence.match(LEAD_PAREN);
  if (lead && parseTag(lead[1])) {
    // "(surpreso)" vale só para esta frase
    tag = { ...parseTag(lead[1]), once: true };
    last = lead[0].length;
  }
  for (const m of sentence.matchAll(BRACKET_TAG)) {
    const parsed = parseTag(m[1]);
    if (!parsed) continue;
    const before = sentence.slice(last, m.index);
    if (before.trim()) parts.push({ script: before.trim(), tag });
    tag = parsed;
    last = m.index + m[0].length;
  }
  const rest = sentence.slice(last);
  if (rest.trim()) parts.push({ script: rest.trim(), tag });
  return parts;
}

/** Divide em frases curtas pela pontuação interna, guardando a pontuação. */
const phrases = (text) => (text.match(/[^,;:—]+(?:[,;:—]+|$)/g) ?? [text]).map((p) => p.trim()).filter(Boolean);

/** Texto falado: pontuação que ajuda o TTS a interpretar (as legendas usam o texto original). */
function spokenShape(text, emotion, role) {
  let t = text.replace(EMPHASIS, "$1");
  if (role === "setup") t = t.replace(/[,;:—]+$/, "").trim() + "…";
  // frases afirmativas empolgadas/surpresas/indignadas ganham "!" na fala
  else if (["excited", "surprised", "angry", "happy"].includes(emotion) && /[^.]\.$/.test(t)) t = t.slice(0, -1) + "!";
  return t;
}

/**
 * Trechos falados de uma cena. Retorna [{ text, spoken, emotion, intensity, role,
 * emphasis, source, pauseAfter, sentence }]. `text` é o texto limpo (legendas).
 * ctx: { catalog, index, total, ai: Map(frase limpa → {emotion, intensity}) }
 */
export function performScene(scene, ctx = {}) {
  const { index = 0, total = 1, ai, flat = false } = ctx;
  const script = scene.script ?? scene.text;
  const sceneTag = scene.emotion ? parseTag(scene.emotion) : null;
  // manchete, número, citação e pergunta têm tom próprio; nas demais, a voz segue a pose
  const base = sceneTag?.emotion ?? LAYOUT_EMOTION[scene.layout] ?? POSE_EMOTION[scene.pose] ?? "neutral";
  const list = sentences(script);
  const segs = [];
  let inline = null; // tag do roteiro: vale até a próxima tag da cena
  let carry = null; // emoção detectada que se estende, mais leve, à frase seguinte

  list.forEach((sentence, si) => {
    const lastSentence = si === list.length - 1;
    const pieces = splitByTags(sentence);
    pieces.forEach((piece, pi) => {
      // [tag] vale até a próxima tag da cena; (tag) só para a própria frase
      const own = piece.tag?.once ? piece.tag : null;
      if (piece.tag && !piece.tag.once) inline = piece.tag;
      const active = own ?? inline;
      const clean = cleanScript(piece.script);
      if (!clean) return;
      let emotion = "neutral";
      let intensity = "normal";
      let source = "";
      const aiLabel = ai?.get(norm(clean));
      const found = analyzeSentence(clean);
      const pick = (e, n, src) => {
        emotion = e;
        intensity = n ?? "normal";
        source = src;
      };
      if (active) pick(active.emotion, active.intensity, "roteiro");
      else if (sceneTag) pick(sceneTag.emotion, sceneTag.intensity, "cena");
      else if (aiLabel) pick(aiLabel.emotion, aiLabel.intensity, "ia");
      // pistas fracas ficam suaves: emoção sem exagero
      else if (found) pick(found.emotion, found.score >= 5 ? "normal" : "suave", `texto: ${found.cues.slice(0, 3).join(", ")}`);
      else if (index === 0 && si === 0) pick(/\?$/.test(clean) ? "curious" : "excited", "normal", "gancho");
      else if (carry) pick(carry, "suave", "continuação");
      else pick(base, "normal", LAYOUT_EMOTION[scene.layout] ? `cena ${scene.layout}` : `pose ${scene.pose}`);
      // despedida calorosa no fim do vídeo
      if (scene.layout === "outro" && lastSentence && index === total - 1 && !["roteiro", "cena"].includes(source)) {
        emotion = /\?$/.test(clean) ? "curious" : "happy";
        source = "despedida";
      }
      // comparação: --sem-emocao lê tudo em tom neutro, sem divisões
      if (flat) pick("neutral", "normal", "sem emoção (comparação)");
      carry = source.startsWith("texto") || source === "ia" ? emotion : null;

      // Divisões internas: suspense antes da revelação e frases com ênfase.
      const emphasized = HAS_EMPHASIS.test(piece.script);
      const ph = phrases(piece.script);
      let chunks = [{ script: piece.script, role: null }];
      if (flat) {
        // mantém um trecho por frase
      } else if (emotion === "dramatic" && ph.length >= 2) {
        // última pausa interna com pelo menos 2 palavras de cada lado
        let cut = -1;
        for (let k = ph.length - 1; k >= 1; k--) {
          const left = ph.slice(0, k).join(" ").split(/\s+/).length;
          const right = ph.slice(k).join(" ").split(/\s+/).length;
          if (left >= 2 && right >= 2) {
            cut = k;
            break;
          }
        }
        if (cut > 0) chunks = [{ script: ph.slice(0, cut).join(" "), role: "setup" }, { script: ph.slice(cut).join(" "), role: "reveal" }];
      } else if (emphasized && ph.length >= 2) {
        chunks = ph.map((p) => ({ script: p, role: HAS_EMPHASIS.test(p) ? "emphasis" : null }));
        // junta pedaços sem ênfase vizinhos para não picotar a frase
        chunks = chunks.reduce((acc, c) => {
          const prev = acc[acc.length - 1];
          if (prev && !prev.role && !c.role) prev.script += " " + c.script;
          else acc.push({ ...c });
          return acc;
        }, []);
      } else if (emphasized) {
        chunks = [{ script: piece.script, role: "emphasis" }];
      }

      chunks.forEach((c, ci) => {
        const text = cleanScript(c.script);
        if (!text) return;
        const endOfSentence = pi === pieces.length - 1 && ci === chunks.length - 1;
        segs.push({
          text,
          spoken: spokenShape(cleanScript(c.script), emotion, c.role),
          emphasisWords: [...c.script.matchAll(EMPHASIS)].map((m) => m[1]),
          emotion,
          intensity,
          role: c.role,
          source,
          sentence: si,
          endOfSentence,
          pauseAfter: 0,
        });
      });
    });
  });

  // Pausas: o respiro depende da emoção, da pontuação e do tamanho da mudança de clima.
  segs.forEach((s, i) => {
    const next = segs[i + 1];
    if (!next) return (s.pauseAfter = 0);
    const e = EMOTIONS[s.emotion];
    let p;
    if (s.role === "setup") p = 0.5;
    else if (!s.endOfSentence) p = /[,;:—]$/.test(s.text) ? 0.1 : 0.06;
    else {
      p = e.pause;
      if (/(…|\.\.\.)$/.test(s.text)) p += 0.16;
      if (/\?$/.test(s.text)) p += 0.04;
      if (next.emotion !== s.emotion && Math.abs(energy(next.emotion) - energy(s.emotion)) > 5) p += 0.1;
      p += (EMOTIONS[next.emotion].before ?? 0) * (next.emotion !== s.emotion ? 1 : 0.4);
    }
    s.pauseAfter = +p.toFixed(2);
  });
  return segs;
}

// ---------------------------------------------------------------------------
// Conversão para os serviços de voz
// ---------------------------------------------------------------------------

const sign = (n, unit) => `${n >= 0 ? "+" : ""}${Math.round(n)}${unit}`;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

/** Prosódia do edge-tts para um trecho. `baseRate` em % (ex.: 0). */
export function prosody(seg, baseRate = 0) {
  const e = EMOTIONS[seg.emotion] ?? EMOTIONS.neutral;
  const k = INTENSITY[seg.intensity] ?? 1;
  let rate = baseRate + e.rate * k + CHARACTER.rate;
  let pitch = e.pitch * k + CHARACTER.pitch;
  let volume = e.volume * k + CHARACTER.volume;
  if (/\?$/.test(seg.spoken ?? seg.text) && seg.emotion !== "curious") pitch += 4;
  if (/!$/.test(seg.spoken ?? seg.text)) rate += 3;
  if (seg.role === "setup") rate -= 4;
  if (seg.role === "reveal") (rate -= 4), (pitch -= 2), (volume += 6);
  if (seg.role === "emphasis") (rate -= 7), (pitch += 3), (volume += 9);
  // frases muito curtas ("Mas calma.") ficam mais marcadas
  if (seg.text.split(/\s+/).length <= 3 && seg.endOfSentence) rate -= 6;
  return {
    rate: sign(clamp(rate, -25, 30), "%"),
    pitch: sign(clamp(pitch, -10, 22), "Hz"),
    volume: sign(clamp(volume, -40, 25), "%"),
  };
}

/** Ganho do trecho em dB (emoção × intensidade, mais ênfase/revelação). */
export function gainDb(seg) {
  const e = EMOTIONS[seg.emotion] ?? EMOTIONS.neutral;
  let g = (e.gain ?? 0) * (INTENSITY[seg.intensity] ?? 1);
  if (seg.role === "emphasis") g += 2;
  if (seg.role === "reveal") g += 1.5;
  return +clamp(g, -6, 5).toFixed(2);
}

/**
 * Filtro ffmpeg do efeito do trecho, de [inLabel] para [outLabel], ou null.
 * Sussurro: fase aleatória no espectro (som de ar) misturada a um pouco da voz original,
 * para continuar inteligível.
 */
export function effectFor(seg, inLabel, outLabel) {
  if (EMOTIONS[seg.emotion]?.fx !== "whisper") return null;
  const keep = seg.intensity === "forte" ? 0.22 : seg.intensity === "suave" ? 0.55 : 0.35;
  const id = outLabel.replace(/\W/g, "");
  return (
    `[${inLabel}]asplit[${id}wa][${id}wb];` +
    `[${id}wa]highpass=f=280,afftfilt=real='hypot(re,im)*cos((random(0)*2-1)*2*3.14)':imag='hypot(re,im)*sin((random(1)*2-1)*2*3.14)':win_size=512:overlap=0.75,volume=1.6[${id}ww];` +
    `[${id}wb]volume=${keep}[${id}wd];[${id}ww][${id}wd]amix=inputs=2:normalize=0[${outLabel}]`
  );
}

/** Frases (já sem tags) de uma cena, na mesma divisão usada pela interpretação. */
export const scenePieces = (scene) =>
  sentences(scene.script ?? scene.text)
    .flatMap((s) => splitByTags(s))
    .map((p) => cleanScript(p.script))
    .filter(Boolean);

/** Texto com "audio tags" para a ElevenLabs v3 (tags não são pronunciadas pelo v3). */
export function elevenTagged(segs) {
  let prev = null;
  return segs
    .map((s, i) => {
      let text = s.spoken ?? s.text;
      for (const w of s.emphasisWords ?? []) text = text.replace(w, w.toUpperCase());
      // emoção suave vinda de pista fraca do texto vai sem tag (leitura natural, sem exagero)
      const weak = s.intensity === "suave" && s.source !== "roteiro" && s.source !== "cena";
      const want = weak ? null : s.emotion;
      const tag = want && want !== prev && EMOTIONS[want]?.eleven ? `${EMOTIONS[want].eleven} ` : "";
      prev = want ?? prev;
      const pause = s.pauseAfter >= 0.45 && i < segs.length - 1 && !/(…|\.\.\.)$/.test(text) ? " …" : "";
      return `${tag}${text}${pause}`;
    })
    .join(" ");
}

/** Linha de log: "excited → curious → serious(suave)". */
export const describe = (segs) =>
  segs
    .filter((s, i) => i === 0 || s.emotion !== segs[i - 1].emotion || s.intensity !== segs[i - 1].intensity)
    .map((s) => s.emotion + (s.intensity !== "normal" ? `(${s.intensity})` : ""))
    .join(" → ");
