import { AbsoluteFill, interpolate } from "remotion";
import { MediaSequence } from "../components/MediaView";
import { FRAME_BANNER, FRAME_WINDOW } from "../config/layout";
import { COLORS, FONTS, TEXT_SHADOW, TITLE_CHAR_EM, TYPE } from "../config/theme";
import type { SceneProps } from "./common";
import { useSceneMotion } from "./common";

const BANNER_LETTER_SPACING = 2;
const BANNER_PADDING = 24;

/**
 * Título da faixa: uma linha no tamanho padrão; se não couber, duas linhas equilibradas,
 * com a fonte reduzida só o necessário para caber na faixa (nada é cortado).
 */
function bannerType(text: string) {
  const width = FRAME_BANNER.w - BANNER_PADDING;
  const charWidth = (size: number) => size * TITLE_CHAR_EM + BANNER_LETTER_SPACING;
  if (text.length * charWidth(TYPE.banner) <= width) return { fontSize: TYPE.banner, twoLines: false };
  // folga para a quebra cair entre palavras
  const perLine = Math.ceil(text.length / 2) + 3;
  const byWidth = (width / perLine - BANNER_LETTER_SPACING) / TITLE_CHAR_EM;
  const byHeight = FRAME_BANNER.h / 2;
  return { fontSize: Math.floor(Math.min(TYPE.banner, byWidth, byHeight)), twoLines: true };
}

/** Mídia exibida dentro do quadro oficial do cenário. */
export const FrameScene: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt } = useSceneMotion(durationInFrames);
  const reveal = inAt(2, true);
  const title = inAt(6);
  const w = FRAME_WINDOW;
  const banner = bannerType(scene.title ?? "");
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
            fontSize: banner.fontSize,
            lineHeight: 1,
            textAlign: "center",
            textWrap: "balance",
            color: COLORS.goldPale,
            textTransform: "uppercase",
            letterSpacing: BANNER_LETTER_SPACING,
            textShadow: TEXT_SHADOW.strong,
            whiteSpace: banner.twoLines ? "normal" : "nowrap",
            padding: `0 ${BANNER_PADDING / 2}px`,
            boxSizing: "border-box",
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
