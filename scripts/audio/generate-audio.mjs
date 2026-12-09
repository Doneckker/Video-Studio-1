// Gera a trilha e os efeitos sonoros próprios do canal (síntese procedural, sem
// samples de terceiros e sem questões de licença).
//
//   npm run audio:generate
//
// Saída: public/audio/sfx/*.wav, public/audio/music/*.mp3 (ou .wav sem ffmpeg).
import { execFileSync } from "node:child_process";
import { mkdirSync, rmSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { findFfmpeg } from "../lib/tools.mjs";

const ROOT = new URL("../..", import.meta.url).pathname;
const SR = 44100;
const SFX = join(ROOT, "public/audio/sfx");
const MUSIC = join(ROOT, "public/audio/music");
mkdirSync(SFX, { recursive: true });
mkdirSync(MUSIC, { recursive: true });

// ---------- utilitários ----------
let seed = 1337;
const rand = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296) * 2 - 1;
const buf = (sec) => new Float32Array(Math.round(sec * SR));
const lowpass = (x, cutoff) => {
  const a = Math.exp((-2 * Math.PI * cutoff) / SR);
  let y = 0;
  for (let i = 0; i < x.length; i++) x[i] = y = (1 - a) * x[i] + a * y;
  return x;
};
const highpass = (x, cutoff) => {
  const a = Math.exp((-2 * Math.PI * cutoff) / SR);
  let lp = 0;
  for (let i = 0; i < x.length; i++) {
    lp = (1 - a) * x[i] + a * lp;
    x[i] -= lp;
  }
  return x;
};
const normalize = (x, peak = 0.89) => {
  let m = 0;
  for (const v of x) m = Math.max(m, Math.abs(v));
  if (m > 0) for (let i = 0; i < x.length; i++) x[i] *= peak / m;
  return x;
};
const fadeEdges = (x, inSec = 0.005, outSec = 0.02) => {
  const fi = inSec * SR, fo = outSec * SR;
  for (let i = 0; i < fi && i < x.length; i++) x[i] *= i / fi;
  for (let i = 0; i < fo && i < x.length; i++) x[x.length - 1 - i] *= i / fo;
  return x;
};
const writeWav = (file, ch) => {
  const chans = Array.isArray(ch) ? ch : [ch];
  const n = chans[0].length, nc = chans.length;
  const b = Buffer.alloc(44 + n * nc * 2);
  b.write("RIFF", 0); b.writeUInt32LE(36 + n * nc * 2, 4); b.write("WAVEfmt ", 8);
  b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(nc, 22);
  b.writeUInt32LE(SR, 24); b.writeUInt32LE(SR * nc * 2, 28); b.writeUInt16LE(nc * 2, 32);
  b.writeUInt16LE(16, 34); b.write("data", 36); b.writeUInt32LE(n * nc * 2, 40);
  for (let i = 0; i < n; i++)
    for (let c = 0; c < nc; c++)
      b.writeInt16LE(Math.max(-1, Math.min(1, chans[c][i])) * 32767, 44 + (i * nc + c) * 2);
  writeFileSync(file, b);
};
// Filtro passa-banda ressonante (state variable) com frequência variável.
const svfBand = (x, freqAt, q = 2) => {
  let low = 0, band = 0;
  for (let i = 0; i < x.length; i++) {
    const f = 2 * Math.sin((Math.PI * Math.min(freqAt(i / SR), SR / 6)) / SR);
    const high = x[i] - low - band / q;
    band += f * high;
    low += f * band;
    x[i] = band;
  }
  return x;
};

// ---------- efeitos ----------
function whoosh() {
  const d = 0.55, x = buf(d);
  for (let i = 0; i < x.length; i++) {
    const t = i / SR, env = Math.sin(Math.PI * Math.min(1, t / d)) ** 2;
    x[i] = rand() * env;
  }
  svfBand(x, (t) => 300 + 2600 * Math.sin(Math.PI * Math.min(1, t / 0.55)), 1.6);
  return fadeEdges(normalize(x, 0.7));
}
function impact() {
  const d = 1.6, x = buf(d);
  for (let i = 0; i < x.length; i++) {
    const t = i / SR;
    const f = 48 + 40 * Math.exp(-t * 9);
    x[i] = Math.sin(2 * Math.PI * f * t) * Math.exp(-t * 2.6) * 0.9 + rand() * Math.exp(-t * 28) * 0.5;
  }
  return fadeEdges(normalize(lowpass(x, 900), 0.85));
}
function riser() {
  const d = 1.1, x = buf(d);
  for (let i = 0; i < x.length; i++) {
    const t = i / SR, k = t / d;
    x[i] = rand() * k ** 2 * 0.6 + Math.sin(2 * Math.PI * (110 + 330 * k * k) * t) * k * 0.25;
  }
  svfBand(x, (t) => 400 + 4000 * (t / d) ** 2, 1.2);
  return fadeEdges(normalize(x, 0.65), 0.01, 0.04);
}
function parchment() {
  const d = 0.4, x = buf(d);
  for (let i = 0; i < x.length; i++) {
    const t = i / SR;
    const grain = Math.abs(rand()) > 0.985 ? rand() * 2 : 0;
    x[i] = (rand() * 0.35 + grain) * Math.exp(-t * 7);
  }
  return fadeEdges(normalize(highpass(lowpass(x, 6000), 700), 0.6));
}
function blade() {
  const d = 1.3, x = buf(d);
  const partials = [1180, 2470, 3710, 5290, 6930];
  for (let i = 0; i < x.length; i++) {
    const t = i / SR;
    let v = 0;
    partials.forEach((f, k) => (v += Math.sin(2 * Math.PI * f * t * (1 + 0.002 * k)) * Math.exp(-t * (2.5 + k)) / (k + 1)));
    const scrape = rand() * Math.exp(-((t - 0.04) ** 2) / 0.002) * 0.7;
    x[i] = v * Math.min(1, t / 0.03) * 0.6 + scrape;
  }
  return fadeEdges(normalize(highpass(x, 500), 0.55));
}
function emberPop() {
  const d = 0.25, x = buf(d);
  for (let i = 0; i < x.length; i++) {
    const t = i / SR;
    x[i] = Math.sin(2 * Math.PI * (900 - 500 * t / d) * t) * Math.exp(-t * 30) + rand() * Math.exp(-t * 60) * 0.4;
  }
  return fadeEdges(normalize(x, 0.55));
}
function drumHit(len = 0.7, f0 = 95, bright = 0.3) {
  const x = buf(len);
  for (let i = 0; i < x.length; i++) {
    const t = i / SR;
    x[i] = Math.sin(2 * Math.PI * (f0 + 50 * Math.exp(-t * 30)) * t) * Math.exp(-t * 7) + rand() * Math.exp(-t * 45) * bright;
  }
  return lowpass(x, 2500);
}

// ---------- ambiente de fogueira (loop) ----------
function fireLoop(sec = 24) {
  const L = buf(sec), R = buf(sec);
  let b1 = 0, b2 = 0;
  for (let i = 0; i < L.length; i++) {
    b1 = 0.995 * b1 + rand() * 0.02;
    b2 = 0.993 * b2 + rand() * 0.02;
    L[i] = b1 * 0.9;
    R[i] = b2 * 0.9;
  }
  // estalos
  for (let k = 0; k < sec * 9; k++) {
    const at = Math.floor(Math.abs(rand()) * (L.length - SR * 0.05));
    const amp = 0.15 + Math.abs(rand()) * 0.6;
    const pan = Math.abs(rand());
    const len = Math.floor(SR * (0.002 + Math.abs(rand()) * 0.012));
    for (let j = 0; j < len; j++) {
      const v = rand() * amp * Math.exp(-j / (len / 3));
      L[at + j] += v * (1 - pan);
      R[at + j] += v * pan;
    }
  }
  highpass(L, 60); highpass(R, 60);
  // crossfade circular para loop sem emenda
  const xf = SR * 1;
  for (let i = 0; i < xf; i++) {
    const g = i / xf;
    L[i] = L[i] * g + L[L.length - xf + i] * (1 - g);
    R[i] = R[i] * g + R[R.length - xf + i] * (1 - g);
  }
  return [normalize(L.subarray(0, L.length - xf), 0.6), normalize(R.subarray(0, R.length - xf), 0.6)];
}

// ---------- trilha: ambiente medieval sombrio (Ré menor) ----------
function music(sec = 96) {
  const L = buf(sec), R = buf(sec);
  const bpm = 76, beat = 60 / bpm, bar = beat * 4;
  const midi = (m) => 440 * 2 ** ((m - 69) / 12);
  // Dm – Bb – F – C (ii-VI-III-VII), duas barras cada
  const chords = [[50, 57, 62, 65], [46, 53, 58, 62], [41, 53, 57, 60], [48, 55, 60, 64]];
  const add = (arr, at, x, gain) => {
    const s = Math.floor(at * SR);
    for (let i = 0; i < x.length && s + i < arr.length; i++) arr[s + i] += x[i] * gain;
  };
  // pad: dente-de-serra filtrado com leve desafinação
  for (let t0 = 0, c = 0; t0 < sec; t0 += bar * 2, c++) {
    const notes = chords[c % chords.length];
    const len = bar * 2 + 1.5;
    notes.forEach((m, k) => {
      for (const det of [-0.08, 0.08]) {
        const x = buf(len), f = midi(m) * 2 ** (det / 12);
        let ph = 0;
        for (let i = 0; i < x.length; i++) {
          const t = i / SR;
          ph += f / SR; ph -= Math.floor(ph);
          const env = Math.min(1, t / 1.2) * Math.min(1, (len - t) / 1.4);
          x[i] = (2 * ph - 1) * env;
        }
        lowpass(lowpass(x, 700), 900);
        add(det < 0 ? L : R, t0, x, k === 0 ? 0.09 : 0.05);
        add(det < 0 ? R : L, t0, x, 0.02);
      }
    });
  }
  // drone grave em Ré
  for (let i = 0; i < L.length; i++) {
    const t = i / SR, v = Math.sin(2 * Math.PI * midi(38) * t) * (0.6 + 0.4 * Math.sin(t * 0.4)) * 0.11;
    L[i] += v; R[i] += v;
  }
  // tambor de moldura (pulso)
  for (let t = bar * 2; t < sec - 1; t += beat) {
    const pos = Math.round((t % bar) / beat);
    if (pos === 0) { const h = drumHit(0.8, 80, 0.2); add(L, t, h, 0.35); add(R, t, h, 0.35); }
    else if (pos === 2) { const h = drumHit(0.5, 120, 0.35); add(L, t, h, 0.18); add(R, t, h, 0.22); }
    else if (pos === 3 && Math.abs(rand()) > 0.5) { const h = drumHit(0.3, 160, 0.5); add(L, t + beat / 2, h, 0.1); add(R, t + beat / 2, h, 0.1); }
  }
  // alaúde (Karplus-Strong) com frases esparsas em Ré eólio
  const scale = [62, 64, 65, 67, 69, 70, 72, 74];
  const pluck = (m, len = 2.2) => {
    const f = midi(m), n = Math.round(SR / f), ring = new Float32Array(n);
    for (let i = 0; i < n; i++) ring[i] = rand();
    const x = buf(len);
    let idx = 0;
    for (let i = 0; i < x.length; i++) {
      const nx = (idx + 1) % n;
      const v = 0.496 * (ring[idx] + ring[nx]);
      x[i] = ring[idx];
      ring[idx] = v;
      idx = nx;
    }
    return lowpass(x, 3200);
  };
  for (let t = bar * 4; t < sec - 3; t += beat / 2) {
    if (Math.abs(rand()) < 0.34) {
      const m = scale[Math.floor(Math.abs(rand()) * scale.length)];
      const p = pluck(m), pan = 0.3 + Math.abs(rand()) * 0.4;
      add(L, t, p, 0.12 * (1 - pan)); add(R, t, p, 0.12 * pan);
    }
  }
  // eco simples
  for (const ch of [L, R]) {
    const dly = Math.floor(SR * beat * 0.75);
    for (let i = dly; i < ch.length; i++) ch[i] += ch[i - dly] * 0.22;
  }
  const fade = (ch) => fadeEdges(ch, 2, 4);
  return [normalize(fade(L), 0.8), normalize(fade(R), 0.8)];
}

// ---------- escrita ----------
const sfx = { whoosh, impact, riser, parchment, blade, "ember-pop": emberPop };
for (const [name, fn] of Object.entries(sfx)) writeWav(join(SFX, `${name}.wav`), fn());

const ffmpeg = findFfmpeg();
const toMp3 = (name, chans) => {
  const wav = join(MUSIC, `${name}.wav`);
  writeWav(wav, chans);
  if (!ffmpeg) return console.log(`ffmpeg não encontrado: mantido ${name}.wav`);
  execFileSync(ffmpeg[0], [...ffmpeg.slice(1), "-y", "-loglevel", "error", "-i", wav, "-b:a", "160k", join(MUSIC, `${name}.mp3`)]);
  rmSync(wav);
};
toMp3("fogueira-ambiente", fireLoop());
toMp3("trilha-fogueira-sombria", music());
console.log("Áudio gerado em public/audio/sfx e public/audio/music.");
