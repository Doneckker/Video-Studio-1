import type { CSSProperties } from "react";
import { MOTION } from "../config/theme";
import type { Scene, Shake } from "../types";

type Offset = { x: number; y: number; rot: number; zoom: number };

/** Impactos das animações (`fx.hits`, força 0..1). */
const fromHits = (scenes: Scene[], t: number): Offset => {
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
  return { x, y, rot, zoom: MOTION.shake.zoom * k };
};

/** Tremores dos elementos e de `{tremor}` (`shakes`, força em pixels). */
const fromShakes = (shakes: Shake[], t: number): Offset => {
  let x = 0;
  let y = 0;
  let rot = 0;
  let amp = 0;
  for (const s of shakes) {
    const k = (t - s.at) / s.duration;
    if (k < 0 || k > 1) continue;
    const a = s.strength * (1 - k) ** 2;
    x += a * Math.sin(t * 97 + s.at * 3);
    y += a * Math.cos(t * 83 + s.at * 5);
    rot += a * 0.035 * Math.sin(t * 71);
    amp = Math.max(amp, a);
  }
  return { x, y, rot, zoom: (amp * 2.4) / 1080 };
};

/** Tremor de tela no tempo `t` (s): estilo da camada que envolve toda a imagem. */
export const screenShake = (scenes: Scene[], shakes: Shake[] | undefined, t: number): CSSProperties | undefined => {
  const a = fromHits(scenes, t);
  const b = fromShakes(shakes ?? [], t);
  const zoom = 1 + Math.max(a.zoom, b.zoom);
  if (zoom === 1) return undefined;
  return { transform: `translate(${a.x + b.x}px, ${a.y + b.y}px) rotate(${a.rot + b.rot}deg) scale(${zoom})` };
};
