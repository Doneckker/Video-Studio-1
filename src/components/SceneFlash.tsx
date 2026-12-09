import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { clamp } from "../lib/motion";
import type { Scene } from "../types";

/** Clarão de brasa curto em cada corte de cena. */
export const SceneFlash: React.FC<{ scenes: Scene[] }> = ({ scenes }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  let opacity = 0;
  for (let i = 1; i < scenes.length; i++) {
    const f = Math.round(scenes[i].start * fps);
    if (frame >= f - 3 && frame <= f + 9) {
      opacity = interpolate(frame, [f - 3, f, f + 9], [0, 0.32, 0], clamp);
    }
  }
  if (!opacity) return null;
  return (
    <AbsoluteFill
      style={{
        opacity,
        mixBlendMode: "screen",
        background: "radial-gradient(ellipse at 50% 70%, rgba(255,170,70,0.9) 0%, rgba(255,90,20,0.4) 40%, rgba(0,0,0,0) 80%)",
      }}
    />
  );
};
