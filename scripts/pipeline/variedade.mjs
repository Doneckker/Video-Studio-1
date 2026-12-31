// Variedade entre vídeos (plano de conteúdo inautêntico, em docs/ROTEIRO.md).
//
//   npm run studio -- variedade          mostra os últimos vídeos e o que usar no próximo
//   npm run studio -- variedade <slug>   compara o roteiro com os 5 anteriores
//
// Cada roteiro novo declara no cabeçalho: data (AAAA-MM-DD, com hora se houver dois no dia), comeco, final e estrutura.
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import { norm } from "../lib/common.mjs";
import { cleanScript } from "./emotion.mjs";

export const COMECOS = {
  "frase-impacto": "uma frase forte e direta",
  acao: "algo já acontecendo, e a fala corre atrás",
  piada: "o Donecker se dá mal ou exagera",
  pergunta: "uma pergunta que o vídeo responde",
  dialogo: "duas vozes ou o Donecker respondendo a alguém",
  silencio: "um ou dois segundos só de imagem e som",
  objeto: "um objeto pequeno, de perto, sem explicar o que é",
  confissao: "o Donecker admite um erro dele, como personagem",
};
export const FINAIS = {
  pergunta: "E você? Escreve aqui embaixo (no máximo 1 de cada 3 vídeos)",
  "volta-ao-gancho": "a primeira cena volta com outro sentido",
  piada: "a última imagem é uma piada, sem pergunta",
  frase: "uma frase que fica, sem pedir nada",
  decisao: "o Donecker escolhe e age",
  virada: "um último fato muda o que se entendeu",
  imagem: "uma imagem sem fala, só com som",
  gancho: "abre o assunto do próximo vídeo, se ele já estiver definido",
};
export const ESTRUTURAS = {
  historia: "o Donecker vive a história",
  investigacao: "um mistério, pistas e resposta",
  debate: "dois lados, com o melhor argumento de cada um",
  lista: "poucos itens, cada um mudando a ideia do anterior",
  errando: "o Donecker tenta, erra e aprende",
  perfil: "a vida de um personagem ou jogador",
  bastidores: "como um jogo ou estúdio foi feito",
  noticia: "o que aconteceu e o que falta saber",
};

/** Vídeos anteriores a esta regra: o cabeçalho deles não tem os campos. */
const ANTIGOS = {
  "gta6-pc-rumor-steam": ["2026-12-09", "frase-impacto", "pergunta", "noticia"],
  "gta6-jogo-do-ano": ["2026-12-12", "frase-impacto", "pergunta", "noticia"],
  "dark-souls-lenha": ["2026-12-24", "frase-impacto", "pergunta", "historia"],
  "bloodborne-monstro": ["2026-12-25T12", "frase-impacto", "pergunta", "historia"],
  "wow-sangue-corrompido": ["2026-12-25T16", "frase-impacto", "pergunta", "historia"],
  "demons-souls-lixo": ["2026-12-25T22", "frase-impacto", "pergunta", "bastidores"],
  "shadow-colossus-musica-triste": ["2026-12-26T18", "frase-impacto", "pergunta", "historia"],
  "elden-ring-pote": ["2026-12-26T20", "frase-impacto", "pergunta", "perfil"],
  "dark-souls-colar": ["2026-12-27T07", "frase-impacto", "pergunta", "investigacao"],
  "sekiro-tosse": ["2026-12-27T15", "frase-impacto", "pergunta", "historia"],
  "fromsoftware-porco": ["2026-12-27T18", "frase-impacto", "pergunta", "bastidores"],
  "elden-ring-mente": ["2026-12-28T03", "frase-impacto", "pergunta", "perfil"],
  "dark-souls-patches": ["2026-12-28T17", "frase-impacto", "pergunta", "perfil"],
};

const PEDE_COMENTARIO = /\b(escrev\w+|coment\w+|conta|me diz|responde)\b[^.!?]*\b(aqui|embaixo|ai|comentarios?)\b/;
const palavras = (t) => norm(t).split(/[^a-z0-9]+/).filter(Boolean);

/** Lê o que importa para a comparação. `antigo` completa o cabeçalho dos vídeos anteriores à regra. */
export function lerRoteiro(slug, raw, antigo) {
  const txt = raw.replace(/\r\n/g, "\n");
  const cab = txt.match(/^---\n([\s\S]*?)\n---\n?/);
  const meta = {};
  for (const l of cab?.[1].split("\n") ?? []) {
    const i = l.indexOf(":");
    if (i > 0) meta[norm(l.slice(0, i))] = l.slice(i + 1).trim().replace(/^"(.*)"$/, "$1");
  }
  const cenas = [];
  let usa = false;
  const variadas = new Map();
  for (const l of txt.slice(cab?.[0].length ?? 0).split("\n")) {
    const v = l.match(/<!--\s*VARIADA:\s*([\w-]+)\s*:\s*(.+?)\s*-->/);
    if (v) variadas.set(v[1], new Set(v[2].split(",").map((s) => norm(s.trim())).filter(Boolean)).size);
    else if (/^\s*<!--\s*3D:/.test(l)) usa = /^\s*<!--\s*3D:\s*usa\s/.test(l);
    else if (/^\s*<!--/.test(l)) continue;
    else if (/^\s*\[[^\]]*(\||:)[^\]]*\]\s*$/.test(l) || /^\s*\[(gancho|manchete|apresentador|quadro)\]\s*$/.test(l)) {
      cenas.push({ nome: l.match(/cena3d:\s*([\w-]+)/)?.[1] ?? "", usa, texto: "" });
      usa = false;
    } else if (cenas.length) cenas.at(-1).texto += ` ${l}`;
  }
  // Cena pronta mudada em três pontos ou mais conta como nova.
  for (const c of cenas) c.pronta = c.usa && (variadas.get(c.nome) ?? 0) < 3;
  const [data, comeco, final, estrutura] = antigo ?? [];
  return {
    slug,
    titulo: meta.titulo ?? "",
    data: meta.data || data || "",
    comeco: meta.comeco || comeco || "",
    final: meta.final || final || "",
    estrutura: meta.estrutura || estrutura || "",
    fixado: /<!--\s*COMENTARIO FIXADO:\s*\S/.test(txt),
    cenas,
    texto: cenas.map((c) => cleanScript(c.texto)).join(" "),
    fim: cleanScript(cenas.at(-1)?.texto ?? ""),
  };
}

export function lerTodos(pasta) {
  return readdirSync(pasta)
    .filter((s) => !s.startsWith("demo-") && existsSync(join(pasta, s, "roteiro.md")))
    .map((s) => lerRoteiro(s, readFileSync(join(pasta, s, "roteiro.md"), "utf8"), ANTIGOS[s]))
    .sort((a, b) => a.data.localeCompare(b.data) || a.slug.localeCompare(b.slug));
}

/** Quantos vídeos seguidos, a partir do último, ficam sem poder repetir. */
const ESPERA = { comeco: 3, final: 3, estrutura: 1 };
const LISTAS = { comeco: COMECOS, final: FINAIS, estrutura: ESTRUTURAS };

/** Opções liberadas, da usada há mais tempo (ou nunca) para a mais recente. */
export function sugerir(anteriores, campo) {
  const vez = (o) => anteriores.findLastIndex((v) => v[campo] === o);
  const presas = new Set(anteriores.slice(-ESPERA[campo]).map((v) => v[campo]));
  return Object.keys(LISTAS[campo]).filter((o) => !presas.has(o)).sort((a, b) => vez(a) - vez(b));
}

function trechosIguais(a, b, n = 7) {
  const grupos = (t) => {
    const p = palavras(t);
    return new Set(p.slice(0, Math.max(0, p.length - n + 1)).map((_, i) => p.slice(i, i + n).join(" ")));
  };
  const outro = grupos(b);
  return [...grupos(a)].filter((t) => outro.has(t));
}

function titulosParecidos(a, b) {
  const chave = (t) => new Set(palavras(t).filter((p) => p.length > 3));
  const [x, y] = [chave(a), chave(b)];
  const comum = [...x].filter((p) => y.has(p)).length;
  return comum >= 3 && comum / Math.min(x.size, y.size) >= 0.6;
}

/** Compara `v` com os vídeos anteriores a ele. `erros` precisam ser corrigidos; `avisos` pedem leitura. */
export function comparar(v, anteriores) {
  const erros = [];
  const avisos = [];
  const ultimos = anteriores.slice(-5);
  if (!/^\d{4}-\d{2}-\d{2}/.test(v.data)) erros.push("falta `data: AAAA-MM-DD` no cabeçalho");
  for (const campo of ["comeco", "final", "estrutura"]) {
    if (!LISTAS[campo][v[campo]]) {
      erros.push(`\`${campo}\` ${v[campo] ? `desconhecido: ${v[campo]}` : "não está no cabeçalho"}. Opções: ${Object.keys(LISTAS[campo]).join(", ")}`);
    } else if (anteriores.slice(-ESPERA[campo]).some((a) => a[campo] === v[campo])) {
      erros.push(`${campo} "${v[campo]}" repetido. Livres: ${sugerir(anteriores, campo).join(", ")}`);
    }
  }
  const pede = PEDE_COMENTARIO.test(norm(v.fim));
  if (pede && v.final !== "pergunta") erros.push("a última cena pede comentário, mas o final declarado é outro");
  if (v.final !== "pergunta" && !v.fixado) erros.push("falta `<!-- COMENTARIO FIXADO: ... -->`, com a pergunta que sai do vídeo");
  const prontas = v.cenas.filter((c) => c.pronta);
  const pct = v.cenas.length ? Math.round((100 * prontas.length) / v.cenas.length) : 0;
  if (v.cenas.length && prontas.length / v.cenas.length > 0.2) erros.push(`${prontas.length} de ${v.cenas.length} cenas prontas (${pct}%); o limite é 20%`);
  if (v.cenas[0]?.usa) erros.push("o gancho usa cena pronta");
  for (const a of ultimos) {
    if (titulosParecidos(v.titulo, a.titulo)) avisos.push(`título parecido com o de ${a.slug}: "${a.titulo}"`);
    for (const t of trechosIguais(v.texto, a.texto).slice(0, 2)) avisos.push(`frase igual à de ${a.slug}: "${t}"`);
  }
  return { erros, avisos, prontas: prontas.length, total: v.cenas.length, pct };
}

export function mostrarVariedade(pasta, slug) {
  const todos = lerTodos(pasta);
  if (!slug) {
    console.log("Últimos vídeos:");
    for (const v of todos.slice(-5)) console.log(`  ${v.slug}: ${v.comeco || "?"} → ${v.final || "?"} (${v.estrutura || "?"})`);
    console.log("\nLivres para o próximo, da usada há mais tempo para a mais recente:");
    for (const campo of Object.keys(LISTAS)) {
      console.log(`  ${campo}:`);
      for (const o of sugerir(todos, campo)) console.log(`    ${o}: ${LISTAS[campo][o]}`);
    }
    return true;
  }
  const v = todos.find((x) => x.slug === slug);
  if (!v) throw new Error(`Roteiro não encontrado: ${slug}`);
  const antes = todos.filter((x) => x !== v && (!v.data || x.data < v.data));
  const r = comparar(v, antes);
  console.log(`${slug}: ${r.prontas} de ${r.total} cenas prontas (${r.pct}%), comparado com ${antes.slice(-5).map((a) => a.slug).join(", ") || "nenhum"}`);
  for (const e of r.erros) console.log(`  ✖ ${e}`);
  for (const a of r.avisos) console.log(`  ! ${a}`);
  if (!r.erros.length) console.log("  ✔ variado. Estrutura e thumb: conferir na leitura.");
  return !r.erros.length;
}
