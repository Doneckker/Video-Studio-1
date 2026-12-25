import { interpolate, random } from "remotion";
import { FIRE } from "../config/layout";
import { clamp } from "../lib/motion";
import type { EffectProps } from "./types";

const COUNT = 46;

/** Faíscas fortes subindo da fogueira (além das brasas do cenário), a partir de `at`. */
export const Sparks: React.FC<EffectProps> = ({ fx, t }) => {
  const k = interpolate(t, [fx.at, fx.at + 0.5], [0, 1], clamp);
  if (k <= 0) return null;
  return (
    <>
      {new Array(COUNT).fill(0).map((_, i) => {
        const life = 1.4 + random(`sl-${i}`) * 1.6;
        const p = ((t - fx.at + random(`so-${i}`) * life) % life) / life;
        const x = FIRE.x + (random(`sx-${i}`) - 0.5) * 260 * (0.4 + p) + Math.sin(t * 3 + i) * 50 * p;
        const y = FIRE.y - 60 - p * (900 + random(`sh-${i}`) * 700);
        const size = 4 + random(`ss-${i}`) * 7;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: y,
              width: size,
              height: size * 2.6,
              borderRadius: "50%",
              background: "radial-gradient(ellipse, #fffbe0 0%, #ffb347 45%, rgba(255,90,20,0) 100%)",
              boxShadow: `0 0 ${size * 4}px rgba(255,140,40,0.95)`,
              opacity: Math.sin(Math.PI * p) * k,
              transform: `rotate(${Math.sin(t * 2 + i) * 20}deg)`,
            }}
          />
        );
      })}
    </>
  );
};
