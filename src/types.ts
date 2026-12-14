// Modelo de dados do vídeo final (gerado por `npm run studio -- build <slug>`).
// Todos os tempos estão em segundos.

export type BackgroundId = "frame" | "open";

/**
 * Layouts de cena:
 * - host: apresentador em destaque com título (gancho, comentário, transição).
 * - frame: mídia dentro do quadro oficial do cenário.
 * - showcase: mídia grande em cartão flutuante sobre o cenário aberto.
 * - headline: manchete real (veículo, data, título) com imagem opcional.
 * - fact: número/dado em destaque.
 * - quote: declaração com autoria.
 * - outro: pergunta final e despedida.
 * - motion: cena animada (gráficos do roteiro em destaque, apresentador menor à esquerda).
 * - stage: apresentador grande perto da fogueira, gráficos no alto (pergunta final, conversa).
 */
export type Layout = "host" | "frame" | "showcase" | "headline" | "fact" | "quote" | "outro" | "motion" | "stage";

export type MediaItem = {
  /** Caminho relativo a public/ ou URL absoluta. */
  src: string;
  kind?: "image" | "video";
  /** Crédito curto exibido no vídeo (ex.: "Steam / Rockstar Games"). */
  credit?: string;
  license?: string;
  sourceUrl?: string;
  /** Imagem ilustrativa (não é registro do fato): exibe o selo "Ilustrativa". */
  illustrative?: boolean;
  /** cover preenche a área; contain mostra a imagem inteira sobre fundo desfocado. */
  fit?: "cover" | "contain";
  /** Ponto focal 0..1 para o enquadramento e o zoom. */
  focusX?: number;
  focusY?: number;
};

export type PoseBeat = { at: number; pose: string };

/**
 * Elementos animados desenhados pelo motor (nada de imagem gerada): placa de madeira,
 * carimbo, balão, calendário, lupa, selo, contador... Ver src/components/graphics/.
 */
export type GraphicKind =
  | "sign"
  | "stamp"
  | "burst"
  | "bus"
  | "calendar"
  | "gameTitle"
  | "phone"
  | "magnifier"
  | "seal"
  | "mic"
  | "chip"
  | "brush"
  | "thought"
  | "comments"
  | "petition"
  | "fireWord"
  | "counter"
  | "choices"
  | "label"
  | "dim";

export type Graphic = {
  kind: GraphicKind;
  /** Entrada, em segundos relativos ao início da cena. */
  at: number;
  /** Saída, em segundos relativos ao início da cena (padrão: fim da cena). */
  until?: number;
  /** Momentos internos (s, relativos à cena): itens da lupa, posts, trava do contador... */
  times?: number[];
  text?: string;
  sub?: string;
  items?: string[];
  value?: string;
  /** Variação do elemento (ex.: placa "queda" | "close"; texto "placa" | "fogo" | "alerta" | "nome"). */
  variant?: string;
  /** Centro do elemento em 1080x1920 (padrão em GRAPHIC_SPOTS). */
  x?: number;
  y?: number;
  scale?: number;
  rotate?: number;
  /** Camada: "base" fica atrás do apresentador; "top" fica à frente. */
  layer?: "base" | "top";
};

/** Tremor de tela (tempos absolutos, em segundos). */
export type Shake = { at: number; duration: number; strength: number };

/** Trilha e ambiente mais baixos num trecho (silêncio dramático), tempos absolutos. */
export type Duck = { from: number; to: number; level: number };

export type Scene = {
  id: string;
  layout: Layout;
  background: BackgroundId;
  start: number;
  duration: number;
  text: string;
  /** Título curto da cena (placa, faixa do quadro ou título do gancho). */
  title?: string;
  pose: string;
  /** Trocas de pose dentro da cena (tempo relativo ao início da cena). */
  poseBeats?: PoseBeat[];
  media?: MediaItem[];
  headline?: { source: string; date?: string; title: string; url?: string };
  fact?: { value: string; label: string };
  quote?: { text: string; author: string };
  /** Palavras destacadas nas legendas. */
  keywords?: string[];
  /** Elementos animados da cena (roteiro: linhas `{tipo: texto | em: palavra}`). */
  graphics?: Graphic[];
};

export type Word = { text: string; start: number; end: number };

export type AudioCue = { src: string; at: number; volume?: number };

export type VideoData = {
  slug: string;
  title: string;
  durationInSeconds: number;
  scenes: Scene[];
  words: Word[];
  narration?: { src: string; volume?: number };
  /** Intensidade da voz por quadro (0..1), para animar o apresentador. */
  voiceEnvelope?: number[];
  music?: { src: string; volume?: number };
  ambience?: { src: string; volume?: number };
  sfx: AudioCue[];
  shakes?: Shake[];
  ducks?: Duck[];
  showSafeZones?: boolean;
};
