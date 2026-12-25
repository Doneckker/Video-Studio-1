import { COLORS, FONTS, GRADIENTS, TEXT_SHADOW, TYPE } from "../config/theme";
import { useFitSize } from "../lib/use-fit-size";
import type { ElementProps } from "./core";
import { At, BOUNCE, clamp01, lines, progress, roomAt } from "./core";

/** Medida do texto de cada estilo (argumentos de useFitSize): uma linha só, menor quando é comprida. */
const labelFit = (variant: string, text: string, room: number): Parameters<typeof useFitSize> => {
  switch (variant) {
    case "placa":
      return [text, Math.min(TYPE.plaque, Math.floor(860 / Math.max(1, text.length * 0.72))), room - 80, { weight: 800, tracking: 2, uppercase: true }];
    case "fogo":
      return [text.split(/\s+/), 104, room, { uppercase: true }];
    case "alerta":
      return [text, 58, room - 170, { tracking: 2 }];
    case "nome":
      return [text, 46, room - 80, { tracking: 2 }];
    case "data":
      return [text, 38, room - 60, { tracking: 2 }];
    default:
      return [text, TYPE.credit + 4, room - 40, { family: FONTS.body, weight: 700 }];
  }
};

/**
 * Texto na tela. Estilos (`variant`): "placa" (padrão, faixa vermelha com borda dourada),
 * "fogo" (título em chamas, palavra por palavra), "alerta" (vermelho), "nome" (nome e cargo),
 * "data" (etiqueta pequena) e "fonte" (crédito discreto).
 */
export const LabelElement: React.FC<ElementProps> = ({ g, x, y, scale, t, out, springAt }) => {
  const variant = g.variant ?? "placa";
  const p = springAt(g.at);
  const text = g.text ?? "";
  const size = useFitSize(...labelFit(variant, text, roomAt(x, scale)));

  if (variant === "placa") {
    return (
      <At x={x} y={y + (1 - p) * -40} scale={scale * (0.9 + 0.1 * p)} opacity={p * out}>
        <div style={{ padding: 4, borderRadius: 14, background: GRADIENTS.ironBorder, boxShadow: "0 0 30px rgba(255,110,30,0.4)" }}>
          <div
            style={{
              padding: "14px 34px",
              borderRadius: 11,
              background: `linear-gradient(180deg, ${COLORS.blood} 0%, #6e0b0f 100%)`,
              fontFamily: FONTS.title,
              fontWeight: 800,
              fontSize: size,
              color: COLORS.goldPale,
              letterSpacing: 2,
              textTransform: "uppercase",
              textShadow: TEXT_SHADOW.strong,
              whiteSpace: "nowrap",
            }}
          >
            {text}
          </div>
        </div>
      </At>
    );
  }

  if (variant === "fogo") {
    const rows = lines(text);
    let n = 0;
    return (
      <At x={x} y={y} scale={scale} opacity={out}>
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", width: 1000 }}>
          {rows.map((row, r) => (
            <div key={r} style={{ display: "flex", gap: "0 22px", justifyContent: "center", flexWrap: "wrap" }}>
              {row.split(/\s+/).map((w) => {
                const k = springAt(g.at + n++ * 0.12, BOUNCE);
                return (
                  <span
                    key={`${r}-${w}-${n}`}
                    style={{
                      display: "inline-block",
                      fontFamily: FONTS.title,
                      fontWeight: 900,
                      fontSize: r === 0 ? size : size * 0.69,
                      lineHeight: 1.1,
                      padding: "0.12em 0.04em 0",
                      marginTop: "-0.12em",
                      textTransform: "uppercase",
                      whiteSpace: "nowrap",
                      backgroundImage: GRADIENTS.fireText,
                      WebkitBackgroundClip: "text",
                      backgroundClip: "text",
                      color: "transparent",
                      filter: "drop-shadow(0 5px 0 rgba(0,0,0,0.9)) drop-shadow(0 0 22px rgba(255,110,30,0.6))",
                      opacity: clamp01(k * 2),
                      transform: `translateY(${(1 - k) * 50}px) scale(${0.6 + 0.4 * k})`,
                    }}
                  >
                    {w}
                  </span>
                );
              })}
            </div>
          ))}
        </div>
      </At>
    );
  }

  if (variant === "alerta") {
    const shake = Math.sin(t * 50) * 8 * (1 - progress(t, 0.1, 0.5));
    return (
      <At x={x + shake} y={y} scale={scale * (0.7 + 0.3 * p)} opacity={clamp01(p * 2) * out} rotate={-1.5}>
        <div style={{ padding: 5, borderRadius: 16, background: GRADIENTS.ironBorder, boxShadow: "0 0 40px rgba(212,42,30,0.6), 0 18px 40px rgba(0,0,0,0.7)" }}>
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: 18,
              padding: "16px 34px",
              borderRadius: 12,
              background: `linear-gradient(180deg, ${COLORS.crimson} 0%, ${COLORS.blood} 70%, #6e0b0f 100%)`,
              fontFamily: FONTS.title,
              fontWeight: 900,
              fontSize: size,
              color: "#fff",
              letterSpacing: 2,
              textShadow: TEXT_SHADOW.strong,
              whiteSpace: "nowrap",
            }}
          >
            <span
              style={{
                width: 62,
                height: 62,
                borderRadius: "50%",
                background: COLORS.goldPale,
                color: COLORS.blood,
                display: "inline-flex",
                alignItems: "center",
                justifyContent: "center",
                fontSize: 48,
                textShadow: "none",
              }}
            >
              !
            </span>
            {text}
          </div>
        </div>
      </At>
    );
  }

  if (variant === "nome") {
    return (
      <At x={x} y={y} scale={scale} opacity={clamp01(p * 2) * out}>
        <div style={{ transform: `translateX(${(1 - p) * -160}px)`, padding: 4, borderRadius: 14, background: GRADIENTS.ironBorder, boxShadow: "0 14px 30px rgba(0,0,0,0.7)" }}>
          <div style={{ padding: "12px 30px", borderRadius: 11, background: GRADIENTS.ironPanel, borderLeft: `8px solid ${COLORS.blood}`, whiteSpace: "nowrap" }}>
            <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: size, color: COLORS.goldPale, letterSpacing: 2 }}>{text}</div>
            {g.sub ? <div style={{ fontFamily: FONTS.body, fontWeight: 800, fontSize: 30, color: COLORS.textMuted, textTransform: "uppercase", letterSpacing: 1.5 }}>{g.sub}</div> : null}
          </div>
        </div>
      </At>
    );
  }

  if (variant === "data") {
    return (
      <At x={x} y={y} scale={scale * (0.8 + 0.2 * p)} rotate={-4} opacity={clamp01(p * 2) * out}>
        <div style={{ padding: 3, borderRadius: 10, background: GRADIENTS.ironBorder }}>
          <div
            style={{
              padding: "8px 22px",
              borderRadius: 8,
              background: `linear-gradient(180deg, ${COLORS.blood}, #6e0b0f)`,
              fontFamily: FONTS.title,
              fontWeight: 900,
              fontSize: size,
              color: COLORS.goldPale,
              letterSpacing: 2,
              whiteSpace: "nowrap",
              textShadow: TEXT_SHADOW.strong,
            }}
          >
            {text}
          </div>
        </div>
      </At>
    );
  }

  // fonte: crédito discreto
  return (
    <At x={x} y={y} scale={scale} opacity={p * out}>
      <div
        style={{
          padding: "5px 14px",
          borderRadius: 8,
          background: "rgba(0,0,0,0.62)",
          color: COLORS.textMuted,
          fontFamily: FONTS.body,
          fontWeight: 700,
          fontSize: size,
          whiteSpace: "nowrap",
        }}
      >
        {text}
      </div>
    </At>
  );
};

/** Escurece a cena (silêncio, suspense). `value` = intensidade 0..1. */
export const DimElement: React.FC<ElementProps> = ({ g, t, life }) => {
  const amount = Math.min(1, Math.max(0, parseFloat(g.value ?? "0.6") || 0.6));
  const k = Math.min(progress(t, 0, 0.3), 1 - progress(t, life - 0.3, life));
  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        background: "radial-gradient(ellipse at 50% 60%, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0.95) 100%)",
        opacity: amount * k,
      }}
    />
  );
};
