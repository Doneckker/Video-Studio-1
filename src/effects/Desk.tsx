import { Easing, interpolate, random } from "remotion";
import { COLORS, FONTS } from "../config/theme";
import { clamp } from "../lib/motion";
import type { EffectProps } from "./types";

const SHEETS = 16;
const PAPER = `linear-gradient(180deg, ${COLORS.parchment} 0%, #d8c39b 100%)`;

const Sheet: React.FC<{ x: number; y: number; rot: number; w?: number }> = ({ x, y, rot, w = 120 }) => (
  <div
    style={{
      position: "absolute",
      left: x - w / 2,
      top: y,
      width: w,
      height: w * 1.25,
      background: PAPER,
      borderRadius: 3,
      boxShadow: "0 6px 12px rgba(0,0,0,0.5)",
      transform: `rotate(${rot}deg)`,
      padding: w * 0.12,
      boxSizing: "border-box",
    }}
  >
    <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: w * 0.2, color: "#5a3a20" }}>DEMO</div>
    {[0.8, 0.6, 0.7, 0.5].map((p, i) => (
      <div key={i} style={{ marginTop: w * 0.07, width: `${p * 100}%`, height: w * 0.035, background: "rgba(90,58,32,0.45)" }} />
    ))}
  </div>
);

/**
 * Mesa de revisão sendo soterrada por papéis de demos; o carimbo `text` tenta
 * acompanhar e escorrega em `at`.
 */
export const Desk: React.FC<EffectProps> = ({ fx, box, t, duration }) => {
  const tableY = box.y + box.h * 0.66;
  const grow = interpolate(t, [0, duration], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
  const stacks = [0.17, 0.4, 0.62].map((p, i) => {
    const maxH = tableY - box.y - 60 - random(`sh-${i}`) * 140;
    const h = 40 + grow * maxH;
    const sway = Math.sin(t * (2 + i) + i) * grow * 3;
    return { x: box.x + box.w * p, h, sway };
  });
  const stampX = box.x + box.w * 0.84;
  const slip = t - fx.at;
  const stampY = slip < 0 ? tableY - 250 - Math.abs(Math.sin(t * 7)) * 70 : tableY - 250 + 0.5 * 2600 * slip * slip;
  const stampRot = slip < 0 ? Math.sin(t * 7) * 4 : slip * 260;
  const stampX2 = slip < 0 ? stampX : stampX + slip * 160;

  return (
    <>
      {/* tampo e frente da mesa */}
      <div
        style={{
          position: "absolute",
          left: box.x + 20,
          right: 1080 - (box.x + box.w - 20),
          top: tableY,
          height: 60,
          clipPath: "polygon(4% 0, 96% 0, 100% 100%, 0 100%)",
          background: "linear-gradient(180deg, #7a4a24 0%, #4a2c14 100%)",
        }}
      />
      <div
        style={{
          position: "absolute",
          left: box.x + 20,
          width: box.w - 40,
          top: tableY + 60,
          height: 90,
          background: "repeating-linear-gradient(90deg, #3e2412 0 120px, #34200f 120px 124px)",
          boxShadow: "0 20px 30px rgba(0,0,0,0.7), inset 0 8px 10px rgba(0,0,0,0.5)",
        }}
      />
      {[0.06, 0.94].map((p) => (
        <div
          key={p}
          style={{ position: "absolute", left: box.x + box.w * p - 18, top: tableY + 150, width: 36, height: box.y + box.h - tableY - 110, background: "linear-gradient(90deg, #24150a, #4a2c14, #24150a)" }}
        />
      ))}
      {/* pilhas de papéis */}
      {stacks.map((s, i) => (
        <div
          key={i}
          style={{
            position: "absolute",
            left: s.x - 95,
            top: tableY + 18 - s.h,
            width: 190,
            height: s.h,
            background: `repeating-linear-gradient(0deg, ${COLORS.parchment} 0 7px, #a88a5a 7px 9px)`,
            borderRadius: 4,
            boxShadow: "0 0 24px rgba(0,0,0,0.6)",
            transformOrigin: "50% 100%",
            transform: `rotate(${s.sway}deg) skewX(${s.sway * 0.6}deg)`,
          }}
        >
          <div style={{ position: "absolute", left: 0, right: 0, top: -6, height: 14, background: PAPER, borderRadius: 3 }} />
        </div>
      ))}
      {/* papéis caindo sem parar */}
      {new Array(SHEETS).fill(0).map((_, i) => {
        const life = 1.3 + random(`life-${i}`) * 0.9;
        const p = ((t + random(`off-${i}`) * life) % life) / life;
        const target = stacks[i % 3];
        const x = target.x + Math.sin(t * 3 + i) * 70 * (1 - p) + (random(`dx-${i}`) - 0.5) * 120;
        const y = box.y - 180 + p * (tableY - target.h - (box.y - 180));
        return <Sheet key={i} x={x} y={y} rot={Math.sin(t * 4 + i * 1.3) * 35} w={100 + random(`w-${i}`) * 40} />;
      })}
      {/* carimbo */}
      <div
        style={{
          position: "absolute",
          left: stampX2 - 90,
          top: stampY,
          width: 180,
          height: 230,
          transformOrigin: "50% 60%",
          transform: `rotate(${stampRot}deg)`,
          opacity: interpolate(slip, [0.5, 0.9], [1, 0], clamp),
        }}
      >
        <div style={{ position: "absolute", left: 55, top: 0, width: 70, height: 70, borderRadius: "50%", background: "radial-gradient(circle at 35% 30%, #a0703c, #4a2c14)" }} />
        <div style={{ position: "absolute", left: 74, top: 60, width: 32, height: 60, background: "linear-gradient(90deg, #3a2414, #7a4a24, #3a2414)" }} />
        <div
          style={{
            position: "absolute",
            left: 0,
            top: 115,
            width: 180,
            height: 80,
            borderRadius: 8,
            background: "linear-gradient(180deg, #7a4a24 0%, #4a2c14 100%)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            fontFamily: FONTS.title,
            fontWeight: 900,
            fontSize: 27,
            color: COLORS.goldPale,
            letterSpacing: 1,
          }}
        >
          {fx.text}
        </div>
        <div style={{ position: "absolute", left: 6, top: 195, width: 168, height: 26, borderRadius: 4, background: COLORS.crimson }} />
      </div>
    </>
  );
};
