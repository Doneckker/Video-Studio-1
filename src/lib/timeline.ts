import type { PresenterSpot } from "../config/layout";
import { sceneLayout } from "../config/layout";
import type { Scene, VideoData } from "../types";

export const sceneIndexAt = (scenes: Scene[], t: number) => {
  let idx = 0;
  for (let i = 0; i < scenes.length; i++) if (scenes[i].start <= t + 1e-6) idx = i;
  return idx;
};

export const presenterSpot = (scene: Scene): PresenterSpot => sceneLayout(scene).presenter;

/** Pose ativa no tempo relativo `local` da cena. */
export const poseAt = (scene: Scene, local: number) => {
  let pose = scene.pose;
  let changedAt = 0;
  for (const b of scene.poseBeats ?? []) {
    if (b.at <= local) {
      pose = b.pose;
      changedAt = b.at;
    }
  }
  return { pose, changedAt };
};

export const totalFrames = (data: VideoData, fps: number) =>
  Math.max(1, Math.ceil(data.durationInSeconds * fps));
