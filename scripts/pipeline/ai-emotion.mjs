// Análise emocional do roteiro com o Claude (`interpret --ai` ou `voice --ai`).
// Credenciais: `ant auth login` ou a variável ANTHROPIC_API_KEY.
// Resultado: productions/<slug>/interpretacao.json, lido pela etapa voice. As tags
// escritas no roteiro continuam tendo prioridade sobre a análise.
import Anthropic from "@anthropic-ai/sdk";
import { join } from "node:path";
import { log, paths, readJson, warn, writeJson } from "../lib/common.mjs";
import { EMOTIONS, INTENSITY, scenePieces } from "./emotion.mjs";

const MODEL = process.env.STUDIO_AI_MODEL ?? "claude-opus-5-5";

const SYSTEM = `Você é o diretor de voz do canal "Além da Fogueira" (vídeos curtos de games e cultura pop em português do Brasil).
O narrador é Donecker, um aventureiro jovem, caloroso e enérgico que conta as novidades como quem conta uma história na fogueira.
Para cada trecho do roteiro, escolha a emoção da interpretação, pensando no contexto da narrativa (o que veio antes e o que vem depois), não só nas palavras do trecho.
Emoções possíveis: ${Object.entries(EMOTIONS).map(([k, e]) => `${k} (${e.label})`).join(", ")}.
Intensidades: ${Object.keys(INTENSITY).join(", ")}. Use "forte" raramente; prefira naturalidade a exagero.
Regras: varie as emoções conforme a história avança, mas sem mudanças bruscas sem motivo; notícias oficiais pedem serious ou confident; rumores pedem curious ou cautela; revelações pedem dramatic antes de entregar a informação; polêmicas pedem angry ou serious conforme o tom; o gancho inicial deve prender (excited, surprised ou curious).
Responda somente com um objeto JSON entre <json> e </json>:
{"labels": [{"id": "c01.1", "emotion": "excited", "intensity": "normal", "reason": "frase curta explicando"}]}`;

export async function aiInterpret(slug) {
  const P = paths(slug);
  const plan = readJson(P.plan);
  if (!plan) throw new Error("Rode a etapa plan primeiro.");
  const items = plan.scenes.flatMap((s) => scenePieces(s).map((text, i) => ({ id: `${s.id}.${i + 1}`, layout: s.layout, text })));
  const script = items.map((it) => `${it.id} [${it.layout}] ${it.text}`).join("\n");

  log(`Análise emocional com IA (${MODEL})…`);
  const client = new Anthropic();
  const stream = client.beta.messages.stream({
    model: MODEL,
    max_tokens: 16000,
    betas: ["server-side-fallback-2026-07-01"],
    fallbacks: "default",
    output_config: { effort: "medium" },
    system: SYSTEM,
    messages: [{ role: "user", content: `Título: ${plan.title}\nTema: ${plan.tema}\n\nTrechos:\n${script}` }],
  });
  const response = await stream.finalMessage();
  if (response.stop_reason === "refusal") {
    warn("O modelo recusou a análise; seguindo com a análise automática.");
    return null;
  }
  const text = response.content.filter((b) => b.type === "text").map((b) => b.text).join("\n");
  const m = text.match(/<json>([\s\S]*?)<\/json>/);
  let parsed;
  try {
    parsed = JSON.parse(m?.[1] ?? "");
  } catch {
    warn("Resposta da IA sem JSON válido; seguindo com a análise automática.");
    return null;
  }
  const byId = new Map(items.map((it) => [it.id, it]));
  const labels = (parsed.labels ?? [])
    .filter((l) => byId.has(l.id) && EMOTIONS[l.emotion])
    .map((l) => ({
      id: l.id,
      text: byId.get(l.id).text,
      emotion: l.emotion,
      intensity: INTENSITY[l.intensity] ? l.intensity : "normal",
      reason: l.reason ?? "",
    }));
  const out = { model: response.model ?? MODEL, createdAt: new Date().toISOString(), labels };
  writeJson(join(P.dir, "interpretacao.json"), out);
  log(`IA: ${labels.length}/${items.length} trechos interpretados.`);
  return out;
}
