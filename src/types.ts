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
 */
export type Layout = "host" | "frame" | "showcase" | "headline" | "fact" | "quote" | "outro";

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
  /**
   * Fundo escolhido no roteiro (`fundo:`). Sem ele, manchete sem imagem e citação vão para o
   * cenário com quadro quando o texto cabe na janela (ver src/lib/frame-text.ts).
   */
  backgroundLocked?: boolean;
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
