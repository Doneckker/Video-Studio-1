import { Composition, Folder } from "remotion";
import catalogo from "./catalogo-animacoes.json";
import { AnimationSheet, sheetSize } from "./components/AnimationSheet";
import { VIDEO } from "./config/video";
import { productions } from "./productions";
import { previewData } from "./preview";
import type { VideoData } from "./types";
import { Video } from "./Video";

const durationOf = (s: number) => Math.max(1, Math.ceil(s * VIDEO.fps));

export const RemotionRoot: React.FC = () => (
  <>
    <Folder name="Producoes">
      {productions.map(({ slug, data }) => (
        <Composition
          key={slug}
          id={`prod-${slug}`}
          component={Video}
          width={VIDEO.width}
          height={VIDEO.height}
          fps={VIDEO.fps}
          durationInFrames={durationOf(data.durationInSeconds)}
          defaultProps={{ data }}
        />
      ))}
    </Folder>
    <Folder name="Estudio">
      <Composition
        id="preview-layouts"
        component={Video}
        width={VIDEO.width}
        height={VIDEO.height}
        fps={VIDEO.fps}
        durationInFrames={durationOf(previewData.durationInSeconds)}
        defaultProps={{ data: previewData }}
      />
      {/* Todas as animações, uma depois da outra (gerado por `npm run animacoes`). */}
      <Composition
        id="catalogo-animacoes"
        component={Video}
        width={VIDEO.width}
        height={VIDEO.height}
        fps={VIDEO.fps}
        durationInFrames={durationOf(catalogo.durationInSeconds)}
        defaultProps={{ data: catalogo as unknown as VideoData }}
      />
      <Composition
        id="folha-animacoes"
        component={AnimationSheet}
        width={VIDEO.width}
        height={VIDEO.height}
        fps={VIDEO.fps}
        durationInFrames={1}
        defaultProps={{ title: "Animações", items: [] }}
        calculateMetadata={({ props }) => sheetSize(props.items.length)}
      />
    </Folder>
  </>
);
