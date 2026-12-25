import { Effects } from "../effects";
import { ElementsLayer } from "../elements";
import { GraphicScene } from "../graphics";
import type { Layout } from "../types";
import type { SceneProps } from "./common";
import { EffectsScene } from "./EffectsScene";
import { FactScene } from "./FactScene";
import { FrameScene } from "./FrameScene";
import { HeadlineScene } from "./HeadlineScene";
import { HostScene } from "./HostScene";
import { MotionScene } from "./MotionScene";
import { OutroScene } from "./OutroScene";
import { QuoteScene } from "./QuoteScene";
import { ShowcaseScene } from "./ShowcaseScene";

const SCENES: Record<Layout, React.FC<SceneProps>> = {
  host: HostScene,
  frame: FrameScene,
  showcase: ShowcaseScene,
  headline: HeadlineScene,
  fact: FactScene,
  quote: QuoteScene,
  outro: OutroScene,
  graphic: GraphicScene,
  effects: EffectsScene,
  motion: MotionScene,
  stage: MotionScene,
};

/** Conteúdo do layout + animações e elementos da cena que ficam atrás do apresentador. */
export const SceneRenderer: React.FC<SceneProps> = (props) => {
  const Component = SCENES[props.scene.layout] ?? HostScene;
  // O layout effects desenha as próprias animações; nos outros layouts elas vêm por cima.
  const overlay = props.scene.layout !== "effects" && props.scene.fx?.length;
  return (
    <>
      <Component {...props} />
      {overlay ? <Effects scene={props.scene} durationInFrames={props.durationInFrames} /> : null}
      <ElementsLayer scene={props.scene} layer="base" />
    </>
  );
};
