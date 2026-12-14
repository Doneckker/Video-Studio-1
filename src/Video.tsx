import { AbsoluteFill, Sequence, useVideoConfig } from "remotion";
import { AudioTrack } from "./components/AudioTrack";
import { Captions } from "./components/Captions";
import { GraphicsLayer, ShakeFrame, hasLayer } from "./components/graphics";
import { useChannelFonts } from "./components/FontLoader";
import { PresenterTrack } from "./components/Presenter";
import { SafeZones } from "./components/SafeZones";
import { SceneFlash } from "./components/SceneFlash";
import { Scenery } from "./components/Scenery";
import { SceneRenderer } from "./scenes";
import type { VideoData } from "./types";

/**
 * Ordem das camadas: cenário oficial → conteúdo da cena (e elementos animados) →
 * apresentador → elementos animados da frente → legendas → clarão de corte.
 * Os tremores de tela movem todas as camadas visuais. O áudio segue a linha do tempo global.
 */
export const Video: React.FC<{ data: VideoData }> = ({ data }) => {
  useChannelFonts();
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <ShakeFrame shakes={data.shakes}>
        <Scenery scenes={data.scenes} />
        {data.scenes.map((scene) => {
          const from = Math.round(scene.start * fps);
          const dur = Math.max(1, Math.round(scene.duration * fps));
          return (
            <Sequence key={scene.id} from={from} durationInFrames={dur} name={`${scene.id} · ${scene.layout}`}>
              <SceneRenderer scene={scene} durationInFrames={dur} />
            </Sequence>
          );
        })}
        <PresenterTrack scenes={data.scenes} envelope={data.voiceEnvelope} />
        {data.scenes
          .filter((scene) => hasLayer(scene, "top"))
          .map((scene) => (
            <Sequence
              key={`${scene.id}-top`}
              from={Math.round(scene.start * fps)}
              durationInFrames={Math.max(1, Math.round(scene.duration * fps))}
              name={`${scene.id} · frente`}
            >
              <GraphicsLayer scene={scene} layer="top" />
            </Sequence>
          ))}
        <Captions words={data.words} scenes={data.scenes} />
        <SceneFlash scenes={data.scenes} />
      </ShakeFrame>
      <AudioTrack data={data} />
      {data.showSafeZones ? <SafeZones /> : null}
    </AbsoluteFill>
  );
};
