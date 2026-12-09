// Localiza ferramentas externas (ffmpeg/ffprobe, Chromium, Python) de forma portátil.
import { execFileSync, spawnSync } from "node:child_process";
import { existsSync, statSync } from "node:fs";

const ROOT = new URL("../..", import.meta.url).pathname;
const works = (cmd, args = ["-version"]) => spawnSync(cmd, args, { stdio: "ignore" }).status === 0;

/** Retorna [comando, ...argsPrefixo] para ffmpeg: do sistema ou o embutido no Remotion. */
export function findFfmpeg() {
  if (process.env.FFMPEG && works(process.env.FFMPEG)) return [process.env.FFMPEG];
  if (works("ffmpeg")) return ["ffmpeg"];
  const npx = process.platform === "win32" ? "npx.cmd" : "npx";
  if (works(npx, ["remotion", "ffmpeg", "-version"])) return [npx, "remotion", "ffmpeg"];
  return null;
}
export function findFfprobe() {
  if (process.env.FFPROBE && works(process.env.FFPROBE)) return [process.env.FFPROBE];
  if (works("ffprobe")) return ["ffprobe"];
  const npx = process.platform === "win32" ? "npx.cmd" : "npx";
  if (works(npx, ["remotion", "ffprobe", "-version"])) return [npx, "remotion", "ffprobe"];
  return null;
}

/** Duração de um arquivo de mídia, em segundos. */
export function mediaDuration(file) {
  const probe = findFfprobe();
  if (!probe) throw new Error("ffprobe não encontrado (instale ffmpeg ou use `npx remotion ffprobe`).");
  const out = execFileSync(probe[0], [
    ...probe.slice(1), "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", file,
  ]).toString();
  return parseFloat(out.trim());
}

/** Decodifica áudio para PCM mono 16 bits (para medir intensidade da voz). */
export function decodePcm(file, sampleRate = 8000) {
  const ff = findFfmpeg();
  if (!ff) throw new Error("ffmpeg não encontrado.");
  const out = execFileSync(ff[0], [
    ...ff.slice(1), "-v", "error", "-i", file, "-ac", "1", "-ar", String(sampleRate), "-f", "s16le", "-",
  ], { maxBuffer: 1 << 30 });
  return new Int16Array(out.buffer, out.byteOffset, Math.floor(out.length / 2));
}

/** Chromium/Chrome para o Remotion quando o download automático não é possível. */
export function findBrowser() {
  const candidates = [
    process.env.REMOTION_BROWSER,
    "/opt/pw-browsers/chromium_headless_shell",
    "/opt/pw-browsers/chromium",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
    "/usr/bin/google-chrome",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
  ].filter(Boolean);
  for (const c of candidates) {
    if (existsSync(c) && statSync(c).isFile()) return c;
  }
  return null;
}

export function findPython() {
  for (const p of [process.env.PYTHON, "python3", "python", "py"].filter(Boolean)) {
    if (works(p, ["--version"])) return p;
  }
  return null;
}

export { ROOT };
