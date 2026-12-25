import { useMemo } from "react";
import { AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig } from "remotion";
import { AudioTrack } from "./components/AudioTrack";
import { Captions } from "./components/Captions";
import { useChannelFonts, useChannelFontsReady } from "./components/FontLoader";
import { PresenterTrack } from "./components/Presenter";
import { SafeZones } from "./components/SafeZones";
import { SceneFlash } from "./components/SceneFlash";
import { Scenery } from "./components/Scenery";
import { placeScenes } from "./lib/frame-text";
import { sceneryCamera } from "./lib/motion";
import { screenShake } from "./lib/shake";
import { SceneRenderer } from "./scenes";
import type { VideoData } from "./types";

/**
 * Ordem das camadas: cenário oficial → conteúdo da cena → apresentador →
 * legendas → clarão de corte. O áudio acompanha a linha do tempo global.
 * Impactos das animações (carimbo, selo...) tremem a imagem inteira.
 */
export const Video: React.FC<{ data: VideoData }> = ({ data }) => {
  useChannelFonts();
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  // Manchete e citação vão para o cenário com quadro quando o texto cabe (medido com as fontes).
  const fontsReady = useChannelFontsReady();
  const scenes = useMemo(() => (fontsReady ? placeScenes(data.scenes) : data.scenes), [fontsReady, data.scenes]);
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <AbsoluteFill style={screenShake(scenes, frame / fps)}>
        <Scenery scenes={scenes} />
        {/* O conteúdo das cenas acompanha o zoom do cenário (fica alinhado ao quadro e à faixa). */}
        <AbsoluteFill style={sceneryCamera(frame, durationInFrames)}>
          {scenes.map((scene) => {
            const from = Math.round(scene.start * fps);
            const dur = Math.max(1, Math.round(scene.duration * fps));
            return (
              <Sequence key={scene.id} from={from} durationInFrames={dur} name={`${scene.id} · ${scene.layout}`}>
                <SceneRenderer scene={scene} durationInFrames={dur} />
              </Sequence>
            );
          })}
        </AbsoluteFill>
        <PresenterTrack scenes={scenes} envelope={data.voiceEnvelope} />
        <Captions words={data.words} scenes={scenes} />
        <SceneFlash scenes={scenes} />
      </AbsoluteFill>
      <AudioTrack data={data} />
      {data.showSafeZones ? <SafeZones /> : null}
    </AbsoluteFill>
  );
};
