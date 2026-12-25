import { AbsoluteFill, interpolate } from "remotion";
import { Plaque } from "../components/Plaque";
import { GRAPHIC_LAYOUTS } from "../config/layout";
import { COLORS, FONTS } from "../config/theme";
import { norm } from "../lib/text";
import type { GraphicProps } from "./common";
import { SPRINGS, useGraphicClock } from "./common";

const CARD = { w: 226, h: 350 };
const FAN = [
  { r: -8, dy: 26 },
  { r: 0, dy: 0 },
  { r: 8, dy: 26 },
];

/** Ícone da carta pela palavra principal (lugar, horário/hora, clima/tempo). */
const CardIcon: React.FC<{ word: string; size: number }> = ({ word, size }) => {
  const w = norm(word);
  const ink = "#3b2410";
  if (/hora|horario|tempo de jogo|noite|dia/.test(w)) {
    return (
      <svg width={size} height={size} viewBox="0 0 48 48">
        <circle cx="24" cy="24" r="19" fill="none" stroke={ink} strokeWidth="4" />
        <path d="M24 12 V24 L32 30" fill="none" stroke={COLORS.blood} strokeWidth="4" strokeLinecap="round" />
      </svg>
    );
  }
  if (/clima|tempo|chuva|sol/.test(w)) {
    return (
      <svg width={size} height={size} viewBox="0 0 48 48">
        <circle cx="18" cy="18" r="8" fill={COLORS.ember} />
        {[0, 45, 90, 135, 180, 225, 270, 315].map((a) => (
          <rect key={a} x="17" y="3" width="2.4" height="5" fill={COLORS.ember} transform={`rotate(${a} 18 18)`} />
        ))}
        <path d="M14 38 A7 7 0 0 1 16 25 A9 9 0 0 1 33 23 A7 7 0 0 1 36 38 Z" fill="#6b5a4a" stroke={ink} strokeWidth="2" />
      </svg>
    );
  }
  return (
    <svg width={size} height={size} viewBox="0 0 48 48">
      <path d="M24 44 C24 44 9 28 9 18 A15 15 0 0 1 39 18 C39 28 24 44 24 44 Z" fill={COLORS.blood} stroke={ink} strokeWidth="2" />
      <circle cx="24" cy="18" r="6" fill="#f3e6c8" />
    </svg>
  );
};

const Back: React.FC = () => (
  <div style={{ position: "absolute", inset: 0, borderRadius: 18, background: `linear-gradient(160deg, ${COLORS.crimson} 0%, #5a080c 100%)`, border: `5px solid ${COLORS.gold}`, boxShadow: "inset 0 0 0 4px #5a2a0e, inset 0 0 40px rgba(0,0,0,0.6)", display: "flex", alignItems: "center", justifyContent: "center" }}>
    <svg width={140} height={140} viewBox="0 0 48 48">
      {new Array(12).fill(0).map((_, i) => (
        <path key={i} d="M24 4 L26 14 L22 14 Z" fill={COLORS.gold} transform={`rotate(${i * 30} 24 24)`} />
      ))}
      <circle cx="24" cy="24" r="9" fill={COLORS.gold} />
      <circle cx="24" cy="24" r="5" fill={COLORS.blood} />
    </svg>
  </div>
);

const Face: React.FC<{ text: string }> = ({ text }) => {
  const [first, ...rest] = text.split(/\s+/);
  const main = rest.join(" ") || first;
  const size = Math.min(44, Math.floor(188 / (main.length * 0.78)));
  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        borderRadius: 18,
        background: "radial-gradient(ellipse at 50% 40%, #f6ead0 0%, #e2c896 70%, #c9a46a 100%)",
        border: `5px solid ${COLORS.gold}`,
        boxShadow: "inset 0 0 0 4px #7a4a16, inset 0 0 30px rgba(110,60,20,0.45)",
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        gap: 10,
      }}
    >
      <CardIcon word={main} size={104} />
      {rest.length ? <div style={{ fontFamily: FONTS.body, fontWeight: 900, fontSize: 30, letterSpacing: 2, color: "#7a4a24" }}>{first}</div> : null}
      <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: size, color: "#2e1b0c", letterSpacing: 1 }}>{main}</div>
    </div>
  );
};

/**
 * Três cartas em leque que viram uma a uma. titulo: placa · itens: texto de cada carta
 * ("MESMO LUGAR": a 1ª palavra fica pequena; o ícone sai da palavra principal).
 */
export const Cartas: React.FC<GraphicProps> = ({ graphic, durationInFrames }) => {
  const { t, pop } = useGraphicClock(durationInFrames);
  const box = GRAPHIC_LAYOUTS.cartas.content;
  const items = graphic.items ?? [];
  const slot = box.w / Math.max(1, items.length);
  return (
    <AbsoluteFill>
      {graphic.title ? <Plaque oneLine text={graphic.title.text} y={box.y - 105} progress={pop(graphic.title.at)} /> : null}
      {items.map((it, i) => {
        const fan = FAN[i % FAN.length];
        const enter = pop(0.08 + i * 0.1, SPRINGS.punch);
        const flip = pop(it.at - 0.12, { damping: 14, stiffness: 150, mass: 0.7 });
        const angle = interpolate(flip, [0, 1], [180, 0]);
        const faceUp = angle < 90;
        const glow = faceUp ? 0.5 + 0.5 * Math.sin((t - it.at) * 5) : 0;
        const cx = box.x + slot * i + slot / 2;
        const cy = box.y + box.h / 2 + fan.dy + Math.sin(t * 1.6 + i) * 5;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: cx - CARD.w / 2,
              top: cy - CARD.h / 2,
              width: CARD.w,
              height: CARD.h,
              opacity: Math.min(1, enter * 1.5),
              transform: `translateY(${(1 - enter) * 420}px) rotate(${fan.r}deg) perspective(1200px) rotateY(${angle}deg) scale(${1 + 0.08 * Math.sin(Math.PI * flip)})`,
              filter: `drop-shadow(0 18px 26px rgba(0,0,0,0.7)) drop-shadow(0 0 ${10 + 20 * glow}px rgba(255,150,40,${faceUp ? 0.6 : 0.25}))`,
            }}
          >
            {faceUp ? <Face text={it.text} /> : <Back />}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};
