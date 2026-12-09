import type { VideoData } from "./types";

// Descobre automaticamente productions/<slug>/video.json (gerado pelo pipeline).
const ctx = require.context("../productions", true, /^\.\/[a-z0-9-]+\/video\.json$/);

export const productions: { slug: string; data: VideoData }[] = ctx
  .keys()
  .map((key) => ({ slug: key.split("/")[1], data: ctx(key) as VideoData }))
  .sort((a, b) => a.slug.localeCompare(b.slug));
