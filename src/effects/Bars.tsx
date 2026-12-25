import { Easing, interpolate, random, spring } from "remotion";
import { COLORS, FONTS, GRADIENTS, TEXT_SHADOW } from "../config/theme";
import { countUp, numberOf } from "../lib/count";
import { clamp, flicker } from "../lib/motion";
import { useFitSize } from "../lib/use-fit-size";
import type { EffectProps } from "./types";

const BORDER = 10;
const IRON = "linear-gradient(180deg, #e0a050 0%, #7a4a24 50%, #3a2414 100%)";

/**
 * Barras comparativas proporcionais (base zero). A maior rasga a borda de cima do
 * gráfico em `marks[0]`: o teto fica em 86% do maior valor.
 */
export const Bars: React.FC<EffectProps> = ({ fx, box, t, frame, fps }) => {
  const items = fx.items ?? [];
  const left = box.x + 90;
  const right = box.x + box.w - 90;
  const base = box.y + box.h - 50;
  const top = box.y + 210;
  const chartH = base - top;
  const values = items.map((it) => numberOf(it.value));
  const max = Math.max(1, ...values);
  const scale = chartH / (max * 0.86);
  const tallest = values.indexOf(max);
  const tearAt = fx.marks?.[0] ?? Infinity;
  const torn = t >= tearAt;
  const tearF = Math.round(tearAt * fps);
  const slot = (right - left) / Math.max(1, items.length);
  const barW = Math.min(250, slot * 0.6);
  const valueSize = useFitSize(items.map((it) => it.value), 76, slot);
  const labelSize = useFitSize(items.map((it) => it.label), 56, slot - 24);

  const heights = items.map((it, i) => {
    const full = values[i] * scale;
    if (i !== tallest || !isFinite(tearAt)) {
      return full * interpolate(t, [it.at, it.at + it.duration], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
    }
    if (!torn) return chartH * 0.985 * interpolate(t, [it.at, tearAt], [0, 1], { ...clamp, easing: Easing.out(Easing.quad) });
    const s = spring({ frame: frame - tearF, fps, config: { damping: 9, stiffness: 160 } });
    return interpolate(s, [0, 1], [chartH * 0.985, full]);
  });

  // Borda de cima: o trecho sobre a barra maior se parte e dobra para fora.
  const cx = left + slot * (tallest + 0.5);
  const gapL = cx - barW / 2 - 24;
  const gapR = cx + barW / 2 + 24;
  const k = torn ? interpolate(frame - tearF, [0, 10], [0, 1], { ...clamp, easing: Easing.out(Easing.back(2)) }) : 0;
  const flash = torn ? interpolate(frame - tearF, [0, 12], [1, 0], clamp) : 0;
  const topPiece = (x0: number, x1: number, pivot: "left" | "right" | null) => (
    <div
      style={{
        position: "absolute",
        left: x0,
        top: top - BORDER,
        width: x1 - x0,
        height: BORDER,
        background: IRON,
        transformOrigin: pivot === "left" ? "0% 50%" : "100% 50%",
        transform: pivot ? `rotate(${(pivot === "left" ? -1 : 1) * k * 38}deg)` : undefined,
        clipPath: pivot === "left" ? "polygon(0 0, 100% 0, 92% 100%, 0 100%)" : pivot === "right" ? "polygon(8% 0, 100% 0, 100% 100%, 0 100%)" : undefined,
      }}
    />
  );

  return (
    <>
      {/* fundo e linhas de grade */}
      <div style={{ position: "absolute", left, top, width: right - left, height: chartH, background: "rgba(12,7,5,0.62)" }} />
      {[0.25, 0.5, 0.75].map((p) => (
        <div key={p} style={{ position: "absolute", left, width: right - left, top: base - chartH * p, height: 2, background: "rgba(242,184,75,0.12)" }} />
      ))}
      {/* barras */}
      {items.map((it, i) => {
        const h = heights[i];
        const x = left + slot * (i + 0.5) - barW / 2;
        const hot = i === tallest;
        const k2 = values[i] ? (h / (values[i] * scale)) : 0;
        const show = t >= it.at - 0.05;
        return (
          <div key={i}>
            <div
              style={{
                position: "absolute",
                left: x,
                top: base - h,
                width: barW,
                height: h,
                borderRadius: "10px 10px 0 0",
                background: hot
                  ? `linear-gradient(180deg, #fff1c9 0%, #ffc65a 12%, ${COLORS.ember} 55%, ${COLORS.blood} 100%)`
                  : `linear-gradient(180deg, ${COLORS.goldPale} 0%, ${COLORS.ironLight} 18%, ${COLORS.iron} 100%)`,
                boxShadow: hot
                  ? `0 0 ${40 + flicker(t) * 30}px rgba(255,110,30,0.65), inset 0 0 0 3px rgba(255,240,200,0.35)`
                  : "0 0 24px rgba(0,0,0,0.6), inset 0 0 0 3px rgba(255,220,160,0.18)",
              }}
            />
            {show ? (
              <div
                style={{
                  position: "absolute",
                  left: x - 80,
                  width: barW + 160,
                  top: base - h - 92,
                  textAlign: "center",
                  fontFamily: FONTS.title,
                  fontWeight: 900,
                  fontSize: valueSize,
                  lineHeight: 1,
                  backgroundImage: hot ? GRADIENTS.fireText : `linear-gradient(180deg, #fff6dc 0%, ${COLORS.gold} 100%)`,
                  WebkitBackgroundClip: "text",
                  backgroundClip: "text",
                  color: "transparent",
                  filter: "drop-shadow(0 5px 0 rgba(0,0,0,0.9)) drop-shadow(0 0 16px rgba(0,0,0,0.7))",
                  fontVariantNumeric: "tabular-nums",
                }}
              >
                {countUp(it.value, k2)}
              </div>
            ) : null}
            <div
              style={{
                position: "absolute",
                left: x - 60,
                width: barW + 120,
                top: base + 14,
                textAlign: "center",
                fontFamily: FONTS.title,
                fontWeight: 900,
                whiteSpace: "nowrap",
                fontSize: labelSize,
                color: hot ? COLORS.goldPale : COLORS.text,
                textShadow: TEXT_SHADOW.strong,
              }}
            >
              {it.label}
            </div>
          </div>
        );
      })}
      {/* moldura de ferro */}
      <div style={{ position: "absolute", left: left - BORDER, top: top - BORDER, width: BORDER, height: chartH + BORDER, background: IRON }} />
      <div style={{ position: "absolute", left: right, top: top - BORDER, width: BORDER, height: chartH + BORDER, background: IRON }} />
      <div style={{ position: "absolute", left: left - BORDER, top: base, width: right - left + BORDER * 2, height: BORDER + 2, background: IRON, boxShadow: "0 6px 14px rgba(0,0,0,0.7)" }} />
      {topPiece(left - BORDER, gapL, null)}
      {topPiece(gapR, right + BORDER, null)}
      {torn ? (
        <>
          {topPiece(gapL, cx, "left")}
          {topPiece(cx, gapR, "right")}
        </>
      ) : (
        topPiece(gapL, gapR, null)
      )}
      {/* estilhaços e clarão do rasgo */}
      {torn
        ? new Array(12).fill(0).map((_, i) => {
            const dt = t - tearAt;
            const vx = (random(`bx-${i}`) - 0.5) * 700;
            const vy = -300 - random(`by-${i}`) * 600;
            return (
              <div
                key={i}
                style={{
                  position: "absolute",
                  left: cx + vx * dt,
                  top: top + vy * dt + 1300 * dt * dt,
                  width: 14,
                  height: 8,
                  background: i % 2 ? COLORS.gold : COLORS.ironLight,
                  transform: `rotate(${dt * 800 + i * 30}deg)`,
                  opacity: interpolate(dt, [0, 0.9], [1, 0], clamp),
                }}
              />
            );
          })
        : null}
      <div
        style={{
          position: "absolute",
          left: cx - 260,
          top: top - 220,
          width: 520,
          height: 440,
          background: "radial-gradient(ellipse at center, rgba(255,200,110,0.75) 0%, rgba(255,110,30,0) 65%)",
          opacity: flash,
          mixBlendMode: "screen",
        }}
      />
    </>
  );
};
