import { HostScene } from "../scenes/HostScene";
import type { SceneProps } from "../scenes/common";
import { Cartas } from "./Cartas";
import { Clima } from "./Clima";
import type { GraphicProps } from "./common";
import { Comparacao } from "./Comparacao";
import { DejaVu } from "./DejaVu";
import { Escolha } from "./Escolha";
import { Explosao } from "./Explosao";
import { Feed } from "./Feed";
import { Laboratorio } from "./Laboratorio";
import { Pergaminho } from "./Pergaminho";

/**
 * Gráficos animados disponíveis no roteiro ([grafico: tipo]). Posições em
 * GRAPHIC_LAYOUTS (src/config/layout.ts); efeitos sonoros em GRAPHIC_SFX
 * (scripts/pipeline/graphics.mjs). Tipo novo entra também no catálogo (scripts/animacoes/exemplos.mjs).
 */
export const GRAPHICS: Record<string, React.FC<GraphicProps>> = {
  comparacao: Comparacao,
  feed: Feed,
  explosao: Explosao,
  pergaminho: Pergaminho,
  laboratorio: Laboratorio,
  clima: Clima,
  dejavu: DejaVu,
  cartas: Cartas,
  escolha: Escolha,
};

/** Cena com gráfico animado; tipo desconhecido cai no layout do apresentador. */
export const GraphicScene: React.FC<SceneProps> = ({ scene, durationInFrames }) => {
  const Component = scene.graphic ? GRAPHICS[scene.graphic.type] : undefined;
  if (!Component || !scene.graphic) return <HostScene scene={scene} durationInFrames={durationInFrames} />;
  return <Component scene={scene} graphic={scene.graphic} durationInFrames={durationInFrames} />;
};
