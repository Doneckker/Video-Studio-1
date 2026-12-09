// Fontes externas: notícias (Google Notícias RSS), imagens oficiais (Steam),
// imagens com licença livre (Wikimedia Commons, Openverse) e resumo da Wikipédia.
// Cada resultado traz origem, autor, licença e endereço original.
import { httpGet, norm, sleep } from "../lib/common.mjs";

const decode = (s) =>
  s
    .replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, "$1")
    .replace(/&amp;/g, "&")
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/<[^>]+>/g, "")
    .trim();
const tag = (xml, name) => {
  const m = xml.match(new RegExp(`<${name}[^>]*>([\\s\\S]*?)</${name}>`));
  return m ? decode(m[1]) : "";
};

/** Notícias recentes em português (Google Notícias RSS). */
export async function searchNews(query, { days = 30, limit = 10 } = {}) {
  const q = encodeURIComponent(`${query} when:${days}d`);
  const xml = await httpGet(`https://news.google.com/rss/search?q=${q}&hl=pt-BR&gl=BR&ceid=BR:pt-419`, { as: "text" });
  const items = xml.split("<item>").slice(1).map((chunk) => {
    const title = tag(chunk, "title");
    const source = tag(chunk, "source");
    const clean = source && title.endsWith(` - ${source}`) ? title.slice(0, -(source.length + 3)) : title;
    return {
      title: clean,
      source,
      date: new Date(tag(chunk, "pubDate")).toISOString(),
      link: tag(chunk, "link"),
      provider: "Google Notícias",
    };
  });
  return items.sort((a, b) => b.date.localeCompare(a.date)).slice(0, limit);
}

/** Resumo de um verbete (pt, depois en). */
export async function wikiSummary(term) {
  for (const lang of ["pt", "en"]) {
    try {
      const s = await httpGet(`https://${lang}.wikipedia.org/api/rest_v1/page/summary/${encodeURIComponent(term.replace(/ /g, "_"))}`);
      if (s?.extract && s.type !== "disambiguation") {
        return { lang, title: s.title, extract: s.extract, url: s.content_urls?.desktop?.page ?? "" };
      }
    } catch {
      /* tenta o próximo idioma */
    }
  }
  return null;
}

const tokens = (s) => norm(s).split(" ").filter((t) => t.length > 1);
const overlap = (a, b) => {
  const A = new Set(tokens(a));
  const B = tokens(b);
  if (!A.size || !B.length) return 0;
  return B.filter((t) => A.has(t)).length / Math.max(A.size, 1);
};

/** Material oficial de divulgação de jogos (capturas e arte da página da Steam). */
export async function searchSteam(query, { limit = 4 } = {}) {
  const s = await httpGet(`https://store.steampowered.com/api/storesearch/?term=${encodeURIComponent(query)}&cc=br&l=portuguese`);
  const best = (s.items ?? [])
    .map((it) => ({ it, score: overlap(query, it.name) }))
    .filter((x) => x.score >= 0.75)
    .sort((a, b) => b.score - a.score)[0];
  if (!best) return [];
  const id = best.it.id;
  const d = (await httpGet(`https://store.steampowered.com/api/appdetails?appids=${id}&l=portuguese`))?.[id]?.data;
  if (!d) return [];
  const owner = [...new Set([...(d.publishers ?? []), ...(d.developers ?? [])])].slice(0, 2).join(" / ");
  const page = `https://store.steampowered.com/app/${id}/`;
  const shots = (d.screenshots ?? []).slice(0, limit).map((sh) => sh.path_full);
  const imgs = [...shots, d.header_image].filter(Boolean);
  return imgs.map((url, i) => ({
    url: url.split("?")[0],
    title: `${d.name} — ${i < shots.length ? "captura oficial" : "arte oficial"}`,
    author: owner,
    license: "Material oficial de divulgação (Steam)",
    licenseUrl: "",
    sourceUrl: page,
    provider: "Steam",
    official: true,
    credit: `${d.name} · Steam / ${owner}`,
  }));
}

const FREE_LICENSE = /^(cc0|cc[- ]by(-sa)?([- ]\d(\.\d)?)?|public domain|pd|no restrictions|attribution)/i;

/** Imagens com licença livre no Wikimedia Commons. */
export async function searchCommons(query, { limit = 4, minWidth = 900 } = {}) {
  const url =
    "https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6" +
    `&gsrsearch=${encodeURIComponent(`${query} filetype:bitmap`)}&gsrlimit=15` +
    "&prop=imageinfo&iiprop=url|extmetadata|size|mime&iiurlwidth=1600";
  const r = await httpGet(url);
  const pages = Object.values(r?.query?.pages ?? {}).sort((a, b) => (a.index ?? 0) - (b.index ?? 0));
  const out = [];
  for (const p of pages) {
    const ii = p.imageinfo?.[0];
    if (!ii || !/image\/(jpeg|png|webp)/.test(ii.mime) || ii.width < minWidth) continue;
    const m = ii.extmetadata ?? {};
    const lic = decode(m.LicenseShortName?.value ?? "");
    if (!FREE_LICENSE.test(lic) || /fair use|non-free/i.test(lic)) continue;
    // Relevância mínima: o nome do arquivo precisa conter termos da busca.
    if (overlap(query, p.title) < 0.5) continue;
    const author = decode(m.Artist?.value ?? "").slice(0, 80) || "Autor desconhecido";
    // Miniatura (≤1600px); se o host da miniatura falhar, baixa o original.
    const thumb = (ii.thumburl ?? "").split("?")[0];
    out.push({
      url: thumb || ii.url,
      fallbackUrl: ii.size < 15e6 ? ii.url : undefined,
      title: p.title.replace(/^File:/, "").replace(/\.[a-z]+$/i, ""),
      author,
      license: lic,
      licenseUrl: m.LicenseUrl?.value ?? "",
      sourceUrl: ii.descriptionurl,
      provider: "Wikimedia Commons",
      official: false,
      credit: `${author} · Wikimedia Commons (${lic})`,
    });
    if (out.length >= limit) break;
  }
  return out;
}

/** Imagens com licença para uso comercial no Openverse. */
export async function searchOpenverse(query, { limit = 4, minWidth = 900 } = {}) {
  const r = await httpGet(
    `https://api.openverse.org/v1/images/?q=${encodeURIComponent(query)}&license_type=commercial&mature=false&page_size=20`,
  );
  return (r.results ?? [])
    .filter((x) => (x.width ?? 0) >= minWidth)
    .slice(0, limit)
    .map((x) => {
      const lic = `${String(x.license).toUpperCase()} ${x.license_version ?? ""}`.trim();
      return {
        url: x.url,
        title: x.title ?? query,
        author: x.creator ?? "Autor desconhecido",
        license: lic,
        licenseUrl: x.license_url ?? "",
        sourceUrl: x.foreign_landing_url ?? x.url,
        provider: `Openverse/${x.source ?? x.provider ?? ""}`,
        official: false,
        credit: `${x.creator ?? "Autor desconhecido"} · ${x.source ?? "Openverse"} (${lic})`,
      };
    });
}

export const PROVIDERS = { steam: searchSteam, commons: searchCommons, openverse: searchOpenverse };

/** Busca em ordem de prioridade: oficial → Commons → Openverse. */
export async function searchImages(query, { order = ["steam", "commons", "openverse"], want = 3 } = {}) {
  const found = [];
  for (const name of order) {
    try {
      const res = await PROVIDERS[name](query);
      found.push(...res);
    } catch (e) {
      console.warn(`⚠ ${name}: ${e.message}`);
    }
    if (found.length >= want) break;
    await sleep(400);
  }
  return found;
}
