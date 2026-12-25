import { useMemo } from "react";
import { AbsoluteFill } from "remotion";
import { useChannelFontsReady } from "../components/FontLoader";
import { FrameBanner, FrameWindow } from "../components/FrameParts";
import { MediaSequence } from "../components/MediaView";
import { Panel } from "../components/Panel";
import { FRAME_TEXT_PAD, LAYOUTS, centeredOnFrame } from "../config/layout";
import { COLORS, FONTS, GRADIENTS, TEXT_SHADOW, TYPE } from "../config/theme";
import { HEADLINE_IN_FRAME, headlineInFrameFit, headlineTitle, showsTextInFrame } from "../lib/frame-text";
import type { SceneProps } from "./common";
import { useSceneMotion } from "./common";

/** Manchete real: veículo, data e título, com imagem da matéria se houver. */
export const HeadlineScene: React.FC<SceneProps> = (props) =>
  showsTextInFrame(props.scene) ? <HeadlineInFrame {...props} /> : <HeadlinePanel {...props} />;

/** Título palavra por palavra (quebra só nos espaços, como na medição do quadro). */
const HeadlineWords: React.FC<{ title: string; inAt: (delay: number) => number }> = ({ title, inAt }) => (
  <>
    {title.split(/\s+/).map((w, i) => {
      const k = inAt(10 + i * 1.5);
      return (
        <span key={i}>
          {i > 0 ? " " : null}
          <span style={{ opacity: k, display: "inline-block", transform: `translateY(${(1 - k) * 16}px)` }}>{w}</span>
        </span>
      );
    })}
  </>
);

const rule = (progress: number) => ({
  height: HEADLINE_IN_FRAME.rule,
  background: `linear-gradient(90deg, ${COLORS.ember}, rgba(255,122,26,0))`,
  transform: `scaleX(${progress})`,
  transformOrigin: "left",
});

/** No cenário com quadro: o veículo vai na faixa e data e título ocupam a janela. */
const HeadlineInFrame: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt } = useSceneMotion(durationInFrames);
  const fontsReady = useChannelFontsReady();
  const size = useMemo(() => (fontsReady ? headlineInFrameFit(scene).size : TYPE.headline), [fontsReady, scene]);
  const H = HEADLINE_IN_FRAME;
  const date = scene.headline?.date;
  return (
    <AbsoluteFill>
      <FrameWindow reveal={inAt(2, true)}>
        <div
          style={{
            position: "absolute",
            inset: 0,
            padding: `${FRAME_TEXT_PAD.y}px ${FRAME_TEXT_PAD.x}px`,
            boxSizing: "border-box",
            display: "flex",
            flexDirection: "column",
            justifyContent: "center",
            background: GRADIENTS.frameText,
          }}
        >
          {date ? (
            <>
              <div
                style={{
                  flexShrink: 0,
                  fontFamily: FONTS.body,
                  fontWeight: 900,
                  fontSize: H.metaSize,
                  lineHeight: 1,
                  letterSpacing: 2,
                  color: COLORS.emberSoft,
                  textShadow: TEXT_SHADOW.strong,
                  opacity: inAt(6),
                }}
              >
                {date}
              </div>
              <div style={{ flexShrink: 0, margin: `${H.ruleTop}px 0 ${H.ruleBottom}px`, ...rule(inAt(8)) }} />
            </>
          ) : null}
          <div style={{ fontFamily: FONTS.body, fontWeight: H.weight, fontSize: size, lineHeight: H.lineHeight, color: COLORS.text, textShadow: TEXT_SHADOW.strong }}>
            <HeadlineWords title={headlineTitle(scene)} inAt={inAt} />
          </div>
        </div>
      </FrameWindow>
      <FrameBanner text={scene.headline?.source || "Manchete"} progress={inAt(6)} />
    </AbsoluteFill>
  );
};

/** No cenário aberto (manchete com imagem ou longa demais): painel centrado na altura do quadro. */
const HeadlinePanel: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt } = useSceneMotion(durationInFrames);
  const box = centeredOnFrame(LAYOUTS.headline.content);
  const h = scene.headline ?? { source: "", title: scene.title ?? "" };
  const hasMedia = Boolean(scene.media?.length);
  const p = inAt(0);
  const imageH = hasMedia ? 420 : 0;
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: box.x, top: box.y, width: box.w, height: box.h, display: "flex", alignItems: "center" }}>
        <Panel
          style={{
            position: "relative",
            width: "100%",
            opacity: p,
            transform: `translateY(${(1 - p) * 120}px) rotate(${(1 - p) * -3}deg)`,
          }}
        >
          {hasMedia ? (
            <div style={{ position: "relative", height: imageH, width: "100%" }}>
              <MediaSequence items={scene.media ?? []} durationInFrames={durationInFrames} />
            </div>
          ) : null}
          <div style={{ padding: "30px 40px 40px" }}>
            <div
              style={{
                display: "flex",
                justifyContent: "space-between",
                alignItems: "center",
                fontFamily: FONTS.body,
                fontWeight: 900,
                fontSize: 30,
                letterSpacing: 2,
                textTransform: "uppercase",
                opacity: inAt(6),
              }}
            >
              <span style={{ color: COLORS.emberSoft }}>{h.source}</span>
              {h.date ? <span style={{ color: COLORS.textMuted, fontWeight: 700 }}>{h.date}</span> : null}
            </div>
            <div style={{ margin: "16px 0 20px", ...rule(inAt(8)) }} />
            <div style={{ fontFamily: FONTS.body, fontWeight: 800, fontSize: TYPE.headline, lineHeight: 1.12, color: COLORS.text }}>
              <HeadlineWords title={h.title} inAt={inAt} />
            </div>
          </div>
        </Panel>
      </div>
    </AbsoluteFill>
  );
};
