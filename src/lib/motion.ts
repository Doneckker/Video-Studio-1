import type { CSSProperties } from "react";
import { interpolate, spring } from "remotion";
import { FIRE } from "../config/layout";
import { MOTION } from "../config/theme";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

/** Progresso 0..1 de entrada (mola) a partir de `delay` quadros. */
export const enter = (frame: number, fps: number, delay = 0, soft = false) =>
  spring({ frame: frame - delay, fps, config: soft ? MOTION.springSoft : MOTION.spring });

/** 1 durante a cena, caindo a 0 nos últimos quadros (saída). */
export const exitFactor = (frame: number, durationInFrames: number, frames: number = MOTION.exitFrames) =>
  interpolate(frame, [durationInFrames - frames, durationInFrames], [1, 0], clamp);

/** Cintilação de fogo determinística (soma de senos incomensuráveis). */
export const flicker = (t: number, seed = 0) =>
  0.5 +
  0.22 * Math.sin(t * 7.3 + seed) +
  0.15 * Math.sin(t * 13.1 + seed * 2.1) +
  0.08 * Math.sin(t * 23.7 + seed * 0.7) +
  0.05 * Math.sin(t * 41.9 + seed * 3.3);

/** Progresso 0..1 de `t` entre `a` e `b` (seguro para intervalos vazios ou infinitos). */
export const ramp = (t: number, a: number, b: number, easing: (x: number) => number = (x) => x) => {
  if (!Number.isFinite(a) || t <= a) return 0;
  if (!Number.isFinite(b) || b <= a) return t >= a ? 1 : 0;
  return easing(Math.min(1, (t - a) / (b - a)));
};

export { clamp };

/**
 * Zoom lento do cenário ao longo do vídeo (quadro global). O conteúdo das cenas usa o mesmo
 * movimento para continuar alinhado ao quadro e à faixa do cenário.
 */
export const sceneryCamera = (frame: number, durationInFrames: number): CSSProperties => ({
  transform: `scale(${1 + MOTION.sceneryZoom * interpolate(frame, [0, durationInFrames], [0, 1], clamp)})`,
  transformOrigin: `${FIRE.x}px ${FIRE.y - 300}px`,
});
