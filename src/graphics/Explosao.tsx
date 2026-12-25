import { AbsoluteFill, interpolate, random } from "remotion";
import { GRAPHIC_LAYOUTS } from "../config/layout";
import { COLORS, FONTS, GRADIENTS } from "../config/theme";
import { clamp, flicker } from "../lib/motion";
import type { GraphicProps } from "./common";
import { GradientText, SPRINGS, shake, useGraphicClock } from "./common";

/** Destinos dos balões (fração da área do gráfico), longe do título no centro. */
const SPOTS = [
  { x: 0.2, y: 0.08, r: -8 },
  { x: 0.78, y: 0.1, r: 7 },
  { x: 0.15, y: 0.3, r: 5 },
  { x: 0.84, y: 0.31, r: -6 },
  { x: 0.5, y: 0.0, r: -3 },
  { x: 0.28, y: 0.72, r: 6 },
  { x: 0.8, y: 0.68, r: -9 },
  { x: 0.6, y: 0.86, r: 4 },
];

const BADGES = 12;

const Bell: React.FC<{ size: number }> = ({ size }) => (
  <svg width={size} height={size} viewBox="0 0 24 24">
    <path d="M12 3 C8 3 6 6 6 10 V15 L4 18 H20 L18 15 V10 C18 6 16 3 12 3 Z" fill={COLORS.goldPale} />
    <circle cx="12" cy="20.5" r="2" fill={COLORS.goldPale} />
  </svg>
);

const isEmoji = (s: string) => !/[A-Za-zÀ-ú0-9]/.test(s);

/**
 * "As redes explodiram": notificações e balões de comentário voando do centro e a palavra
 * do título pegando fogo. itens: comentários (o 1º marca o início da explosão) ·
 * titulo: palavra em chamas (acende no gatilho).
 */
export const Explosao: React.FC<GraphicProps> = ({ graphic, durationInFrames }) => {
  const { t, pop, lin } = useGraphicClock(durationInFrames);
  const box = GRAPHIC_LAYOUTS.explosao.content;
  const items = graphic.items ?? [];
  const start = items[0]?.at ?? 0.3;
  const igniteAt = graphic.title?.at ?? start + 1;
  const cx = box.x + box.w / 2;
  const cy = box.y + box.h * 0.47;
  const sh = shake(t, igniteAt, 20, 0.5);
  const heat = lin(igniteAt, 0.35);
  const wordIn = pop(Math.max(start + 0.35, igniteAt - 0.8), SPRINGS.punch);
  const punch = t < igniteAt ? 1 : interpolate(pop(igniteAt, SPRINGS.slam), [0, 1], [1.35, 1]);
  const pulse = 0.5 + 0.5 * Math.sin(t * 9);

  return (
    <AbsoluteFill style={{ transform: `translate(${sh.x}px, ${sh.y}px)` }}>
      {/* alerta vermelho pulsando */}
      <AbsoluteFill
        style={{
          background: `radial-gradient(ellipse 70% 45% at 50% 47%, rgba(212,42,30,${0.18 + 0.14 * pulse * lin(start, 0.3)}) 0%, rgba(120,10,10,0.12) 45%, rgba(0,0,0,0) 75%)`,
        }}
      />

      {/* notificações (sino, coração, contador) espalhando */}
      {new Array(BADGES).fill(0).map((_, i) => {
        const at = start + random(`b-at-${i}`) * 1.1;
        const p = pop(at, SPRINGS.bouncy);
        if (p <= 0.001) return null;
        const ang = random(`b-ang-${i}`) * Math.PI * 2;
        const dist = (260 + random(`b-d-${i}`) * 230) * p + (t - at) * 40;
        const x = cx + Math.cos(ang) * dist * 1.05;
        const y = cy + Math.sin(ang) * dist * 0.9;
        const kind = i % 3;
        return (
          <div key={i} style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${p}) rotate(${(random(`b-r-${i}`) - 0.5) * 40}deg)` }}>
            {kind === 0 ? (
              <div style={{ width: 70, height: 70, borderRadius: "50%", background: COLORS.crimson, border: `3px solid ${COLORS.goldPale}`, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: "0 0 20px rgba(255,40,20,0.7)" }}>
                <Bell size={40} />
              </div>
            ) : kind === 1 ? (
              <div style={{ padding: "6px 14px", borderRadius: 24, background: COLORS.crimson, color: COLORS.text, fontFamily: FONTS.body, fontWeight: 900, fontSize: 30, border: `2px solid ${COLORS.goldPale}` }}>+99</div>
            ) : (
              <svg width={58} height={58} viewBox="0 0 24 24">
                <path d="M12 21 C5 15 2 12 2 8 A5 5 0 0 1 12 6 A5 5 0 0 1 22 8 C22 12 19 15 12 21 Z" fill={COLORS.crimson} stroke={COLORS.goldPale} strokeWidth={1} />
              </svg>
            )}
          </div>
        );
      })}

      {/* balões de comentário */}
      {items.map((it, i) => {
        const spot = SPOTS[i % SPOTS.length];
        const p = pop(it.at, SPRINGS.bouncy);
        if (p <= 0.001) return null;
        const tx = box.x + spot.x * box.w;
        const ty = box.y + spot.y * box.h;
        const drift = (t - it.at) * 18;
        const x = interpolate(p, [0, 1], [cx, tx]) + Math.sign(tx - cx) * drift;
        const y = interpolate(p, [0, 1], [cy, ty]) + Math.sin(t * 2 + i) * 6;
        const emoji = isEmoji(it.text);
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: y,
              transform: `translate(-50%, 0) rotate(${spot.r}deg) scale(${0.3 + 0.7 * p})`,
              opacity: Math.min(1, p * 1.6),
            }}
          >
            {emoji ? (
              <div style={{ fontSize: 86, lineHeight: 1, filter: "drop-shadow(0 6px 10px rgba(0,0,0,0.6))" }}>{it.text}</div>
            ) : (
              <div style={{ position: "relative" }}>
                <div
                  style={{
                    padding: "12px 22px",
                    borderRadius: 26,
                    background: "linear-gradient(180deg, #2b1a14 0%, #140b08 100%)",
                    border: `3px solid ${i % 2 ? COLORS.crimson : COLORS.gold}`,
                    boxShadow: "0 12px 30px rgba(0,0,0,0.7)",
                    fontFamily: FONTS.body,
                    fontWeight: 900,
                    fontSize: 38,
                    color: COLORS.text,
                    whiteSpace: "nowrap",
                    textTransform: "uppercase",
                  }}
                >
                  {it.text}
                </div>
                <div
                  style={{
                    position: "absolute",
                    left: 36,
                    bottom: -16,
                    width: 0,
                    height: 0,
                    borderLeft: "14px solid transparent",
                    borderRight: "14px solid transparent",
                    borderTop: `18px solid ${i % 2 ? COLORS.crimson : COLORS.gold}`,
                  }}
                />
              </div>
            )}
          </div>
        );
      })}

      {/* palavra em chamas */}
      {graphic.title ? (
        <div style={{ position: "absolute", left: cx, top: cy, transform: `translate(-50%, -50%) scale(${(0.6 + 0.4 * wordIn) * punch})`, opacity: Math.min(1, wordIn * 1.5) }}>
          <svg width={1000} height={420} viewBox="0 0 1000 420" style={{ position: "absolute", left: "50%", marginLeft: -500, top: -238, overflow: "visible" }}>
            <defs>
              <linearGradient id="flame" x1="0" y1="1" x2="0" y2="0">
                <stop offset="0" stopColor="#fff3c4" />
                <stop offset="0.3" stopColor="#ffae42" />
                <stop offset="0.65" stopColor="#ff5a1a" />
                <stop offset="1" stopColor="#b3141b" stopOpacity="0" />
              </linearGradient>
            </defs>
            {new Array(13).fill(0).map((_, i) => {
              const x = 70 + i * 72 + (random(`fx-${i}`) - 0.5) * 30;
              const h = heat * (120 + random(`fh-${i}`) * 150) * (0.7 + 0.45 * flicker(t * 1.3, i * 1.7));
              const w = 60 + random(`fw-${i}`) * 40;
              const sway = Math.sin(t * 7 + i) * 12;
              const base = 330;
              return (
                <path
                  key={i}
                  d={`M${x - w / 2} ${base} Q ${x - w / 2} ${base - h * 0.5} ${x + sway} ${base - h} Q ${x + w / 2} ${base - h * 0.5} ${x + w / 2} ${base} Z`}
                  fill="url(#flame)"
                  opacity={0.9}
                  style={{ mixBlendMode: "screen" }}
                />
              );
            })}
          </svg>
          <GradientText
            size={112}
            maxWidth={1000}
            gradient={heat > 0 ? GRADIENTS.fireText : "linear-gradient(180deg, #6a2a1a 0%, #3a1208 100%)"}
            glow={`rgba(255,${80 + 60 * heat},20,${0.3 + 0.5 * heat})`}
            style={{ position: "relative", filter: `drop-shadow(0 6px 0 rgba(0,0,0,0.9)) drop-shadow(0 0 ${20 + 30 * heat}px rgba(255,90,20,${0.4 + 0.5 * heat}))` }}
          >
            {graphic.title.text}
          </GradientText>
        </div>
      ) : null}

      {/* brasas subindo da palavra */}
      {heat > 0
        ? new Array(26).fill(0).map((_, i) => {
            const life = 0.9 + random(`e-l-${i}`) * 0.8;
            const k = ((t - igniteAt + random(`e-o-${i}`) * life) % life) / life;
            const x = cx + (random(`e-x-${i}`) - 0.5) * 820 + Math.sin(t * 3 + i) * 14;
            const y = cy - 40 - k * (220 + random(`e-h-${i}`) * 200);
            return (
              <div
                key={i}
                style={{
                  position: "absolute",
                  left: x,
                  top: y,
                  width: 7,
                  height: 7,
                  borderRadius: "50%",
                  background: "radial-gradient(circle, #fff3c4 0%, #ffae42 50%, rgba(255,90,20,0) 100%)",
                  boxShadow: "0 0 14px rgba(255,130,40,0.9)",
                  opacity: Math.sin(Math.PI * k) * heat * interpolate(t, [igniteAt, igniteAt + 0.1], [0, 1], clamp),
                }}
              />
            );
          })
        : null}
    </AbsoluteFill>
  );
};
