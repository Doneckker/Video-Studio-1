import type { Layout, Scene, VideoData } from "./types";

// Prévia de todos os layouts com dados fictícios de demonstração (sem narração),
// para revisar a composição no Studio: `npm run dev` → Estudio/preview-layouts.
const demo: Array<Omit<Scene, "id" | "start" | "duration">> = [
  { layout: "host", background: "open", pose: "bem-vindo", title: "Além da Fogueira", text: "Senta aí, viajante." },
  { layout: "frame", background: "frame", pose: "apontando-direita", title: "Prévia do quadro", text: "Imagens aparecem dentro do quadro oficial.", media: [{ src: "assets/scenes/background-without-frame.png", credit: "Exemplo de crédito", focusY: 0.1 }] },
  { layout: "showcase", background: "open", pose: "maos-abertas", title: "Cartão de mídia", text: "Ou em destaque, num cartão flutuante.", media: [{ src: "assets/scenes/background-with-frame.png", credit: "Exemplo", illustrative: true, focusY: 0.35 }] },
  { layout: "headline", background: "open", pose: "surpreso", text: "Manchetes reais com veículo e data.", headline: { source: "Veículo de exemplo", date: "09/12/2026", title: "Exemplo de manchete exibida com a fonte original" } },
  { layout: "fact", background: "open", pose: "sinal-de-vitoria", title: "Números", text: "Dados importantes ganham destaque.", fact: { value: "12,5 milhões", label: "de exemplo em destaque" } },
  { layout: "quote", background: "frame", pose: "defesa-bracos-abertos", text: "Declarações com autoria.", quote: { text: "Uma declaração citada da fonte original.", author: "Autor da declaração" } },
  {
    layout: "effects",
    background: "open",
    pose: "surpreso",
    title: "Animações",
    text: "Animações com placa de título.",
    fx: [
      { kind: "counter", text: "12.345", label: "exemplo de contador", at: 0.2, duration: 0.6, hits: [{ at: 0.8, strength: 0.35 }] },
      { kind: "stamp", text: "EXEMPLO", at: 1.6, hits: [{ at: 1.6, strength: 1 }] },
    ],
  },
  { layout: "outro", background: "open", pose: "aceno", title: "Qual layout você mais gostou?", text: "E você? Conta nos comentários." },
  {
    layout: "motion",
    background: "open",
    pose: "apontando-direita",
    text: "Cenas animadas com objetos desenhados.",
    elements: [
      { kind: "sign", at: 0, variant: "queda", text: "ALÉM DA / FOGUEIRA" },
      { kind: "stamp", at: 1.2, text: "EXEMPLO" },
    ],
  },
  {
    layout: "stage",
    background: "open",
    pose: "descanso-com-caneca",
    text: "E o palco para a pergunta final.",
    elements: [{ kind: "choices", at: 0.2, text: "E VOCÊ?", items: ["OPÇÃO UM", "OPÇÃO DOIS"] }],
  },
];

const SCENE = 3;
const scenes: Scene[] = demo.map((s, i) => ({ ...s, id: `demo-${i + 1}`, start: i * SCENE, duration: SCENE }));

export const previewData: VideoData = {
  slug: "preview",
  title: "Prévia de layouts",
  durationInSeconds: scenes.length * SCENE,
  scenes,
  words: scenes.flatMap((s) => {
    const parts = s.text.split(/\s+/);
    const step = (SCENE - 0.6) / parts.length;
    return parts.map((text, k) => ({ text, start: s.start + 0.2 + k * step, end: s.start + 0.2 + (k + 1) * step }));
  }),
  sfx: [],
  ambience: { src: "audio/music/fogueira-ambiente.mp3", volume: 0.12 },
};

export const LAYOUT_ORDER: Layout[] = demo.map((d) => d.layout);
