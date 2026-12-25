import { Easing, interpolate, random } from "remotion";
import { VIDEO } from "../config/video";
import { FONTS, STORE } from "../config/theme";
import { clamp } from "../lib/motion";
import { useFitSize } from "../lib/use-fit-size";
import { CASE_RATIO, GameCase } from "./GameCase";
import type { EffectProps } from "./types";

const FALLING = 30;
const COLS = 11;
const ROW_STEP = 72;

/**
 * Enxurrada de capinhas: caixas caem do céu desde o primeiro quadro e se amontoam,
 * subindo como uma maré. A placa da loja (`text`) afunda atrás da pilha.
 */
export const Flood: React.FC<EffectProps> = ({ fx, box, t, duration }) => {
  const bottom = box.y + box.h + 110;
  const signSize = useFitSize(fx.text ?? "", 112, 500, { family: FONTS.body, tracking: 14 });
  // Nível da pilha: começa abaixo da área e sobe até um pouco abaixo do meio dela.
  const level = interpolate(t, [0, duration], [box.y + box.h + 10, box.y + box.h * 0.4], {
    ...clamp,
    easing: Easing.out(Easing.quad),
  });

  // Placa da loja afundando (atrás da pilha).
  const plateY = box.y + box.h * 0.22 + Math.max(0, t - 0.25) * 72 + Math.sin(t * 5) * 6;
  const plateRot = Math.sin(t * 3.2) * 4 + t * 2.5;

  // Caixas da pilha, de baixo para cima; cada uma aparece quando o nível passa por ela.
  const rows = Math.ceil((bottom - (box.y + box.h * 0.3)) / ROW_STEP);
  const heap = [];
  for (let r = 0; r < rows; r++) {
    for (let c = 0; c < COLS; c++) {
      const id = `heap-${r}-${c}`;
      const w = 104 + random(`${id}-w`) * 40;
      const x = (c + 0.5) * (VIDEO.width / COLS) + (random(`${id}-x`) - 0.5) * 60 - w / 2 + (r % 2) * 30;
      const y = bottom - r * ROW_STEP - w * CASE_RATIO * 0.75 + (random(`${id}-y`) - 0.5) * 30;
      const showAt = y + w * 0.5;
      const k = Math.max(0, Math.min(1, (showAt + 50 - level) / 50));
      if (k <= 0) continue;
      const rot = (random(`${id}-r`) - 0.5) * 60;
      heap.push(
        <GameCase
          key={id}
          seed={id}
          width={w}
          style={{
            left: x,
            top: y - (1 - k) * 90,
            transform: `rotate(${rot}deg)`,
            opacity: Math.min(1, k * 2),
            filter: `brightness(${0.55 + 0.45 * Math.min(1, (bottom - y) / 500)})`,
          }}
        />,
      );
    }
  }

  // Caixas caindo (em movimento desde o primeiro quadro).
  const falling = new Array(FALLING).fill(0).map((_, i) => {
    const id = `fall-${i}`;
    const w = 80 + random(`${id}-w`) * 70;
    const speed = 900 + random(`${id}-s`) * 700;
    const span = 1500;
    const y = -260 + (((t + random(`${id}-o`) * 3) * speed) % span);
    if (y > level - 20) return null;
    const x = random(`${id}-x`) * (VIDEO.width + 100) - 50 - w / 2;
    const rot = (random(`${id}-r`) - 0.5) * 80 + t * (random(`${id}-spin`) - 0.5) * 360;
    return (
      <GameCase key={id} seed={id} width={w} style={{ left: x, top: y, transform: `rotate(${rot}deg)`, filter: "blur(0.6px)" }} />
    );
  });

  return (
    <>
      {falling}
      {fx.text ? (
        <div
          style={{
            position: "absolute",
            left: VIDEO.width / 2 - 270,
            top: plateY - 85,
            width: 540,
            height: 170,
            borderRadius: 26,
            background: `linear-gradient(180deg, ${STORE.panel} 0%, ${STORE.dark} 100%)`,
            border: `5px solid ${STORE.blue}`,
            boxShadow: `0 0 50px rgba(102,192,244,0.55), 0 20px 40px rgba(0,0,0,0.8)`,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            transform: `rotate(${plateRot}deg)`,
            whiteSpace: "nowrap",
            fontFamily: FONTS.body,
            fontWeight: 900,
            fontSize: signSize,
            letterSpacing: 14,
            color: STORE.text,
            textShadow: `0 0 22px rgba(102,192,244,0.7)`,
          }}
        >
          {fx.text}
        </div>
      ) : null}
      <div
        style={{
          position: "absolute",
          left: 0,
          top: 0,
          width: VIDEO.width,
          height: bottom + 60,
          WebkitMaskImage: `linear-gradient(180deg, #000 0px, #000 ${bottom - 200}px, transparent ${bottom + 40}px)`,
          maskImage: `linear-gradient(180deg, #000 0px, #000 ${bottom - 200}px, transparent ${bottom + 40}px)`,
        }}
      >
        {heap}
      </div>
    </>
  );
};
