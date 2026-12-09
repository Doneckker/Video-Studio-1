import { useEffect, useState } from "react";
import { continueRender, delayRender, staticFile } from "remotion";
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
