// Funções do pipeline 2D, sem rede e sem gravar em productions/.
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { after, test } from "node:test";
import { ROOT, assertSlug, readJson, withLock, writeFileAtomic, writeJson } from "../scripts/lib/common.mjs";
import { imageSize } from "../scripts/lib/image-size.mjs";
import { elevenSpeak, wordsFromChars } from "../scripts/pipeline/elevenlabs.mjs";
import { analyzeSentence, cleanScript, parseTag, sentences } from "../scripts/pipeline/emotion.mjs";
import { planOutdated } from "../scripts/pipeline/plan.mjs";
import { missingAssets } from "../scripts/pipeline/render.mjs";
import { parseRoteiro } from "../scripts/pipeline/roteiro.mjs";
import { alignWords, removeOldAudio, staleScenes } from "../scripts/pipeline/voice.mjs";

const tmp = mkdtempSync(join(tmpdir(), "estúdio teste "));
const slug = `teste-automatico-${process.pid}`;
after(() => {
  rmSync(tmp, { recursive: true, force: true });
  rmSync(join(ROOT, "out", slug), { recursive: true, force: true });
  rmSync(join(ROOT, "public", "productions", slug), { recursive: true, force: true });
});

test("a raiz do projeto é uma pasta real, mesmo com espaço ou acento no caminho", () => {
  assert.ok(existsSync(join(ROOT, "package.json")));
  assert.ok(!ROOT.includes("%20"));
});

test("slug: aceita só letras minúsculas, números e hífen", () => {
  assert.equal(assertSlug("dark-souls-3"), "dark-souls-3");
  for (const s of ["", undefined, "../fora", "Com Espaço", "a/b"]) assert.throws(() => assertSlug(s), /Slug inválido/);
});

test("gravação atômica: troca o conteúdo, não deixa provisório e preserva o anterior se falhar", () => {
  const f = join(tmp, "sub", "a.json");
  writeJson(f, { v: 1 });
  writeJson(f, { v: 2 });
  assert.deepEqual(readJson(f), { v: 2 });
  assert.deepEqual(readdirSync(join(tmp, "sub")), ["a.json"]);
  const dir = join(tmp, "ocupado");
  mkdirSync(join(dir, "x"), { recursive: true });
  assert.throws(() => writeFileAtomic(dir, "texto"));
  assert.ok(existsSync(join(dir, "x")));
  assert.deepEqual(readdirSync(tmp).filter((n) => n.endsWith(".tmp")), []);
});

test("JSON danificado: o erro diz qual é o arquivo", () => {
  const f = join(tmp, "ruim.json");
  writeFileSync(f, '{ "a": ');
  assert.throws(() => readJson(f), /ruim\.json está danificado/);
  assert.equal(readJson(join(tmp, "nao-existe.json"), 7), 7);
});

test("reserva da produção: uma etapa por vez, liberada no fim, no erro e quando o dono morreu", async () => {
  const lock = join(ROOT, "out", slug, ".estudio.lock");
  await withLock(slug, async () => {
    assert.ok(existsSync(lock));
    await assert.rejects(withLock(slug, () => assert.fail("não podia entrar")), /Outra etapa do estúdio/);
  });
  assert.ok(!existsSync(lock));
  await assert.rejects(withLock(slug, () => Promise.reject(new Error("falhou"))), /falhou/);
  assert.ok(!existsSync(lock));
  // processo que já terminou: a reserva dele não vale
  const dead = spawn(process.execPath, ["-e", ""]);
  await new Promise((r) => dead.on("exit", r));
  await withLock(slug, () => {
    const mine = JSON.parse(readFileSync(lock, "utf8"));
    writeFileSync(lock, JSON.stringify({ ...mine, pid: dead.pid }));
    return withLock(slug, () => {});
  });
});

test("roteiro: cabeçalho, tipos de cena, tags de emoção e comentários", () => {
  const f = join(tmp, "roteiro.md");
  writeFileSync(
    f,
    "---\r\ntitulo: Meu vídeo\r\ntema: jogo\r\n---\r\n<!-- fonte: x -->\r\n[gancho: Impacto]\r\n[excited] Você não vai *acreditar*!\r\n\r\n" +
      "[numero: 10 milhões | rotulo: de cópias]\r\nForam dez milhões.\r\n[curious]\r\nE agora?\r\n",
  );
  const r = parseRoteiro(f);
  assert.equal(r.title, "Meu vídeo");
  assert.deepEqual(r.scenes.map((s) => s.layout), ["host", "fact"]);
  assert.equal(r.scenes[0].text, "Você não vai acreditar!");
  assert.match(r.scenes[0].script, /\[excited\]/);
  assert.deepEqual(r.scenes[1].fact, { value: "10 milhões", label: "de cópias" });
  assert.equal(r.scenes[1].text, "Foram dez milhões. E agora?");
  writeFileSync(f, "[invento: x]\ntexto");
  assert.throws(() => parseRoteiro(f), /Tipo de cena desconhecido/);
});

test("tags de emoção: português, intensidade, e colchete que não é emoção fica no texto", () => {
  assert.deepEqual(parseTag("surpreso+"), { emotion: "surprised", intensity: "forte" });
  assert.equal(parseTag("rsrs"), null);
  assert.equal(cleanScript("(triste) Acabou. [serious-] De vez [sic]."), "Acabou. De vez [sic].");
  assert.deepEqual(sentences("Oi. Tudo bem? Sim"), ["Oi.", "Tudo bem?", "Sim"]);
  assert.equal(analyzeSentence("Ninguém esperava, do nada!").emotion, "surprised");
  assert.equal(analyzeSentence("Os leitores gostaram."), null); // "lei" só vale como palavra inteira
});

test("plano: percebe que o texto do roteiro mudou, mesmo com cenas divididas", () => {
  const roteiro = { scenes: [{ text: "Um dois três." }, { text: "Quatro." }] };
  assert.equal(planOutdated({ scenes: [{ text: "Um dois" }, { text: "três." }, { text: "Quatro." }] }, roteiro), false);
  assert.equal(planOutdated({ scenes: [{ text: "Um dois três." }, { text: "Cinco." }] }, roteiro), true);
});

test("legendas: devolve a grafia do texto às palavras do TTS, em ordem", () => {
  const w = alignWords("São R$ 50, né?", [
    { text: "sao", start: 0, end: 0.3 },
    { text: "50", start: 0.4, end: 0.8 },
    { text: "ne", start: 0.9, end: 1.1 },
  ]);
  assert.equal(w.map((x) => x.text).join(" "), "São R$ 50, né?");
  for (let i = 1; i < w.length; i++) assert.ok(w[i].start >= w[i - 1].start);
  assert.ok(w.at(-1).end >= 1.1);
});

test("ElevenLabs: palavras a partir dos caracteres, sem as tags e sem reticências soltas", () => {
  const chars = [..."[excited] Olha só … isso!"].map((ch, i) => ({ ch, start: i / 10, end: (i + 1) / 10 }));
  assert.deepEqual(wordsFromChars(chars).map((w) => w.text), ["Olha", "só", "isso!"]);
});

test("ElevenLabs: sem chave não chama nada; se travar, avisa e não repete (poderia cobrar de novo)", async (t) => {
  const old = process.env.ELEVENLABS_API_KEY;
  t.after(() => (old === undefined ? delete process.env.ELEVENLABS_API_KEY : (process.env.ELEVENLABS_API_KEY = old)));
  let calls = 0;
  t.mock.method(globalThis, "fetch", async (url, opt) => {
    calls++;
    assert.ok(opt.signal instanceof AbortSignal);
    throw new DOMException("tempo", "TimeoutError");
  });
  delete process.env.ELEVENLABS_API_KEY;
  await assert.rejects(elevenSpeak("oi"), /ELEVENLABS_API_KEY não definida/);
  assert.equal(calls, 0);
  process.env.ELEVENLABS_API_KEY = "chave-falsa-de-teste";
  await assert.rejects(elevenSpeak("oi"), /não respondeu em 3 minutos/);
  assert.equal(calls, 1);
});

test("narração: aponta só as cenas cujo texto mudou", () => {
  const voice = { scenes: [{ id: "c01" }, { id: "c02" }], segments: [{ scene: "c01", text: "Olá," }, { scene: "c01", text: "mundo!" }, { scene: "c02", text: "Fim." }] };
  const plan = (b) => ({ scenes: [{ id: "c01", text: "Olá, mundo" }, { id: "c02", text: b }] });
  assert.deepEqual(staleScenes(plan("Fim."), voice), []);
  assert.deepEqual(staleScenes(plan("Outro fim."), voice), ["c02"]);
  assert.deepEqual(staleScenes({ scenes: [...plan("Fim.").scenes, { id: "c03", text: "Nova" }] }, voice), ["c03"]);
});

test("áudio antigo: apaga o que sobrou, mas nunca a narração paga por causa de um teste gratuito", () => {
  const dir = join(ROOT, "public", "productions", slug, "voice");
  mkdirSync(dir, { recursive: true });
  const rel = (n) => `productions/${slug}/voice/${n}`;
  for (const n of ["a.mp3", "a.json", "b.mp3"]) writeFileSync(join(dir, n), "x");
  const prev = { provider: "elevenlabs", scenes: [{ audio: rel("a.mp3") }, { audio: rel("b.mp3") }] };
  assert.deepEqual(removeOldAudio(prev, { provider: "edge", scenes: [] }), []);
  assert.equal(readdirSync(dir).length, 3);
  assert.deepEqual(removeOldAudio(prev, { provider: "elevenlabs", scenes: [{ audio: rel("b.mp3") }] }), [rel("a.mp3")]);
  assert.deepEqual(readdirSync(dir), ["b.mp3"]);
});

test("render: aponta os arquivos que faltam antes de começar", () => {
  const video = {
    narration: { src: "productions/nao-existe/voz.mp3" },
    music: { src: "audio/music/trilha-fogueira-sombria.mp3" },
    sfx: [{ src: "audio/sfx/whoosh.wav" }, { src: "audio/sfx/nao-existe.wav" }, { src: "audio/sfx/nao-existe.wav" }],
    scenes: [{ media: [{ src: "https://exemplo.com/a.jpg" }] }, {}],
  };
  assert.deepEqual(missingAssets(video), ["productions/nao-existe/voz.mp3", "audio/sfx/nao-existe.wav"]);
});

test("tamanho de imagem: PNG real e bytes que não são imagem", () => {
  const png = readFileSync(join(ROOT, "public", "assets", "scenes", "background-with-frame.png"));
  const s = imageSize(png);
  assert.equal(s.type, "png");
  assert.ok(s.width > 0 && s.height > s.width);
  assert.equal(imageSize(Buffer.alloc(64)), null);
});

test("produções versionadas: todo arquivo citado em video.json existe", () => {
  for (const d of readdirSync(join(ROOT, "productions"))) {
    const video = readJson(join(ROOT, "productions", d, "video.json"));
    if (video) assert.deepEqual(missingAssets(video), [], d);
  }
});
