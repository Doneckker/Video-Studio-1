import { AbsoluteFill } from "remotion";
import type { SceneProps } from "./common";

/**
 * Cenas animadas (`motion` e `stage`): o conteúdo são os elementos do roteiro
 * (src/components/graphics), desenhados pelo SceneRenderer; o layout só define
 * onde ficam o apresentador e as legendas (src/config/layout.ts).
 */
export const MotionScene: React.FC<SceneProps> = () => <AbsoluteFill />;
