// Identidade visual implementada: cores, tipografia e movimento.
// Siga STYLE_GUIDE.md antes de alterar qualquer valor.

export const COLORS = {
  night: "#0b0705",
  charcoal: "#140d09",
  ember: "#ff7a1a",
  emberSoft: "#ff9a3d",
  gold: "#f2b84b",
  goldPale: "#ffd98a",
  blood: "#b3141b",
  crimson: "#d42a1e",
  iron: "#3a2a20",
  ironLight: "#7a4a24",
  parchment: "#efe2c6",
  text: "#fbf3e6",
  textMuted: "#cbb8a0",
  shadow: "rgba(0,0,0,0.75)",
} as const;

/**
 * Cores de um jogo citado no vídeo: só dentro dos elementos desse jogo (ex.: o rosa e o
 * ciano de Vice City nas cenas de GTA 6), nunca em placas, legendas ou na identidade do canal.
 */
export const GAME_COLORS = {
  viceCity: {
    pink: "#ff2e88",
    magenta: "#c2187a",
    purple: "#5b1a7a",
    deep: "#1c0b2b",
    cyan: "#26d0ff",
    sunset: "#ff8a3d",
    sun: "#ffd36e",
  },
  /** Faroeste (Red Dead): sépia e poeira. */
  western: {
    sky: "#e9a45a",
    dust: "#c98a4f",
    rock: "#6e3b1f",
    shadow: "#3a1d0e",
    paper: "#d9b98a",
  },
} as const;

export const FONTS = {
  title: "Cinzel",
  body: "Alegreya Sans",
} as const;

/** Arquivos em public/fonts (licença OFL). */
export const FONT_FILES = [
  { family: FONTS.title, file: "fonts/Cinzel-Variable.ttf", weight: "400 900" },
  { family: FONTS.body, file: "fonts/AlegreyaSans-Medium.ttf", weight: "500" },
  { family: FONTS.body, file: "fonts/AlegreyaSans-Bold.ttf", weight: "700" },
  { family: FONTS.body, file: "fonts/AlegreyaSans-ExtraBold.ttf", weight: "800" },
  { family: FONTS.body, file: "fonts/AlegreyaSans-Black.ttf", weight: "900" },
] as const;

export const TYPE = {
  caption: 78,
  hookTitle: 104,
  plaque: 46,
  banner: 34,
  headline: 54,
  factValue: 190,
  factLabel: 50,
  quote: 54,
  credit: 22,
} as const;

/** Texto legível sobre fundo de fogo: contorno escuro + brilho quente discreto. */
export const TEXT_SHADOW = {
  strong: "0 4px 0 rgba(0,0,0,0.85), 0 0 18px rgba(0,0,0,0.9), 0 0 42px rgba(0,0,0,0.6)",
  warmGlow: "0 0 24px rgba(255,122,26,0.55), 0 4px 0 rgba(0,0,0,0.8)",
} as const;

export const GRADIENTS = {
  /** Texto de alerta (vermelho-sangue aceso). */
  alertText: "linear-gradient(180deg, #ffd0a0 0%, #ff5a2a 45%, #b3141b 100%)",
  /** Texto de elemento do GTA (rosa/ciano de Vice City, ver GAME_COLORS). */
  viceText: "linear-gradient(180deg, #ffe3f1 0%, #ff5fa8 45%, #c2187a 100%)",
  fireText: `linear-gradient(180deg, ${"#fff1c9"} 0%, ${"#ffc65a"} 45%, ${"#ff7a1a"} 100%)`,
  ironPanel: "linear-gradient(180deg, rgba(38,24,16,0.94) 0%, rgba(18,11,8,0.96) 100%)",
  ironBorder: "linear-gradient(135deg, #c98a3e 0%, #6b3a1c 35%, #e0a050 55%, #5a3016 80%, #b87632 100%)",
} as const;

export const MOTION = {
  /** Mola padrão para entradas. */
  spring: { damping: 14, stiffness: 120, mass: 0.8 },
  springSoft: { damping: 20, stiffness: 80, mass: 1 },
  /** Troca de cenário (com/sem quadro), em quadros. */
  backgroundCrossfade: 14,
  /** Saída dos elementos antes do fim da cena, em quadros. */
  exitFrames: 8,
  /** Zoom lento do cenário ao longo do vídeo. */
  sceneryZoom: 0.035,
  presenterBreath: 0.012,
  presenterSway: 0.8,
  presenterTalkBounce: 14,
  kenBurnsZoom: 0.12,
} as const;
