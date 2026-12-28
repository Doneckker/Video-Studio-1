import { AbsoluteFill } from "remotion";
import { LAYOUTS } from "../config/layout";
import { FONTS, GRADIENTS, TYPE } from "../config/theme";
import { fitWords } from "../lib/text";
import type { SceneProps } from "./common";
import { useSceneMotion } from "./common";

/** Apresentador em destaque com título de impacto (gancho e comentários). */
export const HostScene: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt } = useSceneMotion(durationInFrames);
  const box = LAYOUTS.host.content;
  const title = (scene.title ?? "").toUpperCase();
  const words = title.split(/\s+/).filter(Boolean);
  const fontSize = fitWords(title, box.w, { family: FONTS.title, weight: 900, size: TYPE.hookTitle });
  return (
    <AbsoluteFill>
      {words.length ? (
        <div
          style={{
            position: "absolute",
            left: box.x,
            top: box.y,
            width: box.w,
            height: box.h,
            display: "flex",
            flexWrap: "wrap",
            alignContent: "center",
            justifyContent: "center",
            gap: "0 22px",
            textAlign: "center",
          }}
        >
          {words.map((w, i) => {
            const p = inAt(3 + i * 4);
            return (
              <span
                key={i}
                style={{
                  fontFamily: FONTS.title,
                  fontWeight: 900,
                  fontSize,
                  lineHeight: 1.12,
                  textTransform: "uppercase",
                  backgroundImage: GRADIENTS.fireText,
                  backgroundClip: "text",
                  WebkitBackgroundClip: "text",
                  color: "transparent",
                  filter: "drop-shadow(0 5px 0 rgba(0,0,0,0.9)) drop-shadow(0 0 22px rgba(255,110,30,0.55))",
                  display: "inline-block",
                  opacity: p,
                  transform: `translateY(${(1 - p) * 50}px) scale(${0.7 + p * 0.3})`,
                }}
              >
                {w}
              </span>
            );
          })}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
