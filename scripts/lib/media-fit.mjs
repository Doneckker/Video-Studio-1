// Enquadramento das imagens no quadro: "cover" preenche e corta as sobras; "contain" mostra a
// imagem inteira sobre um fundo desfocado dela mesma (ver src/components/MediaView.tsx).
import { existsSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { ROOT } from "./common.mjs";
import { imageSize } from "./image-size.mjs";

/** Proporção da área interna do quadro (FRAME_WINDOW em src/config/layout.ts: 824×474). */
export const FRAME_ASPECT = 824 / 474;
/**
 * Fração mínima da imagem que o "cover" pode manter. Abaixo disso a imagem entra inteira:
 * retratos com proporção abaixo de ~1,2 e panorâmicas ou logos acima de ~2,5.
 */
export const COVER_MIN_KEEP = 0.7;

/** "cover" ou "contain" para uma imagem de largura × altura. */
export function fitFor(width, height) {
  if (!width || !height) return "cover";
  const aspect = width / height;
  const kept = aspect > FRAME_ASPECT ? FRAME_ASPECT / aspect : aspect / FRAME_ASPECT;
  return kept >= COVER_MIN_KEEP ? "cover" : "contain";
}

/** Enquadramento de uma mídia do plano que não tem `fit` (ex.: `midia:` no roteiro). */
export function fitForMedia(item) {
  if (item.fit || item.kind === "video" || !item.src) return item.fit;
  const file = join(ROOT, "public", item.src);
  if (!existsSync(file)) return undefined;
  const size = imageSize(readFileSync(file));
  return size ? fitFor(size.width, size.height) : undefined;
}
