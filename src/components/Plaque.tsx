import { COLORS, FONTS, GRADIENTS, TEXT_SHADOW, TYPE } from "../config/theme";
import { useFitSize } from "../lib/use-fit-size";

type PlaqueProps = {
  text: string;
  y: number;
  progress: number;
  /** Título sempre em uma linha (a fonte diminui): para placas logo acima de um painel ou animação. */
  oneLine?: boolean;
};

/** Placa de título (cenário aberto): ferro escuro, borda dourada e texto em Cinzel. */
export const Plaque: React.FC<PlaqueProps> = ({ text, y, progress, oneLine = false }) => {
  const fit = useFitSize(text, TYPE.plaque, 824, { weight: 800, tracking: 2, uppercase: true });
  return (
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
            padding: "14px 38px",
            borderRadius: 11,
            background: `linear-gradient(180deg, ${COLORS.blood} 0%, #6e0b0f 100%)`,
            fontFamily: FONTS.title,
            fontWeight: 800,
            fontSize: oneLine ? fit : TYPE.plaque,
            color: COLORS.goldPale,
            letterSpacing: 2,
            textTransform: "uppercase",
            textShadow: TEXT_SHADOW.strong,
            maxWidth: 900,
            textAlign: "center",
            whiteSpace: oneLine ? "nowrap" : undefined,
          }}
        >
          {text}
        </div>
      </div>
    </div>
  );
};
