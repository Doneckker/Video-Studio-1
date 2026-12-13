import type { Layout } from "../types";
import type { SceneProps } from "./common";
import { FactScene } from "./FactScene";
import { FrameScene } from "./FrameScene";
import { GraphicScene } from "../graphics";
import { HeadlineScene } from "./HeadlineScene";
import { HostScene } from "./HostScene";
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
};

export const SceneRenderer: React.FC<SceneProps> = (props) => {
  const Component = SCENES[props.scene.layout] ?? HostScene;
  return <Component {...props} />;
};
