import { useMemo } from "react";
import { useChannelFontsReady } from "../components/FontLoader";
import { FONTS } from "../config/theme";
import { fitFontSize } from "./fit-text";

type FitSizeOptions = { family?: string; weight?: number; tracking?: number; uppercase?: boolean };

/**
 * Tamanho de fonte para textos das animações: `maxSize` quando a linha mais larga de `rows` cabe em
 * `maxWidth`; senão, o maior que cabe (até 30% do original). Assim a mesma animação serve a qualquer texto.
 */
export const useFitSize = (
  rows: string | string[],
  maxSize: number,
  maxWidth: number,
  { family = FONTS.title, weight = 900, tracking = 0, uppercase = false }: FitSizeOptions = {},
): number => {
  const ready = useChannelFontsReady();
  const key = Array.isArray(rows) ? rows.join("\n") : rows;
  return useMemo(() => {
    if (!ready) return maxSize;
    const sizes = key.split("\n").map(
      (row) =>
        fitFontSize(row, {
          fontFamily: family,
          fontWeight: weight,
          letterSpacing: tracking,
          maxWidth,
          maxSize,
          minSize: maxSize * 0.3,
          uppercase,
        }).size,
    );
    return Math.min(maxSize, ...sizes);
  }, [ready, key, maxSize, maxWidth, family, weight, tracking, uppercase]);
};
