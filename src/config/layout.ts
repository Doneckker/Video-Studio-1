// Composição em 1080x1920: posições medidas nos cenários oficiais.
import type { GraphicKind, Layout } from "../types";

export type Rect = { x: number; y: number; w: number; h: number };
/** Apresentador: x = centro do corpo, y = linha dos pés, height = altura visível. */
export type PresenterSpot = { x: number; y: number; height: number };

/** Área interna do quadro em background-with-frame.png. */
export const FRAME_WINDOW: Rect = { x: 128, y: 532, w: 824, h: 474 };
/** Faixa vermelha no topo do quadro (título da cena). */
export const FRAME_BANNER: Rect = { x: 262, y: 418, w: 548, h: 60 };
/** Centro da fogueira (luz e brasas). */
export const FIRE = { x: 540, y: 1580 } as const;

type LayoutSpec = {
  presenter: PresenterSpot;
  /** Centro vertical das legendas e largura máxima. */
  captions: { x: number; y: number; maxWidth: number };
  /** Área principal de conteúdo (mídia, manchete, número...). */
  content: Rect;
};

export const LAYOUTS: Record<Layout, LayoutSpec> = {
  host: {
    presenter: { x: 360, y: 1860, height: 1000 },
    captions: { x: 540, y: 690, maxWidth: 900 },
    content: { x: 70, y: 260, w: 940, h: 330 },
  },
  frame: {
    presenter: { x: 255, y: 1885, height: 660 },
    captions: { x: 600, y: 1190, maxWidth: 680 },
    content: FRAME_WINDOW,
  },
  showcase: {
    presenter: { x: 230, y: 1890, height: 620 },
    captions: { x: 610, y: 1290, maxWidth: 640 },
    content: { x: 60, y: 300, w: 960, h: 760 },
  },
  headline: {
    presenter: { x: 230, y: 1890, height: 620 },
    captions: { x: 610, y: 1300, maxWidth: 640 },
    content: { x: 70, y: 280, w: 940, h: 860 },
  },
  fact: {
    presenter: { x: 260, y: 1890, height: 700 },
    captions: { x: 620, y: 1260, maxWidth: 620 },
    content: { x: 80, y: 360, w: 920, h: 640 },
  },
  quote: {
    presenter: { x: 240, y: 1890, height: 640 },
    captions: { x: 610, y: 1290, maxWidth: 640 },
    content: { x: 80, y: 320, w: 920, h: 760 },
  },
  outro: {
    presenter: { x: 330, y: 1860, height: 940 },
    captions: { x: 540, y: 820, maxWidth: 900 },
    content: { x: 80, y: 260, w: 920, h: 440 },
  },
  motion: {
    presenter: { x: 225, y: 1890, height: 640 },
    captions: { x: 670, y: 1240, maxWidth: 500 },
    content: { x: 60, y: 240, w: 960, h: 900 },
  },
  stage: {
    presenter: { x: 330, y: 1870, height: 900 },
    captions: { x: 540, y: 845, maxWidth: 900 },
    content: { x: 60, y: 240, w: 960, h: 480 },
  },
};

/**
 * Posição padrão (centro) e escala de cada elemento animado nas cenas `motion`/`stage`.
 * O roteiro pode trocar com `x:`, `y:` e `escala:`. Mantém a área de conteúdo acima das
 * legendas e longe das zonas de interface (topo 210 px, base 380 px).
 */
export const GRAPHIC_SPOTS: Record<GraphicKind, { x: number; y: number; scale: number }> = {
  sign: { x: 610, y: 690, scale: 1 },
  stamp: { x: 610, y: 640, scale: 1 },
  burst: { x: 560, y: 560, scale: 1 },
  bus: { x: 540, y: 330, scale: 1 },
  calendar: { x: 560, y: 650, scale: 1 },
  gameTitle: { x: 560, y: 600, scale: 1 },
  phone: { x: 640, y: 720, scale: 1 },
  magnifier: { x: 540, y: 640, scale: 1 },
  seal: { x: 560, y: 700, scale: 1 },
  mic: { x: 540, y: 600, scale: 1 },
  chip: { x: 540, y: 1000, scale: 1 },
  brush: { x: 900, y: 640, scale: 1 },
  thought: { x: 700, y: 380, scale: 1 },
  comments: { x: 540, y: 700, scale: 1 },
  petition: { x: 600, y: 720, scale: 1 },
  fireWord: { x: 560, y: 360, scale: 1 },
  counter: { x: 560, y: 640, scale: 1 },
  choices: { x: 540, y: 470, scale: 1 },
  label: { x: 540, y: 255, scale: 1 },
  dim: { x: 540, y: 960, scale: 1 },
};
