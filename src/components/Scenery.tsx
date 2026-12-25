import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { FIRE } from "../config/layout";
import { MOTION } from "../config/theme";
import { clamp, flicker, sceneryCamera } from "../lib/motion";
import type { BackgroundId, Scene } from "../types";
import { Embers } from "./Embers";

const SRC: Record<BackgroundId, string> = {
  frame: "assets/scenes/background-with-frame.png",
  open: "assets/scenes/background-without-frame.png",
};

/**
 * Cenário oficial permanente. As imagens originais não são alteradas: apenas
 * recebem luz de fogueira animada, brasas e um zoom lento por cima.
 */
export const Scenery: React.FC<{ scenes: Scene[] }> = ({ scenes }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;

  // Opacidade do cenário com quadro, com transição suave nas trocas.
  let frameOpacity = scenes[0]?.background === "frame" ? 1 : 0;
  for (let i = 1; i < scenes.length; i++) {
    const s = scenes[i];
    const prev = scenes[i - 1];
    if (s.background === prev.background) continue;
    const startF = Math.round(s.start * fps);
    const target = s.background === "frame" ? 1 : 0;
    const from = target === 1 ? 0 : 1;
    if (frame >= startF - MOTION.backgroundCrossfade / 2) {
      frameOpacity = interpolate(
        frame,
        [startF - MOTION.backgroundCrossfade / 2, startF + MOTION.backgroundCrossfade / 2],
        [from, target],
        clamp,
      );
    }
  }

  const glow = flicker(t);

  return (
    <AbsoluteFill style={{ backgroundColor: "#000", overflow: "hidden" }}>
      <AbsoluteFill style={sceneryCamera(frame, durationInFrames)}>
        <Img src={staticFile(SRC.open)} style={{ width: "100%", height: "100%" }} />
        <AbsoluteFill style={{ opacity: frameOpacity }}>
          <Img src={staticFile(SRC.frame)} style={{ width: "100%", height: "100%" }} />
        </AbsoluteFill>
      </AbsoluteFill>
      {/* Luz da fogueira pulsando sobre o cenário */}
      <AbsoluteFill
        style={{
          mixBlendMode: "screen",
          opacity: 0.22 + glow * 0.22,
          background: `radial-gradient(ellipse 620px 520px at ${FIRE.x}px ${FIRE.y}px, rgba(255,140,40,0.55) 0%, rgba(255,90,20,0.18) 45%, rgba(0,0,0,0) 75%)`,
        }}
      />
      <Embers />
      {/* Vinheta cinematográfica */}
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse 120% 85% at 50% 55%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)",
        }}
      />
    </AbsoluteFill>
  );
};
