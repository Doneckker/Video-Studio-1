import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { ELEMENT_SPOTS } from "../config/layout";
import type { ElementKind, Scene, SceneElement } from "../types";
import type { ElementProps } from "./core";
import { makeElementProps } from "./core";
import { ChoicesElement, CommentsElement, CounterElement, PetitionElement } from "./Crowd";
import { BusElement, GameTitleElement, MagnifierElement, PhoneElement } from "./Game";
import { BurstElement, FireWordElement, SealElement, StampElement } from "./Impact";
import { DimElement, LabelElement } from "./Label";
import { BrushElement, SignElement } from "./Sign";
import { CalendarElement, ChipElement, MicElement, ThoughtElement } from "./Stage";

const COMPONENTS: Record<ElementKind, React.FC<ElementProps>> = {
  sign: SignElement,
  stamp: StampElement,
  burst: BurstElement,
  bus: BusElement,
  calendar: CalendarElement,
  gameTitle: GameTitleElement,
  phone: PhoneElement,
  magnifier: MagnifierElement,
  seal: SealElement,
  mic: MicElement,
  chip: ChipElement,
  brush: BrushElement,
  thought: ThoughtElement,
  comments: CommentsElement,
  petition: PetitionElement,
  fireWord: FireWordElement,
  counter: CounterElement,
  choices: ChoicesElement,
  label: LabelElement,
  dim: DimElement,
};

/** Elementos que "explodem na tela" ficam à frente do apresentador por padrão. */
const TOP_KINDS = new Set<ElementKind>(["burst"]);
export const layerOf = (g: SceneElement) => g.layer ?? (TOP_KINDS.has(g.kind) ? "top" : "base");
export const hasLayer = (scene: Scene, layer: "base" | "top") => (scene.elements ?? []).some((g) => layerOf(g) === layer);

/** Desenha os elementos animados de uma cena (dentro da Sequence da cena). */
export const ElementsLayer: React.FC<{ scene: Scene; layer: "base" | "top" }> = ({ scene, layer }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sceneT = frame / fps;
  const elements = (scene.elements ?? []).filter((g) => layerOf(g) === layer);
  if (!elements.length) return null;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {elements.map((g, i) => {
        const props = makeElementProps(g, sceneT, fps, scene.duration, ELEMENT_SPOTS[g.kind]);
        const Component = COMPONENTS[g.kind];
        return props && Component ? <Component key={`${g.kind}-${i}`} {...props} /> : null;
      })}
    </AbsoluteFill>
  );
};
