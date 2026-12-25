import { Easing, interpolate, random, spring } from "remotion";
import { COLORS, FONTS } from "../config/theme";
import { clamp } from "../lib/motion";
import { twoLines } from "../lib/text";
import { useFitSize } from "../lib/use-fit-size";
import type { EffectProps } from "./types";

const R = 250;

/** Borda ondulada de um selo de cera. */
const waxPath = (r: number) => {
  const pts: string[] = [];
  for (let i = 0; i <= 96; i++) {
    const a = (i / 96) * Math.PI * 2;
    const rr = r + Math.sin(a * 9) * r * 0.035 + Math.sin(a * 23 + 1) * r * 0.018;
    pts.push(`${(Math.cos(a) * rr).toFixed(1)},${(Math.sin(a) * rr).toFixed(1)}`);
  }
  return `M${pts.join("L")}Z`;
};
const PATH = waxPath(R);

/** Selo de cera com o texto, caindo do alto e batendo com impacto em `at`. */
export const Seal: React.FC<EffectProps> = ({ fx, box, t, frame, fps }) => {
  const fallDur = 0.45;
  const lines = twoLines(fx.text ?? "");
  const size = useFitSize(lines, 96, R * 1.5);
  if (t < fx.at - fallDur) return null;
  const cx = box.x + box.w / 2;
  const cy = box.y + box.h * 0.45;
  const k = interpolate(t, [fx.at - fallDur, fx.at], [0, 1], { ...clamp, easing: Easing.in(Easing.quad) });
  const hitF = Math.round(fx.at * fps);
  const landed = frame >= hitF;
  const squash = landed ? spring({ frame: frame - hitF, fps, config: { damping: 7, stiffness: 240 } }) : 0;
  const sx = landed ? interpolate(squash, [0, 1], [1.16, 1]) : 1;
  const sy = landed ? interpolate(squash, [0, 1], [0.84, 1]) : 1;
  const y = landed ? 0 : (1 - k) * -1000;
  const rot = landed ? -8 : interpolate(k, [0, 1], [-34, -8]);
  const dustK = landed ? interpolate(frame - hitF, [0, 18], [0, 1], clamp) : 0;
  const pulse = landed ? 0.5 + 0.5 * Math.sin((t - fx.at) * 4) : 0;
  return (
    <>
      {/* sombra no chão, crescendo enquanto o selo cai */}
      <div
        style={{
          position: "absolute",
          left: cx - R * (0.5 + k * 0.5),
          top: cy + R * 0.85,
          width: R * 2 * (0.5 + k * 0.5),
          height: R * 0.35,
          borderRadius: "50%",
          background: "radial-gradient(ellipse, rgba(0,0,0,0.7) 0%, rgba(0,0,0,0) 70%)",
          opacity: k,
        }}
      />
      {/* poeira do impacto */}
      {landed && dustK < 1
        ? new Array(14).fill(0).map((_, i) => {
            const a = Math.PI * (0.05 + 0.9 * (i / 13));
            const dist = R * (0.9 + dustK * (0.6 + random(`dust-${i}`) * 0.6));
            return (
              <div
                key={i}
                style={{
                  position: "absolute",
                  left: cx - Math.cos(a) * dist,
                  top: cy + R * 0.9 - Math.sin(a) * dist * 0.25,
                  width: 26,
                  height: 26,
                  borderRadius: "50%",
                  background: "radial-gradient(circle, rgba(255,190,120,0.7) 0%, rgba(255,120,40,0) 70%)",
                  opacity: 1 - dustK,
                  transform: `scale(${1 + dustK * 2})`,
                }}
              />
            );
          })
        : null}
      <svg
        width={R * 2.4}
        height={R * 2.4}
        viewBox={`${-R * 1.2} ${-R * 1.2} ${R * 2.4} ${R * 2.4}`}
        style={{
          position: "absolute",
          left: cx - R * 1.2,
          top: cy - R * 1.2,
          overflow: "visible",
          transformOrigin: `${R * 1.2}px ${R * 2.1}px`,
          transform: `translateY(${y}px) rotate(${rot}deg) scale(${sx}, ${sy})`,
          filter: `drop-shadow(0 18px 24px rgba(0,0,0,0.75)) drop-shadow(0 0 ${30 + pulse * 30}px rgba(255,80,30,${0.35 + pulse * 0.2}))`,
        }}
      >
        <defs>
          <radialGradient id="wax" cx="38%" cy="32%" r="75%">
            <stop offset="0%" stopColor="#ff5a3c" />
            <stop offset="45%" stopColor={COLORS.crimson} />
            <stop offset="100%" stopColor="#5a080b" />
          </radialGradient>
        </defs>
        <path d={PATH} fill="url(#wax)" />
        <circle r={R * 0.8} fill="none" stroke="rgba(60,4,6,0.75)" strokeWidth={10} />
        <circle r={R * 0.74} fill="none" stroke="rgba(255,190,150,0.35)" strokeWidth={3} strokeDasharray="4 14" />
        <circle r={R * 0.86} fill="none" stroke="rgba(255,160,120,0.25)" strokeWidth={3} />
      </svg>
      <div
        style={{
          position: "absolute",
          left: cx - R,
          top: cy - R,
          width: R * 2,
          height: R * 2,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          transformOrigin: `${R}px ${R * 1.9}px`,
          transform: `translateY(${y}px) rotate(${rot}deg) scale(${sx}, ${sy})`,
          fontFamily: FONTS.title,
          fontWeight: 900,
          fontSize: size,
          lineHeight: 1.02,
          color: COLORS.goldPale,
          textAlign: "center",
          textShadow: "0 -2px 0 rgba(255,230,190,0.5), 0 4px 0 rgba(60,4,6,0.9), 0 0 20px rgba(0,0,0,0.5)",
        }}
      >
        {lines.map((l, i) => (
          <div key={i}>{l}</div>
        ))}
      </div>
    </>
  );
};
