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
// Tipos: gancho, apresentador, quadro, destaque, manchete, numero, citacao, pergunta, grafico.
// Gráfico animado (src/graphics): [grafico: tipo | titulo: TEXTO@palavra | itens: A@palavra; B@palavra |
//   rotulos: X; Y | carimbo: TEXTO@palavra | nota: crédito]. "@palavra" faz o texto entrar
//   quando a narração diz essa palavra (ver docs/PRODUCAO.md).
// Reação no meio de qualquer cena: reacao: pose@palavra (troca a pose naquela palavra).
// Emoção da voz (ver scripts/pipeline/emotion.mjs): tags no texto, que valem até a
// próxima tag da cena e nunca são faladas nem aparecem nas legendas:
//   [excited] Você não vai acreditar no que aconteceu!
//   [curious] Tudo começou quando... [surprised+] E ninguém esperava isso.
// Intensidade: [tag-] suave, [tag+] forte. Ênfase em palavra: *palavra*.
// Também valem `emocao: dramatic` na cena e "(surpreso)" no começo de uma frase.
// Opções: titulo, imagem, midia, pose, emocao, fundo (quadro|aberto), destaque (palavras),
//         fonte, data, url (manchete), rotulo (numero), autor (citacao), ilustrativa (sim).
// Texto sem marcação vira cenas automáticas (um parágrafo por cena).
import { readFileSync } from "node:fs";
import { norm } from "../lib/common.mjs";
import { cleanScript, parseTag } from "./emotion.mjs";

const TYPES = {
  gancho: "host", abertura: "host", apresentador: "host", comentario: "host", host: "host",
  quadro: "frame", frame: "frame",
  destaque: "showcase", midia: "showcase", imagem: "showcase", showcase: "showcase",
  manchete: "headline", noticia: "headline", headline: "headline",
  numero: "fact", dado: "fact", fact: "fact",
  citacao: "quote", declaracao: "quote", quote: "quote",
  pergunta: "outro", final: "outro", encerramento: "outro", outro: "outro",
  grafico: "graphic", animacao: "graphic", graphic: "graphic",
};

const splitList = (v) => (v ?? "").split(";").map((s) => s.trim()).filter(Boolean);

/** "TEXTO@palavra" → { text, cue }: o texto entra quando a narração diz a palavra. */
const beat = (v) => {
  if (!v) return undefined;
  const i = v.lastIndexOf("@");
  return i > 0 ? { text: v.slice(0, i).trim(), cue: v.slice(i + 1).trim() } : { text: v.trim() };
};
const beats = (v) => (v ? splitList(v).map(beat) : undefined);

function parseDirective(line) {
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
  const layout = TYPES[kind];
  if (!layout) throw new Error(`Tipo de cena desconhecido no roteiro: [${body}]`);
  return { kind, layout, value, opts };
}

export function parseRoteiro(file) {
  const raw = readFileSync(file, "utf8").replace(/\r\n/g, "\n");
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
  // Comentários HTML (notas de apuração, de uma ou várias linhas) não entram no vídeo.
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
    if (bracket && parseTag(bracket[1])) {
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
      if (o.titulo) scene.title = beat(o.titulo).text;
      if (["host", "frame", "showcase"].includes(s.layout) && value) scene.title = value;
      if (s.layout === "graphic") {
        scene.graphic = { type: norm(value) };
        if (o.titulo) scene.graphic.title = beat(o.titulo);
        if (o.itens) scene.graphic.items = beats(o.itens);
        if (o.rotulos) scene.graphic.labels = beats(o.rotulos);
        if (o.carimbo) scene.graphic.stamp = beat(o.carimbo);
        if (o.nota) scene.graphic.note = o.nota;
      }
      if (o.reacao) scene.poseCues = beats(o.reacao).map((b) => ({ pose: b.text, cue: b.cue }));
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
