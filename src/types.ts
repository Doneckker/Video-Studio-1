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
 * - graphic: gráfico animado desenhado pelo motor (src/graphics), com textos sincronizados à fala.
 */
export type Layout = "host" | "frame" | "showcase" | "headline" | "fact" | "quote" | "outro" | "graphic";

/** Texto que entra num instante da cena (segundos desde o início da cena). */
export type Beat = { text: string; at: number };

/**
 * Gráfico animado. `type` escolhe o componente em src/graphics; cada tipo usa os grupos
 * de textos à sua maneira (ver docs/PRODUCAO.md, "Gráficos animados").
 */
export type Graphic = {
  type: string;
  title?: Beat;
  items?: Beat[];
  labels?: Beat[];
  stamp?: Beat;
  /** Crédito ou observação curta exibida junto do gráfico. */
  note?: string;
};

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
  graphic?: Graphic;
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
  showSafeZones?: boolean;
};
