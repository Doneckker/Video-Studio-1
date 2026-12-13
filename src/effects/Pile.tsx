import { Easing, interpolate, random, spring } from "remotion";
import { clamp } from "../lib/motion";
import { CASE_RATIO, GameCase } from "./GameCase";
import type { EffectProps } from "./types";

const COLS = 7;

/**
 * Caixas de jogos empilhando cada vez mais rápido até estourar a viga do teto em `at`.
 */
export const Pile: React.FC<EffectProps> = ({ fx, box, t, fps, frame }) => {
  const beamY = box.y + 20;
  const beamH = 48;
  const floor = box.y + box.h;
  const w = (box.w / COLS) * 0.86;
  const rowH = w * CASE_RATIO * 0.92;
  const rows = Math.ceil((floor - beamY - beamH) / rowH);
  const total = rows * COLS;
  const crack = fx.at;
  const burst = t >= crack;
  const crackF = Math.round(crack * fps);
  const lift = burst ? interpolate(frame - crackF, [0, 6, 14], [0, -70, -50], clamp) : 0;

  const cases = [];
  for (let i = 0; i < total; i++) {
    const r = Math.floor(i / COLS);
    const c = i % COLS;
    // empilha de baixo para cima, acelerando (as últimas chegam juntas)
    const order = (r * COLS + random(`o-${i}`) * COLS) / total;
    const landAt = 0.1 + Math.sqrt(order) * (crack - 0.25);
    if (t < landAt - 0.25) continue;
    const landF = Math.round(landAt * fps);
    const drop = spring({ frame: frame - landF, fps, config: { damping: 12, stiffness: 220 } });
    const fall = interpolate(t, [landAt - 0.25, landAt], [0, 1], { ...clamp, easing: Easing.in(Easing.quad) });
    const yRest = floor - (r + 1) * rowH;
    const y = t < landAt ? yRest - (1 - fall) * 700 : yRest + (1 - drop) * 8;
    const x = box.x + (c + 0.5) * (box.w / COLS) - w / 2 + (random(`x-${i}`) - 0.5) * 18;
    const rot = (random(`r-${i}`) - 0.5) * 16;
    cases.push(
      <GameCase
        key={i}
        seed={`pile-${i}`}
        width={w}
        style={{ left: x, top: y + (r >= rows - 2 ? lift : lift * 0.4), transform: `rotate(${rot}deg)` }}
      />,
    );
  }

  // Viga: treme quando a pilha encosta e se parte em duas no estouro.
  const strain = interpolate(t, [crack - 0.45, crack], [0, 1], clamp);
  const shake = burst ? 0 : Math.sin(t * 70) * strain * 4;
  const k = burst ? interpolate(frame - crackF, [0, 20], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) }) : 0;
  const half = (side: -1 | 1) => (
    <div
      key={side}
      style={{
        position: "absolute",
        left: side < 0 ? box.x - 20 : box.x + box.w / 2,
        top: beamY + shake - k * 160,
        width: box.w / 2 + 20,
        height: beamH,
        background: "linear-gradient(180deg, #6b4524 0%, #3a2414 55%, #1d120a 100%)",
        boxShadow: "0 10px 20px rgba(0,0,0,0.75), inset 0 3px 0 rgba(255,200,140,0.18)",
        clipPath:
          side < 0
            ? "polygon(0 0, 100% 0, 96% 30%, 100% 55%, 95% 80%, 98% 100%, 0 100%)"
            : "polygon(0 0, 100% 0, 100% 100%, 2% 100%, 5% 80%, 0 55%, 4% 30%)",
        transformOrigin: side < 0 ? "0% 50%" : "100% 50%",
        transform: `rotate(${side * k * 24}deg)`,
      }}
    >
      {[0.15, 0.5, 0.85].map((p) => (
        <div
          key={p}
          style={{ position: "absolute", left: `${p * 100}%`, top: beamH / 2 - 7, width: 14, height: 14, borderRadius: "50%", background: "#2a1a10", boxShadow: "inset 0 2px 2px rgba(255,220,160,0.4)" }}
        />
      ))}
    </div>
  );
  const debris = burst
    ? new Array(16).fill(0).map((_, i) => {
        const dt = t - crack;
        const vx = (random(`dvx-${i}`) - 0.5) * 900;
        const vy = -500 - random(`dvy-${i}`) * 700;
        const size = 10 + random(`ds-${i}`) * 22;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: box.x + box.w / 2 + vx * dt,
              top: beamY + vy * dt + 1400 * dt * dt,
              width: size,
              height: size * 0.7,
              background: i % 3 ? "#4a2e18" : "#8a8070",
              transform: `rotate(${dt * 600 + i * 40}deg)`,
              opacity: interpolate(dt, [0, 1], [1, 0], clamp),
            }}
          />
        );
      })
    : null;

  return (
    <>
      {cases}
      {half(-1)}
      {half(1)}
      {debris}
    </>
  );
};
