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
 * - effects: animações (src/effects) com placa de título no topo.
 * - graphic: cena inteira pronta (src/graphics), com textos sincronizados à fala.
 * - motion: cena de elementos soltos (src/elements), apresentador menor à esquerda.
 * - stage: palco, apresentador grande perto da fogueira e elementos no alto (pergunta final, conversa).
 */
export type Layout =
  | "host"
  | "frame"
  | "showcase"
  | "headline"
  | "fact"
  | "quote"
  | "outro"
  | "graphic"
  | "effects"
  | "motion"
  | "stage";

/**
 * Animações próprias do canal (src/effects), desenhadas em código no estilo do Style Guide:
 * - flood: capinhas de jogos caindo e se amontoando; `text` = placa da loja afundando.
 * - pile: pilha de caixas de jogos crescendo até estourar o teto em `at`.
 * - counter: contador de 0 até `text` a partir de `at`, travando com estalo.
 * - stamp: carimbo vermelho `text` batendo na tela em `at`.
 * - seal: selo de cera `text` caindo com impacto em `at`.
 * - banner: faixa `text` (rótulo `label`) pegando fogo a partir de `at`.
 * - booths: `count` estandes de demo com lanternas que se apagam nos tempos `marks`.
 * - bars: barras comparativas (`items`); a maior rasga o topo do gráfico em `marks[0]`.
 * - desk: mesa de revisão soterrada por papéis; o carimbo `text` escorrega em `at`.
 * - scroll: pergaminho descendo com a citação da cena (`label` = origem).
 * - conveyor: esteira cuspindo jogos genéricos; balão de fala `text` surge em `at`.
 * - calendar: páginas `steps` voando nos tempos `marks` até a última, em `at`.
 * - lonelyDev: dev em pixel art sozinho num estande vazio.
 * - sparks: faíscas subindo da fogueira.
 */
export type EffectKind =
  | "flood"
  | "pile"
  | "counter"
  | "stamp"
  | "seal"
  | "banner"
  | "booths"
  | "bars"
  | "desk"
  | "scroll"
  | "conveyor"
  | "calendar"
  | "lonelyDev"
  | "sparks";

/** Impacto que treme a tela (tempo relativo à cena; força 0..1). */
export type Hit = { at: number; strength: number };

export type EffectItem = { label: string; value: string; at: number; duration: number };

export type Effect = {
  kind: EffectKind;
  text?: string;
  label?: string;
  /** Momento do evento principal (s, relativo ao início da cena). */
  at: number;
  /** Duração da animação principal (s). */
  duration?: number;
  count?: number;
  /** Tempos secundários (s, relativos à cena). */
  marks?: number[];
  items?: EffectItem[];
  steps?: string[];
  hits?: Hit[];
};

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

/**
 * Elementos animados desenhados pelo motor (nada de imagem gerada): placa de madeira,
 * carimbo, balão, calendário, lupa, selo, contador... Ver src/elements/.
 */
export type ElementKind =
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

export type SceneElement = {
  kind: ElementKind;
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
  /** Centro do elemento em 1080x1920 (padrão em ELEMENT_SPOTS). */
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
  /** Animações da cena (roteiro: opções como `carimbo: TEXTO @ palavra`; ver EffectKind). */
  fx?: Effect[];
  /** "hook": título grande, palavra por palavra junto com a fala (gancho com animação). */
  titleStyle?: "plaque" | "hook";
  /** Tempo (s, relativo à cena) em que cada palavra do título é falada. */
  titleCues?: (number | null)[];
  /** Nota de rodapé curta (fonte de um dado, recorte de data). */
  note?: string;
  /** Esconde as legendas nesta cena (ex.: o título já acompanha a fala). */
  hideCaptions?: boolean;
  /** Cena inteira pronta (roteiro: `[grafico: tipo | …]`). */
  graphic?: Graphic;
  /** Elementos animados da cena (roteiro: linhas `{tipo: texto | em: palavra}`). */
  elements?: SceneElement[];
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
