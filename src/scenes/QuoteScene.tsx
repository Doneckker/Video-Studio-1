import { AbsoluteFill } from "remotion";
import { Panel } from "../components/Panel";
import { LAYOUTS } from "../config/layout";
import { COLORS, FONTS, TYPE } from "../config/theme";
import type { SceneProps } from "./common";
import { useSceneMotion } from "./common";

/** Declaração com autoria (texto real, citado da fonte). */
export const QuoteScene: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt } = useSceneMotion(durationInFrames);
  const box = LAYOUTS.quote.content;
  const q = scene.quote ?? { text: scene.text, author: "" };
  const p = inAt(0);
  // Com o pergaminho (fx "scroll"), a citação é desenhada pela animação.
  if (scene.fx?.some((fx) => fx.kind === "scroll")) return null;
  return (
    <AbsoluteFill>
      <Panel
        padding={56}
        style={{ left: box.x, top: box.y, width: box.w, opacity: p, transform: `scale(${0.85 + p * 0.15})` }}
      >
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
    </AbsoluteFill>
  );
};
