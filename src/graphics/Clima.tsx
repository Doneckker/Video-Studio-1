import { AbsoluteFill, interpolate, random } from "remotion";
import { IllustrativeSeal } from "../components/MediaView";
import { FRAME_BANNER, GRAPHIC_LAYOUTS } from "../config/layout";
import { COLORS, FONTS, GAME_COLORS, TEXT_SHADOW } from "../config/theme";
import { clamp } from "../lib/motion";
import { useFitSize } from "../lib/use-fit-size";
import type { GraphicProps } from "./common";
import { GradientText, SPRINGS, splitTitle, useGraphicClock } from "./common";
import { Palm } from "./NeonCity";

const V = GAME_COLORS.viceCity;
const W = 824;
const H = 474;
const VP = { x: 412, y: 196 };
/** Projeção de um ponto do plano da frente (x, y) recuado `z` em direção ao ponto de fuga. */
const P = (x: number, y: number, z: number) => {
  const f = 1 / (1 + z);
  return { x: VP.x + (x - VP.x) * f, y: VP.y + (y - VP.y) * f };
};
const poly = (pts: { x: number; y: number }[]) => pts.map((p) => `${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(" ");

const hex = (c: string) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
const mix = (a: string, b: string, k: number) => {
  const A = hex(a);
  const B = hex(b);
  return `rgb(${A.map((v, i) => Math.round(v + (B[i] - v) * k)).join(",")})`;
};

const SEGMENTS = [0, 0.7, 1.5, 2.6, 4.2, 7, 14];
const FACADES = ["#f6a5c0", "#9fe3d0", "#ffc89a", "#c8a8f0", "#f5e6c4", "#f6a5c0"];

/** Rua ilustrativa em perspectiva; `w` = 0 sol forte, 1 céu nublado. */
const Street: React.FC<{ w: number; t: number }> = ({ w, t }) => {
  const sun = 1 - w;
  const side = (xw: number, flip: number) =>
    SEGMENTS.slice(0, -1).map((z0, i) => {
      const z1 = SEGMENTS[i + 1] - 0.08;
      const h = 380 + random(`bh-${flip}-${i}`) * 420;
      const top0 = P(xw, H - h, z0);
      const top1 = P(xw, H - h, z1);
      const bot0 = P(xw, H, z0);
      const bot1 = P(xw, H, z1);
      const color = FACADES[(i + (flip > 0 ? 2 : 0)) % FACADES.length];
      const windows = [];
      for (let r = 0; r < 4; r++) {
        for (let c = 0; c < 3; c++) {
          const zz0 = z0 + ((z1 - z0) * (c + 0.25)) / 3;
          const zz1 = z0 + ((z1 - z0) * (c + 0.75)) / 3;
          const y0 = H - h * (0.2 + r * 0.19);
          const y1 = y0 + h * 0.1;
          windows.push(<polygon key={`${r}-${c}`} points={poly([P(xw, y0, zz0), P(xw, y0, zz1), P(xw, y1, zz1), P(xw, y1, zz0)])} fill="#2b3a4a" opacity={0.55} />);
        }
      }
      const neon = i % 2 === 0;
      const ny = H - h * 0.86;
      return (
        <g key={`${flip}-${i}`}>
          <polygon points={poly([top0, top1, bot1, bot0])} fill={color} />
          {windows}
          {neon ? (
            <polygon
              points={poly([P(xw, ny, z0 + 0.05), P(xw, ny, z1 - 0.05), P(xw, ny + 16, z1 - 0.05), P(xw, ny + 16, z0 + 0.05)])}
              fill={i % 4 === 0 ? V.pink : V.cyan}
              style={{ filter: `drop-shadow(0 0 ${4 + 6 * w}px ${i % 4 === 0 ? V.pink : V.cyan})` }}
            />
          ) : null}
        </g>
      );
    });
  const roadL = 210;
  const roadR = 614;
  const far = 60;
  const sky0 = mix("#1f86e0", "#565e68", w);
  const sky1 = mix("#a8ecff", "#a2a8ae", w);
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ display: "block", filter: `saturate(${1.25 - 0.6 * w}) brightness(${1.06 - 0.2 * w}) contrast(${1.08 - 0.12 * w})` }}>
      <defs>
        <linearGradient id="clima-sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={sky0} />
          <stop offset="1" stopColor={sky1} />
        </linearGradient>
        <radialGradient id="clima-sun">
          <stop offset="0" stopColor="#fffbe6" />
          <stop offset="0.35" stopColor="#ffe58a" stopOpacity="0.9" />
          <stop offset="1" stopColor="#ffd36e" stopOpacity="0" />
        </radialGradient>
      </defs>
      <rect x="0" y="0" width={W} height={H} fill="url(#clima-sky)" />
      <circle cx="610" cy="70" r={120} fill="url(#clima-sun)" opacity={sun} />
      <circle cx="610" cy="70" r={30} fill="#fffdf0" opacity={sun} />
      {/* nuvens: brancas e poucas no sol; cinzas e fechadas no nublado */}
      {new Array(9).fill(0).map((_, i) => {
        const x = ((random(`cx-${i}`) * 1000 + t * 14 * (0.5 + random(`cs-${i}`))) % 1000) - 90;
        const y = 22 + random(`cy-${i}`) * 120;
        const s = 0.7 + random(`cz-${i}`) * 0.9;
        const visible = i < 3 ? 0.55 * sun + w : w;
        return (
          <g key={i} opacity={Math.min(1, visible)} transform={`translate(${x} ${y}) scale(${s})`}>
            {[0, 34, 70, 102].map((dx, j) => (
              <ellipse key={j} cx={dx} cy={j % 2 ? -10 : 0} rx={44} ry={26} fill={mix("#ffffff", "#7d848b", w)} />
            ))}
          </g>
        );
      })}
      <polygon points={poly([P(0, H, 0), P(roadL, H, 0), P(roadL, H, far), P(0, H, far)])} fill="#c9b49c" />
      <polygon points={poly([P(roadR, H, 0), P(W, H, 0), P(W, H, far), P(roadR, H, far)])} fill="#c9b49c" />
      <polygon points={poly([P(roadL, H, 0), P(roadR, H, 0), P(roadR, H, far), P(roadL, H, far)])} fill="#3d3c44" />
      {new Array(12).fill(0).map((_, i) => {
        const z0 = i * 0.9 + ((t * 2.2) % 0.9);
        return <polygon key={i} points={poly([P(406, H, z0), P(418, H, z0), P(418, H, z0 + 0.4), P(406, H, z0 + 0.4)])} fill="#f2d36b" opacity={0.9} />;
      })}
      {/* sombras duras do sol na rua */}
      <polygon points={poly([P(roadR, H, 0), P(roadR - 150, H, 0), P(roadR - 40, H, far), P(roadR, H, far)])} fill="#0c0a14" opacity={0.42 * sun} />
      {side(60, -1)}
      {side(W - 60, 1)}
      {[5.5, 2.7, 1.2, 0.25].flatMap((z, i) =>
        [130, W - 130].map((xw, k) => {
          const b = P(xw, H + 6, z);
          const f = 1 / (1 + z);
          const shadow = P(xw - 120, H + 6, z + 0.25);
          return (
            <g key={`${i}-${k}`}>
              <ellipse cx={(b.x + shadow.x) / 2} cy={(b.y + shadow.y) / 2} rx={70 * f} ry={10 * f} fill="#0c0a14" opacity={0.4 * sun} />
              <Palm x={b.x} base={b.y} h={330 * f} lean={(k ? -6 : 6) * f} color="#3b2a1c" frondColor={mix("#2f8d3e", "#3c5a40", w)} />
            </g>
          );
        }),
      )}
    </svg>
  );
};

/**
 * "O culpado: o clima": a mesma rua alternando entre sol forte e céu nublado, dentro do
 * quadro oficial. titulo: "PARTE 1: PARTE 2" (a 1ª entra com o 1º rótulo, a 2ª no gatilho) ·
 * rotulos: [estado 1 (gatilho = 1ª parte do título), estado 2 (gatilho = início do ciclo)].
 */
export const Clima: React.FC<GraphicProps> = ({ graphic, durationInFrames }) => {
  const { t, pop, lin } = useGraphicClock(durationInFrames);
  const box = GRAPHIC_LAYOUTS.clima.content;
  const [l1, l2] = graphic.labels ?? [];
  const [part1, part2] = splitTitle(graphic.title?.text ?? "");
  const part1Size = useFitSize(part1 ?? "", 52, 980, { tracking: 2 });
  const cycleAt = l2?.at ?? 2.5;
  const PERIOD = 1.0;
  let w = 0;
  let flash = 0;
  if (t >= cycleAt) {
    const ph = (t - cycleAt) % PERIOD;
    w = ph < PERIOD / 2 ? interpolate(ph, [0, 0.14], [0, 1], clamp) : interpolate(ph, [PERIOD / 2, PERIOD / 2 + 0.14], [1, 0], clamp);
    const d = Math.min(ph, Math.abs(ph - PERIOD / 2));
    flash = interpolate(d, [0, 0.12], [0.22, 0], clamp);
  }
  const reveal = pop(0, SPRINGS.enter);
  const state = w >= 0.5 ? (l2?.text ?? "Nublado") : (l1?.text ?? "Sol");
  const p1 = pop(l1?.at ?? 0.2);
  const p2 = pop(graphic.title?.at ?? 1, SPRINGS.punch);
  const stateIn = lin(0.2, 0.3);

  return (
    <AbsoluteFill>
      <div
        style={{
          position: "absolute",
          left: box.x,
          top: box.y,
          width: box.w,
          height: box.h,
          overflow: "hidden",
          borderRadius: 6,
          clipPath: `inset(${interpolate(reveal, [0, 1], [50, 0])}% 0 ${interpolate(reveal, [0, 1], [50, 0])}% 0)`,
        }}
      >
        <div style={{ transform: `scale(${1.02 + 0.04 * lin(0, 6)})`, transformOrigin: "50% 45%" }}>
          <Street w={w} t={t} />
        </div>
        <AbsoluteFill style={{ background: "#fff", opacity: flash, pointerEvents: "none" }} />
        <AbsoluteFill style={{ boxShadow: "inset 0 0 70px rgba(0,0,0,0.55)" }} />
        <IllustrativeSeal />
      </div>
      {/* estado atual na faixa do quadro */}
      <div
        style={{
          position: "absolute",
          left: FRAME_BANNER.x,
          top: FRAME_BANNER.y,
          width: FRAME_BANNER.w,
          height: FRAME_BANNER.h,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          gap: 14,
          fontFamily: FONTS.title,
          fontWeight: 900,
          fontSize: 36,
          letterSpacing: 3,
          color: w >= 0.5 ? "#d9dde2" : COLORS.goldPale,
          textShadow: TEXT_SHADOW.strong,
          opacity: stateIn,
        }}
      >
        <span style={{ fontSize: 34 }}>{w >= 0.5 ? "☁" : "☀"}</span>
        {state}
      </div>
      {/* título acima do quadro */}
      <div style={{ position: "absolute", left: 0, right: 0, top: 222, display: "flex", flexDirection: "column", alignItems: "center" }}>
        {part1 ? (
          <div style={{ fontFamily: FONTS.title, fontWeight: 900, whiteSpace: "nowrap", fontSize: part1Size, color: COLORS.text, textShadow: TEXT_SHADOW.strong, letterSpacing: 2, opacity: p1, transform: `translateY(${(1 - p1) * -24}px)` }}>
            {part1}
          </div>
        ) : null}
        {part2 ? (
          <GradientText size={104} style={{ marginTop: -2, opacity: Math.min(1, p2 * 1.4), transform: `scale(${0.5 + 0.5 * p2})` }}>
            {part2}
          </GradientText>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};
