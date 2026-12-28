type Font = { family: string; weight: number; size: number; letterSpacing?: number };

let ctx: CanvasRenderingContext2D | null = null;

/** Largura do texto em pixels. Só vale com as fontes do canal já carregadas (ver useChannelFonts). */
const textWidth = (text: string, f: Font) => {
  ctx ??= document.createElement("canvas").getContext("2d");
  if (!ctx) return 0;
  ctx.font = `${f.weight} ${f.size}px "${f.family}"`;
  return ctx.measureText(text).width;
};

/**
 * Maior tamanho de letra, até `font.size`, em que o texto cabe em `maxWidth`.
 * Texto que já cabe mantém o tamanho do tema.
 */
export const fitSize = (text: string, maxWidth: number, font: Font) => {
  const width = textWidth(text, font);
  const room = maxWidth - (font.letterSpacing ?? 0) * text.length;
  return width <= room || width === 0 ? font.size : Math.floor((font.size * room) / width);
};

/** O mesmo, para texto que quebra linha: quem manda é a palavra mais larga. */
export const fitWords = (text: string, maxWidth: number, font: Font) =>
  Math.min(font.size, ...text.split(/\s+/).filter(Boolean).map((w) => fitSize(w, maxWidth, font)));

/** Linhas que o texto ocupa em `maxWidth`, quebrando entre palavras como o navegador. */
const lineCount = (text: string, maxWidth: number, font: Font) => {
  const width = (s: string) => textWidth(s, font) + (font.letterSpacing ?? 0) * s.length;
  let lines = 0;
  let line = "";
  for (const word of text.split(/\s+/).filter(Boolean)) {
    const next = line ? `${line} ${word}` : word;
    if (line && width(next) <= maxWidth) line = next;
    else {
      lines++;
      line = word;
    }
  }
  return lines;
};

/** Maior tamanho de letra, até `font.size`, em que o texto cabe em `maxLines` linhas de `maxWidth`. */
export const fitLines = (text: string, maxWidth: number, maxLines: number, font: Font) => {
  let size = fitWords(text, maxWidth, font);
  while (size > 1 && lineCount(text, maxWidth, { ...font, size }) > maxLines) size--;
  return size;
};