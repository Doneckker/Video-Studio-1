import { Easing, interpolate, spring } from "remotion";
import { COLORS, FONTS } from "../config/theme";
import { clamp, ramp } from "../lib/motion";
import type { EffectProps } from "./types";

const Page: React.FC<{ label: string; w: number; h: number; crossed?: number; glow?: number }> = ({ label, w, h, crossed = 0, glow = 0 }) => {
  const parts = label.split(/\s+/);
  const year = /^\d{4}$/.test(parts[parts.length - 1]) ? parts.pop() : "";
  const month = parts.join(" ");
  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        width: w,
        height: h,
        borderRadius: 10,
        overflow: "hidden",
        background: `linear-gradient(180deg, ${COLORS.parchment} 0%, #d8c39b 100%)`,
        boxShadow: `0 12px 24px rgba(0,0,0,0.6), 0 0 ${glow * 60}px rgba(255,190,90,${glow * 0.8})`,
      }}
    >
      <div
        style={{
          height: h * 0.36,
          background: `linear-gradient(180deg, ${COLORS.crimson} 0%, ${COLORS.blood} 100%)`,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          color: COLORS.goldPale,
          fontFamily: FONTS.title,
          fontWeight: 900,
        }}
      >
        <div style={{ fontSize: month.length > 6 ? 50 : 62, lineHeight: 1, letterSpacing: 2, textTransform: "uppercase" }}>{month}</div>
        {year ? <div style={{ fontSize: 34, marginTop: 6 }}>{year}</div> : null}
      </div>
      <div style={{ display: "grid", gridTemplateColumns: "repeat(7, 1fr)", gap: 8, padding: 18 }}>
        {new Array(28).fill(0).map((_, i) => (
          <div key={i} style={{ height: h * 0.075, borderRadius: 3, background: "rgba(90,58,32,0.22)" }} />
        ))}
      </div>
      {crossed > 0 ? (
        <svg style={{ position: "absolute", inset: 0 }} width={w} height={h}>
          <line x1={w * 0.12} y1={h * 0.42} x2={w * 0.12 + w * 0.76 * Math.min(1, crossed * 2)} y2={h * 0.42 + h * 0.5 * Math.min(1, crossed * 2)} stroke={COLORS.crimson} strokeWidth={16} strokeLinecap="round" />
          {crossed > 0.5 ? (
            <line x1={w * 0.88} y1={h * 0.42} x2={w * 0.88 - w * 0.76 * Math.min(1, (crossed - 0.5) * 2)} y2={h * 0.42 + h * 0.5 * Math.min(1, (crossed - 0.5) * 2)} stroke={COLORS.crimson} strokeWidth={16} strokeLinecap="round" />
          ) : null}
        </svg>
      ) : null}
    </div>
  );
};

/** Calendário: a primeira página é riscada e as páginas voam (tempos em `marks`) até a última, em `at`. */
export const Calendar: React.FC<EffectProps> = ({ fx, box, t, frame, fps }) => {
  const steps = fx.steps ?? [];
  const marks = fx.marks ?? [];
  const w = Math.min(360, box.w * 0.82);
  const h = w * 1.12;
  const x = box.x + (box.w - w) / 2;
  const y = box.y + box.h * 0.2;
  const crossed = interpolate(t, [0.4, 1.0], [0, 1], clamp);
  const landF = Math.round(fx.at * fps);
  const land = frame >= landF ? spring({ frame: frame - landF, fps, config: { damping: 8, stiffness: 180 } }) : 0;
  const glow = frame >= landF ? 0.6 + 0.4 * Math.sin((t - fx.at) * 5) : 0;
  return (
    <div style={{ position: "absolute", left: x, top: y, width: w, height: h }}>
      {/* páginas de baixo para cima; a de cima voa no seu tempo */}
      {steps
        .map((label, i) => {
          const flyAt = i < steps.length - 1 ? (marks[i] ?? Infinity) : Infinity;
          const k = ramp(t, flyAt, flyAt + 0.35, Easing.in(Easing.quad));
          if (k >= 1) return null;
          const last = i === steps.length - 1;
          return (
            <div
              key={i}
              style={{
                position: "absolute",
                inset: 0,
                transformOrigin: "50% 0%",
                transform: last
                  ? `scale(${frame >= landF ? interpolate(land, [0, 1], [1.14, 1]) : 1})`
                  : `translate(${k * 420}px, ${-k * 380}px) rotate(${k * 70}deg) rotateX(${k * 50}deg)`,
                opacity: 1 - k * 0.6,
                zIndex: steps.length - i,
              }}
            >
              <Page label={label} w={w} h={h} crossed={i === 0 ? crossed : 0} glow={last ? glow : 0} />
            </div>
          );
        })}
      {/* argolas */}
      {[0.28, 0.72].map((p) => (
        <div key={p} style={{ position: "absolute", left: w * p - 12, top: -26, width: 24, height: 50, borderRadius: 12, border: "6px solid #3a2a22", zIndex: 50 }} />
      ))}
    </div>
  );
};
