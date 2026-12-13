// Composição em 1080x1920: posições medidas nos cenários oficiais.
import type { Layout, Scene } from "../types";

export type Rect = { x: number; y: number; w: number; h: number };
/** Apresentador: x = centro do corpo, y = linha dos pés, height = altura visível. */
export type PresenterSpot = { x: number; y: number; height: number };

/** Área interna do quadro em background-with-frame.png. */
export const FRAME_WINDOW: Rect = { x: 128, y: 532, w: 824, h: 474 };
/** Faixa vermelha no topo do quadro (título da cena). */
export const FRAME_BANNER: Rect = { x: 262, y: 418, w: 548, h: 60 };
/** Centro da fogueira (luz e brasas). */
export const FIRE = { x: 540, y: 1580 } as const;

export type LayoutSpec = {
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
  graphic: {
    presenter: { x: 225, y: 1890, height: 630 },
    captions: { x: 620, y: 1300, maxWidth: 620 },
    content: { x: 60, y: 250, w: 960, h: 900 },
  },
};

/**
 * Gráficos animados (src/graphics): área do gráfico, apresentador e legendas de cada tipo.
 * O apresentador fica à esquerda, abaixo do gráfico, sem cobrir a fogueira.
 */
export const GRAPHIC_LAYOUTS: Record<string, LayoutSpec> = {
  comparacao: {
    presenter: { x: 215, y: 1890, height: 610 },
    captions: { x: 625, y: 1300, maxWidth: 610 },
    content: { x: 60, y: 270, w: 960, h: 600 },
  },
  feed: {
    presenter: { x: 215, y: 1890, height: 610 },
    captions: { x: 625, y: 1310, maxWidth: 610 },
    content: { x: 60, y: 250, w: 960, h: 940 },
  },
  explosao: {
    presenter: { x: 230, y: 1890, height: 650 },
    captions: { x: 625, y: 1320, maxWidth: 610 },
    content: { x: 60, y: 250, w: 960, h: 900 },
  },
  pergaminho: {
    presenter: { x: 215, y: 1890, height: 640 },
    captions: { x: 635, y: 1300, maxWidth: 600 },
    content: { x: 60, y: 250, w: 960, h: 900 },
  },
  laboratorio: {
    presenter: { x: 215, y: 1890, height: 610 },
    captions: { x: 625, y: 1320, maxWidth: 610 },
    content: { x: 60, y: 300, w: 960, h: 860 },
  },
  clima: {
    presenter: { x: 250, y: 1885, height: 620 },
    captions: { x: 600, y: 1222, maxWidth: 580 },
    content: FRAME_WINDOW,
  },
  dejavu: {
    presenter: { x: 235, y: 1890, height: 680 },
    captions: { x: 625, y: 1320, maxWidth: 610 },
    content: { x: 110, y: 340, w: 860, h: 540 },
  },
  cartas: {
    presenter: { x: 230, y: 1890, height: 680 },
    captions: { x: 625, y: 1250, maxWidth: 610 },
    content: { x: 300, y: 330, w: 720, h: 640 },
  },
  escolha: {
    presenter: { x: 290, y: 1870, height: 860 },
    captions: { x: 540, y: 880, maxWidth: 900 },
    content: { x: 80, y: 240, w: 920, h: 560 },
  },
};

/** Posições da cena: as do gráfico animado, quando houver, ou as do layout. */
export const sceneLayout = (scene: Pick<Scene, "layout" | "graphic">): LayoutSpec =>
  (scene.layout === "graphic" && scene.graphic ? GRAPHIC_LAYOUTS[scene.graphic.type] : undefined) ?? LAYOUTS[scene.layout];
