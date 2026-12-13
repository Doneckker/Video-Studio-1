import {
  AbsoluteFill,
  Sequence,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { AudioTrack } from "./components/AudioTrack";
import { Captions } from "./components/Captions";
import { useChannelFonts } from "./components/FontLoader";
import { PresenterTrack } from "./components/Presenter";
import { SafeZones } from "./components/SafeZones";
import { SceneFlash } from "./components/SceneFlash";
import { Scenery } from "./components/Scenery";
import { shakeAt } from "./lib/shake";
import { SceneRenderer } from "./scenes";
import type { VideoData } from "./types";

/**
 * Ordem das camadas: cenário oficial → conteúdo da cena → apresentador →
 * legendas → clarão de corte. O áudio acompanha a linha do tempo global.
 * Impactos das animações (carimbo, selo...) tremem a imagem inteira.
 */
export const Video: React.FC<{ data: VideoData }> = ({ data }) => {
  useChannelFonts();
  const { fps } = useVideoConfig();
  const frame = useCurrentFrame();
  const shake = shakeAt(data.scenes, frame / fps);
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <AbsoluteFill
        style={{
          transform: `translate(${shake.x}px, ${shake.y}px) rotate(${shake.rot}deg) scale(${shake.zoom})`,
        }}
      >
        <Scenery scenes={data.scenes} />
        {data.scenes.map((scene) => {
          const from = Math.round(scene.start * fps);
          const dur = Math.max(1, Math.round(scene.duration * fps));
          return (
            <Sequence
              key={scene.id}
              from={from}
              durationInFrames={dur}
              name={`${scene.id} · ${scene.layout}`}
            >
              <SceneRenderer scene={scene} durationInFrames={dur} />
            </Sequence>
          );
        })}
        <PresenterTrack scenes={data.scenes} envelope={data.voiceEnvelope} />
        <Captions words={data.words} scenes={data.scenes} />
        <SceneFlash scenes={data.scenes} />
      </AbsoluteFill>
      <AudioTrack data={data} />
      {data.showSafeZones ? <SafeZones /> : null}
    </AbsoluteFill>
  );
};
