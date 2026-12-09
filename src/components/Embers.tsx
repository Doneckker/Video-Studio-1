import { AbsoluteFill, random, useCurrentFrame, useVideoConfig } from "remotion";
import { FIRE } from "../config/layout";

const COUNT = 34;

/** Brasas subindo da fogueira (determinísticas, discretas). */
export const Embers: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;

  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {new Array(COUNT).fill(0).map((_, i) => {
        const life = 3.5 + random(`life-${i}`) * 4;
        const offset = random(`off-${i}`) * life;
        const p = ((t + offset) % life) / life; // 0..1 ao longo da vida
        const spread = (random(`x-${i}`) - 0.5) * 360;
        const drift = Math.sin((t + i) * (0.8 + random(`w-${i}`))) * 40 * p;
        const x = FIRE.x + spread * (0.3 + p) + drift;
        const y = FIRE.y - 40 - p * (700 + random(`h-${i}`) * 700);
        const size = 3 + random(`s-${i}`) * 5;
        const opacity = Math.sin(Math.PI * p) * (0.5 + random(`o-${i}`) * 0.5);
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: y,
              width: size,
              height: size,
              borderRadius: "50%",
              background: "radial-gradient(circle, #fff3c4 0%, #ffae42 45%, rgba(255,90,20,0) 100%)",
              boxShadow: `0 0 ${size * 3}px rgba(255,130,40,0.9)`,
              opacity,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};
