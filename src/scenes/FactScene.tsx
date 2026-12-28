import { AbsoluteFill } from "remotion";
import { Plaque } from "../components/Plaque";
import { LAYOUTS } from "../config/layout";
import { COLORS, FONTS, GRADIENTS, TEXT_SHADOW, TYPE } from "../config/theme";
import { fitWords } from "../lib/text";
import type { SceneProps } from "./common";
import { useSceneMotion } from "./common";

/** Conta de 0 até o número (mantendo prefixos/sufixos como "R$", "mi", "%"). */
const countUp = (value: string, k: number) => {
  const m = value.match(/^(\D*?)(\d[\d.]*(?:,\d+)?)(.*)$/);
  if (!m) return value;
  const [, pre, num, post] = m;
  const decimals = num.includes(",") ? num.split(",")[1].length : 0;
  const n = parseFloat(num.replace(/\./g, "").replace(",", "."));
  if (!isFinite(n)) return value;
  const cur = n * Math.min(1, k);
  const txt = cur.toLocaleString("pt-BR", { minimumFractionDigits: decimals, maximumFractionDigits: decimals });
  return `${pre}${k >= 1 ? num : txt}${post}`;
};

export const FactScene: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt, frame, fps } = useSceneMotion(durationInFrames);
  const box = LAYOUTS.fact.content;
  const fact = scene.fact ?? { value: "", label: "" };
  const fontSize = fitWords(fact.value, box.w, { family: FONTS.title, weight: 900, size: TYPE.factValue });
  const p = inAt(2);
  const count = Math.min(1, frame / (fps * 1.1));
  return (
    <AbsoluteFill>
      {scene.title ? <Plaque text={scene.title} y={225} progress={inAt(0)} /> : null}
      <div
        style={{
          position: "absolute",
          left: box.x,
          top: box.y,
          width: box.w,
          height: box.h,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          textAlign: "center",
        }}
      >
        <div
          style={{
            position: "absolute",
            inset: 0,
            background: "radial-gradient(ellipse at center, rgba(255,120,30,0.28) 0%, rgba(0,0,0,0) 65%)",
            opacity: p,
          }}
        />
        <div
          style={{
            fontFamily: FONTS.title,
            fontWeight: 900,
            fontSize,
            lineHeight: 1,
            backgroundImage: GRADIENTS.fireText,
            WebkitBackgroundClip: "text",
            backgroundClip: "text",
            color: "transparent",
            filter: "drop-shadow(0 6px 0 rgba(0,0,0,0.9)) drop-shadow(0 0 30px rgba(255,110,30,0.6))",
            transform: `scale(${0.5 + p * 0.5})`,
            opacity: p,
          }}
        >
          {countUp(fact.value, count)}
        </div>
        <div
          style={{
            marginTop: 26,
            fontFamily: FONTS.body,
            fontWeight: 800,
            fontSize: TYPE.factLabel,
            color: COLORS.text,
            textShadow: TEXT_SHADOW.strong,
            maxWidth: 860,
            opacity: inAt(10),
            transform: `translateY(${(1 - inAt(10)) * 30}px)`,
          }}
        >
          {fact.label}
        </div>
      </div>
    </AbsoluteFill>
  );
};
