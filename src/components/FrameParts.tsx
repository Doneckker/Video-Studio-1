import { useMemo, type ReactNode } from "react";
import { interpolate } from "remotion";
import { FRAME_BANNER, FRAME_BANNER_PAD_X, FRAME_WINDOW } from "../config/layout";
import { COLORS, FONTS, TEXT_SHADOW, TYPE } from "../config/theme";
import { fitFontSize } from "../lib/fit-text";
import { useChannelFontsReady } from "./FontLoader";

const BANNER_WEIGHT = 800;
const BANNER_TRACKING = 2;
const BANNER_TEXT_WIDTH = FRAME_BANNER.w - 2 * FRAME_BANNER_PAD_X;

/** Janela interna do quadro oficial; abre como uma cortina a partir do centro. */
export const FrameWindow: React.FC<{ reveal: number; children: ReactNode }> = ({ reveal, children }) => {
  const w = FRAME_WINDOW;
  const inset = interpolate(reveal, [0, 1], [50, 0]);
  return (
    <div
      style={{
        position: "absolute",
        left: w.x,
        top: w.y,
        width: w.w,
        height: w.h,
        overflow: "hidden",
        borderRadius: 6,
        clipPath: `inset(${inset}% 0 ${inset}% 0)`,
      }}
    >
      {children}
    </div>
  );
};

/** Título na faixa vermelha do quadro: a fonte diminui até caber; abaixo do mínimo, reticências. */
export const FrameBanner: React.FC<{ text: string; progress: number }> = ({ text, progress }) => {
  const fontsReady = useChannelFontsReady();
  const fit = useMemo(
    () =>
      fontsReady
        ? fitFontSize(text, {
            fontFamily: FONTS.title,
            fontWeight: BANNER_WEIGHT,
            letterSpacing: BANNER_TRACKING,
            maxWidth: BANNER_TEXT_WIDTH,
            maxSize: TYPE.banner,
            minSize: TYPE.bannerMin,
            uppercase: true,
          })
        : { size: TYPE.banner, fits: true },
    [fontsReady, text],
  );
  return (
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
        fontSize: fit.size,
        color: COLORS.goldPale,
        textTransform: "uppercase",
        letterSpacing: BANNER_TRACKING,
        textShadow: TEXT_SHADOW.strong,
        whiteSpace: "nowrap",
        opacity: progress,
        transform: `scale(${0.85 + progress * 0.15})`,
      }}
    >
      <span style={fit.fits ? undefined : { maxWidth: BANNER_TEXT_WIDTH, overflow: "hidden", textOverflow: "ellipsis" }}>
        {text}
      </span>
    </div>
  );
};
