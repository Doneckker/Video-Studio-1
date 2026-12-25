import { random } from "remotion";
import { ramp } from "../lib/motion";
import { Booth } from "./Booth";
import type { EffectProps } from "./types";

/** Intensidade de uma lanterna que pisca, estoura e apaga em `offAt`. */
export const lanternLight = (t: number, offAt: number, seed: number) => {
  if (t >= offAt + 0.07) return 0;
  if (t >= offAt) return 1.6; // estouro final
  const d = offAt - t;
  if (d < 0.32) return random(`blink-${seed}-${Math.floor(t * 18)}`) > 0.45 ? 1 : 0.15;
  return 0.9 + Math.sin(t * 9 + seed) * 0.08;
};

/** Estandes de demo acesos que se apagam um por um, como lâmpadas queimando (tempos em `marks`). */
export const Booths: React.FC<EffectProps> = ({ fx, box, t }) => {
  const n = fx.count ?? 6;
  const cols = n <= 4 ? 2 : 3;
  const rows = Math.ceil(n / cols);
  const gap = 26;
  const w = (box.w - gap * (cols + 1)) / cols;
  const h = Math.min(w * 1.12, (box.h - gap * (rows + 1)) / rows);
  const marks = fx.marks ?? [];
  return (
    <>
      {new Array(n).fill(0).map((_, i) => {
        const r = Math.floor(i / cols);
        const c = i % cols;
        const offAt = marks[i] ?? Infinity;
        const light = lanternLight(t, offAt, i);
        const smoke = ramp(t, offAt, offAt + 1.2);
        const x = box.x + gap + c * (w + gap);
        const y = box.y + gap + r * (h + gap);
        return (
          <div key={i}>
            <Booth x={x} y={y} w={w} h={h} light={light} />
            {smoke > 0 && smoke < 1 ? (
              <div
                style={{
                  position: "absolute",
                  left: x + w / 2 - 30,
                  top: y + h * 0.3 - smoke * 120,
                  width: 60,
                  height: 60,
                  borderRadius: "50%",
                  background: "radial-gradient(circle, rgba(160,150,140,0.55) 0%, rgba(120,110,100,0) 70%)",
                  opacity: 1 - smoke,
                  transform: `scale(${1 + smoke * 2})`,
                  filter: "blur(4px)",
                }}
              />
            ) : null}
          </div>
        );
      })}
    </>
  );
};
