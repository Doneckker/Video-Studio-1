import { useCurrentFrame, useVideoConfig } from "remotion";
import { enter, exitFactor } from "../lib/motion";
import type { Scene } from "../types";

export type SceneProps = { scene: Scene; durationInFrames: number };

/** Progresso de entrada (com atraso) multiplicado pela saída da cena. */
export const useSceneMotion = (durationInFrames: number) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const out = exitFactor(frame, durationInFrames);
  return {
    frame,
    fps,
    out,
    inAt: (delay = 0, soft = false) => enter(frame, fps, delay, soft) * out,
  };
};
