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
