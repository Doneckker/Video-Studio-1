// Etapa 2 — pesquisa: notícias atuais, contexto e imagens para cada cena.
// - Notícias: Google Notícias (últimos 30 dias), com veículo e data.
// - Imagens: oficiais (Steam) → licença livre (Commons) → Openverse (uso comercial).
// - Registra fonte, autor, licença e endereço original de cada imagem.
// - Gera checagem.md: afirmações do roteiro (números, datas, nomes) ao lado das fontes,
//   para conferência antes de publicar. Com --ai, a checagem é feita pelo Claude com
//   busca na web (ver ai-check.mjs).
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { formatDateBR, httpGet, log, norm, paths, readJson, warn, writeJson } from "../lib/common.mjs";
import { imageSize } from "../lib/image-size.mjs";
import { fitFor } from "../lib/media-fit.mjs";
import { extractEntities } from "./plan.mjs";
import { searchImages, searchNews, wikiSummary } from "./sources.mjs";

const MAX_AGE_DAYS = 30;
const IMAGES_PER_SCENE = 2;

const overlapScore = (a, b) => {
  const A = new Set(norm(a).split(" ").filter((t) => t.length > 2));
  return norm(b).split(" ").filter((t) => A.has(t)).length;
};

async function download(item, destDir, baseName) {
  let got;
  try {
    got = await httpGet(item.url, { as: "buffer", tries: 2 });
  } catch (e) {
    if (!item.fallbackUrl) throw e;
    got = await httpGet(item.fallbackUrl, { as: "buffer", tries: 2 });
  }
  const { buffer, type } = got;
  const size = imageSize(buffer);
  if (!size) throw new Error(`formato não reconhecido (${type})`);
  if (size.width < 640) throw new Error(`imagem pequena demais (${size.width}px)`);
  const file = `${baseName}.${size.type}`;
  mkdirSync(destDir, { recursive: true });
  writeFileSync(join(destDir, file), buffer);
  return { file, ...size };
}

export async function researchProduction(slug, { refresh = false, ai = false } = {}) {
  const P = paths(slug);
  const plan = readJson(P.plan);
  if (!plan) throw new Error("Rode a etapa plan primeiro.");
  const research = refresh ? {} : readJson(P.research, {});
  const query = plan.pesquisa || plan.tema || plan.title;

  // 1) Notícias
  log(`Notícias: "${query}"`);
  try {
    research.news = await searchNews(query, { days: MAX_AGE_DAYS });
    research.newsQuery = query;
    research.searchedAt = new Date().toISOString();
    log(`  ${research.news.length} notícias encontradas.`);
  } catch (e) {
    warn(`Notícias indisponíveis: ${e.message}`);
    research.news ??= [];
  }

  // 2) Contexto enciclopédico para as entidades principais
  const entities = [...new Set(plan.scenes.flatMap((s) => extractEntities(s.text)))].slice(0, 4);
  research.context = [];
  for (const e of entities) {
    const w = await wikiSummary(e).catch(() => null);
    if (w) research.context.push({ term: e, ...w });
  }

  // 3) Manchetes para cenas "headline" sem dados
  for (const s of plan.scenes.filter((x) => x.layout === "headline")) {
    if (s.headline?.title) continue;
    const best = (research.news ?? [])
      // Se a narração cita um veículo ("segundo o Eurogamer"), a manchete vem dele.
      .map((n) => {
        const outlet = norm(n.source).split(" ")[0];
        const cited = outlet.length > 2 && norm(s.text).includes(outlet);
        return { n, score: overlapScore(s.text, n.title) + (cited ? 4 : 0) };
      })
      .sort((a, b) => b.score - a.score || b.n.date.localeCompare(a.n.date))[0];
    if (best && best.score >= 2) {
      s.headline = { title: best.n.title, source: best.n.source, date: formatDateBR(best.n.date), url: best.n.link };
      log(`  ${s.id}: manchete "${best.n.title}" (${best.n.source})`);
    } else {
      warn(`${s.id}: nenhuma manchete compatível; a cena vira cartão de mídia.`);
      s.layout = "showcase";
      s.imageQueries ??= extractEntities(s.text).slice(0, 2);
    }
  }

  // 4) Imagens
  research.images ??= [];
  // Chave de cada imagem: página de origem + arquivo (a Steam usa a mesma página para várias
  // capturas). As imagens já no plano são identificadas pelo registro da pesquisa.
  const keyOf = (x) => x.sourceUrl + x.url;
  const keyByFile = new Map(research.images.map((r) => [r.file, keyOf(r)]));
  const used = new Set(plan.scenes.flatMap((s) => (s.media ?? []).map((m) => keyByFile.get(m.src) ?? m.src)));
  const mediaDir = join(P.publicDir, "media");
  for (const s of plan.scenes) {
    if (!s.imageQueries?.length || (s.media?.length ?? 0) >= IMAGES_PER_SCENE) continue;
    for (const q of s.imageQueries) {
      if ((s.media?.length ?? 0) >= IMAGES_PER_SCENE) break;
      log(`Imagens para ${s.id}: "${q}"`);
      const results = await searchImages(q, { want: 4 });
      for (const item of results) {
        if ((s.media?.length ?? 0) >= IMAGES_PER_SCENE) break;
        if (used.has(keyOf(item))) continue;
        try {
          const n = (s.media?.length ?? 0) + 1;
          const got = await download(item, mediaDir, `${s.id}-${n}`);
          used.add(keyOf(item));
          const media = {
            src: `${P.publicRel}/media/${got.file}`,
            credit: item.credit,
            license: item.license,
            sourceUrl: item.sourceUrl,
            illustrative: s.illustrative ?? !item.official,
            fit: fitFor(got.width, got.height),
          };
          s.media = [...(s.media ?? []), media];
          research.images.push({ scene: s.id, query: q, file: media.src, width: got.width, height: got.height, ...item });
          log(`  + ${got.file} (${item.provider}, ${item.license})`);
        } catch (e) {
          warn(`  falha ao baixar ${item.url}: ${e.message}`);
        }
      }
    }
    if (!s.media?.length) warn(`${s.id}: sem imagem. Adicione uma em plan.json (media) ou ajuste "imagem:" no roteiro.`);
  }

  writeJson(P.plan, plan);
  writeJson(P.research, research);
  writeChecagem(plan, research, P.checagem);

  if (ai) {
    const { aiFactCheck } = await import("./ai-check.mjs");
    await aiFactCheck(slug);
  }
  return research;
}

/** Relatório de conferência de fatos (heurístico). */
function writeChecagem(plan, research, file) {
  const now = Date.now();
  const lines = [
    `# Checagem — ${plan.title}`,
    "",
    `Pesquisa: "${research.newsQuery ?? ""}" em ${formatDateBR(research.searchedAt ?? new Date())}.`,
    "Confira cada afirmação abaixo antes de publicar. Não apresentar rumores como fatos confirmados.",
    "",
    "## Afirmações do roteiro que precisam de fonte",
    "",
  ];
  const claimRe = /\d|\b(anunciou|confirmou|segundo|lançamento|lança|vendeu|demitiu|processo|rumor|vazou|oficial)\b/i;
  for (const s of plan.scenes) {
    // frases (sem quebrar números como "29.555" ou "2,5")
    const sentences = s.text.match(/(?:\d[.,]\d|[^.!?…])+[.!?…]?/g) ?? [];
    for (const sentence of sentences.filter((x) => claimRe.test(x))) {
      const related = (research.news ?? [])
        .map((n) => ({ n, score: overlapScore(sentence, n.title) }))
        .filter((x) => x.score >= 2)
        .sort((a, b) => b.score - a.score)
        .slice(0, 2);
      lines.push(`- [ ] **${s.id}** — ${sentence.trim()}`);
      for (const r of related) lines.push(`  - possível fonte: ${r.n.title} — *${r.n.source}*, ${formatDateBR(r.n.date)} (${r.n.link})`);
      if (!related.length) lines.push("  - ⚠ nenhuma notícia recente relacionada encontrada automaticamente");
    }
  }
  lines.push("", "## Notícias recentes encontradas", "");
  for (const n of research.news ?? []) {
    const age = (now - new Date(n.date).getTime()) / 864e5;
    lines.push(`- ${formatDateBR(n.date)} — **${n.source}**: ${n.title}${age > 14 ? " _(mais de 2 semanas)_" : ""}  \n  ${n.link}`);
  }
  if (research.context?.length) {
    lines.push("", "## Contexto (Wikipédia)", "");
    for (const c of research.context) lines.push(`- **${c.title}** (${c.lang}): ${c.extract.slice(0, 280)}… ${c.url}`);
  }
  // Apuração registrada no roteiro (comentários <!-- … -->), como pede o CLAUDE.md.
  const roteiro = plan.slug ? paths(plan.slug).roteiro : null;
  const notes = roteiro && existsSync(roteiro) ? [...readFileSync(roteiro, "utf8").matchAll(/<!--([\s\S]*?)-->/g)].map((m) => m[1].trim()) : [];
  if (notes.length) lines.push("", "## Apuração registrada no roteiro", "", ...notes.flatMap((n) => [n, ""]));
  if (research.aiCheck) lines.push("", research.aiCheck);
  writeFileSync(file, lines.join("\n") + "\n");
  log(`Checagem → ${file}`);
}

export { writeChecagem };
