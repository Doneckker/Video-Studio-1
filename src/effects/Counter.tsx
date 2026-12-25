import { Easing, interpolate, spring } from "remotion";
import { EFFECTS_STAGE } from "../config/layout";
import { COLORS, FONTS, GRADIENTS, TEXT_SHADOW, TYPE } from "../config/theme";
import { VIDEO } from "../config/video";
import { countUp } from "../lib/count";
import { clamp } from "../lib/motion";
import { useFitSize } from "../lib/use-fit-size";
import type { EffectProps } from "./types";

/** Contador que dispara de 0 até o valor e trava com um estalo (topo da tela). */
export const Counter: React.FC<EffectProps> = ({ fx, t, fps, frame }) => {
  const dur = fx.duration ?? 0.6;
  const size = useFitSize(fx.text ?? "0", TYPE.counter, VIDEO.width - 160);
  const labelSize = useFitSize(fx.label ?? "", 36, VIDEO.width - 160, { family: FONTS.body, tracking: 2, uppercase: true });
  if (t < fx.at - 0.1) return null;
  const k = interpolate(t, [fx.at, fx.at + dur], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const appear = interpolate(t, [fx.at - 0.1, fx.at + 0.05], [0, 1], clamp);
  const lockF = Math.round((fx.at + dur) * fps);
  const lock = frame >= lockF ? spring({ frame: frame - lockF, fps, config: { damping: 8, stiffness: 260 } }) : 0;
  const bump = frame >= lockF ? interpolate(lock, [0, 1], [1.28, 1]) : 0.92 + k * 0.08;
  const glow = frame >= lockF ? interpolate(frame - lockF, [0, 12], [1, 0.35], clamp) : 0.35;
  return (
    <div
      style={{
        position: "absolute",
        left: 0,
        width: VIDEO.width,
        top: EFFECTS_STAGE.counterY - TYPE.counter * 0.6,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        opacity: appear,
      }}
    >
      <div
        style={{
          fontFamily: FONTS.title,
          fontWeight: 900,
          fontSize: size,
          lineHeight: 1,
          backgroundImage: GRADIENTS.fireText,
          WebkitBackgroundClip: "text",
          backgroundClip: "text",
          color: "transparent",
          transform: `scale(${bump})`,
          filter: `drop-shadow(0 6px 0 rgba(0,0,0,0.9)) drop-shadow(0 0 ${20 + glow * 40}px rgba(255,110,30,${0.4 + glow * 0.5}))`,
          fontVariantNumeric: "tabular-nums",
        }}
      >
        {countUp(fx.text ?? "0", k)}
      </div>
      {fx.label ? (
        <div
          style={{
            marginTop: 6,
            fontFamily: FONTS.body,
            fontWeight: 900,
            fontSize: labelSize,
            letterSpacing: 2,
            textTransform: "uppercase",
            color: COLORS.text,
            textShadow: TEXT_SHADOW.strong,
          }}
        >
          {fx.label}
        </div>
      ) : null}
    </div>
  );
};
