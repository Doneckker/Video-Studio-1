// Utilidades compartilhadas do pipeline.
import { existsSync, mkdirSync, readFileSync, renameSync, rmSync, writeFileSync } from "node:fs";
import { hostname } from "node:os";
import { dirname, join, relative } from "node:path";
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

export function readJson(file, fallback) {
  if (!existsSync(file)) return fallback;
  try {
    return JSON.parse(readFileSync(file, "utf8"));
  } catch (e) {
    throw new Error(`${relative(ROOT, file)} está danificado ou com erro de digitação (${e.message}).`, { cause: e });
  }
}

/**
 * Grava em um arquivo provisório e só então troca pelo definitivo: se o processo parar no
 * meio, o arquivo anterior continua inteiro.
 */
export function writeFileAtomic(file, data) {
  mkdirSync(dirname(file), { recursive: true });
  const tmp = `${file}.${process.pid}.tmp`;
  try {
    writeFileSync(tmp, data);
    renameSync(tmp, file);
  } catch (e) {
    rmSync(tmp, { force: true });
    throw e;
  }
}
export const writeJson = (file, data) => writeFileAtomic(file, JSON.stringify(data, null, 2) + "\n");

const isAlive = (pid) => {
  try {
    process.kill(pid, 0);
    return true;
  } catch (e) {
    return e.code === "EPERM"; // existe, mas é de outro usuário
  }
};

/**
 * Executa `fn` com a produção reservada para este processo: duas etapas ao mesmo tempo
 * gravariam plan.json e voice.json uma por cima da outra. A reserva fica em out/ (fora do
 * git) e a de um processo que já terminou não vale.
 */
export async function withLock(slug, fn) {
  const file = join(ROOT, "out", slug, ".estudio.lock");
  const me = { pid: process.pid, host: `${hostname()}/${process.platform}`, since: new Date().toISOString() };
  mkdirSync(dirname(file), { recursive: true });
  for (let i = 0; ; i++) {
    try {
      writeFileSync(file, JSON.stringify(me), { flag: "wx" });
      break;
    } catch (e) {
      if (e.code !== "EEXIST") throw e;
      let other = null;
      try {
        other = JSON.parse(readFileSync(file, "utf8"));
      } catch {
        /* reserva incompleta: trata como abandonada */
      }
      const busy = other && (other.host === me.host ? isAlive(other.pid) : Date.now() - Date.parse(other.since) < 6 * 36e5);
      if (busy || i >= 3) {
        throw new Error(
          `Outra etapa do estúdio está usando "${slug}" (processo ${other?.pid ?? "?"}, desde ${other?.since ?? "?"}). ` +
            `Espere terminar; se ela já parou, apague ${relative(ROOT, file)}.`,
          { cause: e },
        );
      }
      rmSync(file, { force: true });
    }
  }
  try {
    return await fn();
  } finally {
    rmSync(file, { force: true });
  }
}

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
