import type { Rect } from "../config/layout";
import type { Effect } from "../types";

/** Propriedades comuns das animações: o efeito, a área que ele ocupa e o tempo da cena. */
export type EffectProps = {
  fx: Effect;
  box: Rect;
  /** Quadro e tempo (s) relativos ao início da cena. */
  frame: number;
  t: number;
  fps: number;
  /** Duração da cena (s). */
  duration: number;
};
