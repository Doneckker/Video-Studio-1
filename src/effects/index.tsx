import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import type { Rect } from "../config/layout";
import { sceneLayout } from "../config/layout";
import type { EffectKind, Scene } from "../types";
import { Banner } from "./Banner";
import { Bars } from "./Bars";
import { Booths } from "./Booths";
import { Calendar } from "./Calendar";
import { Conveyor } from "./Conveyor";
import { Counter } from "./Counter";
import { Desk } from "./Desk";
import { Flood } from "./Flood";
import { Pile } from "./Pile";
import { PixelDev } from "./PixelDev";
import { Scroll } from "./Scroll";
import { Seal } from "./Seal";
import { Sparks } from "./Sparks";
import { Stamp } from "./Stamp";
import type { EffectProps } from "./types";

type Spec = {
  component: React.FC<EffectProps & { quote?: Scene["quote"] }>;
  /** Ordem de desenho (maior = mais à frente). */
  z: number;
  /** "panel" divide a área com outros painéis da cena (lado a lado); "full" usa a área toda. */
  area: "panel" | "full";
};

const EFFECTS: Record<EffectKind, Spec> = {
  flood: { component: Flood, z: 1, area: "full" },
  pile: { component: Pile, z: 1, area: "full" },
  banner: { component: Banner, z: 1, area: "full" },
  booths: { component: Booths, z: 1, area: "full" },
  bars: { component: Bars, z: 1, area: "full" },
  desk: { component: Desk, z: 1, area: "full" },
  scroll: { component: Scroll, z: 1, area: "full" },
  conveyor: { component: Conveyor, z: 1, area: "full" },
  lonelyDev: { component: PixelDev, z: 1, area: "panel" },
  calendar: { component: Calendar, z: 1, area: "panel" },
  counter: { component: Counter, z: 5, area: "full" },
  stamp: { component: Stamp, z: 8, area: "full" },
  seal: { component: Seal, z: 8, area: "full" },
  sparks: { component: Sparks, z: 9, area: "full" },
};

/** Animações de uma cena, desenhadas na área de conteúdo do layout. */
export const Effects: React.FC<{ scene: Scene; durationInFrames: number }> = ({ scene, durationInFrames }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const list = (scene.fx ?? []).filter((fx) => EFFECTS[fx.kind]);
  if (!list.length) return null;
  const area = sceneLayout(scene).content;
  const panels = list.filter((fx) => EFFECTS[fx.kind].area === "panel");
  const boxOf = (i: number): Rect => {
    const fx = list[i];
    if (EFFECTS[fx.kind].area !== "panel" || panels.length < 2) return area;
    const k = panels.indexOf(fx);
    const w = area.w / panels.length;
    return { x: area.x + k * w, y: area.y, w, h: area.h };
  };
  const ordered = list.map((fx, i) => ({ fx, i })).sort((a, b) => EFFECTS[a.fx.kind].z - EFFECTS[b.fx.kind].z);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {ordered.map(({ fx, i }) => {
        const Component = EFFECTS[fx.kind].component;
        return (
          <Component
            key={`${fx.kind}-${i}`}
            fx={fx}
            box={boxOf(i)}
            frame={frame}
            t={frame / fps}
            fps={fps}
            duration={durationInFrames / fps}
            quote={scene.quote}
          />
        );
      })}
    </AbsoluteFill>
  );
};
