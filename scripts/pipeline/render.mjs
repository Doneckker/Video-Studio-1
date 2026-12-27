// Etapa 5 — renderização em MP4 (H.264 + AAC, 1080x1920, 30 fps).
import { spawnSync } from "node:child_process";
import { existsSync, mkdirSync } from "node:fs";
import { join } from "node:path";
import { ROOT, log, paths, readJson } from "../lib/common.mjs";
import { findBrowser, remotionCli } from "../lib/tools.mjs";

const stamp = () => {
  const d = new Date();
  const p = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}-${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}`;
};

/** Arquivos de public/ que o vídeo usa e que não existem (o Remotion só reclamaria no meio do render). */
export function missingAssets(video) {
  const used = [
    video.narration?.src,
    video.music?.src,
    video.ambience?.src,
    ...(video.sfx ?? []).map((s) => s.src),
    ...video.scenes.flatMap((s) => (s.media ?? []).map((m) => m.src)),
  ].filter((src) => src && !/^https?:\/\//.test(src));
  return [...new Set(used)].filter((src) => !existsSync(join(ROOT, "public", src)));
}

export function renderProduction(slug, extraArgs = []) {
  const P = paths(slug);
  const video = readJson(P.video);
  if (!video) throw new Error("Rode a etapa build primeiro.");
  const missing = missingAssets(video);
  if (missing.length) throw new Error(`Faltam arquivos em public/:\n  ${missing.join("\n  ")}\nRode a etapa que os gera (voice ou research) ou corrija o plan.json.`);
  const [node, cli] = remotionCli();
  if (!existsSync(cli)) throw new Error("Remotion não instalado: rode npm ci na raiz do projeto.");
  const outDir = join(ROOT, "out", slug);
  mkdirSync(outDir, { recursive: true });
  const out = join(outDir, `${slug}_${stamp()}.mp4`);
  const args = [cli, "render", `prod-${slug}`, out, "--codec=h264", "--crf=18", "--audio-bitrate=192k", ...extraArgs];
  const browser = findBrowser();
  if (browser && !extraArgs.some((a) => a.startsWith("--browser-executable"))) args.push(`--browser-executable=${browser}`);
  log(`Renderizando → ${out}`);
  const r = spawnSync(node, args, { cwd: ROOT, stdio: "inherit" });
  if (r.error) throw r.error;
  if (r.status !== 0) throw new Error("Falha na renderização.");
  log(`Pronto: ${out}`);
  return out;
}
