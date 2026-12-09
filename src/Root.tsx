import { Composition, Folder } from "remotion";
import { VIDEO } from "./config/video";
import { productions } from "./productions";
import { previewData } from "./preview";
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
    </Folder>
  </>
);
