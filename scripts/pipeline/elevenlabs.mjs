// Narração com a ElevenLabs (provedor padrão do canal).
//
// Configuração (nunca no código nem no GitHub):
// - ELEVENLABS_API_KEY: chave da API. Fica no .env (ignorado pelo git), criado por
//   `npx -y @elevenlabs/cli@latest onboard init`, ou nos segredos do ambiente. No ambiente
//   de nuvem do Claude Code a chave real é injetada pelo proxy em api.elevenlabs.io e o
//   .env guarda só o marcador "proxy-injected".
// - ELEVENLABS_VOICE_ID (opcional): padrão = voz oficial do Donecker (o1OFbwdvCgUIEgO4HfqF).
// - ELEVENLABS_MODEL (opcional): padrão = eleven_v4.
//
// Endpoint: POST /v1/text-to-speech/{voice_id}/with-timestamps, que devolve o áudio e
// o tempo de cada caractere (usado para legendas e animação da fala).
import { log } from "../lib/common.mjs";

/** Voz oficial do apresentador (substituiu a "Gyro - PT-BR", BOYge8jiiI3FDxFbbxQr, em dez/2026). */
export const ELEVENLABS_DEFAULT_VOICE = { id: "o1OFbwdvCgUIEgO4HfqF", name: "oficial do Donecker (o1OFbwdvCgUIEgO4HfqF)" };
export const ELEVENLABS_DEFAULT_MODEL = "eleven_v4";

/**
 * Recursos por modelo, verificados com chamadas reais (dez/2026):
 * - tags: interpreta audio tags ([excited], [whispers]...) sem falá-las. No v4 e no v3 a
 *   tag ocupa ~0,05 s no alinhamento; no multilingual_v2 ela é LIDA em voz alta.
 * - languageCode: aceita language_code (a especificação diz que o multilingual_v2 não aceita).
 * - context: aceita previous_text/next_text (continuidade entre cenas).
 * Em português, o v4 mostrou a maior variação entre emoções (tom, volume, sussurro real).
 * Modelos fora da tabela recebem texto puro, sem tags.
 */
export const ELEVENLABS_MODELS = {
  eleven_v4: { tags: true, languageCode: true, context: true },
  eleven_v3: { tags: true, languageCode: true, context: false },
  eleven_multilingual_v2: { tags: false, languageCode: false, context: true },
};

export function elevenConfig() {
  const model = process.env.ELEVENLABS_MODEL || ELEVENLABS_DEFAULT_MODEL;
  const voiceId = process.env.ELEVENLABS_VOICE_ID || ELEVENLABS_DEFAULT_VOICE.id;
  const features = ELEVENLABS_MODELS[model] ?? { tags: false, languageCode: true, context: false };
  return { model, voiceId, features, hasKey: Boolean(process.env.ELEVENLABS_API_KEY) };
}

const TIMEOUT_MS = 180000;

const HELP = {
  401: "chave sem permissão de Text to Speech ou inválida (a chave começa com sk_).",
  402: "o plano da conta não permite esta voz pela API (vozes da biblioteca exigem plano pago).",
  429: "limite de uso ou de créditos atingido.",
};

/**
 * Gera um trecho. Retorna { audio: Buffer, chars: [{ ch, start, end }] }.
 * `context` = { previous, next } (texto vizinho, só para continuidade da fala).
 */
export async function elevenSpeak(text, { context } = {}) {
  const cfg = elevenConfig();
  const key = process.env.ELEVENLABS_API_KEY;
  if (!key) {
    throw new Error(
      "ELEVENLABS_API_KEY não definida. Rode `npx -y @elevenlabs/cli@latest onboard init` e coloque a chave no .env, " +
        "ou use `--provider=edge`.",
    );
  }
  const body = { text, model_id: cfg.model };
  if (cfg.features.languageCode) body.language_code = "pt";
  if (cfg.features.context && context?.previous) body.previous_text = context.previous;
  if (cfg.features.context && context?.next) body.next_text = context.next;
  const url = `https://api.elevenlabs.io/v1/text-to-speech/${cfg.voiceId}/with-timestamps?output_format=mp3_44100_128`;
  let res;
  for (let attempt = 0; attempt < 3; attempt++) {
    try {
      res = await fetch(url, {
        method: "POST",
        headers: { "xi-api-key": key, "Content-Type": "application/json" },
        body: JSON.stringify(body),
        signal: AbortSignal.timeout(TIMEOUT_MS),
      });
    } catch (e) {
      if (e.name !== "TimeoutError") throw e;
      // sem nova tentativa: o trecho pode ter sido gerado e cobrado
      throw new Error(`A ElevenLabs não respondeu em ${TIMEOUT_MS / 60000} minutos. Confira os créditos no site antes de repetir.`, { cause: e });
    }
    if (res.status !== 429 && res.status < 500) break;
    log(`ElevenLabs HTTP ${res.status}; nova tentativa…`);
    await new Promise((r) => setTimeout(r, 3000 * (attempt + 1)));
  }
  if (!res.ok) {
    const detail = await res.text();
    throw new Error(`ElevenLabs HTTP ${res.status}${HELP[res.status] ? ` — ${HELP[res.status]}` : ""}\n${detail.slice(0, 400)}`);
  }
  const data = await res.json();
  const a = data.alignment ?? data.normalized_alignment;
  if (!a) throw new Error("ElevenLabs não devolveu o alinhamento de caracteres.");
  const chars = a.characters.map((ch, i) => ({ ch, start: a.character_start_times_seconds[i], end: a.character_end_times_seconds[i] }));
  return { audio: Buffer.from(data.audio_base64, "base64"), chars };
}

/** Palavras faladas a partir do alinhamento por caractere, sem audio tags e pausas "…". */
export function wordsFromChars(chars) {
  const words = [];
  let cur = null;
  let inTag = false;
  for (const { ch, start, end } of chars) {
    if (ch === "[") inTag = true;
    if (inTag) {
      if (ch === "]") inTag = false;
      if (cur) words.push(cur);
      cur = null;
      continue;
    }
    if (/\s/.test(ch)) {
      if (cur) words.push(cur);
      cur = null;
    } else if (!cur) cur = { text: ch, start, end };
    else {
      cur.text += ch;
      cur.end = end;
    }
  }
  if (cur) words.push(cur);
  return words.filter((w) => /[\p{L}\p{N}]/u.test(w.text));
}
