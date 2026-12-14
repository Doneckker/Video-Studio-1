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
//        cena (cena animada) e palco (apresentador grande perto da fogueira).
// Elementos animados (cenas `cena`/`palco`, ou qualquer cena): uma linha entre chaves,
//   {placa: TEXTO / SEGUNDA LINHA | estilo: queda | em: palavra}
//   {lupa | itens: SKINS?; PLACAS? | tempos: Skins; placas}
//   {pose: surpreso | em: milhões}          troca de pose na palavra
//   {tremor | em: guerra}                   tremor de tela
// `em`/`ate`/`tempos` aceitam: palavra da narração (palavra#2 = 2ª ocorrência,
// palavra> = fim da palavra, palavra+0.3 = deslocamento em s), "1.2s", "inicio", "fim".
// Ver docs/PRODUCAO.md (seção "Cenas animadas") para a lista de elementos e opções.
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
  cena: "motion", animacao: "motion", motion: "motion",
  palco: "stage", stage: "stage",
};

/** Elementos animados: nome no roteiro → tipo no motor (+ estilo implícito). */
const GRAPHICS = {
  placa: ["sign"], carimbo: ["stamp"], balao: ["burst"], grito: ["burst"], onibus: ["bus"],
  calendario: ["calendar"], jogo: ["gameTitle"], titulo: ["gameTitle"], celular: ["phone"], lupa: ["magnifier"],
  selo: ["seal"], microfone: ["mic"], ficha: ["chip"], aposta: ["chip"], pincel: ["brush"],
  pensamento: ["thought"], comentarios: ["comments"], "abaixo-assinado": ["petition"], peticao: ["petition"],
  fogo: ["fireWord"], contador: ["counter"], botoes: ["choices"], escolha: ["choices"],
  texto: ["label"], nome: ["label", "nome"], data: ["label", "data"], fonte: ["label", "fonte"], alerta: ["label", "alerta"],
  escurecer: ["dim"], silencio: ["dim"],
};

const num = (v) => {
  const n = parseFloat(String(v).replace(",", "."));
  return isFinite(n) ? n : undefined;
};

/** Linha `{tipo: texto | opção: valor}` → elemento animado, troca de pose ou tremor. */
function parseGraphic(line) {
  const { kind, value, opts } = parseDirective(line.trim().replace(/^\{/, "[").replace(/\}$/, "]"), true);
  if (kind === "pose") return { type: "pose", cue: { pose: value, at: opts.em ?? "inicio" } };
  if (kind === "tremor") {
    return { type: "shake", cue: { at: opts.em ?? "inicio", strength: num(opts.forca) ?? 16, duration: num(opts.duracao) ?? 0.45 } };
  }
  const def = GRAPHICS[kind];
  if (!def) throw new Error(`Elemento desconhecido no roteiro: ${line.trim()} (veja docs/PRODUCAO.md, "Cenas animadas")`);
  const g = { kind: def[0], at: opts.em ?? "inicio" };
  if (value) g.text = value;
  if (def[1]) g.variant = def[1];
  if (opts.estilo) g.variant = opts.estilo;
  if (opts.ate) g.until = opts.ate;
  if (opts.tempos) g.times = splitList(opts.tempos);
  if (opts.itens) g.items = splitList(opts.itens);
  if (opts.sub ?? opts.legenda) g.sub = opts.sub ?? opts.legenda;
  if (opts.valor) g.value = opts.valor;
  for (const [k, field] of [["x", "x"], ["y", "y"], ["escala", "scale"], ["rotacao", "rotate"]]) if (opts[k] !== undefined) g[field] = num(opts[k]);
  if (opts.camada) g.layer = /^(frente|topo|top)/.test(norm(opts.camada)) ? "top" : "base";
  if (opts.tremor) g.shake = opts.tremor === "sim" ? 16 : num(opts.tremor);
  return { type: "graphic", graphic: g };
}

const splitList = (v) => (v ?? "").split(";").map((s) => s.trim()).filter(Boolean);

function parseDirective(line, graphic = false) {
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
  if (graphic) return { kind, value, opts };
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
  // Comentários (inclusive de várias linhas, como a apuração das fontes) não são narrados.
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
      const item = parseGraphic(line);
      if (item.type === "graphic") (current.graphics ??= []).push(item.graphic);
      else if (item.type === "pose") (current.poseCues ??= []).push(item.cue);
      else (current.shakes ??= []).push(item.cue);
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
      if (o.titulo) scene.title = o.titulo;
      if (["host", "frame", "showcase", "motion", "stage"].includes(s.layout) && value) scene.title = value;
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
      if (s.graphics) scene.graphics = s.graphics;
      if (s.poseCues) scene.poseCues = s.poseCues;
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
