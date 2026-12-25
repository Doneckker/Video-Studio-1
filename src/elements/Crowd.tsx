import { random } from "remotion";
import { COLORS, FONTS, GRADIENTS, PROP_COLORS, TEXT_SHADOW } from "../config/theme";
import { useFitSize } from "../lib/use-fit-size";
import type { ElementProps } from "./core";
import { At, BOUNCE, SNAP, clamp01, easeInOutCubic, lines, progress } from "./core";

/** Separa "R$ 1.500+" em prefixo, número e sufixo para a contagem. */
const splitNumber = (value = "") => {
  const m = value.match(/^(\D*?)(\d[\d.]*(?:,\d+)?)(.*)$/);
  if (!m) return null;
  const [, pre, num, post] = m;
  const decimals = num.includes(",") ? num.split(",")[1].length : 0;
  const n = parseFloat(num.replace(/\./g, "").replace(",", "."));
  return isFinite(n) ? { pre, n, post, decimals, raw: num } : null;
};
const formatBR = (n: number, decimals = 0) =>
  n.toLocaleString("pt-BR", { minimumFractionDigits: decimals, maximumFractionDigits: decimals });

/** Chuva de comentários (`items`) caindo e girando pela tela. */
export const CommentsElement: React.FC<ElementProps> = ({ g, y, scale, t, life, out }) => {
  const items = g.items ?? [];
  if (!items.length) return null;
  const every = 0.24;
  const fall = 2.1;
  const count = Math.ceil(life / every);
  return (
    <div style={{ position: "absolute", inset: 0, opacity: out }}>
      {new Array(count).fill(0).map((_, i) => {
        const start = i * every;
        const k = (t - start) / fall;
        if (k < 0 || k > 1) return null;
        const lane = (random(`lane-${i}`) - 0.5) * 760;
        const rot = (random(`rot-${i}`) - 0.5) * 22 + k * (random(`spin-${i}`) - 0.5) * 30;
        const size = (1.1 + random(`size-${i}`) * 0.35) * scale;
        // caem do alto até pouco acima das legendas (sem cobrir o texto falado)
        const cy = y - 800 + k * 1220;
        const fade = Math.min(1, k * 6, (1 - k) * 5);
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: 540 + lane,
              top: cy,
              transform: `translate(-50%, -50%) rotate(${rot}deg) scale(${size})`,
              opacity: fade,
              display: "flex",
              alignItems: "center",
              gap: 14,
              padding: "14px 22px 14px 14px",
              borderRadius: 16,
              background: "linear-gradient(180deg, #2a1610 0%, #170c08 100%)",
              borderLeft: `8px solid ${COLORS.crimson}`,
              boxShadow: "0 10px 24px rgba(0,0,0,0.7), 0 0 16px rgba(212,42,30,0.35)",
              whiteSpace: "nowrap",
            }}
          >
            <div
              style={{
                width: 46,
                height: 46,
                borderRadius: "50%",
                background: `radial-gradient(circle at 35% 35%, #ffb0a0, ${COLORS.crimson} 55%, #3a0505)`,
                flexShrink: 0,
              }}
            />
            <span style={{ fontFamily: FONTS.body, fontWeight: 900, fontSize: 38, color: COLORS.text }}>{items[i % items.length]}</span>
            <span style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: 38, color: COLORS.crimson }}>!!</span>
          </div>
        );
      })}
    </div>
  );
};

/** Abaixo-assinado em pergaminho: assinaturas surgem e o contador sobe até `value`. */
export const PetitionElement: React.FC<ElementProps> = ({ g, x, y, scale, t, out, springAt }) => {
  const enter = springAt(g.at, BOUNCE);
  const num = splitNumber(g.value);
  const count = easeInOutCubic(progress(t, 0.3, 1.7));
  const done = progress(t, 1.7, 1.8);
  const pop = done > 0 ? springAt(g.at + 1.7, SNAP) : 0;
  const titleSize = useFitSize(g.text ?? "ABAIXO-ASSINADO", 42, 500);
  const valueSize = useFitSize(g.value ?? "", 104, 500);
  const Rod: React.FC<{ top: number }> = ({ top }) => (
    <div style={{ position: "absolute", left: -24, right: -24, top, height: 40, borderRadius: 20, background: `linear-gradient(180deg, ${PROP_COLORS.woodLight}, ${PROP_COLORS.woodDark})`, boxShadow: "0 6px 12px rgba(0,0,0,0.6)" }}>
      {[0, 1].map((side) => (
        <div key={side} style={{ position: "absolute", top: -6, ...(side ? { right: -14 } : { left: -14 }), width: 34, height: 52, borderRadius: 12, background: GRADIENTS.ironBorder }} />
      ))}
    </div>
  );
  return (
    <At x={x} y={y + (1 - enter) * 140} scale={scale * (0.85 + 0.15 * enter)} rotate={2} opacity={clamp01(enter * 2) * out}>
      <div style={{ position: "relative", width: 600, height: 680, filter: "drop-shadow(0 24px 30px rgba(0,0,0,0.75))" }}>
        <div
          style={{
            position: "absolute",
            left: 0,
            right: 0,
            top: 16,
            bottom: 16,
            background: `linear-gradient(180deg, ${COLORS.parchment} 0%, #dcc79f 100%)`,
            boxShadow: "inset 0 0 50px rgba(120,80,30,0.4)",
            padding: "50px 46px",
            boxSizing: "border-box",
          }}
        >
          <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: titleSize, color: PROP_COLORS.ink, textAlign: "center", whiteSpace: "nowrap" }}>{g.text ?? "ABAIXO-ASSINADO"}</div>
          {g.sub ? (
            <div style={{ marginTop: 6, fontFamily: FONTS.body, fontWeight: 900, fontSize: 30, color: COLORS.blood, textAlign: "center", textTransform: "uppercase" }}>{g.sub}</div>
          ) : null}
          <svg width={508} height={210} viewBox="0 0 508 210" style={{ marginTop: 18 }}>
            {[0, 1, 2, 3, 4].map((i) => {
              const k = progress(t, 0.25 + i * 0.22, 0.55 + i * 0.22);
              const yy = 30 + i * 42;
              const w = 160 + random(`sig-${i}`) * 200;
              const d = `M10 ${yy} q 20 -26 40 0 t 40 -4 t 36 6 t ${w - 116} -6`;
              return (
                <g key={i}>
                  <line x1={0} y1={yy + 10} x2={508} y2={yy + 10} stroke="rgba(42,22,8,0.25)" strokeWidth={2} />
                  <path d={d} stroke={PROP_COLORS.ink} strokeWidth={4} fill="none" strokeLinecap="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - k} />
                </g>
              );
            })}
          </svg>
          {num ? (
            <div style={{ marginTop: 14, textAlign: "center" }}>
              <div
                style={{
                  fontFamily: FONTS.title,
                  fontWeight: 900,
                  fontSize: valueSize,
                  lineHeight: 1,
                  color: COLORS.blood,
                  transform: `scale(${1 + pop * 0.08 - (done > 0 ? 0.08 : 0)})`,
                }}
              >
                {num.pre}
                {done >= 1 ? num.raw : formatBR(num.n * count, num.decimals)}
                {done >= 1 ? num.post : ""}
              </div>
              <div style={{ fontFamily: FONTS.body, fontWeight: 900, fontSize: 30, color: PROP_COLORS.ink, letterSpacing: 3 }}>ASSINATURAS</div>
            </div>
          ) : null}
        </div>
        <Rod top={0} />
        <Rod top={640} />
      </div>
    </At>
  );
};

/**
 * Contador gigante: dispara a partir de `at` e trava em `times[0]` no número `value`;
 * depois mostra o resumo `text` (ex.: "19,4 / MILHÕES") e a legenda `sub`.
 */
export const CounterElement: React.FC<ElementProps> = ({ g, x, y, scale, sceneT, t, out, springAt, timeOf }) => {
  const lockAt = timeOf(0, g.at + 2);
  const num = splitNumber(g.value);
  const k = progress(sceneT, g.at, lockAt);
  const ramp = k ** 2.6;
  const locked = sceneT >= lockAt;
  const hit = locked ? springAt(lockAt, SNAP) : 0;
  const enter = springAt(g.at, BOUNCE);
  const summary = lines(g.text);
  const bigSize = useFitSize(summary[0] ?? "", 240, 960);
  const smallSize = useFitSize(summary[1] ?? "", 118, 960, { tracking: 4 });
  const countSize = useFitSize(g.value ?? "", 132, 960);
  const subSize = useFitSize(g.sub ?? "", 52, 980, { family: FONTS.body, uppercase: true });
  const showSummary = summary.length > 0 && locked;
  const jitter = !locked ? Math.sin(t * 60) * 3 * k : 0;
  const rays = locked ? progress(sceneT, lockAt, lockAt + 0.6) : 0;
  const glow = locked ? 0.6 + Math.sin((sceneT - lockAt) * 4) * 0.2 : 0.25 + k * 0.4;
  const fire = {
    backgroundImage: GRADIENTS.fireText,
    WebkitBackgroundClip: "text",
    backgroundClip: "text",
    color: "transparent",
    filter: `drop-shadow(0 6px 0 rgba(0,0,0,0.9)) drop-shadow(0 0 ${24 + glow * 30}px rgba(255,110,30,${glow}))`,
    // espaço acima para acentos (Õ, Ê) não serem cortados pelo recorte do gradiente
    padding: "0.16em 0.04em 0",
    marginTop: "-0.16em",
  } as const;
  return (
    <At x={x} y={y} scale={scale * (0.7 + 0.3 * enter)} opacity={clamp01(enter * 2) * out}>
      <div style={{ position: "relative", width: 980, height: 620, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
        {rays > 0 && rays < 1 ? (
          <div
            style={{
              position: "absolute",
              left: 490 - 500 * rays,
              top: 300 - 500 * rays,
              width: 1000 * rays,
              height: 1000 * rays,
              borderRadius: "50%",
              border: `${10 * (1 - rays)}px solid rgba(255,217,138,${1 - rays})`,
            }}
          />
        ) : null}
        <div style={{ fontFamily: FONTS.title, fontWeight: 800, fontSize: 40, letterSpacing: 4, color: COLORS.gold, textShadow: TEXT_SHADOW.strong, opacity: showSummary ? 0 : 1 }}>
          {g.items?.[0] ?? "\u00a0"}
        </div>
        {showSummary ? (
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", transform: `scale(${1.35 - 0.35 * hit})` }}>
            <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: bigSize, lineHeight: 0.95, ...fire }}>{summary[0]}</div>
            {summary[1] ? <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: smallSize, lineHeight: 1, letterSpacing: 4, ...fire }}>{summary[1]}</div> : null}
          </div>
        ) : (
          <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: countSize, lineHeight: 1.1, transform: `translateX(${jitter}px)`, fontVariantNumeric: "tabular-nums", ...fire }}>
            {num ? `${num.pre}${locked ? num.raw : formatBR(Math.round(num.n * ramp), num.decimals)}${num.post}` : g.value}
          </div>
        )}
        {g.sub ? (
          <div
            style={{
              marginTop: 18,
              fontFamily: FONTS.body,
              fontWeight: 900,
              fontSize: subSize,
              color: COLORS.text,
              textShadow: TEXT_SHADOW.strong,
              textTransform: "uppercase",
              opacity: locked ? clamp01(springAt(lockAt + 0.25)) : 0,
              whiteSpace: "nowrap",
            }}
          >
            {g.sub}
          </div>
        ) : null}
      </div>
    </At>
  );
};

/**
 * Dois botões de escolha para a pergunta final (`items`), com um "ou" no meio.
 * `times[0..1]`: quando cada botão surge; `times[2..3]` (opcional): quando é dito (brilha).
 */
export const ChoicesElement: React.FC<ElementProps> = ({ g, x, y, scale, sceneT, out, springAt, timeOf }) => {
  const items = (g.items ?? []).slice(0, 2);
  const head = springAt(g.at);
  const titleSize = useFitSize(g.text ?? "", 64, 920, { tracking: 3 });
  const size = useFitSize(items, 62, 575, { tracking: 2 });
  const styles = [
    { bg: `linear-gradient(180deg, ${COLORS.crimson} 0%, ${COLORS.blood} 60%, #6e0b0f 100%)`, color: "#fff" },
    { bg: GRADIENTS.ironPanel, color: COLORS.goldPale },
  ];
  return (
    <At x={x} y={y} scale={scale} opacity={out}>
      <div style={{ position: "relative", width: 760, display: "flex", flexDirection: "column", alignItems: "center", gap: 8 }}>
        {g.text ? (
          <div
            style={{
              fontFamily: FONTS.title,
              fontWeight: 900,
              whiteSpace: "nowrap",
              fontSize: titleSize,
              letterSpacing: 3,
              color: COLORS.emberSoft,
              textShadow: TEXT_SHADOW.strong,
              opacity: head,
              transform: `translateY(${(1 - head) * -30}px)`,
              marginBottom: 10,
            }}
          >
            {g.text}
          </div>
        ) : null}
        {items.map((label, i) => {
          const at = timeOf(i, g.at + 0.3 + i * 0.5);
          const p = sceneT >= at ? springAt(at, BOUNCE) : 0;
          const said = timeOf(i + 2, Infinity);
          const lit = sceneT >= said ? springAt(said, BOUNCE) : 0;
          const pulse = 1 + Math.max(0, Math.sin((sceneT - at) * 5 + i * Math.PI)) * 0.03 * clamp01(p) + lit * 0.08 - (sceneT >= said ? 0.08 : 0) * clamp01(progress(sceneT, said + 0.6, said + 1));
          const glint = ((sceneT - at) * 0.8 + i * 0.5) % 1.6;
          return (
            <div key={i} style={{ display: "contents" }}>
              {i === 1 ? (
                <div style={{ fontFamily: FONTS.title, fontWeight: 800, fontStyle: "italic", fontSize: 50, color: COLORS.gold, textShadow: TEXT_SHADOW.strong, opacity: p }}>ou</div>
              ) : null}
              <div
                style={{
                  padding: 5,
                  borderRadius: 24,
                  background: GRADIENTS.ironBorder,
                  boxShadow: `0 16px 34px rgba(0,0,0,0.7), 0 0 ${30 + lit * 40}px rgba(255,${110 + lit * 60},30,${0.35 + lit * 0.5})`,
                  transform: `scale(${p * pulse})`,
                  opacity: clamp01(p * 2),
                }}
              >
                <div
                  style={{
                    position: "relative",
                    overflow: "hidden",
                    width: 640,
                    padding: "22px 30px",
                    boxSizing: "border-box",
                    borderRadius: 20,
                    background: styles[i].bg,
                    fontFamily: FONTS.title,
                    fontWeight: 900,
                    fontSize: size,
                    textAlign: "center",
                    color: styles[i].color,
                    textShadow: TEXT_SHADOW.strong,
                    letterSpacing: 2,
                    whiteSpace: "nowrap",
                  }}
                >
                  {label}
                  <div
                    style={{
                      position: "absolute",
                      top: 0,
                      bottom: 0,
                      width: 90,
                      left: `${-20 + glint * 90}%`,
                      background: "linear-gradient(90deg, rgba(255,255,255,0) 0%, rgba(255,240,200,0.35) 50%, rgba(255,255,255,0) 100%)",
                      transform: "skewX(-20deg)",
                    }}
                  />
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </At>
  );
};
