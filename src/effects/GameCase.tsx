import type { CSSProperties } from "react";
import { random } from "remotion";
import { CASE_ACCENTS, CASE_COVERS, FONTS, SLOP_CASE } from "../config/theme";

const SHAPES: Record<string, string | undefined> = {
  circle: undefined,
  diamond: "polygon(50% 0, 100% 50%, 50% 100%, 0 50%)",
  triangle: "polygon(50% 4%, 98% 96%, 2% 96%)",
  star: "polygon(50% 0%, 61% 35%, 98% 35%, 68% 57%, 79% 91%, 50% 70%, 21% 91%, 32% 57%, 2% 35%, 39% 35%)",
  sword: "polygon(44% 0, 56% 0, 56% 60%, 80% 60%, 80% 70%, 56% 70%, 56% 100%, 44% 100%, 44% 70%, 20% 70%, 20% 60%, 44% 60%)",
};
const SHAPE_IDS = Object.keys(SHAPES);

/** Proporção de uma caixa de jogo (altura / largura). */
export const CASE_RATIO = 1.36;

/**
 * Capinha de jogo genérica desenhada em código (não reproduz capas reais):
 * cor, emblema e faixas de título variam pela semente. `slop` = jogo genérico, sem arte.
 */
export const GameCase: React.FC<{ seed: string | number; width: number; slop?: boolean; style?: CSSProperties }> = ({
  seed,
  width,
  slop = false,
  style,
}) => {
  const h = width * CASE_RATIO;
  const pick = (k: string, n: number) => Math.floor(random(`${seed}-${k}`) * n);
  const [c1, c2] = slop ? SLOP_CASE.cover : CASE_COVERS[pick("cover", CASE_COVERS.length)];
  const accent = CASE_ACCENTS[pick("accent", CASE_ACCENTS.length)];
  const shape = SHAPE_IDS[pick("shape", SHAPE_IDS.length)];
  const r = width * 0.05;
  return (
    <div
      style={{
        position: "absolute",
        width,
        height: h,
        borderRadius: r,
        background: "linear-gradient(90deg, #050506 0%, #1a1a1f 9%, #0c0c0f 12%)",
        boxShadow: "0 8px 18px rgba(0,0,0,0.7), inset 0 0 0 1px rgba(255,255,255,0.08)",
        padding: `${width * 0.035}px ${width * 0.035}px ${width * 0.035}px ${width * 0.11}px`,
        boxSizing: "border-box",
        ...style,
      }}
    >
      <div
        style={{
          position: "relative",
          width: "100%",
          height: "100%",
          borderRadius: r * 0.6,
          overflow: "hidden",
          background: `linear-gradient(160deg, ${c1} 0%, ${c2} 100%)`,
          boxShadow: "inset 0 0 18px rgba(0,0,0,0.55)",
        }}
      >
        {slop ? (
          <div
            style={{
              position: "absolute",
              inset: 0,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              fontFamily: FONTS.body,
              fontWeight: 900,
              fontSize: width * 0.24,
              color: SLOP_CASE.text,
              opacity: 0.75,
              letterSpacing: 1,
            }}
          >
            JOGO
          </div>
        ) : (
          <>
            <div
              style={{
                position: "absolute",
                left: "50%",
                top: "40%",
                width: width * 0.42,
                height: width * 0.42,
                transform: "translate(-50%, -50%)",
                background: `radial-gradient(circle at 35% 30%, #fff6dc 0%, ${accent} 45%, rgba(0,0,0,0.4) 100%)`,
                borderRadius: shape === "circle" ? "50%" : 0,
                clipPath: SHAPES[shape],
                opacity: 0.9,
              }}
            />
            <div
              style={{
                position: "absolute",
                left: "14%",
                right: "14%",
                bottom: "17%",
                height: width * 0.07,
                borderRadius: 4,
                background: "rgba(255,240,220,0.85)",
              }}
            />
            <div
              style={{
                position: "absolute",
                left: "26%",
                right: "26%",
                bottom: "9%",
                height: width * 0.045,
                borderRadius: 4,
                background: "rgba(255,240,220,0.5)",
              }}
            />
          </>
        )}
      </div>
    </div>
  );
};
