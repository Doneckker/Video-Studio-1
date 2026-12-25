import { useMemo, type ReactNode } from "react";
import { interpolate } from "remotion";
import { FRAME_BANNER, FRAME_BANNER_PAD_X, FRAME_WINDOW } from "../config/layout";
import { COLORS, FONTS, TEXT_SHADOW, TYPE } from "../config/theme";
import { fitFontSize, fitParagraph } from "../lib/fit-text";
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

/**
 * Título na faixa vermelha do quadro: uma linha, com a fonte diminuindo até caber; se nem o
 * mínimo cabe, duas linhas equilibradas. Só um título enorme termina em reticências.
 */
const fitBanner = (text: string) => {
  const font = { fontFamily: FONTS.title, fontWeight: BANNER_WEIGHT, letterSpacing: BANNER_TRACKING, uppercase: true };
  const range = { maxWidth: BANNER_TEXT_WIDTH, minSize: TYPE.bannerMin };
  const one = fitFontSize(text, { ...font, ...range, maxSize: TYPE.banner });
  if (one.fits) return { size: one.size, lines: 1 };
  const two = fitParagraph(text, { ...font, ...range, lineHeight: 1, maxHeight: FRAME_BANNER.h, maxSize: Math.floor(FRAME_BANNER.h / 2) });
  return { size: two.size, lines: 2 };
};

export const FrameBanner: React.FC<{ text: string; progress: number }> = ({ text, progress }) => {
  const fontsReady = useChannelFontsReady();
  const fit = useMemo(() => (fontsReady ? fitBanner(text) : { size: TYPE.banner, lines: 1 }), [fontsReady, text]);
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
        whiteSpace: fit.lines === 1 ? "nowrap" : "normal",
        opacity: progress,
        transform: `scale(${0.85 + progress * 0.15})`,
      }}
    >
      <span
        style={
          fit.lines === 1
            ? undefined
            : {
                maxWidth: BANNER_TEXT_WIDTH,
                lineHeight: 1,
                textAlign: "center",
                textWrap: "balance",
                display: "-webkit-box",
                WebkitBoxOrient: "vertical",
                WebkitLineClamp: 2,
                overflow: "hidden",
              }
        }
      >
        {text}
      </span>
    </div>
  );
};
