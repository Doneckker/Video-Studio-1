// Composição em 1080x1920: posições medidas nos cenários oficiais.
import type { Layout } from "../types";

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
  stage: {
    presenter: { x: 230, y: 1890, height: 640 },
    captions: { x: 650, y: 1330, maxWidth: 560 },
    content: { x: 60, y: 330, w: 960, h: 760 },
  },
};

/** Palco das animações (layout stage). */
export const STAGE = {
  /** Topo da placa de título (fora da faixa coberta pela interface). */
  plaqueY: 225,
  /** Título grande do gancho, palavra por palavra (abaixo da animação). */
  hookTitle: { x: 60, y: 1030, w: 960, h: 220 } as Rect,
  /** Nota de rodapé (fonte do dado), logo abaixo da área de conteúdo. */
  noteY: 1112,
  /** Contador no gancho: centro vertical do número. */
  counterY: 300,
} as const;
