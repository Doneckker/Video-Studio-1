import { staticFile } from "remotion";

/** Caminho relativo a public/ ou URL absoluta. */
export const resolveAsset = (src: string) => (/^https?:\/\//.test(src) ? src : staticFile(src));
