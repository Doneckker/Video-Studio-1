// Etapa 3 — narração: gera a voz de cada cena com tempos por palavra, junta tudo
// em um único áudio com pausas e mede a intensidade da voz quadro a quadro.
//
// A interpretação (emoção de cada frase) vem de emotion.mjs e é registrada em
// productions/<slug>/interpretacao.md antes da síntese.
//
// Provedores:
// - edge: vozes neurais pt-BR (pt-BR-AntonioNeural, pt-BR-FranciscaNeural,
//   pt-BR-ThalitaMultilingualNeural) via pacote Python `edge-tts`. Sem chave.
//   Cada trecho é sintetizado com sua prosódia; o silêncio das pontas é cortado e as
//   pausas são colocadas sob medida.
// - elevenlabs (padrão): voz oficial do Donecker (o1OFbwdvCgUIEgO4HfqF), modelo eleven_v4 com audio tags e
//   alinhamento por caractere (ver elevenlabs.mjs).
import { createHash } from "node:crypto";
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, renameSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { basename, join } from "node:path";
import { ROOT, log, norm, paths, readJson, writeJson } from "../lib/common.mjs";
import { decodePcm, findFfmpeg, findPython, mediaDuration } from "../lib/tools.mjs";
import { ELEVENLABS_DEFAULT_VOICE, elevenConfig, elevenSpeak, wordsFromChars } from "./elevenlabs.mjs";
import { CHARACTER, EMOTIONS, describe, effectFor, elevenTagged, gainDb, performScene, prosody } from "./emotion.mjs";

const FPS = 30;
export const DEFAULT_VOICE = "pt-BR-AntonioNeural";
const DEFAULT_RATE = "+0%";
/** Pausa após cada cena (respiro entre ideias), além da expectativa da emoção seguinte. */
export const GAP = { default: 0.42, host: 0.48, outro: 1.6 };
/** Versão da interpretação (entra no cache dos áudios). */
const PERFORMANCE_VERSION = 4;

/** Pronúncia: ajustes de texto falado (não altera legendas). */
const SPOKEN = [
  [/\bvs\.?\b/gi, "versus"],
  [/\bR\$\s?(\d)/g, "$1 reais"],
  [/(\d)%/g, "$1 por cento"],
];
const spoken = (text) => SPOKEN.reduce((t, [re, rep]) => t.replace(re, rep), text);

/** Recoloca pontuação e grafia original nas palavras devolvidas pelo TTS. */
export function alignWords(text, boundaries) {
  const tokens = [...text.matchAll(/\S+/g)].map((m) => ({ text: m[0], index: m.index }));
  const simple = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]/g, "");
  const out = [];
  let ti = 0;
  for (const b of boundaries) {
    const target = simple(b.text);
    if (!target) continue;
    // junta tokens do texto até cobrir a palavra do TTS
    let acc = "";
    const group = [];
    let guard = 0;
    while (ti < tokens.length && acc.length < target.length && guard++ < 6) {
      const tk = tokens[ti++];
      const s = simple(tk.text);
      if (!s && !group.length) continue;
      group.push(tk);
      acc += s;
    }
    if (!group.length) continue;
    const total = group.reduce((n, g) => n + Math.max(1, g.text.length), 0);
    let t = b.start;
    for (const g of group) {
      const d = ((b.end - b.start) * Math.max(1, g.text.length)) / total;
      out.push({ text: g.text, start: +t.toFixed(3), end: +(t + d).toFixed(3) });
      t += d;
    }
  }
  // tokens que sobraram (ex.: TTS pulou um símbolo) ficam colados à última palavra
  while (ti < tokens.length && out.length) {
    const last = out[out.length - 1];
    out.push({ text: tokens[ti++].text, start: last.end, end: last.end + 0.2 });
  }
  return out;
}

/** Início e fim da fala no arquivo (s), ignorando o silêncio que o TTS deixa nas pontas. */
export function speechBounds(file) {
  const sr = 16000;
  const pcm = decodePcm(file, sr);
  const win = sr / 100; // 10 ms
  const rms = [];
  for (let i = 0; i + win <= pcm.length; i += win) {
    let sum = 0;
    for (let k = i; k < i + win; k++) sum += (pcm[k] / 32768) ** 2;
    rms.push(Math.sqrt(sum / win));
  }
  const peak = Math.max(...rms, 1e-6);
  const thr = Math.max(peak * 0.04, 0.002);
  const first = rms.findIndex((v) => v > thr);
  const last = rms.length - 1 - [...rms].reverse().findIndex((v) => v > thr);
  if (first < 0) return { start: 0, end: pcm.length / sr };
  return { start: first / 100, end: (last + 1) / 100 };
}

/** Sintetiza os trechos (cada um com sua entonação) e os une com as pausas da interpretação. */
async function ttsEdge(segs, voice, baseRate, mp3, workDir) {
  const py = findPython();
  if (!py) throw new Error("Python não encontrado (necessário para edge-tts).");
  const parts = segs.map((sg, i) => ({
    text: spoken(sg.spoken ?? sg.text),
    ...prosody(sg, baseRate),
    out_audio: join(workDir, `seg-${i}.mp3`),
    out_json: join(workDir, `seg-${i}.json`),
  }));
  const list = join(workDir, "segments.json");
  writeFileSync(list, JSON.stringify(parts));
  execFileSync(py, ["-I", join(ROOT, "scripts/tts/edge_tts_words.py"), "--voice", voice, "--segments", list], {
    stdio: ["ignore", "inherit", "inherit"],
  });
  // Corta o silêncio das pontas, aplica efeitos e acumula os tempos das palavras.
  const words = [];
  let t = 0;
  const pieces = parts.map((part, i) => {
    const total = mediaDuration(part.out_audio);
    const b = speechBounds(part.out_audio);
    const from = Math.max(0, b.start - 0.04);
    const to = Math.min(total, b.end + 0.09);
    const len = to - from;
    for (const w of alignWords(segs[i].text, readJson(part.out_json).words)) {
      const ws = Math.min(len, Math.max(0, w.start - from));
      const we = Math.min(len, Math.max(ws + 0.04, w.end - from));
      words.push({ text: w.text, start: +(t + ws).toFixed(3), end: +(t + we).toFixed(3) });
    }
    const dur = len + segs[i].pauseAfter;
    t += dur;
    return { file: part.out_audio, from, to, dur, seg: segs[i] };
  });
  joinPieces(pieces, mp3);
  return words;
}

/** Une trechos: recorte [from,to], efeito da emoção e pausa (apad) em um só ffmpeg. */
function joinPieces(pieces, out) {
  const ff = findFfmpeg();
  const chains = pieces.map((p, i) => {
    const pre = `[${i}:a]atrim=start=${p.from.toFixed(3)}:end=${p.to.toFixed(3)},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=mono,volume=${gainDb(p.seg)}dB`;
    const fx = effectFor(p.seg, `p${i}`, `f${i}`);
    return fx ? `${pre}[p${i}];${fx};[f${i}]apad=whole_dur=${p.dur.toFixed(3)}[a${i}]` : `${pre},apad=whole_dur=${p.dur.toFixed(3)}[a${i}]`;
  });
  const filter = chains.join(";") + ";" + pieces.map((_, i) => `[a${i}]`).join("") + `concat=n=${pieces.length}:v=0:a=1[out]`;
  execFileSync(ff[0], [...ff.slice(1), "-y", "-loglevel", "error", ...pieces.flatMap((p) => ["-i", p.file]), "-filter_complex", filter, "-map", "[out]", "-b:a", "192k", out]);
}

/**
 * ElevenLabs: uma chamada por cena, com as emoções como audio tags (se o modelo aceita)
 * e o texto das cenas vizinhas como contexto. O silêncio das pontas é cortado, como no edge.
 */
async function ttsElevenLabs(segs, mp3, workDir, context) {
  const { features } = elevenConfig();
  const text = features.tags
    ? elevenTagged(segs.map((x) => ({ ...x, spoken: spoken(x.spoken ?? x.text) })))
    : spoken(segs.map((x) => x.text).join(" "));
  const { audio, chars } = await elevenSpeak(text, { context });
  const raw = join(workDir, "eleven.mp3");
  writeFileSync(raw, audio);
  const local = alignWords(segs.map((x) => x.text).join(" "), wordsFromChars(chars));
  const b = speechBounds(raw);
  const from = Math.max(0, b.start - 0.04);
  const to = Math.min(mediaDuration(raw), b.end + 0.12);
  const ff = findFfmpeg();
  execFileSync(ff[0], [...ff.slice(1), "-y", "-loglevel", "error", "-i", raw, "-af", `atrim=start=${from.toFixed(3)}:end=${to.toFixed(3)},asetpts=PTS-STARTPTS`, "-ar", "44100", "-ac", "1", "-b:a", "192k", mp3]);
  const len = to - from;
  return local.map((w) => {
    const start = Math.min(len, Math.max(0, w.start - from));
    return { text: w.text, start: +start.toFixed(3), end: +Math.min(len, Math.max(start + 0.04, w.end - from)).toFixed(3) };
  });
}

/** Intensidade da voz por quadro (0..1). */
export function envelope(file, seconds) {
  const sr = 8000;
  const pcm = decodePcm(file, sr);
  const per = sr / FPS;
  const frames = Math.ceil(seconds * FPS);
  const rms = new Array(frames).fill(0).map((_, f) => {
    let sum = 0;
    const s0 = Math.floor(f * per);
    for (let i = s0; i < s0 + per && i < pcm.length; i++) sum += (pcm[i] / 32768) ** 2;
    return Math.sqrt(sum / per);
  });
  const sorted = [...rms].sort((a, b) => a - b);
  const p95 = sorted[Math.floor(sorted.length * 0.95)] || 1;
  return rms.map((v) => +Math.max(0, Math.min(1, (v / p95 - 0.08) / 0.92)).toFixed(3));
}

/** Rótulos da análise com IA (interpretacao.json), por frase normalizada. */
function aiLabels(P) {
  const data = readJson(join(P.dir, "interpretacao.json"), null);
  return new Map((data?.labels ?? []).filter((l) => EMOTIONS[l.emotion]).map((l) => [norm(l.text), l]));
}

/** Interpretação de todas as cenas (sem gerar áudio). */
export function interpretProduction(slug, { write = true, flat = false } = {}) {
  const P = paths(slug);
  const plan = readJson(P.plan);
  if (!plan) throw new Error("Rode a etapa plan primeiro.");
  const catalog = readJson(join(ROOT, "public/assets/pose-catalog/catalog.json"));
  const ai = aiLabels(P);
  const performances = plan.scenes.map((s, index) => performScene(s, { catalog, index, total: plan.scenes.length, ai, flat }));
  if (write) writeInterpretation(P, plan, performances, ai.size > 0);
  return { plan, performances };
}

/** Relatório legível da interpretação: frase, emoção, intensidade, origem e prosódia. */
function writeInterpretation(P, plan, performances, usedAi) {
  const lines = [
    `# Interpretação da narração — ${plan.title}`,
    "",
    "Gerado pela etapa `voice` (ou `interpret`). Para mudar uma emoção, coloque a tag no roteiro",
    "(ex.: `[surprised] Frase…`, `[serious-]`, `[excited+]`) e rode a etapa de novo.",
    usedAi ? "Análise com IA aplicada (interpretacao.json); tags do roteiro têm prioridade." : "Análise automática pelo texto; para análise com IA: `npm run studio -- interpret <slug> --ai`.",
    "",
    "| Cena | Trecho | Emoção | Intensidade | Origem | Prosódia (edge-tts) | Pausa |",
    "| --- | --- | --- | --- | --- | --- | --- |",
  ];
  plan.scenes.forEach((s, i) => {
    for (const seg of performances[i]) {
      const p = prosody(seg);
      const g = gainDb(seg);
      const role = seg.role ? ` _(${seg.role === "setup" ? "suspense" : seg.role === "reveal" ? "revelação" : "ênfase"})_` : "";
      lines.push(
        `| ${s.id} | ${seg.text.replace(/\|/g, "/")}${role} | \`${seg.emotion}\` ${EMOTIONS[seg.emotion].label} | ${seg.intensity} | ${seg.source} | ${p.rate} ${p.pitch} ${p.volume}${g ? ` ${g > 0 ? "+" : ""}${g}dB` : ""} | ${seg.pauseAfter ? seg.pauseAfter + "s" : "—"} |`,
      );
    }
  });
  writeFileSync(join(P.dir, "interpretacao.md"), lines.join("\n") + "\n");
}

/** Normalização em duas passagens (modo linear): mantém a diferença de volume entre emoções. */
export function loudnorm(input, out) {
  const ff = findFfmpeg();
  const target = "I=-15:TP=-1.5:LRA=14";
  const probe = execFileSync(ff[0], [...ff.slice(1), "-hide_banner", "-i", input, "-af", `loudnorm=${target}:print_format=json`, "-f", "null", "-"], {
    encoding: "utf8",
    stdio: ["ignore", "pipe", "pipe"],
  });
  let m;
  try {
    m = JSON.parse(probe.slice(probe.lastIndexOf("{")));
  } catch {
    m = null;
  }
  const af = m
    ? `loudnorm=${target}:measured_I=${m.input_i}:measured_TP=${m.input_tp}:measured_LRA=${m.input_lra}:measured_thresh=${m.input_thresh}:offset=${m.target_offset}:linear=true`
    : `loudnorm=${target}`;
  execFileSync(ff[0], [...ff.slice(1), "-y", "-loglevel", "error", "-i", input, "-af", af, "-ar", "44100", "-b:a", "192k", out]);
}

/** Provedor padrão: ElevenLabs (voz oficial do Donecker). `--provider=edge` usa o edge-tts. */
export const DEFAULT_PROVIDER = "elevenlabs";
const PROVIDERS = ["elevenlabs", "edge"];

/**
 * Apaga os áudios por cena da narração anterior que a nova não usa (chamar só depois de
 * gravar o voice.json novo). Os da ElevenLabs, que custaram créditos, só saem quando a
 * nova também é da ElevenLabs: um teste com o edge-tts não joga fora a narração paga.
 */
export function removeOldAudio(prev, next) {
  if (prev?.provider === "elevenlabs" && next.provider !== "elevenlabs") return [];
  const keep = new Set(next.scenes.map((s) => s.audio));
  const old = [...new Set((prev?.scenes ?? []).map((s) => s.audio))].filter((a) => a && !keep.has(a));
  for (const audio of old) for (const f of [audio, audio.replace(/\.mp3$/, ".json")]) rmSync(join(ROOT, "public", f), { force: true });
  return old;
}

/** Cenas do plano cujo texto não é o que foi narrado (roteiro mudou depois da etapa voice). */
export function staleScenes(plan, voice) {
  const said = new Map(voice.scenes.map((s) => [s.id, voice.segments ? "" : null]));
  for (const g of voice.segments ?? []) said.set(g.scene, `${said.get(g.scene) ?? ""} ${g.text}`);
  return plan.scenes.filter((s) => !said.has(s.id) || (said.get(s.id) !== null && norm(said.get(s.id)) !== norm(s.text))).map((s) => s.id);
}

export async function voiceProduction(slug, { provider = process.env.TTS_PROVIDER || DEFAULT_PROVIDER, voice, rate = DEFAULT_RATE, flat = false } = {}) {
  if (!PROVIDERS.includes(provider)) throw new Error(`Provedor de voz desconhecido: "${provider}". Use ${PROVIDERS.join(" ou ")}.`);
  const P = paths(slug);
  const ff = findFfmpeg();
  if (!ff) throw new Error("ffmpeg não encontrado.");
  // 1. Análise emocional do roteiro inteiro (antes de gerar qualquer áudio).
  const { plan, performances } = interpretProduction(slug, { flat });
  log(`Interpretação → ${join(P.dir, "interpretacao.md")}`);
  // edge: `voz:` do roteiro ou --voice; ElevenLabs: --voice ou ELEVENLABS_VOICE_ID (padrão: voz oficial)
  const eleven = provider === "elevenlabs" ? elevenConfig() : null;
  const v = eleven ? (voice ?? eleven.voiceId) : (voice ?? plan.voice ?? DEFAULT_VOICE);
  if (eleven) {
    if (voice) process.env.ELEVENLABS_VOICE_ID = voice;
    const name = v === ELEVENLABS_DEFAULT_VOICE.id ? ELEVENLABS_DEFAULT_VOICE.name : v;
    log(`ElevenLabs: voz ${name}, modelo ${eleven.model} (${eleven.features.tags ? "emoções por audio tags" : "sem audio tags"})`);
  }
  const dir = join(P.publicDir, "voice");
  mkdirSync(dir, { recursive: true });
  const prev = readJson(P.voice, { scenes: [] });

  // 2. Síntese cena a cena (com cache por interpretação).
  let cursor = 0;
  const scenes = [];
  const words = [];
  const segments = [];
  const files = [];
  for (const [i, s] of plan.scenes.entries()) {
    const segsSpec = performances[i];
    const hash = createHash("sha1")
      .update(`${PERFORMANCE_VERSION}|${provider}|${eleven?.model ?? ""}|${v}|${rate}|${JSON.stringify(segsSpec)}|${JSON.stringify(EMOTIONS)}|${JSON.stringify(CHARACTER)}`)
      .digest("hex")
      .slice(0, 10);
    const mp3 = join(dir, `${s.id}-${hash}.mp3`);
    const json = join(dir, `${s.id}-${hash}.json`);
    let local;
    if (existsSync(mp3) && existsSync(json)) {
      local = readJson(json).aligned;
    } else {
      log(`Narração ${s.id} (${provider}, ${v}): ${describe(segsSpec)}`);
      const work = mkdtempSync(join(tmpdir(), "studio-voice-"));
      try {
        const context = { previous: plan.scenes[i - 1]?.text, next: plan.scenes[i + 1]?.text };
        local = eleven ? await ttsElevenLabs(segsSpec, mp3, work, context) : await ttsEdge(segsSpec, v, parseFloat(rate), mp3, work);
      } finally {
        rmSync(work, { recursive: true, force: true });
      }
      writeJson(json, { performance: segsSpec, aligned: local });
    }
    // respiro entre cenas + expectativa se a próxima cena abre dramática/surpresa
    const nextFirst = performances[i + 1]?.[0];
    const gap = (GAP[s.layout] ?? GAP.default) + (nextFirst ? EMOTIONS[nextFirst.emotion].before ?? 0 : 0);
    const duration = +(mediaDuration(mp3) + gap).toFixed(3);
    scenes.push({ id: s.id, start: +cursor.toFixed(3), duration, audio: mp3 });
    for (const w of local) words.push({ text: w.text, start: +(cursor + w.start).toFixed(3), end: +(cursor + w.end).toFixed(3) });
    // trechos com tempo (para poses e conferência): palavras distribuídas na ordem
    let wi = 0;
    for (const seg of segsSpec) {
      const n = seg.text.split(/\s+/).filter(Boolean).length;
      const ws = local.slice(wi, wi + n);
      wi += n;
      if (!ws.length) continue;
      segments.push({
        scene: s.id,
        start: +(cursor + ws[0].start).toFixed(3),
        end: +(cursor + ws[ws.length - 1].end).toFixed(3),
        emotion: seg.emotion,
        intensity: seg.intensity,
        text: seg.text,
      });
    }
    files.push({ mp3, duration });
    cursor += duration;
  }

  // 3. Junta as cenas com as pausas e normaliza o volume preservando a dinâmica.
  const out = join(dir, "narracao.mp3");
  const tmp = join(dir, "narracao-bruta.wav");
  const filter =
    files.map((sg, i) => `[${i}:a]aresample=44100,aformat=channel_layouts=mono,apad=whole_dur=${sg.duration}[a${i}]`).join(";") +
    ";" +
    files.map((_, i) => `[a${i}]`).join("") +
    `concat=n=${files.length}:v=0:a=1[out]`;
  execFileSync(ff[0], [...ff.slice(1), "-y", "-loglevel", "error", ...files.flatMap((sg) => ["-i", sg.mp3]), "-filter_complex", filter, "-map", "[out]", tmp]);
  // troca só com o arquivo pronto: uma falha aqui não estraga a narração anterior
  const ready = join(dir, "narracao-nova.mp3");
  loudnorm(tmp, ready);
  renameSync(ready, out);
  rmSync(tmp, { force: true });

  const total = +cursor.toFixed(3);
  const result = {
    provider,
    model: eleven?.model,
    voice: v,
    rate,
    interpretation: flat ? "sem-emocao" : "emocional",
    durationInSeconds: total,
    narration: `${P.publicRel}/voice/narracao.mp3`,
    scenes: scenes.map(({ audio, ...rest }) => ({ ...rest, audio: `${P.publicRel}/voice/${basename(audio)}` })),
    segments,
    words,
    envelope: envelope(out, total),
  };
  writeJson(P.voice, result);
  removeOldAudio(prev, result);
  log(`Narração: ${total.toFixed(1)}s, ${words.length} palavras, ${segments.length} trechos → ${out}`);
  return result;
}
