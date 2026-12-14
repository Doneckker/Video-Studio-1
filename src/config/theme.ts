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
 * Cores de jogo (ex.: roxo/azul do Fortnite) só em elementos que representam o jogo:
 * ônibus, logo, ícones de skin/menu. O resto segue a paleta de fogueira.
 */
export const GAME_COLORS = {
  blue: "#2f7bff",
  blueLight: "#7fd0ff",
  purple: "#7a3cff",
  purpleDeep: "#3a1a8a",
  pink: "#d94bff",
} as const;

/** Madeira, pergaminho e tinta dos objetos desenhados (placas, calendário, abaixo-assinado). */
export const PROP_COLORS = {
  woodLight: "#b07a43",
  wood: "#8a5a2e",
  woodDark: "#4a2c14",
  woodEdge: "#2a170a",
  ink: "#2a1608",
  stampRed: "#d42a1e",
  wax: "#a3121a",
  waxLight: "#e0443a",
  felt: "#1f3a2a",
  glass: "rgba(190,225,255,0.18)",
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
