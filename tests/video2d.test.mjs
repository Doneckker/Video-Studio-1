// Tempo, legendas e poses do vídeo 2D (src/lib), sem navegador. O Node lê o TypeScript
// direto; só falta ensinar que "./timeline" é "./timeline.ts". Precisa do Node 22.18 ou mais novo.
import assert from "node:assert/strict";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import module from "node:module";
import { join } from "node:path";
import { test } from "node:test";
import { fileURLToPath } from "node:url";
import { ROOT, readJson } from "../scripts/lib/common.mjs";

const skip = module.registerHooks && process.features.typescript ? false : "precisa do Node 22.18 ou mais novo";
let lib = {};
if (!skip) {
  module.registerHooks({
    resolve(spec, ctx, next) {
      if (spec.startsWith(".") && ctx.parentURL?.endsWith(".ts")) {
        const url = new URL(`${spec}.ts`, ctx.parentURL);
        if (existsSync(fileURLToPath(url))) return next(url.href, ctx);
      }
      return next(spec, ctx);
    },
  });
  lib = { ...(await import("../src/lib/captions.ts")), ...(await import("../src/lib/timeline.ts")) };
}

const scene = (start, duration, extra = {}) => ({ id: "c", layout: "host", background: "open", start, duration, text: "", pose: "a", ...extra });
const words = (text, start = 0, step = 0.3) => text.split(" ").map((t, i) => ({ text: t, start: start + i * step, end: start + (i + 1) * step }));

test("cena e pose no tempo certo", { skip }, () => {
  const s = [scene(0, 2, { poseBeats: [{ at: 1, pose: "b" }] }), scene(2, 3)];
  assert.deepEqual([0, 1.99, 2, 99].map((t) => lib.sceneIndexAt(s, t)), [0, 0, 1, 1]);
  assert.deepEqual(lib.poseAt(s[0], 0.9), { pose: "a", changedAt: 0 });
  assert.deepEqual(lib.poseAt(s[0], 1), { pose: "b", changedAt: 1 });
  assert.equal(lib.totalFrames({ durationInSeconds: 1.01 }, 30), 31);
});

test("legendas: até 4 palavras, quebra em pontuação e nunca mistura cenas", { skip }, () => {
  const s = [scene(0, 3), scene(3, 3)];
  const pages = lib.buildPages([...words("Um dois três quatro cinco seis. Sete oito"), ...words("Nova cena aqui", 3)], s);
  assert.deepEqual(pages.map((p) => p.words.map((w) => w.text).join(" ")), ["Um dois três quatro", "cinco seis.", "Sete oito", "Nova cena aqui"]);
  assert.deepEqual(pages.map((p) => p.sceneIndex), [0, 0, 0, 1]);
});

test("produções versionadas: legendas completas, sem sobreposição e dentro da cena", { skip }, () => {
  for (const d of readdirSync(join(ROOT, "productions"))) {
    const v = readJson(join(ROOT, "productions", d, "video.json"));
    if (!v) continue;
    const pages = lib.buildPages(v.words, v.scenes);
    assert.equal(pages.flatMap((p) => p.words).length, v.words.length, d);
    pages.forEach((p, i) => {
      assert.ok(p.end > p.start, `${d}: página ${i} sem duração`);
      if (i) assert.ok(p.start >= pages[i - 1].end - 1e-6, `${d}: páginas ${i - 1} e ${i} sobrepostas`);
      const s = v.scenes[p.sceneIndex];
      assert.ok(p.end <= s.start + s.duration + 1e-6, `${d}: página ${i} passa da cena`);
    });
  }
});

test("produções versionadas: toda pose usada existe no catálogo e no disco", () => {
  const poses = new Map(JSON.parse(readFileSync(join(ROOT, "public/assets/pose-catalog/catalog.json"), "utf8")).poses.map((p) => [p.id, p]));
  for (const p of poses.values()) assert.ok(existsSync(join(ROOT, "public", p.src)), p.src);
  for (const d of readdirSync(join(ROOT, "productions"))) {
    const v = readJson(join(ROOT, "productions", d, "video.json"));
    for (const s of v?.scenes ?? []) for (const id of [s.pose, ...(s.poseBeats ?? []).map((b) => b.pose)]) assert.ok(poses.has(id), `${d}/${s.id}: ${id}`);
  }
});
