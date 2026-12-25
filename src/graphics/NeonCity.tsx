import { useMemo } from "react";
import { random } from "remotion";
import { GAME_COLORS } from "../config/theme";

const V = GAME_COLORS.viceCity;
const W = 1000;
const H = 600;
const HORIZON = 430;

type Building = { x: number; w: number; h: number; pop: number | null; windows: { x: number; y: number; on: number; c: string }[]; neon?: string };

const makeBuildings = (seed: string, count: number, minH: number, maxH: number, popShare: number, density: number): Building[] => {
  const out: Building[] = [];
  let x = -20;
  for (let i = 0; i < count && x < W; i++) {
    const w = 34 + random(`${seed}-w-${i}`) * 52;
    const h = minH + random(`${seed}-h-${i}`) * (maxH - minH);
    const pop = random(`${seed}-p-${i}`) < popShare ? 0.05 + random(`${seed}-t-${i}`) * 0.85 : null;
    const windows: Building["windows"] = [];
    for (let wy = HORIZON - h + 12; wy < HORIZON - 10; wy += 16) {
      for (let wx = x + 7; wx < x + w - 8; wx += 12) {
        const r = random(`${seed}-win-${i}-${wx}-${wy}`);
        if (r < density) windows.push({ x: wx, y: wy, on: 0.35 + r, c: r < density * 0.25 ? V.cyan : r < density * 0.6 ? V.sun : V.pink });
      }
    }
    out.push({ x, w, h, pop, windows, neon: random(`${seed}-n-${i}`) < 0.5 ? V.pink : V.cyan });
    x += w + 2 + random(`${seed}-g-${i}`) * 14;
  }
  return out;
};

/**
 * Cidade neon ilustrativa (inspirada no clima de Vice City, sem reproduzir o jogo).
 * `farBlur` borra o fundo, `popIn` (0..1) faz prédios do fundo surgirem do nada e
 * `fog` encurta a distância de visão.
 */
export const NeonCity: React.FC<{
  id: string;
  width: number;
  height: number;
  farBlur?: number;
  popIn?: number;
  fog?: number;
  t?: number;
}> = ({ id, width, height, farBlur = 0, popIn = 1, fog = 0, t = 0 }) => {
  const far = useMemo(() => makeBuildings("far", 30, 70, 210, 0.45, 0.22), []);
  const mid = useMemo(() => makeBuildings("mid", 16, 150, 320, 0, 0.34), []);
  const shimmer = 0.85 + Math.sin(t * 3.1) * 0.15;
  return (
    <svg width={width} height={height} viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="xMidYMid slice" style={{ display: "block" }}>
      <defs>
        <linearGradient id={`${id}-sky`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={V.deep} />
          <stop offset="0.45" stopColor={V.purple} />
          <stop offset="0.75" stopColor={V.magenta} />
          <stop offset="1" stopColor={V.sunset} />
        </linearGradient>
        <linearGradient id={`${id}-sun`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={V.sun} />
          <stop offset="1" stopColor={V.pink} />
        </linearGradient>
        <linearGradient id={`${id}-sea`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#3a0f3f" />
          <stop offset="1" stopColor="#09040d" />
        </linearGradient>
        <linearGradient id={`${id}-fog`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={V.magenta} stopOpacity="0" />
          <stop offset="0.65" stopColor="#d57aa6" stopOpacity="0.95" />
          <stop offset="1" stopColor="#f0a0b8" stopOpacity="1" />
        </linearGradient>
        <mask id={`${id}-stripes`}>
          <rect x="0" y="0" width={W} height={H} fill="white" />
          {[0, 1, 2, 3, 4, 5].map((k) => (
            <rect key={k} x="0" y={360 + k * 16} width={W} height={3 + k * 1.6} fill="black" />
          ))}
        </mask>
        <filter id={`${id}-farblur`} x="-10%" y="-10%" width="120%" height="120%">
          <feGaussianBlur stdDeviation={farBlur} />
        </filter>
        <filter id={`${id}-midblur`} x="-10%" y="-10%" width="120%" height="120%">
          <feGaussianBlur stdDeviation={farBlur * 0.35} />
        </filter>
      </defs>
      <rect x="0" y="0" width={W} height={H} fill={`url(#${id}-sky)`} />
      {/* estrelas */}
      {new Array(40).fill(0).map((_, i) => (
        <circle key={i} cx={random(`st-x-${i}`) * W} cy={random(`st-y-${i}`) * 220} r={0.8 + random(`st-r-${i}`) * 1.4} fill="#ffe6f3" opacity={0.25 + random(`st-o-${i}`) * 0.5} />
      ))}
      <g filter={`url(#${id}-farblur)`}>
        <circle cx="690" cy="300" r="128" fill={`url(#${id}-sun)`} mask={`url(#${id}-stripes)`} />
        {far.map((b, i) => {
          const k = b.pop === null ? 1 : Math.max(0, Math.min(1, (popIn - b.pop) / 0.06));
          if (k <= 0) return null;
          const s = k < 1 ? 0.6 + 0.4 * k : 1;
          return (
            <g key={i} transform={`translate(0 ${HORIZON * (1 - s)}) scale(1 ${s})`}>
              <rect x={b.x} y={HORIZON - b.h} width={b.w} height={b.h} fill="#3c1856" />
              {b.windows.map((w, j) => (
                <rect key={j} x={w.x} y={w.y} width={5} height={7} fill={w.c} opacity={w.on * 0.55} />
              ))}
            </g>
          );
        })}
      </g>
      {fog > 0 ? <rect x="0" y={HORIZON - 260} width={W} height={262} fill={`url(#${id}-fog)`} opacity={fog} /> : null}
      <g filter={`url(#${id}-midblur)`}>
        {mid.map((b, i) => (
          <g key={i}>
            <rect x={b.x} y={HORIZON - b.h} width={b.w} height={b.h} fill="#1d0b2a" />
            <rect x={b.x} y={HORIZON - b.h} width={b.w} height={4} fill={b.neon} opacity={0.9 * shimmer} />
            {b.windows.map((w, j) => (
              <rect key={j} x={w.x} y={w.y} width={6} height={8} fill={w.c} opacity={Math.min(1, w.on)} />
            ))}
          </g>
        ))}
      </g>
      <rect x="0" y={HORIZON} width={W} height={H - HORIZON} fill={`url(#${id}-sea)`} />
      {/* reflexos na água */}
      {new Array(12).fill(0).map((_, i) => {
        const y = HORIZON + 10 + i * 13;
        const half = 160 - i * 9 + Math.sin(t * 2 + i) * 12;
        return <rect key={i} x={690 - half} y={y} width={half * 2} height={3} rx={1.5} fill={i % 3 === 0 ? V.cyan : V.pink} opacity={0.5 - i * 0.03} />;
      })}
      <Palm x={70} base={H + 10} h={430} lean={12} />
      <Palm x={955} base={H + 10} h={380} lean={-14} />
    </svg>
  );
};

/** Silhueta de coqueiro. */
export const Palm: React.FC<{ x: number; base: number; h: number; lean: number; color?: string; frondColor?: string; opacity?: number }> = ({
  x,
  base,
  h,
  lean,
  color = "#07030a",
  frondColor,
  opacity = 1,
}) => {
  const topX = x + lean * 3;
  const topY = base - h;
  const fronds = [-170, -140, -110, -70, -40, -10, 20, 165];
  return (
    <g opacity={opacity}>
      <path d={`M${x - 9} ${base} Q ${x + lean} ${base - h * 0.5} ${topX - 3} ${topY} L ${topX + 3} ${topY} Q ${x + lean + 10} ${base - h * 0.5} ${x + 9} ${base} Z`} fill={color} />
      {fronds.map((a) => {
        const rad = (a * Math.PI) / 180;
        const len = h * 0.42;
        const ex = topX + Math.cos(rad) * len;
        const ey = topY + Math.sin(rad) * len * 0.55 + len * 0.28;
        const cx = topX + Math.cos(rad) * len * 0.5;
        const cy = topY - len * 0.22;
        return <path key={a} d={`M${topX} ${topY} Q ${cx} ${cy} ${ex} ${ey} Q ${cx} ${cy + 16} ${topX} ${topY + 6} Z`} fill={frondColor ?? color} />;
      })}
    </g>
  );
};
