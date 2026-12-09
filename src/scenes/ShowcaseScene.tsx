import { AbsoluteFill } from "remotion";
import { MediaSequence } from "../components/MediaView";
import { Panel } from "../components/Panel";
import { Plaque } from "../components/Plaque";
import { LAYOUTS } from "../config/layout";
import type { SceneProps } from "./common";
import { useSceneMotion } from "./common";

/** Mídia em destaque num cartão flutuante sobre o cenário aberto. */
export const ShowcaseScene: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt, frame, fps } = useSceneMotion(durationInFrames);
  const box = LAYOUTS.showcase.content;
  const p = inAt(0);
  const float = Math.sin((frame / fps) * 1.3) * 6;
  const top = scene.title ? box.y + 70 : box.y;
  const h = scene.title ? box.h - 70 : box.h;
  return (
    <AbsoluteFill>
      <Panel
        style={{
          left: box.x,
          top: top + float,
          width: box.w,
          height: h,
          opacity: p,
          transform: `perspective(1600px) rotateY(${(1 - p) * -28}deg) rotate(${(1 - p) * 4 - 0.6}deg) scale(${0.8 + p * 0.2})`,
        }}
      >
        <MediaSequence items={scene.media ?? []} durationInFrames={durationInFrames} />
      </Panel>
      {scene.title ? <Plaque text={scene.title} y={225} progress={inAt(5)} /> : null}
    </AbsoluteFill>
  );
};
