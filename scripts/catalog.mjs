// Atualiza o catálogo de poses do apresentador a partir das imagens em
// public/assets/presenter/<categoria>/*.png.
//
//   npm run catalog
//
// - Poses já catalogadas mantêm descrição, tags e ajustes manuais.
// - Imagens novas entram com dados padrão da categoria (revise a descrição!).
// - Imagens removidas saem do catálogo.
// - Mede a área visível (alfa) de cada pose para posicionar o personagem pelos pés.
// Gera: catalog.json, README.md e index.html (prévia visual) em public/assets/pose-catalog/.
import { createHash } from "node:crypto";
import { existsSync, readdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { join, relative } from "node:path";
import { alphaBounds } from "./lib/png.mjs";

const ROOT = new URL("..", import.meta.url).pathname;
const PRESENTER = join(ROOT, "public/assets/presenter");
const OUT = join(ROOT, "public/assets/pose-catalog");
const CATALOG = join(OUT, "catalog.json");

/** Categorias que contêm poses completas (as demais são referência ou objetos). */
const POSE_CATEGORIES = {
  presentation: { label: "Apresentação", energy: "medium", moods: ["intro", "explain", "outro"] },
  gestures: { label: "Gestos", energy: "medium", moods: ["explain", "emphasis"] },
  reactions: { label: "Reações", energy: "high", moods: ["reaction"] },
  emotions: { label: "Emoções", energy: "medium", moods: ["reaction"] },
  action: { label: "Ação", energy: "high", moods: ["hype", "transition"] },
  rest: { label: "Descanso", energy: "low", moods: ["calm", "story"] },
};
const OTHER_CATEGORIES = ["references", "objects"];

const old = existsSync(CATALOG) ? JSON.parse(readFileSync(CATALOG, "utf8")) : { poses: [], objects: [] };
const oldById = new Map([...(old.poses ?? []), ...(old.objects ?? [])].map((p) => [p.id, p]));

const sha256 = (f) => createHash("sha256").update(readFileSync(f)).digest("hex");
const titleCase = (s) => s.replace(/-/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());

const poses = [];
const objects = [];
const added = [];

for (const category of readdirSync(PRESENTER).sort()) {
  const dir = join(PRESENTER, category);
  if (!statSync(dir).isDirectory()) continue;
  for (const name of readdirSync(dir).sort()) {
    if (!/\.png$/i.test(name)) continue;
    const file = join(dir, name);
    const id = name.replace(/\.png$/i, "").toLowerCase();
    const src = relative(join(ROOT, "public"), file).split("\\").join("/");
    const { width, height, bbox } = alphaBounds(file);
    const prev = oldById.get(id);
    const base = {
      id,
      src,
      category,
      width,
      height,
      bbox,
      sha256: sha256(file),
    };
    if (OTHER_CATEGORIES.includes(category)) {
      objects.push({ label: titleCase(id), description: "", ...prev, ...base });
      continue;
    }
    const cat = POSE_CATEGORIES[category];
    if (!cat) {
      console.warn(`Categoria desconhecida ignorada: ${category}/${name}`);
      continue;
    }
    if (!prev) added.push(src);
    poses.push({
      label: titleCase(id),
      description: "Nova pose — revise esta descrição.",
      useWhen: [],
      moods: cat.moods,
      energy: cat.energy,
      keywords: [],
      anchorX: 0.5,
      heightFactor: 1,
      ...prev,
      ...base,
    });
  }
}

const catalog = {
  $comment:
    "Gerado/atualizado por `npm run catalog`. Edite livremente label, description, useWhen, moods, energy, keywords, anchorX e heightFactor: o script preserva esses campos.",
  updatedAt: new Date().toISOString().slice(0, 10),
  poses,
  objects,
};
writeFileSync(CATALOG, JSON.stringify(catalog, null, 2) + "\n");

// README legível.
const md = [
  "# Catálogo de poses — apresentador oficial",
  "",
  "Gerado por `npm run catalog` a partir de `catalog.json` (não edite este arquivo; edite o JSON).",
  "Use somente estas imagens. Não gerar nem redesenhar poses. Prévia visual: `index.html`.",
  "",
  "| Pose (`id`) | Categoria | Energia | Quando usar |",
  "| --- | --- | --- | --- |",
  ...poses.map(
    (p) =>
      `| **${p.label}** (\`${p.id}\`) | ${p.category} | ${p.energy} | ${p.description}${
        p.useWhen.length ? ` Ex.: ${p.useWhen.join("; ")}.` : ""
      } |`,
  ),
  "",
  `Objetos/referências: ${objects.length ? objects.map((o) => `\`${o.src}\``).join(", ") : "nenhum ainda"}.`,
  "",
].join("\n");
writeFileSync(join(OUT, "README.md"), md);

const html = `<!doctype html><meta charset="utf-8"><title>Catálogo de poses</title>
<style>body{background:#140c08;color:#f3e9dc;font-family:system-ui;margin:24px}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:16px}
.c{background:#24160e;border:1px solid #6b3a1c;border-radius:10px;padding:10px}
img{width:100%;height:260px;object-fit:contain}h3{margin:6px 0 2px;color:#ff9a3d}p{font-size:13px;margin:4px 0}</style>
<h1>Catálogo de poses — Além da Fogueira</h1><div class="g">${poses
  .map(
    (p) =>
      `<div class="c"><img src="../../${p.src}"><h3>${p.label}</h3><p><code>${p.id}</code> · ${p.category} · ${p.energy}</p><p>${p.description}</p></div>`,
  )
  .join("")}</div>`;
writeFileSync(join(OUT, "index.html"), html);

console.log(`Catálogo: ${poses.length} poses, ${objects.length} objetos/referências.`);
if (added.length) console.log(`Novas poses (revise a descrição em catalog.json):\n  ${added.join("\n  ")}`);
