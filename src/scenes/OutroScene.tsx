import { AbsoluteFill } from "remotion";
import { Panel } from "../components/Panel";
import { LAYOUTS } from "../config/layout";
import { COLORS, FONTS, TYPE } from "../config/theme";
import type { SceneProps } from "./common";
import { useSceneMotion } from "./common";

/** Pergunta final que convida o espectador a comentar. */
export const OutroScene: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt, frame, fps } = useSceneMotion(durationInFrames);
  const box = LAYOUTS.outro.content;
  const p = inAt(0);
  const pulse = 1 + Math.sin((frame / fps) * 4) * 0.03;
  return (
    <AbsoluteFill>
      <Panel
        padding={40}
        style={{ left: box.x, top: box.y, width: box.w, opacity: p, transform: `translateY(${(1 - p) * -80}px)` }}
      >
        <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: 64, color: COLORS.emberSoft, textAlign: "center", letterSpacing: 3 }}>
          E VOCÊ?
        </div>
        <div style={{ marginTop: 14, fontFamily: FONTS.body, fontWeight: 800, fontSize: TYPE.outroQuestion, lineHeight: 1.12, color: COLORS.text, textAlign: "center", opacity: inAt(6) }}>
          {scene.title ?? scene.text}
        </div>
        <div style={{ display: "flex", justifyContent: "center", marginTop: 26 }}>
          <div
            style={{
              padding: "10px 28px",
              borderRadius: 40,
              background: `linear-gradient(180deg, ${COLORS.crimson}, ${COLORS.blood})`,
              border: `2px solid ${COLORS.gold}`,
              fontFamily: FONTS.body,
              fontWeight: 900,
              fontSize: 34,
              color: COLORS.goldPale,
              textTransform: "uppercase",
              letterSpacing: 2,
              transform: `scale(${inAt(14) * pulse})`,
            }}
          >
            Conta nos comentários
          </div>
        </div>
      </Panel>
    </AbsoluteFill>
  );
};
