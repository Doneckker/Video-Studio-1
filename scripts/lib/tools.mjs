// Localiza ferramentas externas (ffmpeg/ffprobe, Remotion, Chromium, Python) de forma portátil.
import { execFileSync, spawnSync } from "node:child_process";
import { existsSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

/** Raiz do projeto. `fileURLToPath` (e não `.pathname`) para valer com espaços e acentos na pasta e no Windows. */
const ROOT = fileURLToPath(new URL("../..", import.meta.url));
const works = (cmd, args = ["-version"]) => spawnSync(cmd, args, { stdio: "ignore" }).status === 0;

/** Guarda a resposta: cada busca abre um processo, e ela se repete a cada cena da narração. */
const once = (find) => {
  let found;
  return () => (found === undefined ? (found = find()) : found);
};

/**
 * Comando do Remotion: [node, cli]. Chama o arquivo direto, sem o `npx.cmd`, que o Node
 * se recusa a executar no Windows sem shell (e com shell os espaços do caminho quebram).
 */
export const remotionCli = () => [process.execPath, join(ROOT, "node_modules", "@remotion", "cli", "remotion-cli.js")];

const findTool = (name, envName) =>
  once(() => {
    const custom = process.env[envName];
    if (custom && works(custom)) return [custom];
    if (works(name)) return [name];
    const [node, cli] = remotionCli();
    if (existsSync(cli) && works(node, [cli, name, "-version"])) return [node, cli, name];
    return null;
  });

/** Retorna [comando, ...argsPrefixo] para ffmpeg: do sistema ou o embutido no Remotion. */
export const findFfmpeg = findTool("ffmpeg", "FFMPEG");
export const findFfprobe = findTool("ffprobe", "FFPROBE");

/** Duração de um arquivo de mídia, em segundos. */
export function mediaDuration(file) {
  const probe = findFfprobe();
  if (!probe) throw new Error("ffprobe não encontrado (instale ffmpeg ou use `npx remotion ffprobe`).");
  const out = execFileSync(probe[0], [
    ...probe.slice(1), "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", file,
  ]).toString();
  const seconds = parseFloat(out.trim());
  // Áudio vazio ou cortado: melhor parar aqui do que gravar tempos inválidos no voice.json.
  if (!(seconds > 0)) throw new Error(`Arquivo de mídia sem duração válida: ${file}`);
  return seconds;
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

export const findPython = once(() => {
  for (const p of [process.env.PYTHON, "python3", "python", "py"].filter(Boolean)) {
    if (works(p, ["--version"])) return p;
  }
  return null;
});

export { ROOT };
