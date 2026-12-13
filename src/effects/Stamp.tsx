import { Easing, interpolate, spring } from "remotion";
import { COLORS, FONTS, TYPE } from "../config/theme";
import { clamp } from "../lib/motion";
import type { EffectProps } from "./types";

/** Divide um texto curto em duas linhas de tamanho parecido. */
export const twoLines = (text: string) => {
  const words = text.split(/\s+/).filter(Boolean);
  if (words.length < 2) return [text];
  let best = 1;
  let diff = Infinity;
  for (let i = 1; i < words.length; i++) {
    const d = Math.abs(words.slice(0, i).join(" ").length - words.slice(i).join(" ").length);
    if (d < diff) {
      diff = d;
      best = i;
    }
  }
  return [words.slice(0, best).join(" "), words.slice(best).join(" ")];
};

/** Textura de tinta gasta (ruído), usada como máscara do carimbo. */
export const INK_MASK =
  "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.55' numOctaves='3' seed='7'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 2.45'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>\")";

/** Carimbo vermelho que bate na tela em `at` (a tela treme no impacto). */
export const Stamp: React.FC<EffectProps> = ({ fx, box, t, frame, fps }) => {
  const fall = 0.14;
  if (t < fx.at - fall) return null;
  const k = interpolate(t, [fx.at - fall, fx.at], [0, 1], { ...clamp, easing: Easing.in(Easing.quad) });
  const hitF = Math.round(fx.at * fps);
  const settle = frame >= hitF ? spring({ frame: frame - hitF, fps, config: { damping: 10, stiffness: 300 } }) : 0;
  const scale = frame >= hitF ? interpolate(settle, [0, 1], [0.94, 1]) : interpolate(k, [0, 1], [2.4, 1]);
  const flash = frame >= hitF ? interpolate(frame - hitF, [0, 10], [1, 0], clamp) : 0;
  const lines = twoLines(fx.text ?? "");
  return (
    <div
      style={{
        position: "absolute",
        left: box.x,
        top: box.y + box.h * 0.2,
        width: box.w,
        height: box.h * 0.42,
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
      }}
    >
      <div
        style={{
          position: "absolute",
          inset: -80,
          background: "radial-gradient(ellipse at center, rgba(212,42,30,0.55) 0%, rgba(0,0,0,0) 65%)",
          opacity: flash,
        }}
      />
      <div
        style={{
          transform: `rotate(-9deg) scale(${scale})`,
          opacity: Math.min(1, k * 1.6),
          padding: 10,
          border: `9px solid ${COLORS.crimson}`,
          borderRadius: 18,
          background: "rgba(16,3,3,0.82)",
          boxShadow: "0 0 40px rgba(0,0,0,0.6)",
          WebkitMaskImage: INK_MASK,
          maskImage: INK_MASK,
        }}
      >
        <div
          style={{
            border: `4px solid ${COLORS.crimson}`,
            borderRadius: 10,
            padding: "14px 40px",
            fontFamily: FONTS.title,
            fontWeight: 900,
            fontSize: TYPE.stamp,
            lineHeight: 1.02,
            letterSpacing: 5,
            textAlign: "center",
            color: "#ff3b2a",
            textShadow: "0 0 18px rgba(212,42,30,0.55), 0 3px 0 rgba(0,0,0,0.8)",
          }}
        >
          {lines.map((l, i) => (
            <div key={i}>{l}</div>
          ))}
        </div>
      </div>
    </div>
  );
};
