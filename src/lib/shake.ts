import type { CSSProperties } from "react";
import { MOTION } from "../config/theme";
import type { Scene } from "../types";

/** Tremor da tela no tempo `t` (s), somando os impactos das animações (`fx.hits`). */
export const shakeAt = (scenes: Scene[], t: number) => {
  let x = 0;
  let y = 0;
  let rot = 0;
  let k = 0;
  const { duration, amplitude, rotate } = MOTION.shake;
  for (const s of scenes) {
    for (const fx of s.fx ?? []) {
      for (const h of fx.hits ?? []) {
        const dt = t - (s.start + h.at);
        if (dt < 0 || dt > duration) continue;
        const e = (1 - dt / duration) ** 2 * h.strength;
        x += Math.sin(dt * 95) * amplitude * e;
        y += Math.cos(dt * 81) * amplitude * 0.8 * e;
        rot += Math.sin(dt * 63) * rotate * e;
        k = Math.max(k, e);
      }
    }
  }
  return { x, y, rot, zoom: 1 + MOTION.shake.zoom * k };
};

/** O tremor como estilo da camada que envolve toda a imagem. */
export const screenShake = (scenes: Scene[], t: number): CSSProperties => {
  const s = shakeAt(scenes, t);
  return { transform: `translate(${s.x}px, ${s.y}px) rotate(${s.rot}deg) scale(${s.zoom})` };
};
