// Narração gravada fora do estúdio (ex.: gerada no site da ElevenLabs) → voice.json.
//
//   npm run studio -- import-voice <slug> <arquivo.mp3>
//
// O áudio precisa dizer o texto do roteiro (as tags de emoção podem ter sido usadas,
// mas as palavras devem ser as mesmas). A ElevenLabs Forced Alignment
// (POST /v1/forced-alignment) devolve o tempo de cada palavra; com isso o estúdio
// recalcula o início de cada cena, legendas, trocas de pose e a animação da fala.
// Requer ELEVENLABS_API_KEY com a permissão "Forced Alignment".
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { basename, join } from "node:path";
import { ROOT, log, paths, readJson, warn, writeJson } from "../lib/common.mjs";
import { findFfmpeg, mediaDuration } from "../lib/tools.mjs";
import { performScene } from "./emotion.mjs";
import { GAP, alignWords, envelope, loudnorm } from "./voice.mjs";

async function forcedAlignment(file, text) {
  const key = process.env.ELEVENLABS_API_KEY;
  if (!key) throw new Error("ELEVENLABS_API_KEY não definida (veja docs/PRODUCAO.md, seção ElevenLabs).");
  const form = new FormData();
  form.append("file", new Blob([readFileSync(file)]), basename(file));
  form.append("text", text);
  const res = await fetch("https://api.elevenlabs.io/v1/forced-alignment", { method: "POST", headers: { "xi-api-key": key }, body: form });
  if (!res.ok) {
    const detail = await res.text();
    const hint = /forced_alignment/.test(detail) ? " — ative a permissão Forced Alignment na chave (ElevenLabs → API Keys)." : "";
    throw new Error(`ElevenLabs Forced Alignment HTTP ${res.status}${hint}\n${detail.slice(0, 400)}`);
  }
  return res.json();
}

export async function importVoice(slug, file) {
  const P = paths(slug);
  const plan = readJson(P.plan);
  if (!plan) throw new Error("Rode a etapa plan primeiro.");
  if (!file || !existsSync(file)) throw new Error(`Arquivo de áudio não encontrado: ${file ?? "(nenhum)"}`);
  const ff = findFfmpeg();
  const catalog = readJson(join(ROOT, "public/assets/pose-catalog/catalog.json"));

  // 1. Tempos de cada palavra no áudio importado.
  const texts = plan.scenes.map((s) => s.text);
  log(`Alinhando ${basename(file)} com o texto do roteiro (ElevenLabs Forced Alignment)…`);
  const fa = await forcedAlignment(file, texts.join("\n\n"));
  const all = alignWords(texts.join(" "), (fa.words ?? []).map((w) => ({ text: w.text, start: w.start, end: w.end })));
  const expected = texts.join(" ").split(/\s+/).filter(Boolean).length;
  if (all.length !== expected) throw new Error(`Alinhamento incompleto: ${all.length} de ${expected} palavras. O áudio diz o mesmo texto do roteiro?`);
  if (typeof fa.loss === "number" && fa.loss > 1) warn(`Alinhamento com confiança baixa (loss ${fa.loss.toFixed(2)}): confira se o áudio segue o roteiro.`);

  // 2. Palavras por cena e início de cada cena (um respiro antes da primeira palavra).
  let wi = 0;
  const perScene = texts.map((t) => {
    const n = t.split(/\s+/).filter(Boolean).length;
    const ws = all.slice(wi, wi + n);
    wi += n;
    return ws;
  });
  const starts = perScene.map((ws, i) => (i === 0 ? 0 : Math.max(perScene[i - 1].at(-1).end + 0.02, ws[0].start - 0.25)));
  // fim = última palavra + respiro do encerramento (ignora silêncio que venha no arquivo)
  const total = +Math.min(mediaDuration(file) + GAP.outro, perScene.at(-1).at(-1).end + GAP.outro).toFixed(3);

  // 3. Áudio final: volume normalizado (−15 LUFS) e respiro no fim.
  const dir = join(P.publicDir, "voice");
  mkdirSync(dir, { recursive: true });
  const out = join(dir, "narracao.mp3");
  const work = mkdtempSync(join(tmpdir(), "studio-import-"));
  try {
    const norm = join(work, "norm.mp3");
    loudnorm(file, norm);
    execFileSync(ff[0], [...ff.slice(1), "-y", "-loglevel", "error", "-i", norm, "-af", `apad=whole_dur=${total}`, "-t", String(total), "-ar", "44100", "-ac", "1", "-b:a", "192k", out]);
  } finally {
    rmSync(work, { recursive: true, force: true });
  }

  // 4. voice.json no mesmo formato da etapa voice.
  const rel = `${P.publicRel}/voice/narracao.mp3`;
  const scenes = plan.scenes.map((s, i) => ({
    id: s.id,
    start: +starts[i].toFixed(3),
    duration: +((i < starts.length - 1 ? starts[i + 1] : total) - starts[i]).toFixed(3),
    audio: rel,
  }));
  const segments = [];
  plan.scenes.forEach((s, i) => {
    let k = 0;
    for (const seg of performScene(s, { catalog, index: i, total: plan.scenes.length })) {
      const n = seg.text.split(/\s+/).filter(Boolean).length;
      const ws = perScene[i].slice(k, k + n);
      k += n;
      if (ws.length) segments.push({ scene: s.id, start: ws[0].start, end: ws.at(-1).end, emotion: seg.emotion, intensity: seg.intensity, text: seg.text });
    }
  });
  const prev = readJson(P.voice, { scenes: [] });
  const result = {
    provider: "importado",
    source: basename(file),
    alignmentLoss: fa.loss,
    durationInSeconds: total,
    narration: rel,
    scenes,
    segments,
    words: all.map((w) => ({ text: w.text, start: +w.start.toFixed(3), end: +w.end.toFixed(3) })),
    envelope: envelope(out, total),
  };
  // remove os áudios por cena da narração anterior (o importado é um arquivo só)
  for (const old of prev.scenes ?? []) {
    if (old.audio !== rel) for (const f of [old.audio, old.audio.replace(/\.mp3$/, ".json")]) rmSync(join(ROOT, "public", f), { force: true });
  }
  writeJson(P.voice, result);
  log(`Narração importada: ${total.toFixed(1)}s, ${all.length} palavras, ${scenes.length} cenas → ${out}`);
  log("Próximo passo: npm run studio -- build " + slug + " && npm run studio -- render " + slug);
  return result;
}
