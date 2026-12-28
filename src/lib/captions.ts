import type { Scene, Word } from "../types";
import { sceneIndexAt } from "./timeline";

type Page = { words: Word[]; start: number; end: number; sceneIndex: number };

const MAX_WORDS = 4;
const MAX_CHARS = 22;

/** Forma de comparar palavras: minúsculas, sem acento nem pontuação. */
export const normalize = (s: string) =>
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
