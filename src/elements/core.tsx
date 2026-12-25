import type { CSSProperties, ReactNode } from "react";
import { interpolate, spring } from "remotion";
import { MOTION } from "../config/theme";
import { VIDEO } from "../config/video";
import { clamp } from "../lib/motion";
import type { SceneElement } from "../types";

/** Quadros de saída de um elemento antes do seu `until`. */
export const ELEMENT_EXIT = 6;

/**
 * O que cada elemento animado recebe. Tempos em segundos; `sceneT` conta a partir do
 * início da cena, `t` a partir da entrada do elemento.
 */
export type ElementProps = {
  g: SceneElement;
  x: number;
  y: number;
  scale: number;
  sceneT: number;
  t: number;
  fps: number;
  /** Tempo visível (until − at). */
  life: number;
  /** 1 durante a vida do elemento, caindo a 0 nos quadros de saída. */
  out: number;
  /** Mola a partir de um instante da cena (s). */
  springAt: (sceneSec: number, config?: Parameters<typeof spring>[0]["config"]) => number;
  /** Instante interno `times[i]` (relativo à cena), com valor padrão. */
  timeOf: (i: number, fallback: number) => number;
};

export const makeElementProps = (
  g: SceneElement,
  sceneT: number,
  fps: number,
  sceneDuration: number,
  spot: { x: number; y: number; scale: number },
): ElementProps | null => {
  const until = Math.min(g.until ?? sceneDuration, sceneDuration);
  if (sceneT < g.at - 1e-6 || sceneT > until + 1e-6) return null;
  const exit = ELEMENT_EXIT / fps;
  return {
    g,
    x: g.x ?? spot.x,
    y: g.y ?? spot.y,
    scale: (g.scale ?? 1) * spot.scale,
    sceneT,
    t: sceneT - g.at,
    fps,
    life: until - g.at,
    out: interpolate(sceneT, [until - exit, until], [1, 0], clamp),
    springAt: (sec, config = MOTION.spring) => spring({ frame: Math.round((sceneT - sec) * fps), fps, config }),
    timeOf: (i, fallback) => g.times?.[i] ?? fallback,
  };
};

export const clamp01 = (v: number) => Math.max(0, Math.min(1, v));
/** Progresso linear 0..1 entre dois instantes. */
export const progress = (t: number, from: number, to: number) => clamp01((t - from) / Math.max(1e-6, to - from));
export const easeInQuad = (k: number) => k * k;
export const easeOutCubic = (k: number) => 1 - (1 - k) ** 3;
export const easeInOutCubic = (k: number) => (k < 0.5 ? 4 * k * k * k : 1 - (-2 * k + 2) ** 3 / 2);

/** Mola rápida e "seca" para batidas (carimbo, selo, ficha). */
export const SNAP = { damping: 11, stiffness: 260, mass: 0.6 } as const;
/** Mola com ricochete para explosões e entradas de impacto. */
export const BOUNCE = { damping: 8, stiffness: 170, mass: 0.7 } as const;

/** Posiciona o filho centrado em (x, y), com escala e rotação. */
export const At: React.FC<{
  x: number;
  y: number;
  scale?: number;
  rotate?: number;
  opacity?: number;
  style?: CSSProperties;
  children: ReactNode;
}> = ({ x, y, scale = 1, rotate = 0, opacity = 1, style, children }) => (
  <div
    style={{
      position: "absolute",
      left: x,
      top: y,
      width: 0,
      height: 0,
      opacity,
      transform: `scale(${scale}) rotate(${rotate}deg)`,
      ...style,
    }}
  >
    <div style={{ position: "absolute", left: 0, top: 0, transform: "translate(-50%, -50%)" }}>{children}</div>
  </div>
);

/** Largura livre (px do próprio objeto) para algo centrado em `x`, até as margens da tela. */
export const roomAt = (x: number, scale = 1) => (2 * Math.min(x, VIDEO.width - x) - 40) / scale;

/** Divide "linha 1 / linha 2" em linhas (para placas, balões e botões). */
export const lines = (text = "") =>
  text
    .split(/\s*\/\s*|\\n/)
    .map((l) => l.trim())
    .filter(Boolean);
