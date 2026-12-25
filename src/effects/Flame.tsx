import { flicker } from "../lib/motion";

/** Língua de fogo (gradiente desfocado) com base em (x, y); tremula com o tempo. */
export const Flame: React.FC<{ x: number; y: number; size: number; t: number; seed: number; opacity?: number }> = ({
  x,
  y,
  size,
  t,
  seed,
  opacity = 1,
}) => {
  const h = size * (0.75 + flicker(t * 1.6, seed) * 0.6);
  const w = size * 0.55;
  return (
    <div
      style={{
        position: "absolute",
        left: x - w / 2,
        top: y - h,
        width: w,
        height: h,
        borderRadius: "50% 50% 45% 45% / 70% 70% 30% 30%",
        background:
          "radial-gradient(ellipse 50% 60% at 50% 78%, rgba(255,250,210,0.95) 0%, rgba(255,190,70,0.9) 28%, rgba(255,110,25,0.7) 55%, rgba(200,30,10,0) 100%)",
        filter: "blur(5px)",
        mixBlendMode: "screen",
        opacity,
        transform: `skewX(${Math.sin(t * 5 + seed) * 8}deg)`,
        transformOrigin: "50% 100%",
      }}
    />
  );
};
