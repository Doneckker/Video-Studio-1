// Substitui a ElevenLabs nos testes (node --import): devolve um tom no lugar da voz e anota
// cada pedido em FALSA_LOG. Qualquer outro endereço é recusado: nenhum teste usa a internet.
import { execFileSync } from "node:child_process";
import { appendFileSync } from "node:fs";

globalThis.fetch = async (url, opt) => {
  if (!String(url).startsWith("https://api.elevenlabs.io/v1/text-to-speech/")) throw new Error(`rede proibida no teste: ${url}`);
  const { text } = JSON.parse(opt.body);
  appendFileSync(process.env.FALSA_LOG, JSON.stringify(text) + "\n");
  const chars = [...text];
  const step = 0.05;
  const audio = execFileSync("ffmpeg", ["-loglevel", "error", "-f", "lavfi", "-i", `sine=frequency=220:duration=${chars.length * step}`, "-f", "mp3", "-"]);
  return Response.json({
    audio_base64: audio.toString("base64"),
    alignment: {
      characters: chars,
      character_start_times_seconds: chars.map((_, i) => i * step),
      character_end_times_seconds: chars.map((_, i) => (i + 1) * step),
    },
  });
};
