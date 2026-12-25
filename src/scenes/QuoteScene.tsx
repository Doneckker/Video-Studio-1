import { useMemo } from "react";
import { AbsoluteFill } from "remotion";
import { useChannelFontsReady } from "../components/FontLoader";
import { FrameBanner, FrameWindow } from "../components/FrameParts";
import { Panel } from "../components/Panel";
import { FRAME_TEXT_PAD, LAYOUTS, centeredOnFrame } from "../config/layout";
import { COLORS, FONTS, GRADIENTS, TEXT_SHADOW, TYPE } from "../config/theme";
import { QUOTE_IN_FRAME, quoteInFrameFit, quoteParts, showsTextInFrame } from "../lib/frame-text";
import type { SceneProps } from "./common";
import { useSceneMotion } from "./common";

/** Declaração com autoria (texto real, citado da fonte). */
export const QuoteScene: React.FC<SceneProps> = (props) => {
  // Com o pergaminho (fx "scroll"), a citação é desenhada pela animação.
  if (props.scene.fx?.some((fx) => fx.kind === "scroll")) return null;
  return showsTextInFrame(props.scene) ? <QuoteInFrame {...props} /> : <QuotePanel {...props} />;
};

/** No cenário com quadro: a declaração ocupa a janela e a faixa diz "Declaração". */
const QuoteInFrame: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt } = useSceneMotion(durationInFrames);
  const fontsReady = useChannelFontsReady();
  const size = useMemo(() => (fontsReady ? quoteInFrameFit(scene).size : TYPE.quoteFrameMax), [fontsReady, scene]);
  const q = quoteParts(scene);
  const Q = QUOTE_IN_FRAME;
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
          <div style={{ flexShrink: 0, height: Q.markHeight, fontFamily: FONTS.title, fontWeight: 900, fontSize: Q.markSize, lineHeight: 0.6, color: COLORS.ember }}>
            “
          </div>
          <div
            style={{
              fontFamily: FONTS.body,
              fontWeight: Q.weight,
              fontStyle: "italic",
              fontSize: size,
              lineHeight: Q.lineHeight,
              color: COLORS.text,
              textShadow: TEXT_SHADOW.strong,
              opacity: inAt(8),
            }}
          >
            {q.text}
          </div>
          {q.author ? (
            <div
              style={{
                marginTop: Q.authorGap,
                fontFamily: FONTS.title,
                fontWeight: 800,
                fontSize: Q.authorSize,
                lineHeight: Q.lineHeight,
                color: COLORS.gold,
                textShadow: TEXT_SHADOW.strong,
                opacity: inAt(14),
              }}
            >
              — {q.author}
            </div>
          ) : null}
        </div>
      </FrameWindow>
      <FrameBanner text="Declaração" progress={inAt(6)} />
    </AbsoluteFill>
  );
};

/** No cenário aberto: painel de ferro centrado na altura do quadro. */
const QuotePanel: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt } = useSceneMotion(durationInFrames);
  const box = centeredOnFrame(LAYOUTS.quote.content);
  const q = quoteParts(scene);
  const p = inAt(0);
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: box.x, top: box.y, width: box.w, height: box.h, display: "flex", alignItems: "center" }}>
        <Panel padding={56} style={{ position: "relative", width: "100%", opacity: p, transform: `scale(${0.85 + p * 0.15})` }}>
          <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: 180, lineHeight: 0.6, color: COLORS.ember, height: 80 }}>
            “
          </div>
          <div style={{ fontFamily: FONTS.body, fontWeight: 700, fontStyle: "italic", fontSize: TYPE.quote, lineHeight: 1.2, color: COLORS.text, opacity: inAt(6) }}>
            {q.text}
          </div>
          {q.author ? (
            <div style={{ marginTop: 30, fontFamily: FONTS.title, fontWeight: 800, fontSize: 34, color: COLORS.gold, opacity: inAt(12) }}>
              — {q.author}
            </div>
          ) : null}
        </Panel>
      </div>
    </AbsoluteFill>
  );
};
