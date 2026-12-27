import { useEffect, useState } from "react";
import { cancelRender, continueRender, delayRender, staticFile } from "remotion";
import { FONT_FILES } from "../config/theme";

let loaded: Promise<void> | null = null;

const loadAll = () => {
  if (!loaded) {
    loaded = Promise.all(
      FONT_FILES.map(async (f) => {
        const face = new FontFace(f.family, `url(${staticFile(f.file)})`, { weight: f.weight });
        await face.load();
        document.fonts.add(face);
      }),
    ).then(() => undefined);
  }
  return loaded;
};

/**
 * Carrega as fontes do canal antes do primeiro quadro. Quando ficam prontas, o
 * vídeo é desenhado de novo, já com as medidas certas (ver lib/text.ts). Se uma
 * fonte falhar, o render para: melhor um erro que um vídeo com a letra errada.
 */
export const useChannelFonts = () => {
  const [handle] = useState(() => delayRender("Carregando fontes do canal"));
  const [ready, setReady] = useState(false);
  useEffect(() => {
    loadAll()
      .then(() => setReady(true))
      .catch((err) => cancelRender(err));
  }, []);
  useEffect(() => {
    if (ready) continueRender(handle);
  }, [ready, handle]);
};
