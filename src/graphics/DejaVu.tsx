import { AbsoluteFill, interpolate, random } from "remotion";
import { IllustrativeSeal } from "../components/MediaView";
import { Panel } from "../components/Panel";
import { Plaque } from "../components/Plaque";
import { GRAPHIC_LAYOUTS } from "../config/layout";
import { COLORS, FONTS, GAME_COLORS, TEXT_SHADOW } from "../config/theme";
import { clamp } from "../lib/motion";
import { useFitSize } from "../lib/use-fit-size";
import type { GraphicProps } from "./common";
import { Chip, GradientText, SPRINGS, splitTitle, useGraphicClock } from "./common";

const WEST = GAME_COLORS.western;

/** Paisagem de faroeste ilustrativa (mesas, cactos e sol baixo), em sépia. */
const Western: React.FC<{ w: number; h: number }> = ({ w, h }) => (
  <svg width={w} height={h} viewBox="0 0 860 540" preserveAspectRatio="xMidYMid slice" style={{ display: "block" }}>
    <defs>
      <linearGradient id="west-sky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#b9672e" />
        <stop offset="0.6" stopColor={WEST.sky} />
        <stop offset="1" stopColor="#f6d79c" />
      </linearGradient>
      <linearGradient id="west-ground" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={WEST.dust} />
        <stop offset="1" stopColor="#6e3b1f" />
      </linearGradient>
    </defs>
    <rect width="860" height="540" fill="url(#west-sky)" />
    <circle cx="560" cy="300" r="70" fill="#fff0c8" opacity="0.95" />
    <path d="M0 330 L60 330 L80 250 L210 250 L232 330 L420 330 L436 290 L520 290 L534 330 L860 330 L860 540 L0 540 Z" fill={WEST.rock} opacity="0.75" />
    <path d="M600 330 L640 230 L760 230 L790 330 Z" fill={WEST.rock} />
    <rect y="330" width="860" height="210" fill="url(#west-ground)" />
    {[
      { x: 140, s: 1.2 },
      { x: 700, s: 0.9 },
      { x: 420, s: 0.6 },
    ].map((c) => (
      <g key={c.x} transform={`translate(${c.x} ${470 - 40 * (1.2 - c.s)}) scale(${c.s})`} fill={WEST.shadow}>
        <rect x="-10" y="-120" width="20" height="130" rx="10" />
        <path d="M-10 -60 H-34 V-96 A10 10 0 0 1 -14 -96 V-76 H-10 Z" />
        <path d="M10 -40 H34 V-84 A10 10 0 0 0 14 -84 V-56 H10 Z" />
      </g>
    ))}
    <path d="M0 480 Q 200 455 430 470 T 860 465 L860 540 L0 540 Z" fill="#5a2e15" opacity="0.6" />
  </svg>
);

/** Chapéu de caubói desenhado (genérico). */
const CowboyHat: React.FC<{ size: number }> = ({ size }) => (
  <svg width={size} height={size * 0.55} viewBox="0 0 300 165">
    <path d="M10 118 C40 150 110 150 150 138 C190 150 260 150 290 118 C270 128 230 130 210 116 L90 116 C70 130 30 128 10 118 Z" fill="#6b3f1d" stroke="#2a1608" strokeWidth="4" />
    <path d="M90 118 C84 70 96 26 124 20 C138 30 150 30 150 30 C150 30 162 30 176 20 C204 26 216 70 210 118 C180 126 120 126 90 118 Z" fill="#8a5428" stroke="#2a1608" strokeWidth="4" />
    <path d="M92 100 C130 110 170 110 208 100 L210 116 C170 126 130 126 90 116 Z" fill="#3a1e0c" />
    <path d="M124 20 C140 34 160 34 176 20" fill="none" stroke="#5a3214" strokeWidth="5" />
  </svg>
);

/**
 * "Já aconteceu antes": chapéu de caubói cai sobre uma moldura de déjà vu com efeito de fita
 * rebobinando até o caso anterior. titulo: "TEXTO / DESTAQUE" · rotulos: etiqueta do caso ·
 * nota: "2026 → 2019" (contador da fita).
 */
export const DejaVu: React.FC<GraphicProps> = ({ graphic, durationInFrames }) => {
  const { t, pop, lin } = useGraphicClock(durationInFrames);
  const box = GRAPHIC_LAYOUTS.dejavu.content;
  const tag = graphic.labels?.[0];
  // nota "2026 → 2019": contador da fita rebobinando de um ano ao outro
  const span = graphic.note?.match(/(\d{4})\D+(\d{4})/);
  const rewind = lin(0.15, 1.3);
  const rewinding = rewind > 0 && rewind < 1;
  const year = span ? Math.round(interpolate(rewind, [0, 1], [Number(span[1]), Number(span[2])])) : null;
  const enter = pop(0);
  const hat = pop(0.05, SPRINGS.bouncy);
  const hatY = interpolate(hat, [0, 1], [-520, 0]);
  const hatR = interpolate(hat, [0, 1], [-50, -14]);
  const band = ((t * 1100) % (box.h + 200)) - 100;
  const jitter = rewinding ? Math.sin(t * 60) * 4 : 0;
  const [lead, name] = splitTitle(graphic.title?.text ?? "");
  const leadSize = useFitSize(lead ?? "", 54, 980, { family: FONTS.body, uppercase: true });
  const tp = pop(graphic.title?.at ?? 1.5, SPRINGS.punch);

  return (
    <AbsoluteFill>
      <Plaque oneLine text="Déjà vu" y={box.y - 112} progress={pop(0.25)} />
      <Panel style={{ left: box.x, top: box.y, width: box.w, height: box.h, opacity: enter, transform: `scale(${0.9 + 0.1 * enter})` }}>
        <div style={{ position: "absolute", inset: 0, transform: `translateX(${jitter}px)`, filter: `sepia(${0.35 + 0.4 * rewind}) contrast(1.05)` }}>
          <Western w={box.w - 10} h={box.h - 10} />
        </div>
        {/* linhas de varredura e faixa de rebobinar */}
        <AbsoluteFill style={{ background: "repeating-linear-gradient(0deg, rgba(0,0,0,0.18) 0 2px, rgba(0,0,0,0) 2px 5px)", opacity: 0.7 }} />
        {rewinding ? (
          <>
            <div style={{ position: "absolute", left: 0, right: 0, top: box.h - band, height: 46, background: "linear-gradient(180deg, rgba(255,240,200,0) 0%, rgba(255,240,200,0.55) 45%, rgba(255,240,200,0) 100%)", filter: "blur(1px)" }} />
            {new Array(6).fill(0).map((_, i) => (
              <div key={i} style={{ position: "absolute", left: random(`rw-${i}-${Math.floor(t * 12)}`) * box.w * 0.6, top: random(`rh-${i}-${Math.floor(t * 12)}`) * box.h, width: 120 + random(`rl-${i}`) * 260, height: 3, background: "rgba(255,245,220,0.7)" }} />
            ))}
          </>
        ) : null}
        <AbsoluteFill style={{ boxShadow: "inset 0 0 90px rgba(40,15,5,0.85)" }} />
        <div style={{ position: "absolute", left: 22, top: 18, fontFamily: FONTS.body, fontWeight: 900, fontSize: 34, color: "#fff3dc", textShadow: TEXT_SHADOW.strong, opacity: rewinding ? 0.6 + 0.4 * Math.sign(Math.sin(t * 14)) : 0.9 }}>
          {rewinding ? "◀◀ REBOBINANDO" : "▶ PLAY"}
        </div>
        {year ? (
          <div style={{ position: "absolute", right: 24, top: 14, fontFamily: FONTS.title, fontWeight: 900, fontSize: 48, color: COLORS.goldPale, textShadow: TEXT_SHADOW.strong }}>{year}</div>
        ) : null}
        {tag ? (
          <div style={{ position: "absolute", right: 18, bottom: 18, transform: `scale(${pop(tag.at, SPRINGS.punch)})`, transformOrigin: "right bottom" }}>
            <Chip tone="dark" size={30} style={{ color: COLORS.goldPale }}>
              {tag.text}
            </Chip>
          </div>
        ) : null}
        <IllustrativeSeal style={{ top: "auto", bottom: 18, left: 18 }} />
      </Panel>
      {/* chapéu que cai e pousa no canto da moldura */}
      <div style={{ position: "absolute", left: box.x - 60, top: box.y - 120 + hatY, transform: `rotate(${hatR}deg)`, filter: "drop-shadow(0 18px 18px rgba(0,0,0,0.6))" }}>
        <CowboyHat size={300} />
      </div>
      {/* título */}
      <div style={{ position: "absolute", left: 0, right: 0, top: box.y + box.h + 22, display: "flex", flexDirection: "column", alignItems: "center", opacity: Math.min(1, tp * 1.4), transform: `translateY(${(1 - tp) * 40}px)` }}>
        <div style={{ fontFamily: FONTS.body, fontWeight: 900, whiteSpace: "nowrap", fontSize: leadSize, color: COLORS.text, textShadow: TEXT_SHADOW.strong, textTransform: "uppercase" }}>{lead}</div>
        {name ? (
          <GradientText size={112} style={{ transform: `scale(${0.7 + 0.3 * tp})` }}>
            {name}
          </GradientText>
        ) : null}
      </div>
      <AbsoluteFill style={{ background: "#fff3dc", mixBlendMode: "screen", opacity: interpolate(t, [1.45, 1.5, 1.7], [0, 0.18, 0], clamp) }} />
    </AbsoluteFill>
  );
};
