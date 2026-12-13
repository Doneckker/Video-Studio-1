import { useMemo } from "react";
import { AbsoluteFill, interpolate } from "remotion";
import { useChannelFontsReady } from "../components/FontLoader";
import { MediaSequence } from "../components/MediaView";
import { FRAME_BANNER, FRAME_BANNER_PAD_X, FRAME_WINDOW } from "../config/layout";
import { COLORS, FONTS, TEXT_SHADOW, TYPE } from "../config/theme";
import { fitFontSize } from "../lib/fit-text";
import type { SceneProps } from "./common";
import { useSceneMotion } from "./common";

const BANNER_WEIGHT = 800;
const BANNER_TRACKING = 2;
const BANNER_TEXT_WIDTH = FRAME_BANNER.w - 2 * FRAME_BANNER_PAD_X;

/** Mídia exibida dentro do quadro oficial do cenário. */
export const FrameScene: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt } = useSceneMotion(durationInFrames);
  const reveal = inAt(2, true);
  const title = inAt(6);
  const w = FRAME_WINDOW;
  const fontsReady = useChannelFontsReady();
  // Título longo: a fonte diminui até caber na faixa; abaixo do mínimo, termina em reticências.
  const banner = useMemo(
    () =>
      fontsReady && scene.title
        ? fitFontSize(scene.title, {
            fontFamily: FONTS.title,
            fontWeight: BANNER_WEIGHT,
            letterSpacing: BANNER_TRACKING,
            maxWidth: BANNER_TEXT_WIDTH,
            maxSize: TYPE.banner,
            minSize: TYPE.bannerMin,
            uppercase: true,
          })
        : { size: TYPE.banner, fits: true },
    [fontsReady, scene.title],
  );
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
            fontWeight: BANNER_WEIGHT,
            fontSize: banner.size,
            color: COLORS.goldPale,
            textTransform: "uppercase",
            letterSpacing: BANNER_TRACKING,
            textShadow: TEXT_SHADOW.strong,
            whiteSpace: "nowrap",
            opacity: title,
            transform: `scale(${0.85 + title * 0.15})`,
          }}
        >
          <span style={banner.fits ? undefined : { maxWidth: BANNER_TEXT_WIDTH, overflow: "hidden", textOverflow: "ellipsis" }}>
            {scene.title}
          </span>
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
