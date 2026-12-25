import { AbsoluteFill } from "remotion";
import { FrameBanner, FrameWindow } from "../components/FrameParts";
import { MediaSequence } from "../components/MediaView";
import type { SceneProps } from "./common";
import { useSceneMotion } from "./common";

/** Mídia exibida dentro do quadro oficial do cenário. */
export const FrameScene: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt } = useSceneMotion(durationInFrames);
  return (
    <AbsoluteFill>
      <FrameWindow reveal={inAt(2, true)}>
        <MediaSequence items={scene.media ?? []} durationInFrames={durationInFrames} />
      </FrameWindow>
      {scene.title ? <FrameBanner text={scene.title} progress={inAt(6)} /> : null}
    </AbsoluteFill>
  );
};
