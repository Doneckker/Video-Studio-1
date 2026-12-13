import { useMemo } from "react";
import { AbsoluteFill, Sequence, useVideoConfig } from "remotion";
import { AudioTrack } from "./components/AudioTrack";
import { Captions } from "./components/Captions";
import { useChannelFonts, useChannelFontsReady } from "./components/FontLoader";
import { PresenterTrack } from "./components/Presenter";
import { SafeZones } from "./components/SafeZones";
import { SceneFlash } from "./components/SceneFlash";
import { Scenery } from "./components/Scenery";
import { placeScenes } from "./lib/frame-text";
import { SceneRenderer } from "./scenes";
import type { VideoData } from "./types";

/**
 * Ordem das camadas: cenário oficial → conteúdo da cena → apresentador →
 * legendas → clarão de corte. O áudio acompanha a linha do tempo global.
 */
export const Video: React.FC<{ data: VideoData }> = ({ data }) => {
  useChannelFonts();
  const { fps } = useVideoConfig();
  // Manchete e citação vão para o cenário com quadro quando o texto cabe (medido com as fontes).
  const fontsReady = useChannelFontsReady();
  const scenes = useMemo(() => (fontsReady ? placeScenes(data.scenes) : data.scenes), [fontsReady, data.scenes]);
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <Scenery scenes={scenes} />
      {scenes.map((scene) => {
        const from = Math.round(scene.start * fps);
        const dur = Math.max(1, Math.round(scene.duration * fps));
        return (
          <Sequence key={scene.id} from={from} durationInFrames={dur} name={`${scene.id} · ${scene.layout}`}>
            <SceneRenderer scene={scene} durationInFrames={dur} />
          </Sequence>
        );
      })}
      <PresenterTrack scenes={scenes} envelope={data.voiceEnvelope} />
      <Captions words={data.words} scenes={scenes} />
      <SceneFlash scenes={scenes} />
      <AudioTrack data={data} />
      {data.showSafeZones ? <SafeZones /> : null}
    </AbsoluteFill>
  );
};
