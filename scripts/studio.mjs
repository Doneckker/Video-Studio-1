#!/usr/bin/env node
// Linha de produção do Além da Fogueira.
//
//   npm run studio -- new <slug>             cria productions/<slug>/roteiro.md
//   npm run studio -- plan <slug> [--force]  roteiro → plan.json (cenas, poses, layouts)
//   npm run studio -- research <slug> [--ai] notícias, imagens, créditos, checagem.md
//   npm run studio -- interpret <slug> [--ai] emoção de cada frase → interpretacao.md (sem áudio)
//   npm run studio -- voice <slug> [--ai] [--provider=edge] [--voice=ID] [--sem-emocao]
//                                    (padrão: ElevenLabs, voz o1OFbwdvCgUIEgO4HfqF, modelo eleven_v4)
//   npm run studio -- import-voice <slug> <audio.mp3>  narração gravada fora (ex.: site da ElevenLabs)
//   npm run studio -- build <slug> [--safe-zones]
//   npm run studio -- render <slug> [opções do remotion render]
//   npm run studio -- make <slug> [--ai]      todas as etapas em sequência
//   npm run studio -- status <slug>
//   npm run studio -- variedade [slug]       compara o roteiro com os 5 anteriores; sem slug, sugere o próximo
import { spawnSync } from "node:child_process";
import { existsSync, mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { ROOT, assertSlug, log, paths, readJson, withLock } from "./lib/common.mjs";
import { aiInterpret } from "./pipeline/ai-emotion.mjs";
import { buildProduction } from "./pipeline/build.mjs";
import { importVoice } from "./pipeline/import-voice.mjs";
import { planProduction } from "./pipeline/plan.mjs";
import { renderProduction } from "./pipeline/render.mjs";
import { researchProduction } from "./pipeline/research.mjs";
import { mostrarVariedade } from "./pipeline/variedade.mjs";
import { interpretProduction, staleScenes, voiceProduction } from "./pipeline/voice.mjs";

// Credenciais locais (ELEVENLABS_API_KEY...) ficam no .env, ignorado pelo git.
const envFile = join(ROOT, ".env");
if (existsSync(envFile)) process.loadEnvFile(envFile);

// Em redes com proxy (HTTPS_PROXY), o fetch do Node só o usa com NODE_USE_ENV_PROXY=1.
if ((process.env.HTTPS_PROXY || process.env.https_proxy) && !process.env.NODE_USE_ENV_PROXY) {
  const r = spawnSync(process.execPath, ["--no-warnings", ...process.argv.slice(1)], {
    stdio: "inherit",
    env: { ...process.env, NODE_USE_ENV_PROXY: "1" },
  });
  process.exit(r.status ?? 1);
}

const [cmd, slugArg, ...rest] = process.argv.slice(2);
const flags = Object.fromEntries(
  rest.filter((a) => a.startsWith("--")).map((a) => {
    const [k, v] = a.slice(2).split("=");
    return [k, v ?? true];
  }),
);

const TEMPLATE = `---
titulo: Título do vídeo
tema: assunto principal
pesquisa: termos para buscar notícias
voz: pt-BR-AntonioNeural
data: AAAA-MM-DD
comeco:
final:
estrutura:
---

<!-- Começo, final e estrutura: npm run studio -- variedade -->

[gancho: Frase de impacto]
[excited] Primeira frase forte, que prende a atenção em até três segundos.

[quadro: Contexto | imagem: nome do jogo ou produto]
Explique o que aconteceu. As imagens pesquisadas aparecem dentro do quadro.

[manchete]
Segundo o veículo tal, o fato aconteceu. A manchete real é buscada automaticamente.

[numero: 10 milhões | rotulo: o dado em destaque]
Um número importante, dito na narração.

[apresentador]
[curious] Comentário do apresentador. As tags de emoção ([curious], [serious], [surprised+]...)
mudam a interpretação da voz e não são faladas; sem tag, a emoção é escolhida pelo texto.

[pergunta: E você, o que acha?]
Encerramento. Só pedir comentário quando o final escolhido for "pergunta".
`;

const voiceOptions = () => ({ provider: flags.provider, voice: flags.voice, rate: flags.rate, flat: Boolean(flags["sem-emocao"]) });

/** Etapas que gravam arquivos da produção: uma de cada vez por produção. */
const WRITES = new Set(["plan", "research", "interpret", "voice", "import-voice", "build", "make"]);

async function main() {
  if (!cmd || cmd === "help") {
    console.log(readHelp());
    return;
  }
  if (cmd === "variedade") {
    if (!mostrarVariedade(join(ROOT, "productions"), slugArg && assertSlug(slugArg))) process.exitCode = 1;
    return;
  }
  const slug = assertSlug(slugArg);
  if (WRITES.has(cmd)) await withLock(slug, () => run(slug));
  else await run(slug);
}

/** Narração gravada fora (import-voice) é mantida pelo `make`: refazer gastaria créditos e apagaria a gravação. */
function keepsImportedVoice(P) {
  const voice = readJson(P.voice);
  if (voice?.provider !== "importado") return false;
  const stale = staleScenes(readJson(P.plan), voice);
  if (stale.length) throw new Error(`A narração importada não tem mais o texto de: ${stale.join(", ")}. Importe o novo áudio (import-voice) ou gere outro (voice).`);
  log("Narração importada mantida.");
  return true;
}

async function run(slug) {
  const P = paths(slug);
  switch (cmd) {
    case "new":
      if (existsSync(P.roteiro)) throw new Error(`Já existe: ${P.roteiro}`);
      mkdirSync(P.dir, { recursive: true });
      writeFileSync(P.roteiro, TEMPLATE.replace("AAAA-MM-DD", new Date().toISOString().slice(0, 16)));
      console.log(`Roteiro criado: ${P.roteiro}`);
      break;
    case "plan":
      planProduction(slug, { force: Boolean(flags.force) });
      break;
    case "research":
      await researchProduction(slug, { refresh: Boolean(flags.refresh), ai: Boolean(flags.ai) });
      break;
    case "interpret":
      if (flags.ai) await aiInterpret(slug);
      interpretProduction(slug);
      console.log(`Interpretação: ${P.dir}/interpretacao.md`);
      break;
    case "voice":
      if (flags.ai) await aiInterpret(slug);
      await voiceProduction(slug, voiceOptions());
      break;
    case "import-voice":
      await importVoice(slug, rest.find((a) => !a.startsWith("--")));
      break;
    case "build":
      buildProduction(slug, { safeZones: Boolean(flags["safe-zones"]) });
      break;
    case "render":
      renderProduction(slug, rest.filter((a) => !["--ai"].includes(a)));
      break;
    case "make":
      planProduction(slug, { force: Boolean(flags.force) });
      if (!flags["skip-research"]) await researchProduction(slug, { ai: Boolean(flags.ai) });
      if (!keepsImportedVoice(P)) {
        if (flags.ai) await aiInterpret(slug);
        await voiceProduction(slug, voiceOptions());
      }
      buildProduction(slug);
      if (!flags["no-render"]) renderProduction(slug);
      break;
    case "status": {
      const has = (f) => (existsSync(f) ? "✔" : "·");
      console.log(`${slug}\n ${has(P.roteiro)} roteiro.md\n ${has(P.plan)} plan.json\n ${has(P.research)} research.json / checagem.md\n ${has(P.voice)} voice.json\n ${has(P.video)} video.json`);
      const v = readJson(P.video);
      if (v) console.log(` duração: ${v.durationInSeconds.toFixed(1)}s, ${v.scenes.length} cenas`);
      break;
    }
    default:
      throw new Error(`Comando desconhecido: ${cmd}`);
  }
}

function readHelp() {
  return `Uso: npm run studio -- <comando> <slug>\nComandos: new, plan, research, interpret, voice, import-voice, build, render, make, status, variedade (veja docs/PRODUCAO.md)`;
}

if (!process.exitCode) main().catch((e) => {
  console.error(`✖ ${e.message}`);
  process.exit(1);
});
