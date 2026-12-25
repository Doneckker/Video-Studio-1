// Ajuste de texto de uma linha a uma largura, medido com as fontes do canal já carregadas.

export type FitTextOptions = {
  fontFamily: string;
  fontWeight: number;
  /** Espaçamento entre letras em px (igual ao `letterSpacing` do estilo). */
  letterSpacing: number;
  maxWidth: number;
  maxSize: number;
  minSize: number;
  uppercase?: boolean;
};

const REFERENCE_SIZE = 100;
let context: CanvasRenderingContext2D | null = null;

/**
 * Maior tamanho de fonte, entre minSize e maxSize, em que o texto cabe em maxWidth.
 * `fits` é false quando nem minSize cabe (o texto precisa ser cortado).
 */
export const fitFontSize = (text: string, o: FitTextOptions): { size: number; fits: boolean } => {
  const unmeasured = { size: o.maxSize, fits: true };
  if (typeof document === "undefined") return unmeasured;
  context ??= document.createElement("canvas").getContext("2d");
  if (!context) return unmeasured;
  const shown = o.uppercase ? text.toUpperCase() : text;
  context.font = `${o.fontWeight} ${REFERENCE_SIZE}px "${o.fontFamily}"`;
  const widthPerPx = context.measureText(shown).width / REFERENCE_SIZE;
  if (widthPerPx <= 0) return unmeasured;
  const tracking = o.letterSpacing * [...shown].length;
  const size = Math.floor(((o.maxWidth - tracking) / widthPerPx) * 2) / 2;
  return { size: Math.max(o.minSize, Math.min(o.maxSize, size)), fits: size >= o.minSize };
};

export type FitParagraphOptions = {
  fontFamily: string;
  fontWeight: number;
  italic?: boolean;
  /** Espaçamento entre letras em px (igual ao `letterSpacing` do estilo). */
  letterSpacing?: number;
  uppercase?: boolean;
  /** Altura da linha em múltiplos do tamanho da fonte. */
  lineHeight: number;
  maxWidth: number;
  maxHeight: number;
  maxSize: number;
  minSize: number;
};

/** Linhas ocupadas pelo texto em maxWidth, quebrando entre palavras. */
const countLines = (words: string[], maxWidth: number, tracking = 0) => {
  if (!context) return 1;
  const space = context.measureText(" ").width + tracking;
  let lines = 1;
  let width = 0;
  for (const word of words) {
    const w = context.measureText(word).width + tracking * [...word].length;
    if (width > 0 && width + space + w > maxWidth) {
      lines++;
      width = w;
    } else {
      width += (width > 0 ? space : 0) + w;
    }
  }
  return lines;
};

/**
 * Maior tamanho de fonte, entre minSize e maxSize, em que o parágrafo cabe em
 * maxWidth × maxHeight. `fits` é false quando nem minSize cabe.
 */
export const fitParagraph = (text: string, o: FitParagraphOptions): { size: number; fits: boolean } => {
  const unmeasured = { size: o.maxSize, fits: true };
  if (typeof document === "undefined") return unmeasured;
  context ??= document.createElement("canvas").getContext("2d");
  if (!context) return unmeasured;
  const words = (o.uppercase ? text.toUpperCase() : text).split(/\s+/).filter(Boolean);
  // margem para diferenças de arredondamento entre o canvas e o layout do navegador
  const width = o.maxWidth * 0.97;
  for (let size = o.maxSize; size >= o.minSize; size--) {
    context.font = `${o.italic ? "italic " : ""}${o.fontWeight} ${size}px "${o.fontFamily}"`;
    if (countLines(words, width, o.letterSpacing) * size * o.lineHeight <= o.maxHeight) return { size, fits: true };
  }
  return { size: o.minSize, fits: false };
};
