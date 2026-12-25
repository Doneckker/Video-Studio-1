import { interpolate, spring } from "remotion";
import { COLORS, FONTS } from "../config/theme";
import { clamp, flicker } from "../lib/motion";
import { twoLines } from "../lib/text";
import { useFitSize } from "../lib/use-fit-size";
import { CASE_RATIO, GameCase } from "./GameCase";
import type { EffectProps } from "./types";

const SPEED = 420;
const EVERY = 0.26;
const CASE_W = 96;

/**
 * Forja-fábrica cuspindo jogos genéricos (todos iguais) numa esteira sem parar;
 * um balão de fala `text` surge em `at`.
 */
export const Conveyor: React.FC<EffectProps> = ({ fx, box, t, frame, fps }) => {
  const beltY = box.y + box.h * 0.72;
  const size = useFitSize(twoLines(fx.text ?? ""), 92, box.w * 0.58 - 80);
  const mouthX = box.x + 270;
  const beltEnd = box.x + box.w - 10;
  const beltLen = beltEnd - mouthX;
  const caseH = CASE_W * CASE_RATIO;

  // Caixas na esteira (já cheia no primeiro quadro) e caindo da ponta.
  const n = Math.ceil((beltLen / SPEED + 1.2) / EVERY) + 1;
  const first = Math.floor(t / EVERY) - n;
  const boxes = [];
  for (let k = first; k <= Math.floor(t / EVERY); k++) {
    const age = t - k * EVERY;
    if (age < 0) continue;
    const dist = age * SPEED;
    const x = mouthX - CASE_W + dist;
    let y = beltY - caseH;
    let rot = 0;
    const over = dist - beltLen - CASE_W * 0.5;
    if (over > 0) {
      const dt = over / SPEED;
      y += 0.5 * 2600 * dt * dt;
      rot = dt * 280;
      if (y > box.y + box.h + 300) continue;
    }
    boxes.push(<GameCase key={k} seed="slop" slop width={CASE_W} style={{ left: x, top: y, transform: `rotate(${rot}deg)`, transformOrigin: "0% 100%" }} />);
  }

  const stripe = (t * SPEED) % 40;
  const gear = t * 240;
  const bubbleF = Math.round(fx.at * fps);
  const pop = frame >= bubbleF ? spring({ frame: frame - bubbleF, fps, config: { damping: 9, stiffness: 200 } }) : 0;
  const wobble = frame >= bubbleF ? Math.sin((t - fx.at) * 9) * interpolate(t - fx.at, [0, 1], [5, 0], clamp) : 0;

  return (
    <>
      {/* chaminé e fumaça */}
      <div style={{ position: "absolute", left: box.x + 70, top: beltY - 420, width: 70, height: 120, background: "linear-gradient(90deg, #1a1210, #3a2a22, #1a1210)" }} />
      {new Array(6).fill(0).map((_, i) => {
        const p = ((t * 0.6 + i / 6) % 1);
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: box.x + 105 - 40 + Math.sin(p * 5 + i) * 30 + p * 60,
              top: beltY - 440 - p * 260,
              width: 80,
              height: 80,
              borderRadius: "50%",
              background: "radial-gradient(circle, rgba(90,80,75,0.6) 0%, rgba(60,50,45,0) 70%)",
              transform: `scale(${0.6 + p * 1.6})`,
              opacity: 1 - p,
              filter: "blur(3px)",
            }}
          />
        );
      })}
      {/* corpo da forja */}
      <div
        style={{
          position: "absolute",
          left: box.x + 20,
          top: beltY - 310,
          width: 270,
          height: 340,
          borderRadius: 14,
          background: "linear-gradient(180deg, #3a2a22 0%, #1d1410 100%)",
          boxShadow: "inset 0 0 0 6px #4a3428, inset 0 0 40px rgba(0,0,0,0.8), 0 20px 30px rgba(0,0,0,0.7)",
        }}
      >
        {[0, 1, 2, 3].map((i) => (
          <div key={i} style={{ position: "absolute", left: i % 2 ? 236 : 16, top: i < 2 ? 16 : 306, width: 16, height: 16, borderRadius: "50%", background: "#6b4a30" }} />
        ))}
        <div
          style={{
            position: "absolute",
            left: 54,
            top: 50,
            width: 120,
            height: 120,
            borderRadius: "50%",
            background: "repeating-conic-gradient(#6b4a30 0deg 14deg, transparent 14deg 30deg)",
            transform: `rotate(${gear}deg)`,
            WebkitMaskImage: "radial-gradient(circle, transparent 0 22px, #000 23px 60px, transparent 61px)",
            maskImage: "radial-gradient(circle, transparent 0 22px, #000 23px 60px, transparent 61px)",
          }}
        />
        <div style={{ position: "absolute", left: 92, top: 88, width: 44, height: 44, borderRadius: "50%", background: "radial-gradient(circle, #8a6040, #3a2414)" }} />
      </div>
      {/* boca incandescente */}
      <div
        style={{
          position: "absolute",
          left: mouthX - 40,
          top: beltY - caseH - 30,
          width: 60,
          height: caseH + 30,
          borderRadius: "10px 0 0 10px",
          background: `radial-gradient(ellipse at 100% 60%, #fff1c9 0%, ${COLORS.ember} 40%, #5a1a08 100%)`,
          boxShadow: `0 0 ${40 + flicker(t) * 30}px rgba(255,120,30,0.8)`,
        }}
      />
      {/* esteira */}
      <div
        style={{
          position: "absolute",
          left: mouthX - 10,
          top: beltY,
          width: beltLen + 20,
          height: 34,
          borderRadius: 17,
          background: `repeating-linear-gradient(90deg, #2a2420 ${stripe}px ${stripe + 26}px, #4a3e36 ${stripe + 26}px ${stripe + 40}px)`,
          boxShadow: "inset 0 4px 6px rgba(0,0,0,0.6), 0 10px 18px rgba(0,0,0,0.7)",
        }}
      />
      {[mouthX + 6, beltEnd - 6].map((rx) => (
        <div
          key={rx}
          style={{
            position: "absolute",
            left: rx - 17,
            top: beltY,
            width: 34,
            height: 34,
            borderRadius: "50%",
            background: "conic-gradient(#7a6a5a 0 25%, #3a2e26 0 50%, #7a6a5a 0 75%, #3a2e26 0)",
            transform: `rotate(${gear * 2}deg)`,
          }}
        />
      ))}
      {[0.25, 0.75].map((p) => (
        <div key={p} style={{ position: "absolute", left: mouthX + beltLen * p - 8, top: beltY + 30, width: 16, height: box.y + box.h - beltY, background: "linear-gradient(90deg, #1d1410, #3a2a22, #1d1410)" }} />
      ))}
      {boxes}
      {/* balão de fala */}
      {pop > 0 ? (
        <div
          style={{
            position: "absolute",
            left: box.x + box.w * 0.4,
            top: box.y + 10,
            width: box.w * 0.58,
            transformOrigin: "85% 100%",
            transform: `scale(${pop}) rotate(${wobble}deg)`,
          }}
        >
          <div
            style={{
              position: "relative",
              padding: "34px 30px",
              borderRadius: 60,
              background: `radial-gradient(ellipse at 40% 30%, #fbf3e6 0%, ${COLORS.parchment} 60%, #d8c39b 100%)`,
              border: "7px solid #2a170b",
              boxShadow: "0 18px 30px rgba(0,0,0,0.7)",
              textAlign: "center",
              fontFamily: FONTS.title,
              fontWeight: 900,
              fontSize: size,
              lineHeight: 1,
              color: COLORS.blood,
            }}
          >
            {fx.text}
            <div
              style={{
                position: "absolute",
                right: 70,
                bottom: -58,
                width: 70,
                height: 60,
                background: "#2a170b",
                clipPath: "polygon(0 0, 100% 0, 85% 100%)",
              }}
            />
            <div
              style={{
                position: "absolute",
                right: 80,
                bottom: -42,
                width: 52,
                height: 44,
                background: COLORS.parchment,
                clipPath: "polygon(0 0, 100% 0, 85% 100%)",
              }}
            />
          </div>
        </div>
      ) : null}
      {/* tudo se ilumina de leve com a forja */}
      <div
        style={{
          position: "absolute",
          left: mouthX - 300,
          top: beltY - 300,
          width: 600,
          height: 500,
          background: "radial-gradient(ellipse at 50% 60%, rgba(255,120,30,0.22) 0%, rgba(0,0,0,0) 65%)",
          mixBlendMode: "screen",
          opacity: 0.6 + flicker(t) * 0.4,
        }}
      />
    </>
  );
};
