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
 * Cores da loja (Steam): usadas só em elementos que representam a loja
 * (placa da loja, por exemplo), nunca no restante da identidade.
 */
export const STORE = {
  dark: "#171a21",
  panel: "#1b2838",
  blue: "#66c0f4",
  text: "#c7d5e0",
} as const;

/** Capas genéricas desenhadas nas animações (capinhas de jogos). */
export const CASE_COVERS = [
  ["#7a1b1b", "#2a0a0a"],
  ["#1f3b4d", "#0b141c"],
  ["#4a2a5c", "#170b1f"],
  ["#5c4a1f", "#1c1508"],
  ["#2f4f2a", "#0d170b"],
  ["#8a3d12", "#2a1005"],
  ["#3a3a46", "#121218"],
  ["#6b1f3a", "#200912"],
] as const;
export const CASE_ACCENTS = ["#f2b84b", "#ff9a3d", "#efe2c6", "#ff5a3c", "#ffd98a"] as const;
/** Jogo genérico "feito em massa": todos iguais, sem arte. */
export const SLOP_CASE = { cover: ["#6a655d", "#3e3a35"], text: "#d8d0c2" } as const;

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
  /** Fortnite: roxo e azul do ônibus, do logo e dos ícones de skin/menu. */
  fortnite: {
    blue: "#2f7bff",
    blueLight: "#7fd0ff",
    purple: "#7a3cff",
    purpleDeep: "#3a1a8a",
    pink: "#d94bff",
  },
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
  /** Título na faixa do quadro: de `banner` até `bannerMin` em uma linha; se não couber, duas linhas. */
  banner: 34,
  bannerMin: 24,
  headline: 54,
  /** Manchete e citação dentro do quadro diminuem até aqui para caber na janela. */
  headlineMin: 38,
  factValue: 190,
  factLabel: 50,
  quote: 54,
  /** Citação curta no quadro cresce até aqui. */
  quoteFrameMax: 72,
  quoteMin: 38,
  credit: 22,
  outroQuestion: 64,
  counter: 170,
  stamp: 88,
  note: 26,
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
  /** Escurece a janela do quadro por trás de manchete e citação (a arte do cenário continua visível). */
  frameText: "radial-gradient(ellipse at 50% 45%, rgba(10,6,4,0.35) 0%, rgba(10,6,4,0.6) 100%)",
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
  /** Tremor de tela nos impactos (carimbo, selo, estouro). */
  shake: { duration: 0.45, amplitude: 26, rotate: 1.2, zoom: 0.035 },
} as const;
