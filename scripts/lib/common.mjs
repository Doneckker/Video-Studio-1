// Utilidades compartilhadas do pipeline.
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { ROOT } from "./tools.mjs";

export { ROOT };

export const paths = (slug) => ({
  dir: join(ROOT, "productions", slug),
  roteiro: join(ROOT, "productions", slug, "roteiro.md"),
  plan: join(ROOT, "productions", slug, "plan.json"),
  research: join(ROOT, "productions", slug, "research.json"),
  checagem: join(ROOT, "productions", slug, "checagem.md"),
  voice: join(ROOT, "productions", slug, "voice.json"),
  video: join(ROOT, "productions", slug, "video.json"),
  credits: join(ROOT, "productions", slug, "CREDITOS.md"),
  /** Arquivos servidos ao Remotion (relativos a public/). */
  publicDir: join(ROOT, "public", "productions", slug),
  publicRel: `productions/${slug}`,
});

export const readJson = (file, fallback) => (existsSync(file) ? JSON.parse(readFileSync(file, "utf8")) : fallback);
export const writeJson = (file, data) => {
  mkdirSync(dirname(file), { recursive: true });
  writeFileSync(file, JSON.stringify(data, null, 2) + "\n");
};

/** minúsculas, sem acentos, só letras/números/espaços. */
export const norm = (s) =>
  String(s)
    .toLowerCase()
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .replace(/[^a-z0-9\s-]/g, " ")
    .replace(/\s+/g, " ")
    .trim();

export const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

export const log = (...a) => console.log("•", ...a);
export const warn = (...a) => console.warn("⚠", ...a);

export const assertSlug = (slug) => {
  if (!slug || !/^[a-z0-9][a-z0-9-]*$/.test(slug)) {
    throw new Error(`Slug inválido: "${slug ?? ""}". Use letras minúsculas, números e hífen.`);
  }
  return slug;
};

export const formatDateBR = (iso) => {
  const d = new Date(iso);
  if (isNaN(d)) return "";
  return d.toLocaleDateString("pt-BR", { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "America/Sao_Paulo" });
};

const UA = "VideoStudioResearch/0.1 (automated research client; respects robots and API etiquette)";

/** fetch com User-Agent, tempo limite e novas tentativas em 429/5xx. */
export async function httpGet(url, { as = "json", tries = 4, headers = {} } = {}) {
  let wait = 1500;
  for (let i = 0; i < tries; i++) {
    try {
      const res = await fetch(url, { headers: { "User-Agent": UA, ...headers }, signal: AbortSignal.timeout(30000) });
      if (res.status === 429 || res.status >= 500) throw Object.assign(new Error(`HTTP ${res.status}`), { retry: true });
      if (!res.ok) throw new Error(`HTTP ${res.status} em ${url}`);
      if (as === "json") return await res.json();
      if (as === "text") return await res.text();
      return { buffer: Buffer.from(await res.arrayBuffer()), type: res.headers.get("content-type") ?? "" };
    } catch (e) {
      if (i === tries - 1 || (!e.retry && e.name !== "TimeoutError" && !/fetch failed/.test(e.message))) throw e;
      await sleep(wait);
      wait *= 2;
    }
  }
}
