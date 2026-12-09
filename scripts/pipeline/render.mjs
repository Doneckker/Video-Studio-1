// Etapa 5 — renderização em MP4 (H.264 + AAC, 1080x1920, 30 fps).
import { spawnSync } from "node:child_process";
import { mkdirSync } from "node:fs";
import { join } from "node:path";
import { ROOT, log, paths, readJson } from "../lib/common.mjs";
import { findBrowser } from "../lib/tools.mjs";

const stamp = () => {
  const d = new Date();
  const p = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}-${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}`;
};

export function renderProduction(slug, extraArgs = []) {
  const P = paths(slug);
  if (!readJson(P.video)) throw new Error("Rode a etapa build primeiro.");
  const outDir = join(ROOT, "out", slug);
  mkdirSync(outDir, { recursive: true });
  const out = join(outDir, `${slug}_${stamp()}.mp4`);
  const args = ["remotion", "render", `prod-${slug}`, out, "--codec=h264", "--crf=18", "--audio-bitrate=192k", ...extraArgs];
  const browser = findBrowser();
  if (browser && !extraArgs.some((a) => a.startsWith("--browser-executable"))) args.push(`--browser-executable=${browser}`);
  log(`Renderizando → ${out}`);
  const npx = process.platform === "win32" ? "npx.cmd" : "npx";
  const r = spawnSync(npx, args, { cwd: ROOT, stdio: "inherit" });
  if (r.status !== 0) throw new Error("Falha na renderização.");
  log(`Pronto: ${out}`);
  return out;
}
