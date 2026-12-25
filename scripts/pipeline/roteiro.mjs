// Leitura do roteiro (productions/<slug>/roteiro.md).
//
// Formato:
//   ---
//   titulo: Título do vídeo
//   tema: Assunto principal (usado na pesquisa)
//   pesquisa: termos para buscar notícias (opcional; padrão = tema)
//   voz: pt-BR-AntonioNeural (opcional)
//   ---
//   [gancho: Título de impacto]
//   Texto narrado...
//
//   [quadro: Título na faixa | imagem: consulta de imagem; outra consulta | pose: surpreso]
//   Texto narrado...
//
// Tipos: gancho, apresentador, quadro, destaque, manchete, numero, citacao, pergunta,
//        grafico, animacao, cena e palco.
// Animações desenhadas pelo estúdio, em três formatos (lista com fotos em docs/ANIMACOES.md):
//   [grafico: cartas | titulo: A DICA@comparar | itens: MESMO LUGAR@mesmo; MESMO CLIMA@mesmo]
//       cena inteira pronta (graphics.mjs)
//   [animacao: Demos grátis | estandes: 6 @ grátis]
//       placa de título + animações (effects.mjs)
//   [cena: Gancho] ou [palco: Pergunta], com uma linha por elemento (elements.mjs):
//   {placa: TEXTO | estilo: queda | em: palavra}   {pose: surpreso | em: milhões}   {tremor | em: guerra}
//       objetos soltos; no palco o apresentador fica grande, perto da fogueira
// As marcas de tempo ("@ palavra" e "em: palavra") são as mesmas em todos: ver cues.mjs.
// Emoção da voz (ver scripts/pipeline/emotion.mjs): tags no texto, que valem até a
// próxima tag da cena e nunca são faladas nem aparecem nas legendas:
//   [excited] Você não vai acreditar no que aconteceu!
//   [curious] Tudo começou quando... [surprised+] E ninguém esperava isso.
// Intensidade: [tag-] suave, [tag+] forte. Ênfase em palavra: *palavra*.
// Também valem `emocao: dramatic` na cena e "(surpreso)" no começo de uma frase.
// Opções: titulo, imagem, midia, pose, emocao, fundo (quadro|aberto), destaque (palavras),
//         fonte, data, url (manchete), rotulo (numero), autor (citacao), ilustrativa (sim),
//         nota (fonte de um dado, em letra pequena), legendas (nao),
//         reacao ou troca (pose @ palavra: troca a pose naquela palavra).
// Animações (effects.mjs): enxurrada, pilha, contador, carimbo, selo, faixa, estandes, barras, mesa,
// pergaminho, esteira, calendario, dev, faiscas. Uma cena de apresentador/quadro/destaque com
// animação vira o layout "effects".
// Texto sem marcação vira cenas automáticas (um parágrafo por cena).
import { readFileSync } from "node:fs";
import { norm } from "../lib/common.mjs";
import { cleanScript, parseTag } from "./emotion.mjs";
import { parseCue } from "./cues.mjs";
import { parseEffects } from "./effects.mjs";
import { parseElement } from "./elements.mjs";
import { parseGraphic } from "./graphics.mjs";

const TYPES = {
  gancho: "host", abertura: "host", apresentador: "host", comentario: "host", host: "host",
  quadro: "frame", frame: "frame",
  destaque: "showcase", midia: "showcase", imagem: "showcase", showcase: "showcase",
  manchete: "headline", noticia: "headline", headline: "headline",
  numero: "fact", dado: "fact", fact: "fact",
  citacao: "quote", declaracao: "quote", quote: "quote",
  pergunta: "outro", final: "outro", encerramento: "outro", outro: "outro",
  animacao: "effects", effects: "effects",
  grafico: "graphic", graphic: "graphic",
  cena: "motion", motion: "motion",
  palco: "stage", stage: "stage",
};

const splitList = (v) => (v ?? "").split(";").map((s) => s.trim()).filter(Boolean);

/** `[tipo: valor | opção: valor]` ou `{tipo: valor | opção: valor}` → { kind, value, opts }. */
function parseOptions(line) {
  const body = line.trim().slice(1, -1);
  const parts = body.split("|").map((p) => p.trim()).filter(Boolean);
  const [head, ...rest] = parts;
  const hi = head.indexOf(":");
  const kind = norm(hi >= 0 ? head.slice(0, hi) : head);
  const value = hi >= 0 ? head.slice(hi + 1).trim() : "";
  const opts = {};
  for (const p of rest) {
    const i = p.indexOf(":");
    if (i < 0) opts[norm(p)] = "sim";
    else opts[norm(p.slice(0, i))] = p.slice(i + 1).trim();
  }
  return { kind, value, opts };
}

function parseDirective(line) {
  const d = parseOptions(line);
  const layout = TYPES[d.kind];
  if (!layout) throw new Error(`Tipo de cena desconhecido no roteiro: ${line.trim()}`);
  return { ...d, layout };
}

export const parseRoteiro = (file) => parseRoteiroText(readFileSync(file, "utf8"));

export function parseRoteiroText(text) {
  const raw = text.replace(/\r\n/g, "\n");
  const meta = {};
  let body = raw;
  const fm = raw.match(/^---\n([\s\S]*?)\n---\n?/);
  if (fm) {
    for (const line of fm[1].split("\n")) {
      const i = line.indexOf(":");
      if (i > 0) meta[norm(line.slice(0, i))] = line.slice(i + 1).trim();
    }
    body = raw.slice(fm[0].length);
  }
  // Comentários HTML (fontes da apuração) podem ocupar várias linhas.
  body = body.replace(/<!--[\s\S]*?-->/g, "");

  const scenes = [];
  let current = null;
  let buffer = [];
  const flushAuto = (lines) => {
    // Texto sem marcação: um parágrafo por cena.
    const paragraphs = lines.join("\n").split(/\n\s*\n/).map((p) => p.replace(/\s+/g, " ").trim()).filter(Boolean);
    for (const text of paragraphs) scenes.push({ layout: "auto", text, opts: {} });
  };
  const flush = () => {
    if (current) {
      current.text = buffer.join(" ").replace(/\s+/g, " ").trim();
      scenes.push(current);
    } else {
      flushAuto(buffer);
    }
    buffer = [];
  };

  for (const line of body.split("\n")) {
    if (/^\s*#/.test(line) && !current && !buffer.length) continue; // títulos markdown soltos
    const bracket = line.match(/^\s*\[(.+)\]\s*$/);
    if (/^\s*\{.+\}\s*$/.test(line)) {
      if (!current) throw new Error(`Elemento animado fora de uma cena marcada: ${line.trim()}`);
      const item = parseElement(parseOptions(line));
      if (item.element) (current.elements ??= []).push(item.element);
      if (item.pose) (current.poseCues ??= []).push(item.pose);
      if (item.shake) (current.shakes ??= []).push(item.shake);
    } else if (bracket && parseTag(bracket[1])) {
      buffer.push(line.trim()); // tag de emoção sozinha na linha: vale para o texto seguinte
    } else if (bracket) {
      flush();
      current = parseDirective(line);
    } else if (/^\s*<!--/.test(line)) {
      continue;
    } else {
      buffer.push(line);
    }
  }
  flush();

  const out = scenes
    .filter((s) => cleanScript(s.text))
    .map((s) => {
      const o = s.opts ?? {};
      // `text` é o texto limpo (legendas, pesquisa); `script` guarda as tags de interpretação.
      const scene = { layout: s.layout, text: cleanScript(s.text), kind: s.kind ?? "auto" };
      if (scene.text !== s.text) scene.script = s.text;
      const value = s.value ?? "";
      if (s.layout === "graphic") scene.graphic = parseGraphic(value, o);
      // No gráfico, `carimbo` é um texto do próprio gráfico (parseGraphic).
      const fx = parseEffects(o, s.layout === "graphic" ? ["carimbo"] : []);
      if (fx.length) {
        scene.fx = fx;
        if (["host", "frame", "showcase"].includes(s.layout)) {
          scene.layout = "effects";
          if (s.kind === "gancho" || s.kind === "abertura") scene.titleStyle = "hook";
        }
      }
      if (o.titulo && !scene.graphic) scene.title = o.titulo;
      if (["host", "frame", "showcase", "effects", "motion", "stage"].includes(scene.layout) && value) scene.title = value;
      if (s.layout === "outro") scene.title = value || o.titulo || undefined;
      if (s.layout === "headline") {
        scene.headline = { title: value || o.titulo || "", source: o.fonte ?? "", date: o.data ?? "", url: o.url ?? "" };
      }
      if (s.layout === "fact") scene.fact = { value: value, label: o.rotulo ?? o.legenda ?? "" };
      if (s.layout === "quote") scene.quote = { text: value.replace(/^["“]|["”]$/g, ""), author: o.autor ?? "" };
      if (o.imagem) scene.imageQueries = splitList(o.imagem);
      if (o.midia) scene.media = splitList(o.midia).map((src) => ({ src, credit: o.credito ?? "", illustrative: o.ilustrativa === "sim" }));
      if (o.pose) scene.pose = o.pose;
      if (o.emocao) scene.emotion = o.emocao;
      if (o.fundo) scene.background = norm(o.fundo).startsWith("q") ? "frame" : "open";
      if (o.destaque) scene.keywords = splitList(o.destaque.replace(/,/g, ";"));
      if (o.ilustrativa) scene.illustrative = o.ilustrativa === "sim";
      if (o.nota && !scene.graphic) scene.note = o.nota;
      if (o.legendas && /^n(a|ã)o$/.test(norm(o.legendas))) scene.hideCaptions = true;
      const poseCues = [...splitList(o.reacao), ...splitList(o.troca)].map(parseCue).map((c) => ({ pose: c.value, cue: c.cue }));
      if (s.poseCues) poseCues.push(...s.poseCues);
      if (poseCues.length) scene.poseCues = poseCues;
      if (s.elements) scene.elements = s.elements;
      if (s.shakes) scene.shakes = s.shakes;
      return scene;
    });

  return {
    title: meta.titulo ?? meta.title ?? "Sem título",
    tema: meta.tema ?? meta.titulo ?? "",
    pesquisa: meta.pesquisa ?? meta.tema ?? meta.titulo ?? "",
    voz: meta.voz ?? "",
    scenes: out,
  };
}
