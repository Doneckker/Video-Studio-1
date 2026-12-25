import { AbsoluteFill, Img } from "remotion";
import { COLORS, FONTS } from "../config/theme";
import { useChannelFonts } from "./FontLoader";

export type AnimationSheetProps = {
  title: string;
  /** Nome da animação e foto (data URL ou caminho servido). */
  items: { name: string; photo: string }[];
};

const COLUMNS = 6;
const PHOTO = { w: 270, h: 480 };
const GAP = 24;
const LABEL = 54;
const HEADER = 110;

export const sheetSize = (count: number) => {
  const columns = Math.max(1, Math.min(COLUMNS, count));
  return {
    width: GAP + columns * (PHOTO.w + GAP),
    height: HEADER + Math.max(1, Math.ceil(count / COLUMNS)) * (PHOTO.h + LABEL + GAP),
  };
};

/** Folha com a foto e o nome de cada animação (docs/animacoes, gerada por `npm run animacoes`). */
export const AnimationSheet: React.FC<AnimationSheetProps> = ({ title, items }) => {
  useChannelFonts();
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg, #1c110b 0%, #0c0705 100%)" }}>
      <div
        style={{
          height: HEADER,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontFamily: FONTS.title,
          fontWeight: 900,
          fontSize: 50,
          color: COLORS.gold,
        }}
      >
        {title}
      </div>
      <div style={{ display: "flex", flexWrap: "wrap", gap: GAP, padding: `0 ${GAP}px` }}>
        {items.map((it) => (
          <div key={it.name} style={{ width: PHOTO.w, height: PHOTO.h + LABEL }}>
            <Img src={it.photo} style={{ width: PHOTO.w, height: PHOTO.h, borderRadius: 10, display: "block" }} />
            <div
              style={{
                height: LABEL,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                fontFamily: FONTS.body,
                fontWeight: 800,
                fontSize: 27,
                whiteSpace: "nowrap",
                color: COLORS.text,
              }}
            >
              {it.name}
            </div>
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};
