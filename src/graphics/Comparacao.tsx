import { AbsoluteFill, interpolate } from "remotion";
import { IllustrativeSeal } from "../components/MediaView";
import { Panel } from "../components/Panel";
import { GRAPHIC_LAYOUTS } from "../config/layout";
import { COLORS, GRADIENTS } from "../config/theme";
import { clamp } from "../lib/motion";
import type { GraphicProps } from "./common";
import { Chip, GradientText, SPRINGS, Stamp, shake, useGraphicClock } from "./common";
import { NeonCity } from "./NeonCity";

const LENS = 118;
const ZOOM = 1.75;

/** Metade "antes" nítida e metade "depois" (borrada a partir de `blur`). */
const Split: React.FC<{ id: string; w: number; h: number; blur: number; t: number }> = ({ id, w, h, blur, t }) => (
  <div style={{ position: "absolute", left: 0, top: 0, width: w, height: h, overflow: "hidden" }}>
    <div style={{ position: "absolute", inset: 0, clipPath: "inset(0 50% 0 0)" }}>
      <NeonCity id={`${id}-a`} width={w} height={h} t={t} />
    </div>
    <div style={{ position: "absolute", inset: 0, clipPath: "inset(0 0 0 50%)", filter: `blur(${blur * 0.6}px) saturate(${1 - blur * 0.05})` }}>
      <NeonCity id={`${id}-b`} width={w} height={h} farBlur={blur} fog={blur / 14} t={t} />
    </div>
    <div
      style={{
        position: "absolute",
        left: w / 2 - 3,
        top: 0,
        width: 6,
        height: h,
        background: `linear-gradient(180deg, ${COLORS.goldPale}, ${COLORS.gold}, ${COLORS.goldPale})`,
        boxShadow: "0 0 18px rgba(255,190,80,0.9)",
      }}
    />
  </div>
);

/**
 * Gancho "antes × depois": cidade dividida ao meio, lupa em movimento desde o 1º quadro,
 * o lado "depois" borra no primeiro item, palavras entram uma a uma e o carimbo bate com tremor.
 * itens: palavras do título · rotulos: [antes, depois] · carimbo: selo final.
 */
export const Comparacao: React.FC<GraphicProps> = ({ graphic, durationInFrames }) => {
  const { t, pop, lin, seconds } = useGraphicClock(durationInFrames);
  const box = GRAPHIC_LAYOUTS.comparacao.content;
  const items = graphic.items ?? [];
  const [before, after] = (graphic.labels ?? []).map((l) => l.text);
  const blurAt = items[0]?.at ?? 0.8;
  const blur = lin(blurAt, 0.18) * 7;
  const stampAt = graphic.stamp?.at ?? seconds * 0.75;
  const sh = shake(t, stampAt, 24);
  const iw = box.w - 10;
  const ih = box.h - 10;

  // Lupa: já em movimento no primeiro quadro, chega ao lado "depois" quando ele borra.
  const lx = iw * (interpolate(t, [0, blurAt, blurAt + 1.2, seconds], [0.22, 0.7, 0.62, 0.74], clamp) + Math.sin(t * 2.3) * 0.03);
  const ly = ih * (0.46 + Math.sin(t * 2.9 + 0.6) * 0.12);
  const zoomIn = interpolate(t, [0, 0.6], [1.06, 1], clamp);
  const flash = interpolate(t, [stampAt, stampAt + 0.05, stampAt + 0.25], [0, 0.45, 0], clamp);

  return (
    <AbsoluteFill style={{ transform: `translate(${sh.x}px, ${sh.y}px)` }}>
      <Panel style={{ left: box.x, top: box.y, width: box.w, height: box.h, transform: `scale(${zoomIn})` }}>
        <Split id="cmp" w={iw} h={ih} blur={blur} t={t} />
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
            boxShadow: "0 0 0 10px #5a3218, 0 0 0 14px #c98a3e, 0 18px 40px rgba(0,0,0,0.7)",
          }}
        >
          <div style={{ position: "absolute", left: LENS - lx * ZOOM, top: LENS - ly * ZOOM, width: iw, height: ih, transform: `scale(${ZOOM})`, transformOrigin: "0 0" }}>
            <Split id="cmp-lens" w={iw} h={ih} blur={blur} t={t} />
          </div>
          <div style={{ position: "absolute", inset: 0, borderRadius: "50%", background: "radial-gradient(circle at 32% 28%, rgba(255,255,255,0.35) 0%, rgba(255,255,255,0) 38%)" }} />
        </div>
        <div
          style={{
            position: "absolute",
            left: lx + LENS * 0.62,
            top: ly + LENS * 0.62,
            width: 150,
            height: 30,
            borderRadius: 14,
            background: "linear-gradient(180deg, #7a4a24 0%, #3a2414 100%)",
            border: "3px solid #c98a3e",
            transform: "rotate(45deg)",
            transformOrigin: "0 50%",
          }}
        />
        <div style={{ position: "absolute", top: 16, left: 16 }}>
          <Chip tone="dark" size={30} style={{ color: COLORS.goldPale }}>
            {before ?? "Antes"}
          </Chip>
        </div>
        <div style={{ position: "absolute", top: 16, right: 16, transform: `scale(${1 + lin(blurAt, 0.15) * 0.12 - lin(blurAt + 0.15, 0.2) * 0.12})` }}>
          <Chip tone="alert" size={30}>
            {after ?? "Depois"}
          </Chip>
        </div>
        <IllustrativeSeal style={{ top: "auto", bottom: 14 }} />
      </Panel>

      {/* título palavra por palavra */}
      <div style={{ position: "absolute", left: 0, right: 0, top: box.y + box.h + 18, display: "flex", flexDirection: "column", alignItems: "center" }}>
        {items.map((it, i) => {
          const p = pop(it.at, SPRINGS.punch);
          const isGame = /gta/i.test(it.text);
          return (
            <GradientText
              key={i}
              size={118}
              gradient={isGame ? GRADIENTS.viceText : GRADIENTS.alertText}
              glow={isGame ? "rgba(255,46,136,0.6)" : "rgba(255,60,30,0.6)"}
              style={{ opacity: Math.min(1, p * 1.5), transform: `translateY(${(1 - p) * 60}px) scale(${0.6 + p * 0.4})` }}
            >
              {it.text}
            </GradientText>
          );
        })}
      </div>

      {/* interrogação gigante + carimbo */}
      {graphic.stamp ? (
        <>
          <div
            style={{
              position: "absolute",
              left: box.x + box.w * 0.78,
              top: box.y + box.h * 0.48,
              transform: `translate(-50%, -50%) rotate(14deg) scale(${interpolate(pop(stampAt - 0.04, SPRINGS.bouncy), [0, 1], [0.2, 1])})`,
              opacity: pop(stampAt - 0.04) * 0.92,
            }}
          >
            <GradientText size={460} gradient={GRADIENTS.alertText} glow="rgba(255,40,20,0.7)">
              ?
            </GradientText>
          </div>
          <Stamp text={graphic.stamp.text} progress={pop(stampAt, SPRINGS.slam)} x={box.x + box.w * 0.44} y={box.y + box.h * 0.5} size={150} />
        </>
      ) : null}
      <AbsoluteFill style={{ background: "rgba(255,60,30,1)", opacity: flash, mixBlendMode: "screen", pointerEvents: "none" }} />
    </AbsoluteFill>
  );
};
