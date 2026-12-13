import { Effects } from "../effects";
import type { Layout } from "../types";
import type { SceneProps } from "./common";
import { FactScene } from "./FactScene";
import { FrameScene } from "./FrameScene";
import { HeadlineScene } from "./HeadlineScene";
import { HostScene } from "./HostScene";
import { OutroScene } from "./OutroScene";
import { QuoteScene } from "./QuoteScene";
import { ShowcaseScene } from "./ShowcaseScene";
import { StageScene } from "./StageScene";

const SCENES: Record<Layout, React.FC<SceneProps>> = {
  host: HostScene,
  frame: FrameScene,
  showcase: ShowcaseScene,
  headline: HeadlineScene,
  fact: FactScene,
  quote: QuoteScene,
  outro: OutroScene,
  stage: StageScene,
};

export const SceneRenderer: React.FC<SceneProps> = (props) => {
  const Component = SCENES[props.scene.layout] ?? HostScene;
  // O palco desenha as próprias animações; nos outros layouts elas vêm por cima.
  const overlay = props.scene.layout !== "stage" && props.scene.fx?.length;
  return (
    <>
      <Component {...props} />
      {overlay ? <Effects scene={props.scene} durationInFrames={props.durationInFrames} /> : null}
    </>
  );
};
