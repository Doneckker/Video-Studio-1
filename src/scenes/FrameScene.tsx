import { AbsoluteFill, interpolate } from "remotion";
import { MediaSequence } from "../components/MediaView";
import { FRAME_BANNER, FRAME_WINDOW } from "../config/layout";
import { COLORS, FONTS, TEXT_SHADOW, TYPE } from "../config/theme";
import type { SceneProps } from "./common";
import { useSceneMotion } from "./common";

/** Mídia exibida dentro do quadro oficial do cenário. */
export const FrameScene: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt } = useSceneMotion(durationInFrames);
  const reveal = inAt(2, true);
  const title = inAt(6);
  const w = FRAME_WINDOW;
  return (
    <AbsoluteFill>
      <div
        style={{
          position: "absolute",
          left: w.x,
          top: w.y,
          width: w.w,
          height: w.h,
          overflow: "hidden",
          borderRadius: 6,
          // abre como uma cortina a partir do centro
          clipPath: `inset(${interpolate(reveal, [0, 1], [50, 0])}% 0 ${interpolate(reveal, [0, 1], [50, 0])}% 0)`,
        }}
      >
        <MediaSequence items={scene.media ?? []} durationInFrames={durationInFrames} />
      </div>
      {scene.title ? (
        <div
          style={{
            position: "absolute",
            left: FRAME_BANNER.x,
            top: FRAME_BANNER.y,
            width: FRAME_BANNER.w,
            height: FRAME_BANNER.h,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            fontFamily: FONTS.title,
            fontWeight: 800,
            fontSize: TYPE.banner,
            color: COLORS.goldPale,
            textTransform: "uppercase",
            letterSpacing: 2,
            textShadow: TEXT_SHADOW.strong,
            whiteSpace: "nowrap",
            overflow: "hidden",
            opacity: title,
            transform: `scale(${0.85 + title * 0.15})`,
          }}
        >
          {scene.title}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
