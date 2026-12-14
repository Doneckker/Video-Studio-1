import type { ReactNode } from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { GRAPHIC_SPOTS } from "../../config/layout";
import type { Graphic, GraphicKind, Scene, Shake } from "../../types";
import type { GraphicProps } from "./core";
import { makeGraphicProps } from "./core";
import { ChoicesGraphic, CommentsGraphic, CounterGraphic, PetitionGraphic } from "./Crowd";
import { BusGraphic, GameTitleGraphic, MagnifierGraphic, PhoneGraphic } from "./Game";
import { BurstGraphic, FireWordGraphic, SealGraphic, StampGraphic } from "./Impact";
import { DimGraphic, LabelGraphic } from "./Label";
import { BrushGraphic, SignGraphic } from "./Sign";
import { CalendarGraphic, ChipGraphic, MicGraphic, ThoughtGraphic } from "./Stage";

const COMPONENTS: Record<GraphicKind, React.FC<GraphicProps>> = {
  sign: SignGraphic,
  stamp: StampGraphic,
  burst: BurstGraphic,
  bus: BusGraphic,
  calendar: CalendarGraphic,
  gameTitle: GameTitleGraphic,
  phone: PhoneGraphic,
  magnifier: MagnifierGraphic,
  seal: SealGraphic,
  mic: MicGraphic,
  chip: ChipGraphic,
  brush: BrushGraphic,
  thought: ThoughtGraphic,
  comments: CommentsGraphic,
  petition: PetitionGraphic,
  fireWord: FireWordGraphic,
  counter: CounterGraphic,
  choices: ChoicesGraphic,
  label: LabelGraphic,
  dim: DimGraphic,
};

/** Elementos que "explodem na tela" ficam à frente do apresentador por padrão. */
const TOP_KINDS = new Set<GraphicKind>(["burst"]);
export const layerOf = (g: Graphic) => g.layer ?? (TOP_KINDS.has(g.kind) ? "top" : "base");
export const hasLayer = (scene: Scene, layer: "base" | "top") => (scene.graphics ?? []).some((g) => layerOf(g) === layer);

/** Desenha os elementos animados de uma cena (dentro da Sequence da cena). */
export const GraphicsLayer: React.FC<{ scene: Scene; layer: "base" | "top" }> = ({ scene, layer }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sceneT = frame / fps;
  const graphics = (scene.graphics ?? []).filter((g) => layerOf(g) === layer);
  if (!graphics.length) return null;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {graphics.map((g, i) => {
        const props = makeGraphicProps(g, sceneT, fps, scene.duration, GRAPHIC_SPOTS[g.kind]);
        const Component = COMPONENTS[g.kind];
        return props && Component ? <Component key={`${g.kind}-${i}`} {...props} /> : null;
      })}
    </AbsoluteFill>
  );
};

/** Tremor de tela: desloca todas as camadas visuais nos impactos (balão, placa, contador). */
export const ShakeFrame: React.FC<{ shakes?: Shake[]; children: ReactNode }> = ({ shakes, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  let dx = 0;
  let dy = 0;
  let rot = 0;
  let amp = 0;
  for (const s of shakes ?? []) {
    const k = (t - s.at) / s.duration;
    if (k < 0 || k > 1) continue;
    const a = s.strength * (1 - k) ** 2;
    dx += a * Math.sin(t * 97 + s.at * 3);
    dy += a * Math.cos(t * 83 + s.at * 5);
    rot += a * 0.035 * Math.sin(t * 71);
    amp = Math.max(amp, a);
  }
  if (!amp) return <AbsoluteFill>{children}</AbsoluteFill>;
  return (
    <AbsoluteFill style={{ transform: `translate(${dx}px, ${dy}px) rotate(${rot}deg) scale(${1 + (amp * 2.4) / 1080})` }}>{children}</AbsoluteFill>
  );
};
