import { Html5Audio, Sequence, interpolate, useVideoConfig } from "remotion";
import { resolveAsset } from "../lib/assets";
import type { VideoData } from "../types";

/** Narração (principal), trilha e ambiente baixos e efeitos sonoros pontuais. */
export const AudioTrack: React.FC<{ data: VideoData }> = ({ data }) => {
  const { fps, durationInFrames } = useVideoConfig();
  const fadeOut = (base: number) => (f: number) =>
    base * interpolate(f, [0, fps, durationInFrames - fps * 1.5, durationInFrames], [0, 1, 1, 0], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  return (
    <>
      {data.narration ? <Html5Audio src={resolveAsset(data.narration.src)} volume={data.narration.volume ?? 1} /> : null}
      {data.music ? <Html5Audio src={resolveAsset(data.music.src)} loop volume={fadeOut(data.music.volume ?? 0.08)} /> : null}
      {data.ambience ? (
        <Html5Audio src={resolveAsset(data.ambience.src)} loop volume={fadeOut(data.ambience.volume ?? 0.12)} />
      ) : null}
      {data.sfx.map((cue, i) => (
        <Sequence key={i} from={Math.max(0, Math.round(cue.at * fps))} layout="none">
          <Html5Audio src={resolveAsset(cue.src)} volume={cue.volume ?? 0.4} />
        </Sequence>
      ))}
    </>
  );
};
