import { AbsoluteFill, interpolate, random } from "remotion";
import { FIRE, GRAPHIC_LAYOUTS } from "../config/layout";
import { COLORS, FONTS, TEXT_SHADOW } from "../config/theme";
import { clamp } from "../lib/motion";
import { useFitSize } from "../lib/use-fit-size";
import type { GraphicProps } from "./common";
import { Chip, SPRINGS, useGraphicClock } from "./common";

/** Faíscas extras subindo da fogueira (mais rápidas e brilhantes que as brasas do cenário). */
const Sparks: React.FC<{ t: number; strength: number }> = ({ t, strength }) => (
  <AbsoluteFill style={{ pointerEvents: "none" }}>
    {new Array(46).fill(0).map((_, i) => {
      const life = 1.2 + random(`sp-l-${i}`) * 1.4;
      const k = ((t + random(`sp-o-${i}`) * life) % life) / life;
      const x = FIRE.x + (random(`sp-x-${i}`) - 0.5) * 220 * (0.4 + k) + Math.sin((t + i) * 4) * 18 * k;
      const y = FIRE.y - 60 - k * (500 + random(`sp-h-${i}`) * 650);
      const size = 3 + random(`sp-s-${i}`) * 5;
      return (
        <div
          key={i}
          style={{
            position: "absolute",
            left: x,
            top: y,
            width: size,
            height: size * 2.2,
            borderRadius: "50%",
            background: "radial-gradient(circle, #fff6d0 0%, #ffb347 45%, rgba(255,90,20,0) 100%)",
            boxShadow: `0 0 ${size * 3}px rgba(255,150,50,0.95)`,
            opacity: Math.sin(Math.PI * k) * strength,
          }}
        />
      );
    })}
  </AbsoluteFill>
);

/**
 * Pergunta final com duas opções que surgem como botões, perto da fogueira.
 * titulo: chamada ("E VOCÊ?") · itens: as duas opções (entre elas, "OU").
 */
export const Escolha: React.FC<GraphicProps> = ({ graphic, durationInFrames }) => {
  const { t, pop, lin, seconds } = useGraphicClock(durationInFrames);
  const box = GRAPHIC_LAYOUTS.escolha.content;
  const items = graphic.items ?? [];
  const head = pop(graphic.title?.at ?? 0.1);
  const titleSize = useFitSize(graphic.title?.text ?? "", 74, 940, { tracking: 4 });
  const chipSize = useFitSize(items.map((it) => it.text), 72, 780, { family: FONTS.body, tracking: 1.5, uppercase: true });
  const last = items.at(-1)?.at ?? seconds * 0.6;
  const cta = pop(last + 0.7, SPRINGS.punch);
  return (
    <AbsoluteFill>
      <Sparks t={t} strength={lin(0, 0.6)} />
      <div style={{ position: "absolute", left: box.x, top: box.y, width: box.w, display: "flex", flexDirection: "column", alignItems: "center", gap: 18 }}>
        {graphic.title ? (
          <div style={{ fontFamily: FONTS.title, fontWeight: 900, whiteSpace: "nowrap", fontSize: titleSize, color: COLORS.emberSoft, letterSpacing: 4, textShadow: TEXT_SHADOW.warmGlow, opacity: head, transform: `translateY(${(1 - head) * -30}px)` }}>
            {graphic.title.text}
          </div>
        ) : null}
        {items.map((it, i) => {
          const p = pop(it.at - 0.05, SPRINGS.bouncy);
          const press = interpolate(t - it.at, [0.35, 0.45, 0.6], [1, 0.94, 1], clamp);
          const pulse = 1 + 0.025 * Math.sin((t - it.at) * 5 + i);
          return (
            <div key={i} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
              {i > 0 ? (
                <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: 48, color: COLORS.gold, textShadow: TEXT_SHADOW.strong, opacity: p }}>OU</div>
              ) : null}
              <div style={{ opacity: Math.min(1, p * 1.5), transform: `scale(${(0.4 + 0.6 * p) * press * pulse})` }}>
                <Chip tone={i === 0 ? "gold" : "alert"} size={i === 0 ? chipSize : Math.min(60, chipSize)} style={{ padding: "18px 54px", borderRadius: 30, justifyContent: "center" }}>
                  {it.text}
                </Chip>
              </div>
            </div>
          );
        })}
        <div style={{ marginTop: 14, opacity: cta, transform: `scale(${0.6 + 0.4 * cta})` }}>
          <Chip tone="dark" size={34} style={{ color: COLORS.goldPale, borderRadius: 40 }}>
            Conta nos comentários
          </Chip>
        </div>
      </div>
    </AbsoluteFill>
  );
};
