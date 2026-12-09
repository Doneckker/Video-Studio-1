import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import type { PresenterSpot } from "../config/layout";
import { MOTION } from "../config/theme";
import { getPose } from "../lib/catalog";
import { clamp } from "../lib/motion";
import { poseAt, presenterSpot, sceneIndexAt } from "../lib/timeline";
import type { Scene } from "../types";

const mix = (a: number, b: number, k: number) => a + (b - a) * k;
const mixSpot = (a: PresenterSpot, b: PresenterSpot, k: number): PresenterSpot => ({
  x: mix(a.x, b.x, k),
  y: mix(a.y, b.y, k),
  height: mix(a.height, b.height, k),
});

/**
 * Apresentador oficial como camada contínua do vídeo: desliza entre as posições
 * de cada layout, troca de pose com um "pop" e reage à intensidade da voz.
 * Usa somente as imagens do catálogo, sem redesenho nem espelhamento.
 */
export const PresenterTrack: React.FC<{ scenes: Scene[]; envelope?: number[] }> = ({ scenes, envelope }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const i = sceneIndexAt(scenes, t);
  const scene = scenes[i];
  if (!scene) return null;

  const sceneStartF = Math.round(scene.start * fps);
  const local = t - scene.start;

  // Movimento entre posições de layout.
  const target = presenterSpot(scene);
  const prevSpot = i > 0 ? presenterSpot(scenes[i - 1]) : null;
  const move = spring({ frame: frame - sceneStartF, fps, config: MOTION.springSoft });
  const spot = prevSpot ? mixSpot(prevSpot, target, move) : target;

  // Pose ativa e "pop" de troca.
  const { pose: poseId, changedAt } = poseAt(scene, local);
  const prevPose = i > 0 ? poseAt(scenes[i - 1], scenes[i - 1].duration).pose : null;
  const changeF = changedAt > 0 ? sceneStartF + Math.round(changedAt * fps) : sceneStartF;
  const poseChanged = changedAt > 0 || prevPose !== poseId;
  const pop = poseChanged ? spring({ frame: frame - changeF, fps, config: { damping: 9, stiffness: 180 } }) : 1;
  const popScale = interpolate(pop, [0, 1], [0.9, 1]);
  const popLift = interpolate(pop, [0, 1], [26, 0]);

  // Entrada no início do vídeo: sobe da borda inferior.
  const intro = spring({ frame, fps, config: MOTION.spring, delay: 4 });
  const introY = interpolate(intro, [0, 1], [spot.height * 0.6, 0]);

  // Respiração, balanço e reação à fala.
  const breath = 1 + Math.sin(t * 2.2) * MOTION.presenterBreath;
  const sway = Math.sin(t * 0.9) * MOTION.presenterSway;
  const env = envelope ? smoothEnvelope(envelope, frame) : 0;
  const talk = env * MOTION.presenterTalkBounce;

  const p = getPose(poseId);
  const s = (spot.height * p.heightFactor) / p.bbox.h;
  const w = p.width * s;
  const h = p.height * s;
  const anchorX = (p.bbox.x + p.bbox.w * p.anchorX) * s;
  const footY = (p.bbox.y + p.bbox.h) * s;

  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {/* Sombra no chão */}
      <div
        style={{
          position: "absolute",
          left: spot.x - spot.height * 0.24,
          top: spot.y - spot.height * 0.035,
          width: spot.height * 0.48,
          height: spot.height * 0.07,
          borderRadius: "50%",
          background: "radial-gradient(ellipse, rgba(0,0,0,0.65) 0%, rgba(0,0,0,0) 70%)",
          transform: `translateY(${introY}px)`,
        }}
      />
      <Img
        src={staticFile(p.src)}
        style={{
          position: "absolute",
          left: spot.x - anchorX,
          top: spot.y - footY,
          width: w,
          height: h,
          transformOrigin: `${anchorX}px ${footY}px`,
          transform: `translateY(${introY + popLift - talk}px) rotate(${sway}deg) scale(${popScale * (1 + env * 0.012)}, ${popScale * breath})`,
          filter: "drop-shadow(0 0 26px rgba(255,120,40,0.30)) drop-shadow(0 10px 18px rgba(0,0,0,0.55))",
        }}
      />
      {/* Luz quente da fogueira no lado do personagem */}
      <div
        style={{
          position: "absolute",
          left: spot.x - spot.height * 0.5,
          top: spot.y - spot.height * 0.45,
          width: spot.height,
          height: spot.height * 0.5,
          background: "radial-gradient(ellipse at 70% 100%, rgba(255,120,30,0.16) 0%, rgba(0,0,0,0) 65%)",
          mixBlendMode: "screen",
          opacity: interpolate(intro, [0, 1], [0, 1], clamp),
        }}
      />
    </AbsoluteFill>
  );
};

/** Média móvel curta para o movimento não tremer. */
const smoothEnvelope = (env: number[], frame: number) => {
  let sum = 0;
  let n = 0;
  for (let k = -2; k <= 1; k++) {
    const v = env[frame + k];
    if (v !== undefined) {
      sum += v;
      n++;
    }
  }
  return n ? sum / n : 0;
};
