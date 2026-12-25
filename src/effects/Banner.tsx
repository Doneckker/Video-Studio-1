import { Easing, random } from "remotion";
import { COLORS, FONTS, GRADIENTS } from "../config/theme";
import { flicker, ramp } from "../lib/motion";
import { twoLines } from "../lib/text";
import { useFitSize } from "../lib/use-fit-size";
import { Flame } from "./Flame";
import type { EffectProps } from "./types";

const EDGE_POINTS = 28;

/**
 * Faixa de tecido pendurada numa haste de ferro, com letras douradas (`text`).
 * A partir de `at` o fogo consome a faixa de baixo para cima e as letras derretem.
 */
export const Banner: React.FC<EffectProps> = ({ fx, box, t, duration }) => {
  const W = Math.min(720, box.w - 120);
  const H = box.h * 0.72;
  const x0 = box.x + (box.w - W) / 2;
  const y0 = box.y + 70;
  const burn = 0.55 * ramp(t, fx.at, duration, Easing.in(Easing.quad));
  const melt = ramp(t, fx.at + 0.2, duration);
  const sway = Math.sin(t * 1.7) * 1.2;

  // Borda inferior: rabo de andorinha + linha de queima irregular subindo.
  const edge: Array<[number, number]> = [];
  for (let i = 0; i <= EDGE_POINTS; i++) {
    const u = i / EDGE_POINTS;
    const tail = H - (1 - Math.abs(u - 0.5) * 2) * 70;
    const jag = burn > 0 ? (random(`edge-${i}`) - 0.5) * 46 + Math.sin(t * 6 + i) * 6 : 0;
    const burnY = H * (1 - burn) + jag - Math.sin(u * Math.PI) * burn * 90;
    edge.push([u * W, Math.min(tail, burnY)]);
  }
  const clip = `polygon(0 0, ${W}px 0, ${edge
    .slice()
    .reverse()
    .map(([x, y]) => `${x.toFixed(1)}px ${y.toFixed(1)}px`)
    .join(", ")})`;
  const [line1, line2] = twoLines(fx.text ?? "");
  const size = useFitSize(line2 ? [line1, line2] : line1, 168, W - 70, { tracking: 6 });

  const letters = (word: string, row: number) =>
    word.split("").map((ch, i) => {
      const id = `${row}-${i}`;
      const m = melt * (0.6 + random(`m-${id}`) * 0.6);
      const drips = [0, 1].map((d) => {
        const len = m * (40 + random(`dl-${id}-${d}`) * 110);
        return (
          <div
            key={d}
            style={{
              position: "absolute",
              left: `${20 + random(`dx-${id}-${d}`) * 60}%`,
              top: "82%",
              width: 10 + random(`dw-${id}-${d}`) * 8,
              height: len,
              borderRadius: "0 0 10px 10px",
              background: "linear-gradient(180deg, #ffc65a 0%, #ff9a3d 70%, #ffdc8a 100%)",
              boxShadow: "0 0 10px rgba(255,150,40,0.7)",
            }}
          />
        );
      });
      return (
        <span
          key={id}
          style={{
            position: "relative",
            display: "inline-block",
            transformOrigin: "50% 0%",
            transform: `scaleY(${1 + m * 0.22}) skewX(${(random(`sk-${id}`) - 0.5) * m * 14}deg)`,
          }}
        >
          <span
            style={{
              backgroundImage: GRADIENTS.fireText,
              WebkitBackgroundClip: "text",
              backgroundClip: "text",
              color: "transparent",
              filter: `drop-shadow(0 5px 0 rgba(0,0,0,0.85)) brightness(${1 + m * 0.35})`,
            }}
          >
            {ch}
          </span>
          {drips}
        </span>
      );
    });

  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: "100%", height: "100%", transform: `rotate(${sway}deg)`, transformOrigin: `${x0 + W / 2}px ${y0}px` }}>
      {/* brilho do incêndio */}
      <div
        style={{
          position: "absolute",
          left: x0 - 200,
          top: y0,
          width: W + 400,
          height: H + 200,
          background: "radial-gradient(ellipse 45% 38% at 50% 62%, rgba(255,110,30,0.45) 0%, rgba(0,0,0,0) 100%)",
          opacity: Math.min(1, burn * 3) * (0.7 + flicker(t) * 0.3),
          mixBlendMode: "screen",
        }}
      />
      {/* haste de ferro */}
      <div
        style={{
          position: "absolute",
          left: x0 - 50,
          top: y0 - 26,
          width: W + 100,
          height: 22,
          borderRadius: 11,
          background: "linear-gradient(180deg, #9a6a3a 0%, #3a2414 60%, #1a0f08 100%)",
          boxShadow: "0 6px 14px rgba(0,0,0,0.7)",
        }}
      />
      {/* tecido */}
      <div
        style={{
          position: "absolute",
          left: x0,
          top: y0,
          width: W,
          height: H,
          clipPath: clip,
          background: `linear-gradient(180deg, ${COLORS.blood} 0%, #6e0b0f 70%, #3a0507 100%)`,
          boxShadow: `inset 0 0 0 10px #5a0a0c, inset 0 0 0 16px ${COLORS.gold}, inset 0 0 80px rgba(0,0,0,0.6)`,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          paddingTop: H * 0.12,
          boxSizing: "border-box",
        }}
      >
        <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: size, lineHeight: 1.02, letterSpacing: 6 }}>{letters(line1, 0)}</div>
        {line2 ? (
          <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: size, lineHeight: 1.02, letterSpacing: 6 }}>{letters(line2, 1)}</div>
        ) : null}
        {fx.label ? (
          <div
            style={{
              marginTop: 18,
              fontFamily: FONTS.title,
              fontWeight: 800,
              fontSize: 40,
              letterSpacing: 4,
              color: COLORS.parchment,
              opacity: 0.9,
            }}
          >
            {fx.label}
          </div>
        ) : null}
        {/* chamuscado subindo com a queima */}
        <div
          style={{
            position: "absolute",
            left: 0,
            right: 0,
            bottom: 0,
            height: H * (burn + 0.2),
            background: "linear-gradient(0deg, rgba(10,3,2,0.95) 0%, rgba(40,8,4,0.7) 30%, rgba(0,0,0,0) 100%)",
            opacity: Math.min(1, burn * 4),
          }}
        />
      </div>
      {/* brasas na linha de queima */}
      {burn > 0 ? (
        <svg style={{ position: "absolute", left: x0, top: y0, overflow: "visible" }} width={W} height={H}>
          <polyline
            points={edge.map(([x, y]) => `${x},${y}`).join(" ")}
            fill="none"
            stroke="#ffb347"
            strokeWidth={7}
            style={{ filter: "blur(2px)" }}
            opacity={0.9}
          />
        </svg>
      ) : null}
      {burn > 0
        ? edge
            .filter((_, i) => i % 3 === 1)
            .map(([x, y], i) => (
              <Flame key={i} x={x0 + x} y={y0 + y + 12} size={150 + random(`fl-${i}`) * 140} t={t} seed={i * 1.7} opacity={Math.min(1, burn * 5)} />
            ))
        : null}
    </div>
  );
};
