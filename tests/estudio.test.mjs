// O estúdio 2D de ponta a ponta (sem o render), numa cópia do projeto em pasta com espaço e
// acento, com uma ElevenLabs falsa. Precisa do ffmpeg.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, symlinkSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { after, test } from "node:test";
import { pathToFileURL } from "node:url";
import { ROOT } from "../scripts/lib/common.mjs";
import { findFfmpeg } from "../scripts/lib/tools.mjs";

const semFfmpeg = findFfmpeg() ? false : "ffmpeg não encontrado";
const base = mkdtempSync(join(tmpdir(), "estudio-"));
const P = join(base, "Além da Fogueira", "vídeo studio");
after(() => rmSync(base, { recursive: true, force: true }));

mkdirSync(join(P, "public", "assets"), { recursive: true });
cpSync(join(ROOT, "scripts"), join(P, "scripts"), { recursive: true, filter: (f) => !f.includes("3d") });
cpSync(join(ROOT, "public", "assets", "pose-catalog"), join(P, "public", "assets", "pose-catalog"), { recursive: true });
cpSync(join(ROOT, "package.json"), join(P, "package.json"));
symlinkSync(join(ROOT, "node_modules"), join(P, "node_modules"), "junction");

const LOG = join(base, "pedidos.txt");
const falsa = pathToFileURL(join(ROOT, "tests", "elevenlabs-falsa.mjs")).href;
const { HTTPS_PROXY, https_proxy, ELEVENLABS_VOICE_ID, ELEVENLABS_MODEL, TTS_PROVIDER, ...env } = process.env;
/** Roda um comando do estúdio. Devolve { ok, out, pedidos } (pedidos = textos enviados à voz). */
const studio = (...args) => {
  writeFileSync(LOG, "");
  const r = spawnSync(process.execPath, ["--import", falsa, join(P, "scripts", "studio.mjs"), ...args], {
    cwd: base, // de propósito fora do projeto
    encoding: "utf8",
    env: { ...env, FALSA_LOG: LOG, ELEVENLABS_API_KEY: "chave-falsa-de-teste" },
  });
  return { ok: r.status === 0, out: r.stdout + r.stderr, pedidos: readFileSync(LOG, "utf8").split("\n").filter(Boolean) };
};
const passa = (...args) => {
  const r = studio(...args);
  assert.ok(r.ok, r.out);
  return r;
};
const prod = (...f) => join(P, "productions", "teste", ...f);
const ler = (f) => JSON.parse(readFileSync(prod(f), "utf8"));
const roteiro = (fim) => `---
titulo: Vídeo de teste
tema: teste
---
[gancho: Começo]
[excited] Você não vai acreditar!

[apresentador]
Uma explicação simples do que aconteceu.

[pergunta: E você?]
${fim}
`;

test("plan → voice → build: refaz só o que mudou", { skip: semFfmpeg }, () => {
  passa("new", "teste");
  writeFileSync(prod("roteiro.md"), roteiro("O que você achou?"));
  passa("plan", "teste");
  assert.equal(ler("plan.json").scenes.length, 3);

  assert.equal(passa("voice", "teste").pedidos.length, 3);
  const voz = ler("voice.json");
  for (const s of voz.scenes) assert.ok(existsSync(join(P, "public", s.audio)), s.audio);
  assert.ok(voz.scenes.every((s) => !s.audio.includes("\\")));
  // cenas em sequência, sem buraco nem sobreposição
  voz.scenes.reduce((t, s) => (assert.ok(Math.abs(s.start - t) < 0.002), s.start + s.duration), 0);

  passa("build", "teste");
  const video = ler("video.json");
  assert.equal(video.words.map((w) => w.text).join(" "), "Você não vai acreditar! Uma explicação simples do que aconteceu. O que você achou?");
  assert.ok(Math.abs(video.durationInSeconds - voz.durationInSeconds) < 1e-6);

  // nada mudou: nenhum pedido pago
  assert.deepEqual(passa("voice", "teste").pedidos, []);

  // só a última frase mudou: o plano antigo avisa, o build recusa e a voz refaz uma cena
  writeFileSync(prod("roteiro.md"), roteiro("Conta para a gente nos comentários?"));
  assert.match(passa("plan", "teste").out, /diferente do plan\.json/);
  passa("plan", "teste", "--force");
  const velho = studio("build", "teste");
  assert.equal(velho.ok, false);
  assert.match(velho.out, /mudou depois da narração em: c03/);
  const antes = readdirSync(join(P, "public", "productions", "teste", "voice")).length;
  assert.equal(passa("voice", "teste").pedidos.length, 1);
  assert.equal(readdirSync(join(P, "public", "productions", "teste", "voice")).length, antes, "o áudio trocado foi apagado");
  passa("build", "teste");
});

test("narração importada: o make mantém e não gera outra", { skip: semFfmpeg }, () => {
  const voz = { ...ler("voice.json"), provider: "importado" };
  writeFileSync(prod("voice.json"), JSON.stringify(voz));
  const r = passa("make", "teste", "--skip-research", "--no-render");
  assert.match(r.out, /Narração importada mantida/);
  assert.deepEqual(r.pedidos, []);
});

test("erros claros: provedor desconhecido, arquivo faltando no render e produção em uso", { skip: semFfmpeg }, () => {
  assert.match(studio("voice", "teste", "--provider=azure").out, /Provedor de voz desconhecido/);
  const r = studio("render", "teste"); // a cópia não tem trilha nem efeitos
  assert.equal(r.ok, false);
  assert.match(r.out, /Faltam arquivos em public\/:[\s\S]*trilha-fogueira-sombria\.mp3/);
  const lock = join(P, "out", "teste", ".estudio.lock");
  mkdirSync(join(P, "out", "teste"), { recursive: true });
  writeFileSync(lock, JSON.stringify({ pid: 1, host: "outra-maquina", since: new Date().toISOString() }));
  assert.match(studio("build", "teste").out, /Outra etapa do estúdio está usando "teste"/);
  rmSync(lock);
  assert.deepEqual(readdirSync(prod()).filter((f) => f.endsWith(".tmp")), []);
});
