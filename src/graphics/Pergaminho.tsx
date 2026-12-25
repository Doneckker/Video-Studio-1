import { AbsoluteFill, interpolate } from "remotion";
import { GRAPHIC_LAYOUTS } from "../config/layout";
import { COLORS, FONTS, GRADIENTS } from "../config/theme";
import { clamp } from "../lib/motion";
import type { Beat } from "../types";
import { useFitSize } from "../lib/use-fit-size";
import type { GraphicProps } from "./common";
import { CrossMark, GradientText, SPRINGS, useGraphicClock } from "./common";

const INK = "#2e1b0c";
const PAPER = { dx: 370, w: 590, h: 860 };
const ROW_Y0 = 168;
const ROW_H = 62;
const LENS = 92;
const ZOOM = 1.45;

/** Conteúdo do pergaminho (desenhado duas vezes: na folha e dentro da lupa). */
const Sheet: React.FC<{ title: string; note?: string; items: Beat[]; stamp?: Beat; t: number }> = ({ title, note, items, stamp, t }) => {
  const k = (at: number, d = 0.25) => interpolate(t, [at, at + d], [0, 1], clamp);
  const lastY = ROW_Y0 + items.length * ROW_H + 26;
  const inner = PAPER.w - 100;
  const titleSize = useFitSize(title, 46, inner, { tracking: 2 });
  const rowSize = useFitSize(items.map((it) => it.text), 34, inner - 60, { family: FONTS.body, weight: 800 });
  const stampSize = useFitSize(stamp?.text ?? "", 40, inner - 90, { tracking: 2 });
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: PAPER.w, height: PAPER.h }}>
      <div style={{ position: "absolute", top: 40, width: "100%", textAlign: "center", fontFamily: FONTS.title, fontWeight: 900, whiteSpace: "nowrap", fontSize: titleSize, color: INK, letterSpacing: 2 }}>{title}</div>
      {note ? <div style={{ position: "absolute", top: 102, width: "100%", textAlign: "center", fontFamily: FONTS.body, fontWeight: 800, fontSize: 26, color: "#6b4a2a" }}>{note}</div> : null}
      <div style={{ position: "absolute", left: 50, right: 50, top: 146, height: 3, background: "linear-gradient(90deg, rgba(110,60,20,0), #8a5a2a, rgba(110,60,20,0))" }} />
      {items.map((it, i) => {
        const p = k(it.at);
        return (
          <div key={i} style={{ position: "absolute", left: 50, top: ROW_Y0 + i * ROW_H, display: "flex", alignItems: "center", gap: 18, opacity: p, transform: `translateX(${(1 - p) * 30}px)` }}>
            <div style={{ width: 42, height: 42, borderRadius: "50%", background: COLORS.blood, color: COLORS.goldPale, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: FONTS.title, fontWeight: 900, fontSize: 24 }}>{i + 1}</div>
            <div style={{ fontFamily: FONTS.body, fontWeight: 800, whiteSpace: "nowrap", fontSize: rowSize, color: INK }}>{it.text}</div>
          </div>
        );
      })}
      {stamp ? (
        <>
          <div style={{ position: "absolute", left: 50, right: 50, top: lastY - 12, height: 2, background: "#8a5a2a", opacity: k(stamp.at - 0.3) }} />
          <div style={{ position: "absolute", left: 50, top: lastY, display: "flex", alignItems: "center", gap: 18, opacity: k(stamp.at - 0.3) }}>
            <div style={{ position: "relative", fontFamily: FONTS.title, fontWeight: 900, whiteSpace: "nowrap", fontSize: stampSize, color: INK, letterSpacing: 2 }}>
              {stamp.text}
              <div style={{ position: "absolute", left: -6, right: -6, top: "52%", height: 5, background: COLORS.crimson, transform: `scaleX(${k(stamp.at, 0.3)})`, transformOrigin: "left" }} />
            </div>
            <CrossMark size={64} progress={k(stamp.at, 0.35)} />
          </div>
        </>
      ) : null}
    </div>
  );
};

/**
 * Notas do patch num pergaminho que se desenrola, lidas com lupa; contadores ao lado.
 * titulo: cabeçalho · nota: versão/data · itens: linhas da lista · rotulos: contadores
 * ("7 CORREÇÕES", "0 MUDANÇAS VISUAIS": número + texto) · carimbo: linha riscada com X.
 */
export const Pergaminho: React.FC<GraphicProps> = ({ graphic, durationInFrames }) => {
  const { t, pop, lin } = useGraphicClock(durationInFrames);
  const box = GRAPHIC_LAYOUTS.pergaminho.content;
  const items = graphic.items ?? [];
  const unroll = interpolate(lin(0.05, 0.7), [0, 1], [0, 1], { ...clamp, easing: (x) => 1 - Math.pow(1 - x, 3) });
  const enter = pop(0);
  const px = box.x + PAPER.dx;
  const py = box.y + 16;

  // a lupa desliza acompanhando a última linha revelada e depois vai à linha riscada
  const rowCenter = (r: number) => ROW_Y0 + r * ROW_H + 21;
  const rows = items.reduce((sum, it) => sum + lin(it.at, 0.25), 0);
  const yRows = rows < 1 ? interpolate(rows, [0, 1], [70, rowCenter(0)]) : rowCenter(rows - 1);
  const stampRow = ROW_Y0 + items.length * ROW_H + 26 + 22;
  const toStamp = graphic.stamp ? lin(graphic.stamp.at - 0.4, 0.35) : 0;
  const ly = yRows + (stampRow - yRows) * toStamp * 0.5;
  const lx = 230 + Math.sin(t * 1.8) * 70;
  // a lupa sai de cena quando a linha riscada aparece, para o X ficar à vista
  const lensIn = pop(0.5) * (1 - toStamp);

  return (
    <AbsoluteFill>
      {/* contadores */}
      <div style={{ position: "absolute", left: box.x, top: box.y + 60, width: PAPER.dx - 20, display: "flex", flexDirection: "column", alignItems: "center", gap: 46 }}>
        {(graphic.labels ?? []).map((l, i) => {
          const p = pop(l.at, SPRINGS.punch);
          const m = l.text.match(/^(\d+)\s+(.*)$/);
          const num = m ? m[1] : "";
          const rest = m ? m[2] : l.text;
          const zero = num === "0";
          const shown = zero ? num : String(Math.round(Number(num || 0) * lin(l.at, 0.45)));
          return (
            <div key={i} style={{ display: "flex", flexDirection: "column", alignItems: "center", opacity: Math.min(1, p * 1.5), transform: `scale(${0.5 + p * 0.5})` }}>
              {num ? (
                <GradientText size={200} gradient={zero ? GRADIENTS.alertText : GRADIENTS.fireText} glow={zero ? "rgba(255,40,20,0.6)" : undefined} style={{ lineHeight: 0.95 }}>
                  {shown}
                </GradientText>
              ) : null}
              <div style={{ fontFamily: FONTS.body, fontWeight: 900, fontSize: 42, lineHeight: 1.05, textAlign: "center", color: zero ? "#ff8a6a" : COLORS.text, textShadow: "0 3px 0 rgba(0,0,0,0.85), 0 0 18px rgba(0,0,0,0.9)" }}>{rest}</div>
            </div>
          );
        })}
      </div>

      {/* pergaminho */}
      <div style={{ position: "absolute", left: px, top: py, width: PAPER.w, opacity: enter, transform: `translateX(${(1 - enter) * 80}px)` }}>
        <div
          style={{
            position: "absolute",
            left: 0,
            top: 20,
            width: PAPER.w,
            height: PAPER.h * unroll,
            overflow: "hidden",
            background: "radial-gradient(ellipse at 50% 40%, #f3e6c8 0%, #e6cf9f 60%, #c9a46a 100%)",
            boxShadow: "inset 0 0 50px rgba(110,60,20,0.55), 0 20px 50px rgba(0,0,0,0.7)",
          }}
        >
          <Sheet title={graphic.title?.text ?? "Notas"} note={graphic.note} items={items} stamp={graphic.stamp} t={t} />
          {/* lupa */}
          <div
            style={{
              position: "absolute",
              left: lx - LENS,
              top: ly - LENS,
              width: LENS * 2,
              height: LENS * 2,
              borderRadius: "50%",
              overflow: "hidden",
              opacity: lensIn,
              background: "#f3e6c8",
              boxShadow: "0 0 0 9px #5a3218, 0 0 0 13px #c98a3e, 0 16px 34px rgba(0,0,0,0.55)",
            }}
          >
            <div style={{ position: "absolute", left: LENS - lx * ZOOM, top: LENS - ly * ZOOM, transform: `scale(${ZOOM})`, transformOrigin: "0 0" }}>
              <div style={{ position: "relative", width: PAPER.w, height: PAPER.h, background: "radial-gradient(ellipse at 50% 40%, #f3e6c8 0%, #e6cf9f 60%, #c9a46a 100%)" }}>
                <Sheet title={graphic.title?.text ?? "Notas"} note={graphic.note} items={items} stamp={graphic.stamp} t={t} />
              </div>
            </div>
            <div style={{ position: "absolute", inset: 0, borderRadius: "50%", background: "radial-gradient(circle at 30% 28%, rgba(255,255,255,0.45) 0%, rgba(255,255,255,0) 40%)" }} />
          </div>
          <div
            style={{
              position: "absolute",
              left: lx + LENS * 0.6,
              top: ly + LENS * 0.6,
              width: 120,
              height: 26,
              borderRadius: 12,
              opacity: lensIn,
              background: "linear-gradient(180deg, #7a4a24 0%, #3a2414 100%)",
              border: "3px solid #c98a3e",
              transform: "rotate(45deg)",
              transformOrigin: "0 50%",
            }}
          />
        </div>
        {/* bastões do pergaminho */}
        {[0, 1].map((end) => (
          <div
            key={end}
            style={{
              position: "absolute",
              left: -22,
              top: end ? 20 + PAPER.h * unroll - 8 : 0,
              width: PAPER.w + 44,
              height: 40,
              borderRadius: 20,
              background: "linear-gradient(180deg, #8a5530 0%, #4a2a14 55%, #2a170a 100%)",
              border: `3px solid ${COLORS.gold}`,
              boxShadow: "0 8px 18px rgba(0,0,0,0.6)",
            }}
          />
        ))}
      </div>
    </AbsoluteFill>
  );
};
