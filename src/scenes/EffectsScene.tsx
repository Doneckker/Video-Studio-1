import { AbsoluteFill, interpolate, spring } from "remotion";
import { Plaque } from "../components/Plaque";
import { EFFECTS_STAGE } from "../config/layout";
import { COLORS, FONTS, GRADIENTS, TEXT_SHADOW, TYPE } from "../config/theme";
import { Effects } from "../effects";
import { clamp } from "../lib/motion";
import type { SceneProps } from "./common";
import { useSceneMotion } from "./common";

/** Título do gancho: cada palavra entra quando é falada (`titleCues`). */
const HookTitle: React.FC<{ words: string[]; cues: (number | null)[]; frame: number; fps: number; out: number }> = ({ words, cues, frame, fps, out }) => {
  const box = EFFECTS_STAGE.hookTitle;
  let last = 0;
  const times = words.map((_, i) => {
    const c = cues[i];
    last = typeof c === "number" ? c : last + 0.18;
    return last;
  });
  return (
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
        gap: "0 26px",
        textAlign: "center",
        opacity: out,
      }}
    >
      <div
        style={{
          position: "absolute",
          inset: -40,
          background: "radial-gradient(ellipse at center, rgba(0,0,0,0.65) 0%, rgba(0,0,0,0) 70%)",
        }}
      />
      {words.map((w, i) => {
        const f = Math.round(times[i] * fps) - 2;
        const p = spring({ frame: frame - f, fps, config: { damping: 11, stiffness: 220 } });
        return (
          <span
            key={i}
            style={{
              position: "relative",
              fontFamily: FONTS.title,
              fontWeight: 900,
              fontSize: TYPE.hookTitle + 8,
              lineHeight: 1.08,
              textTransform: "uppercase",
              backgroundImage: GRADIENTS.fireText,
              backgroundClip: "text",
              WebkitBackgroundClip: "text",
              color: "transparent",
              filter: "drop-shadow(0 5px 0 rgba(0,0,0,0.9)) drop-shadow(0 0 22px rgba(255,110,30,0.6))",
              display: "inline-block",
              opacity: interpolate(p, [0, 0.3], [0, 1], clamp),
              transform: `scale(${interpolate(p, [0, 1], [1.8, 1])})`,
            }}
          >
            {w}
          </span>
        );
      })}
    </div>
  );
};

/** Animações com placa de título: efeitos na área de conteúdo, placa (ou título do gancho) e nota de fonte. */
export const EffectsScene: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const { inAt, out, frame, fps } = useSceneMotion(durationInFrames);
  const words = (scene.title ?? "").split(/\s+/).filter(Boolean);
  return (
    <AbsoluteFill>
      <Effects scene={scene} durationInFrames={durationInFrames} />
      {words.length && scene.titleStyle === "hook" ? (
        <HookTitle words={words} cues={scene.titleCues ?? []} frame={frame} fps={fps} out={out} />
      ) : null}
      {words.length && scene.titleStyle !== "hook" ? <Plaque oneLine text={scene.title ?? ""} y={EFFECTS_STAGE.plaqueY} progress={inAt(0)} /> : null}
      {scene.note ? (
        <div
          style={{
            position: "absolute",
            left: 60,
            right: 60,
            top: EFFECTS_STAGE.noteY,
            textAlign: "center",
            fontFamily: FONTS.body,
            fontWeight: 700,
            fontSize: TYPE.note,
            color: COLORS.textMuted,
            textShadow: TEXT_SHADOW.strong,
            opacity: inAt(8),
          }}
        >
          {scene.note}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
