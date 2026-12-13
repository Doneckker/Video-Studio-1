/** Conta de 0 até o número (mantendo prefixos/sufixos como "R$", "mi", "%"); k = progresso 0..1. */
export const countUp = (value: string, k: number) => {
  const m = value.match(/^(\D*?)(\d[\d.]*(?:,\d+)?)(.*)$/);
  if (!m) return value;
  const [, pre, num, post] = m;
  const decimals = num.includes(",") ? num.split(",")[1].length : 0;
  const n = parseFloat(num.replace(/\./g, "").replace(",", "."));
  if (!isFinite(n)) return value;
  const cur = n * Math.min(1, k);
  const txt = cur.toLocaleString("pt-BR", { minimumFractionDigits: decimals, maximumFractionDigits: decimals });
  return `${pre}${k >= 1 ? num : txt}${post}`;
};

/** Valor numérico de um texto como "29.555" ou "12,5 milhões" (sem o sufixo). */
export const numberOf = (value: string) => {
  const m = value.match(/\d[\d.]*(?:,\d+)?/);
  return m ? parseFloat(m[0].replace(/\./g, "").replace(",", ".")) : 0;
};
