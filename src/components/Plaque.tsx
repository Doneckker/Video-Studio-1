import { COLORS, FONTS, GRADIENTS, TEXT_SHADOW, TYPE } from "../config/theme";
import { fitLines } from "../lib/text";

const FONT = { family: FONTS.title, weight: 800, size: TYPE.plaque, letterSpacing: 2 };
const MAX_WIDTH = 900;
const PADDING_X = 38;

/**
 * Placa de título (cenário aberto): ferro escuro, borda dourada e texto em Cinzel.
 * No máximo duas linhas: com três, cobriria o conteúdo.
 */
export const Plaque: React.FC<{ text: string; y: number; progress: number }> = ({ text, y, progress }) => (
  <div
    style={{
      position: "absolute",
      top: y,
      left: 0,
      right: 0,
      display: "flex",
      justifyContent: "center",
      opacity: progress,
      transform: `translateY(${(1 - progress) * -40}px) scale(${0.9 + progress * 0.1})`,
    }}
  >
    <div style={{ padding: 4, borderRadius: 14, background: GRADIENTS.ironBorder, boxShadow: "0 0 30px rgba(255,110,30,0.4)" }}>
      <div
        style={{
          padding: `14px ${PADDING_X}px`,
          borderRadius: 11,
          background: `linear-gradient(180deg, ${COLORS.blood} 0%, #6e0b0f 100%)`,
          fontFamily: FONTS.title,
          fontWeight: FONT.weight,
          fontSize: fitLines(text.toUpperCase(), MAX_WIDTH - 2 * PADDING_X, 2, FONT),
          color: COLORS.goldPale,
          letterSpacing: FONT.letterSpacing,
          textTransform: "uppercase",
          textShadow: TEXT_SHADOW.strong,
          maxWidth: MAX_WIDTH,
          textAlign: "center",
        }}
      >
        {text}
      </div>
    </div>
  </div>
);
