// Manchete e citação dentro do quadro do cenário. As medidas ficam aqui para que a decisão
// (o texto cabe na janela do quadro?) e o desenho das cenas usem exatamente os mesmos valores.
import { FRAME_TEXT_PAD, FRAME_WINDOW } from "../config/layout";
import { FONTS, TYPE } from "../config/theme";
import type { Scene } from "../types";
import { fitParagraph } from "./fit-text";

export const FRAME_TEXT_WIDTH = FRAME_WINDOW.w - 2 * FRAME_TEXT_PAD.x;
const FRAME_TEXT_HEIGHT = FRAME_WINDOW.h - 2 * FRAME_TEXT_PAD.y;

/** Manchete no quadro: data, filete e título (o veículo vai na faixa do quadro). */
export const HEADLINE_IN_FRAME = { metaSize: 28, ruleTop: 14, rule: 3, ruleBottom: 18, weight: 800, lineHeight: 1.12 } as const;
/** Citação no quadro: aspas, texto e autoria. */
export const QUOTE_IN_FRAME = { markSize: 140, markHeight: 56, authorSize: 30, authorGap: 20, weight: 700, lineHeight: 1.2 } as const;

export const headlineTitle = (scene: Scene) => scene.headline?.title || scene.title || "";
export const quoteParts = (scene: Scene) => scene.quote ?? { text: scene.text, author: "" };

/** Tamanho do título da manchete no quadro; `fits` é false se nem o mínimo cabe. */
export const headlineInFrameFit = (scene: Scene) => {
  const h = HEADLINE_IN_FRAME;
  const meta = scene.headline?.date ? h.metaSize + h.ruleTop + h.rule + h.ruleBottom : 0;
  return fitParagraph(headlineTitle(scene), {
    fontFamily: FONTS.body,
    fontWeight: h.weight,
    lineHeight: h.lineHeight,
    maxWidth: FRAME_TEXT_WIDTH,
    maxHeight: FRAME_TEXT_HEIGHT - meta,
    maxSize: TYPE.headline,
    minSize: TYPE.headlineMin,
  });
};

/** Tamanho do texto da citação no quadro; `fits` é false se nem o mínimo cabe. */
export const quoteInFrameFit = (scene: Scene) => {
  const q = QUOTE_IN_FRAME;
  const author = quoteParts(scene).author ? q.authorGap + q.authorSize * q.lineHeight : 0;
  return fitParagraph(quoteParts(scene).text, {
    fontFamily: FONTS.body,
    fontWeight: q.weight,
    italic: true,
    lineHeight: q.lineHeight,
    maxWidth: FRAME_TEXT_WIDTH,
    maxHeight: FRAME_TEXT_HEIGHT - q.markHeight - author,
    maxSize: TYPE.quoteFrameMax,
    minSize: TYPE.quoteMin,
  });
};

/** Manchete sem imagem e citação aparecem no quadro quando o fundo é o com quadro. */
export const showsTextInFrame = (scene: Scene) =>
  scene.background === "frame" && (scene.layout === "quote" || (scene.layout === "headline" && !scene.media?.length));

/**
 * Decide o cenário de cada cena: manchete sem imagem e citação vão para o cenário com quadro
 * quando o texto cabe na janela, a não ser que o roteiro tenha fixado o fundo (`fundo:`) ou que
 * a cena tenha animações (elas são desenhadas para o cenário aberto).
 * Precisa das fontes do canal carregadas (useChannelFontsReady).
 */
export const placeScenes = (scenes: Scene[]): Scene[] =>
  scenes.map((s) => {
    if (s.backgroundLocked || s.background === "frame" || s.fx?.length) return s;
    const fits =
      (s.layout === "headline" && !s.media?.length && headlineInFrameFit(s).fits) ||
      (s.layout === "quote" && quoteInFrameFit(s).fits);
    return fits ? { ...s, background: "frame" } : s;
  });
