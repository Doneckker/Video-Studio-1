import { interpolate } from "remotion";
import { COLORS, FONTS, PROP_COLORS, TYPE } from "../config/theme";
import { clamp } from "../lib/motion";
import { twoLines } from "../lib/text";
import { useFitSize } from "../lib/use-fit-size";
import type { ElementProps } from "./core";
import { At, BOUNCE, clamp01, easeInQuad, lines, progress } from "./core";

const BOARD_W = 660;
const BOARD_H = 290;
/** Duração da queda da placa (s): o build usa o mesmo valor para o impacto e o som. */
export const SIGN_FALL = 0.85;

const wood = (base: string) =>
  [
    "repeating-linear-gradient(178deg, rgba(0,0,0,0) 0px, rgba(0,0,0,0) 13px, rgba(42,23,10,0.22) 14px, rgba(0,0,0,0) 17px)",
    "repeating-linear-gradient(92deg, rgba(255,220,170,0.05) 0px, rgba(0,0,0,0) 40px, rgba(42,23,10,0.10) 80px)",
    base,
  ].join(", ");

const Nail: React.FC<{ left: number; top: number }> = ({ left, top }) => (
  <div
    style={{
      position: "absolute",
      left,
      top,
      width: 18,
      height: 18,
      borderRadius: "50%",
      background: "radial-gradient(circle at 35% 35%, #d9b37a 0%, #6b4a2a 55%, #2a170a 100%)",
      boxShadow: "0 2px 3px rgba(0,0,0,0.6)",
    }}
  />
);

/** Placa de madeira com texto entalhado (desenhada pelo motor, recriação ilustrativa). */
const Board: React.FC<{ text?: string; sub?: string; tag?: boolean }> = ({ text, sub, tag = true }) => {
  const rows = lines(text);
  // cada linha do roteiro pode ocupar até duas na tábua
  const firstSize = useFitSize(twoLines(rows[0] ?? ""), rows.length > 1 ? 50 : 62, BOARD_W - 100, { tracking: 1 });
  const nextSize = useFitSize(rows.slice(1).flatMap(twoLines), 62, BOARD_W - 100, { tracking: 1 });
  return (
    <div style={{ position: "relative", width: BOARD_W, height: BOARD_H + 250 }}>
      {/* Estacas */}
      {[-205, 175].map((dx) => (
        <div
          key={dx}
          style={{
            position: "absolute",
            left: BOARD_W / 2 + dx,
            top: BOARD_H - 30,
            width: 34,
            height: 280,
            borderRadius: "6px 6px 2px 2px",
            background: wood(`linear-gradient(90deg, ${PROP_COLORS.woodDark}, ${PROP_COLORS.wood} 45%, ${PROP_COLORS.woodDark})`),
            boxShadow: "inset 0 0 8px rgba(0,0,0,0.6)",
          }}
        />
      ))}
      {/* Tábua */}
      <div
        style={{
          position: "absolute",
          left: 0,
          top: 0,
          width: BOARD_W,
          height: BOARD_H,
          borderRadius: 14,
          border: `7px solid ${PROP_COLORS.woodEdge}`,
          boxSizing: "border-box",
          background: wood(`linear-gradient(180deg, ${PROP_COLORS.woodLight} 0%, ${PROP_COLORS.wood} 62%, #6b4220 100%)`),
          boxShadow: "0 22px 40px rgba(0,0,0,0.65), inset 0 0 30px rgba(42,23,10,0.55), 0 0 40px rgba(255,120,30,0.25)",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          overflow: "hidden",
        }}
      >
        {/* Emendas das tábuas */}
        {[0.34, 0.67].map((k) => (
          <div key={k} style={{ position: "absolute", left: 0, right: 0, top: `${k * 100}%`, height: 3, background: "rgba(42,23,10,0.55)" }} />
        ))}
        <Nail left={14} top={14} />
        <Nail left={BOARD_W - 46} top={14} />
        <Nail left={14} top={BOARD_H - 46} />
        <Nail left={BOARD_W - 46} top={BOARD_H - 46} />
        {rows.map((r, i) => (
          <div
            key={i}
            style={{
              position: "relative",
              fontFamily: FONTS.title,
              fontWeight: 900,
              fontSize: i === 0 ? firstSize : nextSize,
              lineHeight: 1.12,
              letterSpacing: 1,
              color: PROP_COLORS.ink,
              textShadow: "0 2px 0 rgba(255,225,180,0.35), 0 -1px 0 rgba(0,0,0,0.45)",
              textAlign: "center",
              padding: "0 40px",
            }}
          >
            {r}
          </div>
        ))}
      </div>
      {tag ? (
        <div
          style={{
            position: "absolute",
            right: 10,
            top: -34,
            padding: "3px 10px",
            borderRadius: 6,
            background: "rgba(0,0,0,0.65)",
            border: `1px solid ${COLORS.gold}`,
            color: COLORS.goldPale,
            fontFamily: FONTS.body,
            fontWeight: 800,
            fontSize: TYPE.credit,
            letterSpacing: 1.5,
            textTransform: "uppercase",
          }}
        >
          Ilustração
        </div>
      ) : null}
      {sub ? (
        <div
          style={{
            position: "absolute",
            left: "50%",
            top: BOARD_H + 22,
            transform: "translateX(-50%) rotate(-2deg)",
            padding: "8px 18px",
            background: `linear-gradient(180deg, ${COLORS.parchment}, #d8c49c)`,
            color: PROP_COLORS.ink,
            fontFamily: FONTS.body,
            fontWeight: 800,
            fontStyle: "italic",
            fontSize: 32,
            whiteSpace: "nowrap",
            borderRadius: 4,
            boxShadow: "0 6px 14px rgba(0,0,0,0.6)",
          }}
        >
          {sub}
        </div>
      ) : null}
    </div>
  );
};

/** Poeira levantada quando a placa crava no chão. */
const Dust: React.FC<{ k: number }> = ({ k }) => {
  if (k <= 0 || k >= 1) return null;
  return (
    <>
      {[-1, 1].map((side) =>
        [0, 1, 2].map((n) => {
          const d = (90 + n * 70) * k;
          const size = 70 + n * 30 + k * 60;
          return (
            <div
              key={`${side}-${n}`}
              style={{
                position: "absolute",
                left: BOARD_W / 2 + side * (180 + d) - size / 2,
                top: BOARD_H + 210 - size / 2 - k * 40 * (n + 1),
                width: size,
                height: size * 0.7,
                borderRadius: "50%",
                background: "radial-gradient(ellipse, rgba(150,110,70,0.55) 0%, rgba(90,60,30,0) 70%)",
                opacity: 1 - k,
              }}
            />
          );
        }),
      )}
    </>
  );
};

/**
 * Placa: "queda" (despenca girando e crava no chão), "close" (aproximação lenta)
 * ou entrada com mola (padrão).
 */
export const SignElement: React.FC<ElementProps> = ({ g, x, y, scale, t, out, springAt }) => {
  const variant = g.variant ?? "pop";
  let dy = 0;
  let rot = g.rotate ?? -3;
  let s = scale;
  let squash = 1;
  let dust = 0;
  if (variant === "queda") {
    const k = progress(t, 0, SIGN_FALL);
    dy = -(y + 700) * (1 - easeInQuad(k));
    rot = (g.rotate ?? -3) + (1 - easeInQuad(k)) * 540;
    const land = springAt(g.at + SIGN_FALL, BOUNCE);
    squash = t >= SIGN_FALL ? interpolate(land, [0, 0.4, 1], [0.86, 1.04, 1], clamp) : 1;
    dust = progress(t, SIGN_FALL, SIGN_FALL + 0.8);
  } else if (variant === "close") {
    s = scale * interpolate(t, [0, 6], [1.18, 1.34], clamp);
    dy = interpolate(springAt(g.at), [0, 1], [80, 0]);
  } else {
    const p = springAt(g.at);
    s = scale * (0.6 + 0.4 * p);
    dy = (1 - p) * 120;
  }
  const appear = variant === "queda" ? 1 : clamp01(springAt(g.at) * 1.5);
  return (
    <At x={x} y={y + dy} scale={s} rotate={rot} opacity={appear * out}>
      <div style={{ transform: `scale(${2 - squash}, ${squash})`, transformOrigin: "50% 100%" }}>
        <Board text={g.text} sub={g.sub} tag={g.variant !== "sem-selo"} />
      </div>
      <div style={{ position: "absolute", inset: 0, transform: `rotate(${-rot}deg)` }}>
        <Dust k={dust} />
      </div>
    </At>
  );
};

/** Pincel de artista que paira ao lado e cai no instante `times[0]`. */
export const BrushElement: React.FC<ElementProps> = ({ x, y, scale, t, sceneT, out, springAt, timeOf, g }) => {
  const fallAt = timeOf(0, g.at + 2.5);
  const fall = progress(sceneT, fallAt, fallAt + 0.75);
  const hover = Math.sin(t * 3.1) * 14 * (1 - fall);
  const enter = springAt(g.at);
  const dy = hover + easeInQuad(fall) * 760 + (1 - enter) * -60;
  const rot = 24 + Math.sin(t * 2.3) * 6 + fall * 140;
  return (
    <At x={x} y={y + dy} scale={scale} rotate={rot} opacity={Math.min(enter, 1 - progress(fall, 0.7, 1)) * out}>
      <svg width={90} height={460} viewBox="0 0 90 460" style={{ overflow: "visible", filter: "drop-shadow(0 12px 14px rgba(0,0,0,0.6))" }}>
        <defs>
          <linearGradient id="brush-handle" x1="0" x2="1">
            <stop offset="0" stopColor="#3a1f0c" />
            <stop offset="0.45" stopColor="#a8682e" />
            <stop offset="1" stopColor="#3a1f0c" />
          </linearGradient>
          <linearGradient id="brush-ferrule" x1="0" x2="1">
            <stop offset="0" stopColor="#6b4a1e" />
            <stop offset="0.5" stopColor="#ffd98a" />
            <stop offset="1" stopColor="#6b4a1e" />
          </linearGradient>
        </defs>
        <path d="M33 0 Q45 -6 57 0 L52 270 L38 270 Z" fill="url(#brush-handle)" />
        <rect x={32} y={268} width={26} height={70} rx={4} fill="url(#brush-ferrule)" />
        <path d="M32 336 Q24 380 38 430 Q45 456 52 430 Q66 380 58 336 Z" fill="#3b2414" />
        <path d="M36 395 Q40 440 45 452 Q50 440 54 395 Q45 405 36 395 Z" fill={COLORS.ember} />
      </svg>
    </At>
  );
};
