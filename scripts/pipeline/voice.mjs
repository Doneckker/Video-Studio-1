// Etapa 3 — narração: gera a voz de cada cena com tempos por palavra, junta tudo
// em um único áudio com pausas e mede a intensidade da voz quadro a quadro.
//
// Provedores:
// - edge (padrão): vozes neurais pt-BR (pt-BR-AntonioNeural, pt-BR-FranciscaNeural,
//   pt-BR-ThalitaMultilingualNeural) via pacote Python `edge-tts`. Sem chave.
// - elevenlabs: ELEVENLABS_API_KEY e ELEVENLABS_VOICE_ID (modelo multilíngue,
//   alinhamento por caractere).
import { createHash } from "node:crypto";
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, rmSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { ROOT, log, paths, readJson, writeJson } from "../lib/common.mjs";
import { decodePcm, findFfmpeg, findPython, mediaDuration } from "../lib/tools.mjs";

const FPS = 30;
export const DEFAULT_VOICE = "pt-BR-AntonioNeural";
const DEFAULT_RATE = "+6%";
/** Pausa após cada cena (respiro entre ideias). */
const GAP = { default: 0.32, host: 0.4, outro: 1.6 };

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

async function ttsEdge(text, voice, rate, mp3, json) {
  const py = findPython();
  if (!py) throw new Error("Python não encontrado (necessário para edge-tts).");
  const txt = mp3.replace(/\.mp3$/, ".txt");
  writeFileSync(txt, spoken(text));
  execFileSync(py, ["-I", join(ROOT, "scripts/tts/edge_tts_words.py"), "--voice", voice, "--rate", rate, "--text-file", txt, "--out-audio", mp3, "--out-json", json], {
    stdio: ["ignore", "inherit", "inherit"],
  });
  rmSync(txt);
  const { words } = readJson(json);
  return words;
}

async function ttsElevenLabs(text, mp3) {
  const key = process.env.ELEVENLABS_API_KEY;
  const voiceId = process.env.ELEVENLABS_VOICE_ID;
  if (!key || !voiceId) throw new Error("Defina ELEVENLABS_API_KEY e ELEVENLABS_VOICE_ID.");
  const res = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${voiceId}/with-timestamps?output_format=mp3_44100_128`, {
    method: "POST",
    headers: { "xi-api-key": key, "Content-Type": "application/json" },
    body: JSON.stringify({
      text: spoken(text),
      model_id: process.env.ELEVENLABS_MODEL ?? "eleven_multilingual_v2",
      language_code: "pt",
      voice_settings: { stability: 0.4, similarity_boost: 0.8, style: 0.35, use_speaker_boost: true },
    }),
  });
  if (!res.ok) throw new Error(`ElevenLabs HTTP ${res.status}: ${await res.text()}`);
  const data = await res.json();
  writeFileSync(mp3, Buffer.from(data.audio_base64, "base64"));
  const a = data.alignment;
  const words = [];
  let cur = null;
  a.characters.forEach((ch, i) => {
    if (/\s/.test(ch)) {
      if (cur) words.push(cur);
      cur = null;
    } else if (!cur) cur = { text: ch, start: a.character_start_times_seconds[i], end: a.character_end_times_seconds[i] };
    else {
      cur.text += ch;
      cur.end = a.character_end_times_seconds[i];
    }
  });
  if (cur) words.push(cur);
  return words;
}

/** Intensidade da voz por quadro (0..1). */
function envelope(file, seconds) {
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

export async function voiceProduction(slug, { provider = process.env.TTS_PROVIDER ?? "edge", voice, rate = DEFAULT_RATE } = {}) {
  const P = paths(slug);
  const plan = readJson(P.plan);
  if (!plan) throw new Error("Rode a etapa plan primeiro.");
  const ff = findFfmpeg();
  if (!ff) throw new Error("ffmpeg não encontrado.");
  const v = voice ?? plan.voice ?? DEFAULT_VOICE;
  const dir = join(P.publicDir, "voice");
  mkdirSync(dir, { recursive: true });
  const prev = readJson(P.voice, { scenes: [] });

  let cursor = 0;
  const scenes = [];
  const words = [];
  const segs = [];
  for (const s of plan.scenes) {
    const hash = createHash("sha1").update(`${provider}|${v}|${rate}|${s.text}`).digest("hex").slice(0, 10);
    const mp3 = join(dir, `${s.id}-${hash}.mp3`);
    const json = join(dir, `${s.id}-${hash}.json`);
    let local;
    if (existsSync(mp3) && existsSync(json)) {
      local = readJson(json).aligned;
    } else {
      log(`Narração ${s.id} (${provider}, ${v})`);
      const raw = provider === "elevenlabs" ? await ttsElevenLabs(s.text, mp3) : await ttsEdge(s.text, v, rate, mp3, json);
      local = alignWords(s.text, raw);
      writeJson(json, { words: raw, aligned: local });
    }
    const audioLen = mediaDuration(mp3);
    const duration = +(audioLen + (GAP[s.layout] ?? GAP.default)).toFixed(3);
    scenes.push({ id: s.id, start: +cursor.toFixed(3), duration, audio: mp3 });
    for (const w of local) words.push({ text: w.text, start: +(cursor + w.start).toFixed(3), end: +(cursor + w.end).toFixed(3) });
    segs.push({ mp3, duration });
    cursor += duration;
  }

  // Junta as cenas em um único arquivo com as pausas.
  const out = join(dir, "narracao.mp3");
  const inputs = segs.flatMap((sg) => ["-i", sg.mp3]);
  const filter =
    segs.map((sg, i) => `[${i}:a]aresample=44100,aformat=channel_layouts=mono,apad=whole_dur=${sg.duration}[a${i}]`).join(";") +
    ";" +
    segs.map((_, i) => `[a${i}]`).join("") +
    `concat=n=${segs.length}:v=0:a=1,loudnorm=I=-15:TP=-1.5:LRA=9[out]`;
  execFileSync(ff[0], [...ff.slice(1), "-y", "-loglevel", "error", ...inputs, "-filter_complex", filter, "-map", "[out]", "-ar", "44100", "-b:a", "192k", out]);

  const total = +cursor.toFixed(3);
  const result = {
    provider,
    voice: v,
    rate,
    durationInSeconds: total,
    narration: `${P.publicRel}/voice/narracao.mp3`,
    scenes: scenes.map(({ audio, ...rest }) => ({ ...rest, audio: audio.slice(join(ROOT, "public").length + 1) })),
    words,
    envelope: envelope(out, total),
  };
  // limpa áudios antigos que não pertencem mais ao roteiro
  for (const old of prev.scenes ?? []) {
    if (!result.scenes.some((x) => x.audio === old.audio)) {
      for (const f of [old.audio, old.audio.replace(/\.mp3$/, ".json")]) rmSync(join(ROOT, "public", f), { force: true });
    }
  }
  writeJson(P.voice, result);
  log(`Narração: ${total.toFixed(1)}s, ${words.length} palavras → ${out}`);
  return result;
}
