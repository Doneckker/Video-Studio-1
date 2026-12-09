// Checagem de fatos opcional com o Claude + busca na web (`research --ai`).
// Credenciais: `ant auth login` ou a variável ANTHROPIC_API_KEY.
// Cada afirmação do roteiro recebe um status (confirmado, não confirmado,
// contraditório, rumor ou desatualizado) com as fontes consultadas.
import Anthropic from "@anthropic-ai/sdk";
import { formatDateBR, log, paths, readJson, warn, writeJson } from "../lib/common.mjs";
import { writeChecagem } from "./research.mjs";

const MODEL = process.env.STUDIO_AI_MODEL ?? "claude-opus-5-5";

const SYSTEM = `Você é o checador de fatos do canal "Além da Fogueira" (vídeos curtos em português do Brasil).
Recebe um roteiro e deve verificar, com a busca na web, cada afirmação factual: nomes, datas, números, declarações e lançamentos.
Priorize fontes oficiais (empresas, desenvolvedoras, comunicados) e veículos reconhecidos; confira a data de cada fonte e se a informação ainda é atual.
Não trate rumores ou vazamentos como fatos confirmados. Quando houver controvérsia, descreva os lados.
Responda ao final somente com um objeto JSON entre as tags <json> e </json>, no formato:
{"summary": "...", "claims": [{"scene": "c01", "claim": "...", "status": "confirmado|nao_confirmado|contraditorio|rumor|desatualizado", "note": "...", "suggestion": "texto corrigido, se necessário", "sources": [{"title": "...", "url": "...", "date": "AAAA-MM-DD"}]}]}`;

export async function aiFactCheck(slug) {
  const P = paths(slug);
  const plan = readJson(P.plan);
  const research = readJson(P.research, {});
  const client = new Anthropic();
  const today = formatDateBR(new Date());
  const script = plan.scenes.map((s) => `${s.id}: ${s.text}`).join("\n");
  const news = (research.news ?? []).slice(0, 10).map((n) => `- ${formatDateBR(n.date)} ${n.source}: ${n.title}`).join("\n");

  const messages = [
    {
      role: "user",
      content: `Data de hoje: ${today}.\nTema: ${plan.tema}\n\nRoteiro:\n${script}\n\nNotícias recentes já encontradas:\n${news || "(nenhuma)"}\n\nVerifique as afirmações.`,
    },
  ];

  log(`Checagem com IA (${MODEL}, busca na web)…`);
  let response;
  // pause_turn: a busca no servidor pode pausar o turno; reenviamos para continuar.
  for (let i = 0; i < 5; i++) {
    const stream = client.beta.messages.stream({
      model: MODEL,
      max_tokens: 32000,
      betas: ["server-side-fallback-2026-07-01"],
      fallbacks: "default",
      output_config: { effort: "high" },
      system: SYSTEM,
      tools: [{ type: "web_search_20260318", name: "web_search", max_uses: 12 }],
      messages,
    });
    response = await stream.finalMessage();
    if (response.stop_reason !== "pause_turn") break;
    messages.push({ role: "assistant", content: response.content });
  }

  if (response.stop_reason === "refusal") {
    warn(`O modelo recusou a checagem (${response.stop_details?.category ?? "sem categoria"}).`);
    return null;
  }
  const text = response.content.filter((b) => b.type === "text").map((b) => b.text).join("\n");
  const m = text.match(/<json>([\s\S]*?)<\/json>/);
  if (!m) {
    warn("Resposta da checagem sem JSON; texto salvo em research.json (aiCheckRaw).");
    research.aiCheckRaw = text;
    writeJson(P.research, research);
    return null;
  }
  const result = JSON.parse(m[1]);
  research.claims = result.claims ?? [];
  const label = { confirmado: "✅ confirmado", nao_confirmado: "❔ não confirmado", contraditorio: "⚠ contraditório", rumor: "🌫 rumor", desatualizado: "⌛ desatualizado" };
  research.aiCheck = [
    "## Checagem com IA",
    "",
    result.summary ?? "",
    "",
    ...research.claims.flatMap((c) => [
      `- **${c.scene}** ${label[c.status] ?? c.status} — ${c.claim}`,
      ...(c.note ? [`  - ${c.note}`] : []),
      ...(c.suggestion ? [`  - sugestão: ${c.suggestion}`] : []),
      ...(c.sources ?? []).map((s) => `  - fonte: ${s.title} (${s.date ?? "s/d"}) ${s.url}`),
    ]),
  ].join("\n");
  writeJson(P.research, research);
  writeChecagem(plan, research, P.checagem);
  const bad = research.claims.filter((c) => c.status !== "confirmado");
  if (bad.length) warn(`${bad.length} afirmação(ões) exigem atenção — veja checagem.md.`);
  return result;
}
