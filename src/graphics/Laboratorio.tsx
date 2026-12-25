import { AbsoluteFill, interpolate } from "remotion";
import { Panel } from "../components/Panel";
import { Plaque } from "../components/Plaque";
import { GRAPHIC_LAYOUTS } from "../config/layout";
import { COLORS, FONTS } from "../config/theme";
import { clamp } from "../lib/motion";
import type { GraphicProps } from "./common";
import { CheckMark, SPRINGS, Stamp, useGraphicClock } from "./common";

const PANEL_H = 540;
const CONSOLE = { w: 190, h: 300 };
const SCAN = 0.75;

/** Silhuetas genéricas de console (sem logotipos), escolhidas pelo nome do rótulo. */
const ConsoleArt: React.FC<{ name: string; lit: number }> = ({ name, lit }) => {
  const n = name.toLowerCase();
  const glow = `drop-shadow(0 0 ${8 + 22 * lit}px rgba(255,170,60,${0.25 + 0.55 * lit}))`;
  if (n.includes("xbox")) {
    return (
      <svg width={CONSOLE.w} height={CONSOLE.h} viewBox="0 0 190 300" style={{ filter: glow }}>
        <rect x="35" y="40" width="120" height="250" rx="10" fill="#151515" stroke="#3a3a3a" strokeWidth="3" />
        <ellipse cx="95" cy="44" rx="50" ry="9" fill="#0a0a0a" />
        {new Array(18).fill(0).map((_, i) => (
          <circle key={i} cx={58 + (i % 6) * 15} cy={40 + Math.floor(i / 6) * 4 - 4} r="2" fill="#2f2f2f" />
        ))}
        <rect x="35" y="40" width="10" height="250" fill="#262626" />
        <circle cx="140" cy="62" r="4" fill={`rgba(255,220,150,${0.4 + 0.6 * lit})`} />
      </svg>
    );
  }
  const pro = n.includes("pro");
  return (
    <svg width={CONSOLE.w} height={CONSOLE.h} viewBox="0 0 190 300" style={{ filter: glow }}>
      <path d="M95 30 C70 30 52 40 46 70 L40 280 C70 292 120 292 150 280 L144 70 C138 40 120 30 95 30 Z" fill="#141414" />
      <path d="M46 70 C30 40 30 20 58 14 L78 26 C62 34 50 48 46 70 Z M40 280 L28 284 L36 66 L46 70 Z" fill="#ece8e2" />
      <path d="M144 70 C160 40 160 20 132 14 L112 26 C128 34 140 48 144 70 Z M150 280 L162 284 L154 66 L144 70 Z" fill="#ece8e2" />
      <path d="M28 284 C30 200 32 130 36 66 L46 70 L40 280 Z" fill="#dcd6cc" />
      <path d="M162 284 C160 200 158 130 154 66 L144 70 L150 280 Z" fill="#dcd6cc" />
      {pro
        ? [120, 170, 220].map((y) => <rect key={y} x="26" y={y} width="138" height="7" fill="#141414" />)
        : null}
      <rect x="88" y="40" width="14" height="236" rx="4" fill={`rgba(120,160,255,${0.08 + 0.2 * lit})`} />
    </svg>
  );
};

/**
 * Bancada de testes: consoles lado a lado, cada um escaneado quando é citado, checklist
 * marcado palavra a palavra e carimbo final. titulo: placa · rotulos: consoles ·
 * itens: checklist · carimbo: veredito · nota: crédito do teste.
 */
export const Laboratorio: React.FC<GraphicProps> = ({ graphic, durationInFrames }) => {
  const { t, pop, lin, seconds } = useGraphicClock(durationInFrames);
  const box = GRAPHIC_LAYOUTS.laboratorio.content;
  const consoles = graphic.labels ?? [];
  const checks = graphic.items ?? [];
  const enter = pop(0);
  const iw = box.w - 10;
  const slot = iw / Math.max(1, consoles.length);
  const stampAt = graphic.stamp?.at ?? seconds - 0.8;

  return (
    <AbsoluteFill>
      {graphic.title ? <Plaque oneLine text={graphic.title.text} y={box.y - 78} progress={pop(graphic.title.at)} /> : null}
      <Panel style={{ left: box.x, top: box.y, width: box.w, height: PANEL_H, opacity: enter, transform: `scale(${0.92 + 0.08 * enter})` }}>
        <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 70% at 50% 85%, rgba(255,120,30,0.18) 0%, rgba(0,0,0,0) 70%)" }} />
        {consoles.map((c, i) => {
          const cx = slot * i + slot / 2;
          const scan = lin(c.at - 0.1, SCAN);
          const scanning = scan > 0 && scan < 1;
          const done = lin(c.at - 0.1 + SCAN, 0.2);
          const label = pop(c.at - 0.1, SPRINGS.punch);
          const top = 60;
          return (
            <div key={i}>
              {/* pedestal */}
              <div style={{ position: "absolute", left: cx - 120, top: top + CONSOLE.h - 6, width: 240, height: 34, borderRadius: 10, background: "linear-gradient(180deg, #6b4a30 0%, #2a1a10 100%)", border: `2px solid ${COLORS.ironLight}` }} />
              <div style={{ position: "absolute", left: cx - CONSOLE.w / 2, top, opacity: 0.45 + 0.55 * Math.max(scan > 0 ? 0.7 : 0, done) }}>
                <ConsoleArt name={c.text} lit={done} />
              </div>
              {/* feixe do scanner (luz de brasa, não neon) */}
              {scanning ? (
                <>
                  <div
                    style={{
                      position: "absolute",
                      left: cx - 130,
                      top: top + scan * CONSOLE.h - 4,
                      width: 260,
                      height: 8,
                      borderRadius: 4,
                      background: `linear-gradient(90deg, rgba(255,200,90,0), ${COLORS.goldPale}, rgba(255,200,90,0))`,
                      boxShadow: "0 0 30px 10px rgba(255,170,60,0.55)",
                    }}
                  />
                  <div style={{ position: "absolute", left: cx - 130, top, width: 260, height: scan * CONSOLE.h, background: "linear-gradient(180deg, rgba(255,170,60,0) 0%, rgba(255,170,60,0.16) 100%)" }} />
                </>
              ) : null}
              {/* selo de aprovado */}
              <div
                style={{
                  position: "absolute",
                  left: cx + 52,
                  top: top - 6,
                  width: 58,
                  height: 58,
                  borderRadius: "50%",
                  background: "radial-gradient(circle at 35% 30%, #3a2414 0%, #140b06 100%)",
                  border: `3px solid ${COLORS.gold}`,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  transform: `scale(${done})`,
                }}
              >
                <CheckMark size={36} progress={done} />
              </div>
              <div
                style={{
                  position: "absolute",
                  left: cx - slot / 2,
                  width: slot,
                  top: top + CONSOLE.h + 44,
                  textAlign: "center",
                  fontFamily: FONTS.title,
                  fontWeight: 900,
                  fontSize: 34,
                  color: COLORS.goldPale,
                  textShadow: "0 3px 0 rgba(0,0,0,0.85)",
                  opacity: Math.min(1, label * 1.5),
                  transform: `translateY(${(1 - label) * 20}px)`,
                }}
              >
                {c.text}
              </div>
            </div>
          );
        })}
        {graphic.note ? (
          <div style={{ position: "absolute", right: 16, bottom: 10, fontFamily: FONTS.body, fontWeight: 700, fontSize: 22, color: COLORS.textMuted }}>{graphic.note}</div>
        ) : null}
      </Panel>

      {/* checklist */}
      <div style={{ position: "absolute", left: box.x, top: box.y + PANEL_H + 26, width: box.w, display: "grid", gridTemplateColumns: "1fr 1fr", gap: 18 }}>
        {checks.map((c, i) => {
          const k = lin(c.at - 0.05, 0.3);
          const p = pop(c.at - 0.05, SPRINGS.punch);
          return (
            <div
              key={i}
              style={{
                display: "flex",
                alignItems: "center",
                gap: 18,
                padding: "14px 22px",
                borderRadius: 16,
                background: "linear-gradient(180deg, rgba(38,24,16,0.94) 0%, rgba(18,11,8,0.96) 100%)",
                border: `3px solid ${k > 0 ? COLORS.gold : COLORS.iron}`,
                boxShadow: k > 0 ? "0 0 26px rgba(255,150,40,0.45)" : "none",
                opacity: interpolate(k, [0, 1], [0.45, 1]),
                transform: `scale(${1 + (p > 0 ? 0.06 * Math.sin(Math.PI * Math.min(1, p)) : 0)})`,
              }}
            >
              <div style={{ width: 54, height: 54, borderRadius: 10, border: `3px solid ${COLORS.gold}`, display: "flex", alignItems: "center", justifyContent: "center", background: "#0d0806" }}>
                <CheckMark size={40} progress={k} />
              </div>
              <div style={{ fontFamily: FONTS.body, fontWeight: 900, fontSize: 42, color: COLORS.text, letterSpacing: 1 }}>{c.text}</div>
            </div>
          );
        })}
      </div>

      {graphic.stamp ? (
        <Stamp
          text={graphic.stamp.text}
          progress={pop(stampAt, SPRINGS.slam)}
          x={box.x + box.w / 2}
          y={box.y + PANEL_H * 0.46}
          size={104}
          color={COLORS.gold}
          rotate={-8}
        />
      ) : null}
      <AbsoluteFill style={{ background: COLORS.gold, mixBlendMode: "screen", opacity: interpolate(t, [stampAt, stampAt + 0.05, stampAt + 0.22], [0, 0.25, 0], clamp) }} />
    </AbsoluteFill>
  );
};
