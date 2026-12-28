import { Composition, Folder } from "remotion";
import { VIDEO } from "./config/video";
import { totalFrames } from "./lib/timeline";
import { productions } from "./productions";
import { previewData } from "./preview";
import { Video } from "./Video";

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
          durationInFrames={totalFrames(data, VIDEO.fps)}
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
        durationInFrames={totalFrames(previewData, VIDEO.fps)}
        defaultProps={{ data: previewData }}
      />
    </Folder>
  </>
);
