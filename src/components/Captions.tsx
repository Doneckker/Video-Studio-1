import { useMemo } from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { LAYOUTS, sceneLayout } from "../config/layout";
import { COLORS, FONTS, TEXT_SHADOW, TYPE } from "../config/theme";
import { clamp } from "../lib/motion";
import { sceneIndexAt } from "../lib/timeline";
import type { Scene, Word } from "../types";

type Page = { words: Word[]; start: number; end: number; sceneIndex: number };

const MAX_WORDS = 4;
const MAX_CHARS = 22;

const normalize = (s: string) =>
  s
    .toLowerCase()
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .replace(/[^\p{L}\p{N}]/gu, "");

/** Agrupa palavras em "páginas" curtas, quebrando em pontuação, pausas e cenas. */
export const buildPages = (words: Word[], scenes: Scene[]): Page[] => {
  const pages: Page[] = [];
  let cur: Word[] = [];
  let curScene = -1;
  const flush = () => {
    if (!cur.length) return;
    pages.push({ words: cur, start: cur[0].start, end: cur[cur.length - 1].end, sceneIndex: curScene });
    cur = [];
  };
  for (let i = 0; i < words.length; i++) {
    const w = words[i];
    const si = sceneIndexAt(scenes, w.start);
    if (si !== curScene) {
      flush();
      curScene = si;
    }
    const chars = cur.reduce((n, x) => n + x.text.length + 1, 0) + w.text.length;
    const gap = cur.length ? w.start - cur[cur.length - 1].end : 0;
    if (cur.length >= MAX_WORDS || chars > MAX_CHARS || gap > 0.45) flush();
    cur.push(w);
    if (/[.!?…:;]$/.test(w.text) || (/,$/.test(w.text) && cur.length >= 2)) flush();
  }
  flush();
  // Cada página fica visível até a próxima começar (sem piscar), com limite.
  for (let i = 0; i < pages.length; i++) {
    const next = pages[i + 1];
    const sceneEnd = scenes[pages[i].sceneIndex]
      ? scenes[pages[i].sceneIndex].start + scenes[pages[i].sceneIndex].duration
      : Infinity;
    pages[i].end = Math.min(next ? next.start : pages[i].end + 0.6, pages[i].end + 0.6, sceneEnd);
  }
  return pages;
};

/** Legendas sincronizadas palavra por palavra com a narração. */
export const Captions: React.FC<{ words: Word[]; scenes: Scene[] }> = ({ words, scenes }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const pages = useMemo(() => buildPages(words, scenes), [words, scenes]);
  const page = pages.find((p) => t >= p.start && t < p.end);
  if (!page) return null;
  const scene = scenes[page.sceneIndex];
  if (scene?.hideCaptions) return null;
  const spec = scene ? sceneLayout(scene).captions : LAYOUTS.host.captions;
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
