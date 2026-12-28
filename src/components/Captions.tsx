import { useMemo } from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { LAYOUTS } from "../config/layout";
import { COLORS, FONTS, TEXT_SHADOW, TYPE } from "../config/theme";
import { buildPages, normalize } from "../lib/captions";
import { clamp } from "../lib/motion";
import type { Scene, Word } from "../types";

/** Legendas sincronizadas palavra por palavra com a narração. */
export const Captions: React.FC<{ words: Word[]; scenes: Scene[] }> = ({ words, scenes }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const pages = useMemo(() => buildPages(words, scenes), [words, scenes]);
  const page = pages.find((p) => t >= p.start && t < p.end);
  if (!page) return null;
  const scene = scenes[page.sceneIndex];
  const spec = LAYOUTS[scene?.layout ?? "host"].captions;
  const keywords = new Set((scene?.keywords ?? []).flatMap((k) => k.split(/\s+/)).map(normalize));
  const pop = spring({ frame: frame - Math.round(page.start * fps), fps, config: { damping: 12, stiffness: 200 } });

  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: spec.x - spec.maxWidth / 2,
          width: spec.maxWidth,
          top: spec.y,
          transform: `translateY(-50%) scale(${interpolate(pop, [0, 1], [0.86, 1])})`,
          opacity: interpolate(pop, [0, 1], [0, 1], clamp),
          display: "flex",
          flexWrap: "wrap",
          justifyContent: "center",
          gap: "4px 26px",
          fontFamily: FONTS.body,
          fontWeight: 900,
          fontSize: TYPE.caption,
          lineHeight: 1.08,
          textTransform: "uppercase",
          textAlign: "center",
        }}
      >
        {page.words.map((w, i) => {
          const next = page.words[i + 1];
          const active = t >= w.start && t < (next ? next.start : page.end);
          const spoken = t >= w.start;
          const isKey = keywords.has(normalize(w.text));
          const color = active ? COLORS.emberSoft : isKey ? COLORS.gold : COLORS.text;
          return (
            <span
              key={`${w.start}-${i}`}
              style={{
                color,
                opacity: spoken ? 1 : 0.82,
                display: "inline-block",
                transform: `scale(${active ? 1.05 : 1})`,
                textShadow: active ? TEXT_SHADOW.warmGlow : TEXT_SHADOW.strong,
                WebkitTextStroke: "2px rgba(0,0,0,0.85)",
                paintOrder: "stroke fill",
              }}
            >
              {w.text}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
