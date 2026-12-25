// Composição em 1080x1920: posições medidas nos cenários oficiais.
import type { ElementKind, Layout, Scene } from "../types";

export type Rect = { x: number; y: number; w: number; h: number };
/** Apresentador: x = centro do corpo, y = linha dos pés, height = altura visível. */
export type PresenterSpot = { x: number; y: number; height: number };

/** Área interna do quadro em background-with-frame.png. */
export const FRAME_WINDOW: Rect = { x: 128, y: 532, w: 824, h: 474 };
/** Faixa vermelha no topo do quadro (título da cena). */
export const FRAME_BANNER: Rect = { x: 262, y: 418, w: 548, h: 60 };
/** Margem do título até as pontas da faixa. */
export const FRAME_BANNER_PAD_X = 16;
/** Margem do texto (manchete, citação) dentro da janela do quadro. */
export const FRAME_TEXT_PAD = { x: 48, y: 36 } as const;
/**
 * Centro vertical da moldura do quadro no cenário (y≈380 a 1080, sem as fitas): o "meio" da tela.
 * Painéis no cenário aberto (manchete, citação) ficam centrados nessa altura.
 */
export const FRAME_CENTER_Y = 730;

/** Mesma área com o mesmo topo, estendida para ficar centrada na altura do quadro. */
export const centeredOnFrame = (box: Rect): Rect => ({ ...box, h: 2 * (FRAME_CENTER_Y - box.y) });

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
  effects: {
    presenter: { x: 230, y: 1890, height: 640 },
    captions: { x: 650, y: 1330, maxWidth: 560 },
    content: { x: 60, y: 330, w: 960, h: 760 },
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
export const ELEMENT_SPOTS: Record<ElementKind, { x: number; y: number; scale: number }> = {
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

/** Placa, título do gancho e nota das animações (layout effects). */
export const EFFECTS_STAGE = {
  /** Topo da placa de título (fora da faixa coberta pela interface). */
  plaqueY: 225,
  /** Título grande do gancho, palavra por palavra (abaixo da animação). */
  hookTitle: { x: 60, y: 1030, w: 960, h: 220 } as Rect,
  /** Nota de rodapé (fonte do dado), logo abaixo da área de conteúdo. */
  noteY: 1112,
  /** Contador no gancho: centro vertical do número. */
  counterY: 300,
} as const;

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
