import { interpolate, random } from "remotion";
import { COLORS, FONTS, GRADIENTS, PROP_COLORS } from "../config/theme";
import { flicker } from "../lib/motion";
import { useFitSize } from "../lib/use-fit-size";
import type { ElementProps } from "./core";
import { At, BOUNCE, SNAP, clamp01, easeOutCubic, lines, progress, roomAt } from "./core";

/** Filtro de "tinta gasta" usado por carimbo e selo (bordas irregulares). */
const InkFilter: React.FC<{ id: string; seed?: number }> = ({ id, seed = 3 }) => (
  <svg width={0} height={0} style={{ position: "absolute" }}>
    <filter id={id}>
      <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={seed} result="noise" />
      <feDisplacementMap in="SourceGraphic" in2="noise" scale={6} xChannelSelector="R" yChannelSelector="G" result="d" />
      <feComponentTransfer in="noise" result="holes">
        <feFuncA type="discrete" tableValues="1 1 1 0.55 1 1 1 1" />
      </feComponentTransfer>
      <feComposite in="d" in2="holes" operator="in" />
    </filter>
  </svg>
);

/** Carimbo vermelho que bate na tela; as palavras aparecem uma a uma. */
export const StampElement: React.FC<ElementProps> = ({ g, x, y, scale, t, out, springAt }) => {
  const hit = springAt(g.at, SNAP);
  const s = interpolate(hit, [0, 1], [2.6, 1]);
  const words = (g.text ?? "").split(/\s+/).filter(Boolean);
  const size = useFitSize(words.join(" "), 104, roomAt(x, scale) - 130);
  const id = `ink-${Math.round(g.at * 100)}`;
  return (
    <At x={x} y={y} scale={scale * s} rotate={g.rotate ?? -10} opacity={progress(t, 0, 0.07) * out}>
      <InkFilter id={id} />
      <div
        style={{
          filter: `url(#${id})`,
          padding: "18px 40px",
          border: `9px solid ${PROP_COLORS.stampRed}`,
          outline: `3px solid ${PROP_COLORS.stampRed}`,
          outlineOffset: 8,
          borderRadius: 10,
          display: "flex",
          gap: 26,
          whiteSpace: "nowrap",
          background: "rgba(212,42,30,0.07)",
        }}
      >
        {words.map((w, i) => {
          const k = progress(t, 0.04 + i * 0.16, 0.12 + i * 0.16);
          return (
            <span
              key={i}
              style={{
                fontFamily: FONTS.title,
                fontWeight: 900,
                fontSize: size,
                lineHeight: 1,
                color: PROP_COLORS.stampRed,
                opacity: k,
                transform: `scale(${1.5 - 0.5 * k})`,
                display: "inline-block",
              }}
            >
              {w}
            </span>
          );
        })}
      </div>
    </At>
  );
};

/** Pontas de um balão de grito (determinísticas). */
const burstPath = (w: number, h: number, spikes: number, seed: string) => {
  const pts: string[] = [];
  for (let i = 0; i < spikes * 2; i++) {
    const a = (i / (spikes * 2)) * Math.PI * 2;
    const outer = i % 2 === 0;
    const k = outer ? 1 + random(`${seed}-${i}`) * 0.12 : 0.74 + random(`${seed}-${i}`) * 0.06;
    pts.push(`${(w / 2 + Math.cos(a) * (w / 2) * k * 0.92).toFixed(1)},${(h / 2 + Math.sin(a) * (h / 2) * k * 0.92).toFixed(1)}`);
  }
  return `M${pts.join(" L")} Z`;
};

/** Balão de fala gigante que explode na tela (com linhas de impacto). */
export const BurstElement: React.FC<ElementProps> = ({ g, x, y, scale, t, out, springAt }) => {
  const W = 900;
  const H = 560;
  const p = springAt(g.at, BOUNCE);
  const jitter = 1 + Math.sin(t * 19) * 0.012;
  const rows = lines(g.text);
  const rays = progress(t, 0, 0.45);
  const size = useFitSize(rows, 112, W * 0.68);
  const path = burstPath(W, H, 15, "burst");
  return (
    <At x={x} y={y} scale={scale * p * jitter} rotate={(g.rotate ?? -4) + (1 - p) * -25} opacity={clamp01(p * 3) * out}>
      <div style={{ position: "relative", width: W, height: H }}>
        {/* linhas de impacto */}
        <svg width={W * 1.6} height={H * 1.8} style={{ position: "absolute", left: -W * 0.3, top: -H * 0.4, opacity: 1 - rays }}>
          {new Array(18).fill(0).map((_, i) => {
            const a = (i / 18) * Math.PI * 2;
            const cx = W * 0.8;
            const cy = H * 0.9;
            const r0 = 300 + rays * 160;
            const r1 = r0 + 140;
            return (
              <line
                key={i}
                x1={cx + Math.cos(a) * r0}
                y1={cy + Math.sin(a) * r0 * 0.75}
                x2={cx + Math.cos(a) * r1}
                y2={cy + Math.sin(a) * r1 * 0.75}
                stroke={COLORS.goldPale}
                strokeWidth={10}
                strokeLinecap="round"
              />
            );
          })}
        </svg>
        <svg width={W} height={H} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
          <defs>
            <radialGradient id="burst-fill" cx="50%" cy="45%" r="60%">
              <stop offset="0" stopColor="#fff6d8" />
              <stop offset="0.55" stopColor="#ffc65a" />
              <stop offset="1" stopColor={COLORS.ember} />
            </radialGradient>
          </defs>
          <path d={path} fill={COLORS.blood} transform="translate(14 16)" />
          <path d={path} fill="url(#burst-fill)" stroke="#2a0f05" strokeWidth={10} strokeLinejoin="round" />
        </svg>
        <div
          style={{
            position: "absolute",
            inset: 0,
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
          }}
        >
          {rows.map((r, i) => (
            <div
              key={i}
              style={{
                fontFamily: FONTS.title,
                fontWeight: 900,
                fontSize: size,
                lineHeight: 1.02,
                color: "#2a0f05",
                textShadow: "0 3px 0 rgba(255,240,200,0.6)",
                whiteSpace: "nowrap",
              }}
            >
              {r}
            </div>
          ))}
        </div>
      </div>
    </At>
  );
};

const sealPath = (r: number, bumps: number) => {
  const pts: string[] = [];
  for (let i = 0; i < 72; i++) {
    const a = (i / 72) * Math.PI * 2;
    const k = 1 + Math.sin(a * bumps) * 0.035 + (random(`seal-${i}`) - 0.5) * 0.05;
    pts.push(`${(Math.cos(a) * r * k).toFixed(1)},${(Math.sin(a) * r * k).toFixed(1)}`);
  }
  return `M${pts.join(" L")} Z`;
};

/**
 * Selo de cera "CONFIRMADO" que tenta descer sobre um documento, trava no meio do caminho
 * (tremendo) e some em `times[0]` (padrão: perto do fim).
 */
export const SealElement: React.FC<ElementProps> = ({ g, x, y, scale, t, sceneT, out, life, timeOf, springAt }) => {
  const vanishAt = timeOf(0, g.at + Math.max(1.6, life - 0.6));
  const descend = easeOutCubic(progress(t, 0, 0.7));
  const stuck = t > 0.7 ? Math.max(0, 1 - progress(sceneT, g.at + 0.7, vanishAt)) : 0;
  const shakeX = stuck * Math.sin(t * 55) * 7;
  const shakeY = stuck * Math.sin(t * 43) * 4;
  const vanish = progress(sceneT, vanishAt, vanishAt + 0.35);
  const sealY = -760 + descend * 420; // para na metade do caminho (o documento fica em y + 170)
  const doc = springAt(g.at);
  const R = 150;
  const size = useFitSize(g.text ?? "CONFIRMADO", 30, R * 1.45, { tracking: 1 });
  return (
    <At x={x} y={y} scale={scale} opacity={out}>
      <div style={{ position: "relative", width: 620, height: 700 }}>
        {/* Documento à espera do selo */}
        <div
          style={{
            position: "absolute",
            left: 40,
            top: 300,
            width: 540,
            height: 360,
            borderRadius: 10,
            background: `linear-gradient(180deg, ${COLORS.parchment} 0%, #d9c39a 100%)`,
            boxShadow: "0 18px 40px rgba(0,0,0,0.7), inset 0 0 40px rgba(120,80,30,0.35)",
            opacity: doc,
            transform: `translateY(${(1 - doc) * 60}px) rotate(1.5deg)`,
            padding: "28px 36px",
            boxSizing: "border-box",
          }}
        >
          <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: 40, color: PROP_COLORS.ink, textAlign: "center" }}>{g.sub ?? ""}</div>
          {[0, 1, 2].map((i) => (
            <div key={i} style={{ height: 6, margin: `${i ? 18 : 22}px ${i === 2 ? 120 : 10}px 0 10px`, borderRadius: 3, background: "rgba(42,22,8,0.28)" }} />
          ))}
          <div
            style={{
              position: "absolute",
              left: "50%",
              bottom: 26,
              width: 150,
              height: 150,
              marginLeft: -75,
              borderRadius: "50%",
              border: "5px dashed rgba(163,18,26,0.45)",
              boxSizing: "border-box",
            }}
          />
        </div>
        {/* Selo */}
        <div
          style={{
            position: "absolute",
            left: 310 - R,
            top: 470 - R + sealY,
            width: R * 2,
            height: R * 2,
            transform: `translate(${shakeX}px, ${shakeY}px) scale(${1 - vanish * 0.5}) rotate(${-8 + vanish * 30}deg)`,
            opacity: 1 - vanish,
            filter: `drop-shadow(0 20px 22px rgba(0,0,0,0.7)) blur(${vanish * 6}px)`,
          }}
        >
          <svg width={R * 2} height={R * 2} viewBox={`${-R} ${-R} ${R * 2} ${R * 2}`} style={{ overflow: "visible" }}>
            <defs>
              <radialGradient id="wax-solto" cx="40%" cy="35%" r="70%">
                <stop offset="0" stopColor={PROP_COLORS.waxLight} />
                <stop offset="0.6" stopColor={PROP_COLORS.wax} />
                <stop offset="1" stopColor="#5a070c" />
              </radialGradient>
            </defs>
            <path d={sealPath(R * 0.96, 9)} fill="url(#wax-solto)" />
            <circle r={R * 0.72} fill="none" stroke="rgba(255,200,180,0.55)" strokeWidth={5} />
            <circle r={R * 0.64} fill="none" stroke="rgba(60,0,0,0.5)" strokeWidth={3} />
            <path d="M-46 -32 L-14 0 L48 -62" fill="none" stroke="#ffd9c8" strokeWidth={14} strokeLinecap="round" strokeLinejoin="round" transform="translate(0 -6)" />
            <text y={52} textAnchor="middle" fontFamily={FONTS.title} fontWeight={900} fontSize={size} fill="#ffe3d6" letterSpacing={1}>
              {g.text ?? "CONFIRMADO"}
            </text>
          </svg>
        </div>
        {/* Fumaça ao sumir */}
        {vanish > 0 && vanish < 1
          ? [0, 1, 2, 3, 4].map((i) => {
              const a = (i / 5) * Math.PI * 2;
              const d = 40 + vanish * 120;
              return (
                <div
                  key={i}
                  style={{
                    position: "absolute",
                    left: 310 + Math.cos(a) * d - 60,
                    top: 470 + sealY + Math.sin(a) * d - 60 - vanish * 40,
                    width: 120,
                    height: 120,
                    borderRadius: "50%",
                    background: "radial-gradient(circle, rgba(120,110,100,0.5) 0%, rgba(0,0,0,0) 70%)",
                    opacity: 1 - vanish,
                  }}
                />
              );
            })
          : null}
      </div>
    </At>
  );
};

/** Chama desenhada (gota) que tremula. */
const Flame: React.FC<{ left: number; bottom: number; h: number; t: number; seed: number }> = ({ left, bottom, h, t, seed }) => {
  const f = flicker(t * 1.6, seed);
  const hh = h * (0.75 + f * 0.5);
  const w = h * 0.46;
  return (
    <svg
      width={w}
      height={hh}
      viewBox="0 0 50 100"
      preserveAspectRatio="none"
      style={{ position: "absolute", left: left - w / 2, bottom, transform: `skewX(${Math.sin(t * 5 + seed) * 8}deg)`, mixBlendMode: "screen" }}
    >
      <defs>
        <linearGradient id={`flame-${seed}`} x1="0" y1="1" x2="0" y2="0">
          <stop offset="0" stopColor="#fff1c9" />
          <stop offset="0.35" stopColor="#ffb13b" />
          <stop offset="0.75" stopColor="#ff5a14" stopOpacity={0.85} />
          <stop offset="1" stopColor="#b3141b" stopOpacity={0} />
        </linearGradient>
      </defs>
      <path d="M25 0 C33 28 50 42 46 70 C43 92 32 100 25 100 C18 100 7 92 4 70 C0 42 17 28 25 0 Z" fill={`url(#flame-${seed})`} />
    </svg>
  );
};

/** Palavra pegando fogo (ex.: "FORA"). */
export const FireWordElement: React.FC<ElementProps> = ({ g, x, y, scale, t, out, springAt }) => {
  const p = springAt(g.at, BOUNCE);
  const ignite = progress(t, 0.05, 0.5);
  const text = g.text ?? "";
  const W = Math.max(300, text.length * 175);
  // palavra comprida: tudo (letras e chamas) diminui junto
  const fit = useFitSize(text, 230, roomAt(x, scale) - 60, { tracking: 6 }) / 230;
  return (
    <At x={x} y={y} scale={scale * fit * (0.6 + 0.4 * p)} rotate={g.rotate ?? -3} opacity={clamp01(p * 2) * out}>
      <div style={{ position: "relative", width: W, height: 260, display: "flex", alignItems: "flex-end", justifyContent: "center" }}>
        <div
          style={{
            position: "absolute",
            inset: -60,
            background: "radial-gradient(ellipse at 50% 70%, rgba(255,110,20,0.55) 0%, rgba(0,0,0,0) 65%)",
            opacity: ignite * (0.7 + flicker(t, 2) * 0.4),
          }}
        />
        {new Array(Math.max(4, text.length * 2)).fill(0).map((_, i, arr) => (
          <Flame key={i} left={(W * (i + 0.5)) / arr.length} bottom={90} h={(150 + random(`fw-${i}`) * 110) * ignite} t={t} seed={i * 1.7} />
        ))}
        <div
          style={{
            position: "relative",
            fontFamily: FONTS.title,
            fontWeight: 900,
            fontSize: 230,
            lineHeight: 1,
            letterSpacing: 6,
            padding: "0.14em 0.04em 0",
            whiteSpace: "nowrap",
            backgroundImage: GRADIENTS.fireText,
            WebkitBackgroundClip: "text",
            backgroundClip: "text",
            color: "transparent",
            filter: `drop-shadow(0 6px 0 rgba(0,0,0,0.9)) drop-shadow(0 0 ${20 + ignite * 30}px rgba(255,90,20,0.85))`,
          }}
        >
          {text}
        </div>
      </div>
    </At>
  );
};
