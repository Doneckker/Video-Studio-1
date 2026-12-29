// Variedade entre vídeos: sem rede e sem gravar em productions/.
import assert from "node:assert/strict";
import { join } from "node:path";
import { test } from "node:test";
import { ROOT } from "../scripts/lib/common.mjs";
import { comparar, lerRoteiro, lerTodos, sugerir } from "../scripts/pipeline/variedade.mjs";

const cena = (nome, usa, fala) => `<!-- 3D: ${usa ? "usa escolha" : "NOVA"}: algo -->\n[apresentador: Título | cena3d: ${nome}]\n${fala}\n`;
const roteiro = ({ data = "2027-01-02", comeco = "piada", final = "frase", estrutura = "debate", extra = "", cenas }) =>
  `---\ntitulo: Um título novo\ndata: ${data}\ncomeco: ${comeco}\nfinal: ${final}\nestrutura: ${estrutura}\n---\n${extra}\n${cenas}`;
const FIXADO = "<!-- COMENTARIO FIXADO: E você? -->";
const cinco = (n) => [0, 1, 2, 3, 4].map((i) => cena(`c${i}`, i > 0 && i <= n, `Fala número ${i}.`)).join("\n");
const antes = ["a", "b", "c", "d"].map((s, i) => ({ slug: s, titulo: s, data: `2027-01-0${i}`, comeco: "frase-impacto", final: "pergunta", estrutura: "historia", texto: "", cenas: [] }));

test("variedade: roteiro diferente dos anteriores passa", () => {
  const r = comparar(lerRoteiro("x", roteiro({ extra: FIXADO, cenas: cinco(1) })), antes);
  assert.deepEqual(r.erros, []);
  assert.equal(r.pct, 20);
});

test("variedade: acusa começo, final e estrutura repetidos", () => {
  const r = comparar(lerRoteiro("x", roteiro({ comeco: "frase-impacto", final: "pergunta", estrutura: "historia", cenas: cinco(0) })), antes);
  assert.equal(r.erros.filter((e) => /repetido/.test(e)).length, 3);
});

test("variedade: acusa pedido de comentário escondido e falta do comentário fixado", () => {
  const r = comparar(lerRoteiro("x", roteiro({ cenas: cinco(0) + cena("fim", false, "[curious] E você? Escreve aqui embaixo.") })), antes);
  assert.ok(r.erros.some((e) => /pede comentário/.test(e)));
  assert.ok(r.erros.some((e) => /COMENTARIO FIXADO/.test(e)));
});

test("variedade: limite de 20% de cenas prontas, e cena variada em três pontos conta como nova", () => {
  assert.ok(comparar(lerRoteiro("x", roteiro({ extra: FIXADO, cenas: cinco(2) })), antes).erros.some((e) => /limite é 20%/.test(e)));
  const variada = `${FIXADO}\n<!-- VARIADA: c1: lugar, ator, camera -->`;
  assert.deepEqual(comparar(lerRoteiro("x", roteiro({ extra: variada, cenas: cinco(2) })), antes).erros, []);
  const pouca = `${FIXADO}\n<!-- VARIADA: c1: camera, camera, texto -->`;
  assert.equal(comparar(lerRoteiro("x", roteiro({ extra: pouca, cenas: cinco(2) })), antes).erros.length, 1);
});

test("variedade: gancho nunca é cena pronta, e cabeçalho vazio é acusado", () => {
  const r = comparar(lerRoteiro("x", `---\ntitulo: X\n---\n${cena("g", true, "Oi.")}`), []);
  assert.ok(r.erros.some((e) => /gancho/.test(e)));
  assert.equal(r.erros.filter((e) => /cabeçalho/.test(e)).length, 4);
});

test("variedade: sugere primeiro o que não foi usado e segura a pergunta", () => {
  assert.ok(!sugerir(antes, "final").includes("pergunta"));
  const dois = [...antes, { final: "frase" }, { final: "piada" }];
  assert.ok(!sugerir(dois, "final").includes("pergunta"));
  assert.equal(sugerir([...dois, { final: "virada" }], "final").includes("pergunta"), true);
});

test("variedade: todo vídeo do repositório tem data, começo, final e estrutura", () => {
  for (const v of lerTodos(join(ROOT, "productions"))) assert.ok(v.data && v.comeco && v.final && v.estrutura, `${v.slug}: preencher o cabeçalho`);
});
