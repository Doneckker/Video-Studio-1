export const VIDEO = {
  width: 1080,
  height: 1920,
  fps: 30,
} as const;

/** Áreas cobertas pela interface do YouTube Shorts / TikTok (para revisão). */
export const SAFE_ZONES = {
  top: 210,
  bottom: 380,
  rightColumn: { x: 930, top: 1000, bottom: 1700 },
} as const;
