import { useMemo } from "react";
import { Easing, interpolate } from "remotion";
import { useChannelFontsReady } from "../components/FontLoader";
import { COLORS, FONTS } from "../config/theme";
import { fitParagraph } from "../lib/fit-text";
import { clamp } from "../lib/motion";
import type { EffectProps } from "./types";

const Roller: React.FC<{ x: number; y: number; w: number }> = ({ x, y, w }) => (
  <>
    <div
      style={{
        position: "absolute",
        left: x - 30,
        top: y - 18,
        width: w + 60,
        height: 36,
        borderRadius: 18,
        background: "linear-gradient(180deg, #a0703c 0%, #5a3418 55%, #2a170b 100%)",
        boxShadow: "0 8px 16px rgba(0,0,0,0.7)",
      }}
    />
    {[x - 46, x + w + 14].map((kx) => (
      <div key={kx} style={{ position: "absolute", left: kx, top: y - 22, width: 32, height: 44, borderRadius: 12, background: `radial-gradient(circle at 35% 30%, ${COLORS.goldPale}, #8a5a20)` }} />
    ))}
  </>
);

/**
 * Pergaminho desenrolando de cima para baixo e descendo devagar, com a citação
 * da cena (`scene.quote`, passada em `text`/`label` pela camada de animações) e a origem em `label`.
 */
export const Scroll: React.FC<EffectProps & { quote?: { text: string; author: string } }> = ({ fx, box, t, duration, quote }) => {
  const w = box.w - 160;
  const x = box.x + 80;
  const drift = interpolate(t, [0, duration], [0, 50], clamp);
  const y0 = box.y + 40 + drift;
  const fullH = box.h * 0.74;
  const open = interpolate(t, [fx.at, fx.at + (fx.duration ?? 1)], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const h = 20 + open * fullH;
  const ready = useChannelFontsReady();
  const text = quote?.text ?? fx.text ?? "";
  const size = useMemo(() => {
    const font = { fontFamily: FONTS.title, fontWeight: 800, uppercase: true, lineHeight: 1.15 };
    return ready ? fitParagraph(text, { ...font, maxWidth: w - 120, maxHeight: fullH - 300, maxSize: 66, minSize: 30 }).size : 66;
  }, [ready, text, w, fullH]);
  return (
    <>
      <div
        style={{
          position: "absolute",
          left: x,
          top: y0,
          width: w,
          height: h,
          overflow: "hidden",
          background: `radial-gradient(ellipse at 50% 40%, #f3e7cc 0%, ${COLORS.parchment} 50%, #cfb486 100%)`,
          boxShadow: "inset 0 0 60px rgba(90,58,32,0.55), 0 20px 40px rgba(0,0,0,0.6)",
        }}
      >
        <div
          style={{
            position: "absolute",
            left: 0,
            right: 0,
            top: 0,
            height: fullH,
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            padding: "0 60px",
            boxSizing: "border-box",
            textAlign: "center",
          }}
        >
          <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: 140, lineHeight: 0.5, color: COLORS.blood, height: 60 }}>“</div>
          <div style={{ fontFamily: FONTS.title, fontWeight: 800, fontSize: size, lineHeight: 1.15, color: "#3a2414", textTransform: "uppercase" }}>
            {text}
          </div>
          {quote?.author ? (
            <div style={{ marginTop: 34, fontFamily: FONTS.title, fontWeight: 900, fontSize: 46, color: COLORS.blood }}>— {quote.author}</div>
          ) : null}
          {fx.label ? (
            <div style={{ marginTop: 14, fontFamily: FONTS.body, fontWeight: 700, fontSize: 28, color: "#6b4a2a" }}>{fx.label}</div>
          ) : null}
        </div>
      </div>
      <Roller x={x} y={y0} w={w} />
      <Roller x={x} y={y0 + h} w={w} />
    </>
  );
};
