// Catálogo das animações 2D: `npm run animacoes`.
//
// Lê os exemplos (exemplos.mjs) como se fossem um roteiro, monta cada cena com uma fala simulada,
// tira uma foto de cada uma e escreve:
//   src/catalogo-animacoes.json      composição "catalogo-animacoes" (ver no Studio: npm run dev)
//   docs/animacoes/<família>.jpg     folhas com foto e nome
//   docs/ANIMACOES.md                tabelas e exemplos para copiar (entre as marcas do catálogo)
// Opção: --sem-fotos refaz só os textos e a composição.
import { spawnSync } from "node:child_process";
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { ROOT, log } from "../lib/common.mjs";
import { findBrowser } from "../lib/tools.mjs";
import { buildVideo } from "../pipeline/build.mjs";
import { cueTime } from "../pipeline/cues.mjs";
import { parseRoteiroText } from "../pipeline/roteiro.mjs";
import { EXEMPLOS, FAMILIAS } from "./exemplos.mjs";

const FPS = 30;
const DOC = join(ROOT, "docs/ANIMACOES.md");
const DATA = join(ROOT, "src/catalogo-animacoes.json");
const PHOTOS = join(ROOT, "docs/animacoes");
/** Fala simulada: respiro inicial, segundos por palavra e pausa no fim da cena. */
const SPEECH = { lead: 0.25, word: 0.38, tail: 0.9 };

const r2 = (x) => +x.toFixed(2);

/** Exemplos → { video, moments }: dados do vídeo e o instante (s) da foto de cada exemplo. */
function buildCatalog() {
  const { scenes } = parseRoteiroText(EXEMPLOS.map((e) => `${e.cena}\n${e.fala}`).join("\n\n"));
  if (scenes.length !== EXEMPLOS.length) throw new Error("Cada exemplo precisa ser exatamente uma cena com fala.");
  const plan = {
    title: "Catálogo de animações",
    scenes: scenes.map((s, i) => ({ id: `ex${String(i + 1).padStart(2, "0")}`, ...s, background: s.background ?? "open", poseLocked: true })),
  };
  const words = [];
  let start = 0;
  const timing = plan.scenes.map((s) => {
    const spoken = s.text.split(/\s+/);
    spoken.forEach((text, k) => {
      const at = start + SPEECH.lead + k * SPEECH.word;
      words.push({ text, start: r2(at), end: r2(at + SPEECH.word) });
    });
    const scene = { id: s.id, start: r2(start), duration: r2(SPEECH.lead + spoken.length * SPEECH.word + SPEECH.tail) };
    start += scene.duration;
    return scene;
  });
  const video = buildVideo(plan, { scenes: timing, words, durationInSeconds: r2(start) }, { slug: "catalogo-animacoes" });
  const moments = video.scenes.map((scene, i) => {
    const inScene = words.filter((w) => w.start >= scene.start && w.start < scene.start + scene.duration);
    return scene.start + Math.min(scene.duration - 0.2, cueTime(EXEMPLOS[i].foto ?? "fim", { scene, words: inScene }, scene.duration * 0.8));
  });
  return { video, moments };
}

async function takePhotos(moments) {
  const { openBrowser, renderStill, selectComposition } = await import("@remotion/renderer");
  const tmp = mkdtempSync(join(tmpdir(), "animacoes-"));
  const serveUrl = join(tmp, "bundle");
  const npx = process.platform === "win32" ? "npx.cmd" : "npx";
  if (spawnSync(npx, ["remotion", "bundle", "--out-dir", serveUrl, "--log=error"], { cwd: ROOT, stdio: "inherit" }).status !== 0) {
    throw new Error("Falha ao preparar o projeto para as fotos.");
  }
  const browserExecutable = findBrowser() ?? undefined;
  const puppeteerInstance = await openBrowser("chrome", { browserExecutable });
  const common = { serveUrl, puppeteerInstance, browserExecutable, imageFormat: "jpeg" };
  try {
    const composition = await selectComposition({ ...common, id: "catalogo-animacoes" });
    const photos = [];
    for (const [i, t] of moments.entries()) {
      const { buffer } = await renderStill({ ...common, composition, frame: Math.round(t * FPS), scale: 0.25, jpegQuality: 88, output: null });
      photos.push(`data:image/jpeg;base64,${buffer.toString("base64")}`);
      if (i % 10 === 9) log(`${i + 1} de ${moments.length} fotos`);
    }
    mkdirSync(PHOTOS, { recursive: true });
    for (const [familia, { titulo }] of Object.entries(FAMILIAS)) {
      const items = EXEMPLOS.flatMap((e, i) => (e.familia === familia ? [{ name: e.nome, photo: photos[i] }] : []));
      const inputProps = { title: titulo, items };
      const sheet = await selectComposition({ ...common, id: "folha-animacoes", inputProps });
      const output = join(PHOTOS, `${familia}.jpg`);
      await renderStill({ ...common, composition: sheet, inputProps, jpegQuality: 85, output });
      log(`Folha → ${output}`);
    }
  } finally {
    await puppeteerInstance.close({ silent: true });
    rmSync(tmp, { recursive: true, force: true });
  }
}

const cell = (s) => s.replace(/\|/g, "\\|");

function writeDoc() {
  const sections = Object.entries(FAMILIAS).map(([familia, { titulo, resumo }]) => {
    const list = EXEMPLOS.filter((e) => e.familia === familia);
    return [
      `## ${titulo}`,
      resumo,
      `![Foto de cada animação](animacoes/${familia}.jpg)`,
      ["| Nome | O que acontece | Como preencher |", "| --- | --- | --- |", ...list.map((e) => `| \`${e.nome}\` | ${cell(e.oque)} | ${cell(e.como)} |`)].join("\n"),
      "Exemplos para copiar:",
      ["```markdown", list.map((e) => `${e.cena}\n${e.fala}`).join("\n\n"), "```"].join("\n"),
    ].join("\n\n");
  });
  const doc = readFileSync(DOC, "utf8");
  const [open, close] = ["<!-- catalogo:inicio (gerado por `npm run animacoes`; não editar aqui) -->", "<!-- catalogo:fim -->"];
  const a = doc.indexOf(open);
  const b = doc.indexOf(close);
  if (a < 0 || b < a) throw new Error(`Marcas do catálogo não encontradas em ${DOC}.`);
  writeFileSync(DOC, `${doc.slice(0, a + open.length)}\n\n${sections.join("\n\n")}\n\n${doc.slice(b)}`);
  log(`Catálogo: ${EXEMPLOS.length} animações → ${DOC}`);
}

const { video, moments } = buildCatalog();
writeFileSync(DATA, JSON.stringify(video, null, 1) + "\n");
log(`Composição catalogo-animacoes: ${video.durationInSeconds.toFixed(0)} s`);
if (!process.argv.includes("--sem-fotos")) await takePhotos(moments);
writeDoc();
