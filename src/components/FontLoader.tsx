import { useEffect, useState } from "react";
import { continueRender, delayRender, staticFile } from "remotion";
import { FONT_FILES } from "../config/theme";

let loaded: Promise<void> | null = null;
let ready = false;

const loadAll = () => {
  if (!loaded) {
    loaded = Promise.all(
      FONT_FILES.map(async (f) => {
        const face = new FontFace(f.family, `url(${staticFile(f.file)})`, { weight: f.weight });
        await face.load();
        document.fonts.add(face);
      }),
    ).then(() => {
      ready = true;
    });
  }
  return loaded;
};

/** Carrega as fontes do canal antes de renderizar o primeiro quadro. */
export const useChannelFonts = () => {
  const [handle] = useState(() => delayRender("Carregando fontes do canal"));
  useEffect(() => {
    loadAll()
      .then(() => continueRender(handle))
      .catch((err) => {
        console.error(err);
        continueRender(handle);
      });
  }, [handle]);
};

/**
 * true quando as fontes do canal já estão carregadas. Use antes de medir texto: até lá o
 * quadro fica segurado (delayRender) e o componente renderiza de novo quando elas chegam.
 */
export const useChannelFontsReady = (): boolean => {
  const [isReady, setReady] = useState(ready);
  useEffect(() => {
    if (isReady) return;
    const handle = delayRender("Medindo texto com as fontes do canal");
    loadAll()
      .catch((err) => console.error(err))
      .then(() => {
        setReady(true);
        continueRender(handle);
      });
  }, [isReady]);
  return isReady;
};
