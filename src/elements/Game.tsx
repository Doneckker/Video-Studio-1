import { interpolate, random } from "remotion";
import { COLORS, FONTS, GAME_COLORS, GRADIENTS, MOTION, PROP_COLORS, TEXT_SHADOW, TYPE } from "../config/theme";
import { norm } from "../lib/text";
import { useFitSize } from "../lib/use-fit-size";
import type { ElementProps } from "./core";
import { At, BOUNCE, clamp01, lines, progress } from "./core";

/** Selo pequeno "Ilustração" para objetos desenhados que representam algo real. */
export const IllustrationTag: React.FC<{ style?: React.CSSProperties }> = ({ style }) => (
  <div
    style={{
      position: "absolute",
      padding: "3px 10px",
      borderRadius: 6,
      background: "rgba(0,0,0,0.65)",
      border: `1px solid ${COLORS.gold}`,
      color: COLORS.goldPale,
      fontFamily: FONTS.body,
      fontWeight: 800,
      fontSize: TYPE.credit,
      letterSpacing: 1.5,
      textTransform: "uppercase",
      whiteSpace: "nowrap",
      ...style,
    }}
  >
    Ilustração
  </div>
);

/** Ônibus voador do jogo (desenho simples nas cores do jogo), cruzando a tela da direita para a esquerda. */
export const BusElement: React.FC<ElementProps> = ({ g, y, scale, t, life, out }) => {
  const from = g.variant === "esquerda" ? -320 : 1000;
  const to = g.variant === "esquerda" ? 1400 : -320;
  const k = t / Math.max(0.5, life);
  const x = interpolate(k, [0, 1], [from, to]);
  const bob = Math.sin(t * 2.6) * 10;
  const tilt = Math.sin(t * 1.9) * 3;
  return (
    <At x={x} y={y + bob} scale={scale} rotate={tilt} opacity={out}>
      <svg width={360} height={400} viewBox="0 0 360 400" style={{ overflow: "visible", filter: "drop-shadow(0 14px 18px rgba(0,0,0,0.6))" }}>
        <defs>
          <linearGradient id="bus-balloon" x1="0" x2="1">
            <stop offset="0" stopColor={GAME_COLORS.fortnite.purpleDeep} />
            <stop offset="0.5" stopColor={GAME_COLORS.fortnite.blue} />
            <stop offset="1" stopColor={GAME_COLORS.fortnite.purpleDeep} />
          </linearGradient>
          <linearGradient id="bus-body" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={GAME_COLORS.fortnite.blueLight} />
            <stop offset="0.35" stopColor={GAME_COLORS.fortnite.blue} />
            <stop offset="1" stopColor="#1b3f9a" />
          </linearGradient>
        </defs>
        {/* linhas de vento */}
        {[0, 1, 2].map((i) => (
          <line
            key={i}
            x1={300 + i * 10}
            y1={250 + i * 28}
            x2={380 + i * 30 + Math.sin(t * 9 + i) * 12}
            y2={250 + i * 28}
            stroke="rgba(255,255,255,0.35)"
            strokeWidth={5}
            strokeLinecap="round"
          />
        ))}
        {/* balão */}
        <ellipse cx={180} cy={110} rx={120} ry={108} fill="url(#bus-balloon)" />
        {[-70, -24, 24, 70].map((dx) => (
          <path key={dx} d={`M${180 + dx * 0.2} 4 Q${180 + dx * 1.55} 110 ${180 + dx * 0.55} 212`} stroke={GAME_COLORS.fortnite.purple} strokeWidth={10} fill="none" />
        ))}
        <ellipse cx={140} cy={70} rx={34} ry={22} fill="rgba(255,255,255,0.35)" />
        {/* cordas */}
        {[100, 150, 210, 260].map((bx, i) => (
          <line key={i} x1={150 + i * 20} y1={208} x2={bx} y2={268} stroke="#2a1a3a" strokeWidth={4} />
        ))}
        {/* ônibus */}
        <rect x={50} y={262} width={270} height={98} rx={20} fill="url(#bus-body)" stroke="#0e2257" strokeWidth={6} />
        {[0, 1, 2, 3].map((i) => (
          <rect key={i} x={76 + i * 52} y={278} width={40} height={34} rx={6} fill="#14204a" stroke={GAME_COLORS.fortnite.blueLight} strokeWidth={3} />
        ))}
        <rect x={286} y={278} width={24} height={46} rx={6} fill="#14204a" />
        <rect x={50} y={330} width={270} height={10} fill="rgba(255,255,255,0.25)" />
        <circle cx={100} cy={362} r={20} fill="#151018" stroke="#3a3a4a" strokeWidth={5} />
        <circle cx={270} cy={362} r={20} fill="#151018" stroke="#3a3a4a" strokeWidth={5} />
      </svg>
    </At>
  );
};

/** Fogos de artifício: partículas que se abrem e caem (cores do jogo + dourado). */
const Firework: React.FC<{ cx: number; cy: number; t: number; seed: number }> = ({ cx, cy, t, seed }) => {
  if (t < 0 || t > 1.3) return null;
  const colors = [COLORS.goldPale, GAME_COLORS.fortnite.purple, GAME_COLORS.fortnite.blueLight, GAME_COLORS.fortnite.pink];
  const k = Math.min(1, t / 0.55);
  const ease = 1 - (1 - k) ** 3;
  return (
    <>
      {new Array(22).fill(0).map((_, i) => {
        const a = (i / 22) * Math.PI * 2 + seed;
        const r = (110 + random(`fwk-${seed}-${i}`) * 70) * ease;
        const px = cx + Math.cos(a) * r;
        const py = cy + Math.sin(a) * r + t * t * 60;
        const c = colors[(i + Math.round(seed)) % colors.length];
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: px - 5,
              top: py - 5,
              width: 10,
              height: 10,
              borderRadius: "50%",
              background: c,
              boxShadow: `0 0 14px ${c}, 0 0 4px #fff`,
              opacity: 1 - Math.max(0, (t - 0.6) / 0.7),
            }}
          />
        );
      })}
    </>
  );
};

/** Nome do jogo com fogos (letreiro próprio nas cores do jogo, sem usar a logo oficial). */
export const GameTitleElement: React.FC<ElementProps> = ({ g, x, y, scale, t, out, springAt }) => {
  const p = springAt(g.at, BOUNCE);
  const sub = springAt(g.at + 0.35);
  const extra = springAt(g.at + 0.6);
  const glow = 0.6 + Math.sin(t * 4) * 0.2;
  const size = useFitSize((g.text ?? "").split(/\s+/), 150, 860, { tracking: 4 });
  const subSize = useFitSize(g.sub ?? "", 54, 780, { tracking: 3 });
  return (
    <At x={x} y={y} scale={scale} opacity={out}>
      <div style={{ position: "relative", width: 900, height: 520, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
        <Firework cx={170} cy={110} t={t - 0.1} seed={0.3} />
        <Firework cx={740} cy={90} t={t - 0.45} seed={1.4} />
        <Firework cx={460} cy={10} t={t - 0.8} seed={2.2} />
        <Firework cx={120} cy={380} t={t - 1.2} seed={3.1} />
        <Firework cx={800} cy={360} t={t - 1.5} seed={4.6} />
        <div
          style={{
            fontFamily: FONTS.title,
            fontWeight: 900,
            fontSize: size,
            textAlign: "center",
            lineHeight: 1,
            letterSpacing: 4,
            backgroundImage: `linear-gradient(180deg, #ffffff 0%, ${GAME_COLORS.fortnite.blueLight} 30%, ${GAME_COLORS.fortnite.blue} 62%, ${GAME_COLORS.fortnite.purple} 100%)`,
            WebkitBackgroundClip: "text",
            backgroundClip: "text",
            color: "transparent",
            filter: `drop-shadow(0 5px 0 ${GAME_COLORS.fortnite.purpleDeep}) drop-shadow(0 10px 0 #120a2a) drop-shadow(0 0 ${30 * glow}px rgba(122,60,255,0.8))`,
            transform: `scale(${0.4 + 0.6 * p})`,
            opacity: clamp01(p * 2),
          }}
        >
          {g.text}
        </div>
        {g.sub ? (
          <div style={{ marginTop: 28, padding: 4, borderRadius: 14, background: GRADIENTS.ironBorder, opacity: sub, transform: `translateY(${(1 - sub) * 40}px)` }}>
            <div
              style={{
                padding: "12px 40px",
                borderRadius: 11,
                background: `linear-gradient(180deg, ${COLORS.blood} 0%, #6e0b0f 100%)`,
                fontFamily: FONTS.title,
                fontWeight: 900,
                fontSize: subSize,
                color: COLORS.goldPale,
                letterSpacing: 3,
                textShadow: TEXT_SHADOW.strong,
                whiteSpace: "nowrap",
              }}
            >
              {g.sub}
            </div>
          </div>
        ) : null}
        {g.value ? (
          <div
            style={{
              marginTop: 18,
              fontFamily: FONTS.title,
              fontWeight: 800,
              fontSize: 46,
              color: COLORS.gold,
              letterSpacing: 3,
              textShadow: TEXT_SHADOW.strong,
              opacity: extra,
              transform: `translateY(${(1 - extra) * 30}px)`,
              whiteSpace: "nowrap",
            }}
          >
            {g.value}
          </div>
        ) : null}
      </div>
    </At>
  );
};

const AVATAR = [GAME_COLORS.fortnite.purple, COLORS.ember, GAME_COLORS.fortnite.blue, COLORS.crimson, GAME_COLORS.fortnite.pink, COLORS.gold];

/** Celular com prints sendo postados em sequência (posts em `items`, momentos em `times`). */
export const PhoneElement: React.FC<ElementProps> = ({ g, x, y, scale, sceneT, out, springAt, timeOf }) => {
  const enter = springAt(g.at, MOTION.springSoft);
  const items = g.items ?? [];
  const when = items.map((_, i) => timeOf(i, g.at + 0.35 + i * 0.55));
  const CARD = 168;
  return (
    <At x={x} y={y + (1 - enter) * 900} scale={scale} rotate={-5 + (1 - enter) * 10} opacity={out}>
      <div style={{ position: "relative", width: 420, height: 780, borderRadius: 58, padding: 9, boxSizing: "border-box", background: GRADIENTS.ironBorder, boxShadow: "0 30px 60px rgba(0,0,0,0.75), 0 0 40px rgba(255,110,30,0.3)" }}>
        <div style={{ position: "relative", width: "100%", height: "100%", borderRadius: 50, background: "#120c09", overflow: "hidden", boxShadow: "inset 0 0 40px rgba(0,0,0,0.8)" }}>
          <div style={{ position: "absolute", top: 14, left: "50%", width: 110, height: 26, marginLeft: -55, borderRadius: 14, background: "#000" }} />
          <div
            style={{
              position: "absolute",
              top: 56,
              left: 0,
              right: 0,
              textAlign: "center",
              fontFamily: FONTS.body,
              fontWeight: 900,
              fontSize: 32,
              color: GAME_COLORS.fortnite.blueLight,
              letterSpacing: 1,
            }}
          >
            {g.text ?? "#Fortnite"}
          </div>
          <div style={{ position: "absolute", top: 104, left: 24, right: 24, height: 2, background: "rgba(255,255,255,0.12)" }} />
          {items.map((text, i) => {
            if (sceneT < when[i]) return null;
            const k = springAt(when[i], BOUNCE);
            // posts mais novos entram no topo e empurram os anteriores para baixo
            let push = 0;
            for (let j = i + 1; j < items.length; j++) if (sceneT >= when[j]) push += springAt(when[j]) * CARD;
            return (
              <div
                key={i}
                style={{
                  position: "absolute",
                  left: 18,
                  right: 18,
                  top: 120 + push,
                  height: CARD - 14,
                  borderRadius: 18,
                  background: "linear-gradient(180deg, #2a1c14 0%, #1c130e 100%)",
                  border: "1px solid rgba(242,184,75,0.25)",
                  display: "flex",
                  gap: 14,
                  padding: 14,
                  boxSizing: "border-box",
                  opacity: clamp01(k * 2),
                  transform: `scale(${0.8 + 0.2 * k}) translateY(${(1 - k) * -30}px)`,
                }}
              >
                <div style={{ width: 54, height: 54, borderRadius: "50%", flexShrink: 0, background: `radial-gradient(circle at 35% 35%, #fff 0%, ${AVATAR[i % AVATAR.length]} 45%, #000 120%)` }} />
                <div style={{ flex: 1, minWidth: 0 }}>
                  <div style={{ fontFamily: FONTS.body, fontWeight: 700, fontSize: 22, color: COLORS.textMuted }}>@jogador_{(i * 37 + 12) % 97}</div>
                  <div style={{ fontFamily: FONTS.body, fontWeight: 800, fontSize: 33, lineHeight: 1.05, color: COLORS.text }}>{text}</div>
                </div>
                <div
                  style={{
                    width: 92,
                    height: 92,
                    flexShrink: 0,
                    borderRadius: 12,
                    background: `linear-gradient(135deg, ${GAME_COLORS.fortnite.purpleDeep}, ${GAME_COLORS.fortnite.blue})`,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    fontFamily: FONTS.title,
                    fontWeight: 900,
                    fontSize: 54,
                    color: COLORS.crimson,
                    textShadow: "0 0 8px #fff",
                  }}
                >
                  ?
                </div>
              </div>
            );
          })}
        </div>
        <IllustrationTag style={{ right: 30, top: -38 }} />
      </div>
    </At>
  );
};

/** Ícones simples dos itens inspecionados pela lupa (skin, placa, menu). */
const ItemIcon: React.FC<{ label: string }> = ({ label }) => {
  const k = norm(label);
  if (k.includes("skin")) {
    return (
      <svg width={170} height={190} viewBox="0 0 170 190">
        <defs>
          <linearGradient id="skin-g" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={GAME_COLORS.fortnite.blueLight} />
            <stop offset="1" stopColor={GAME_COLORS.fortnite.purple} />
          </linearGradient>
        </defs>
        <circle cx={85} cy={62} r={42} fill="url(#skin-g)" />
        <path d="M15 190 Q18 112 85 108 Q152 112 155 190 Z" fill="url(#skin-g)" />
        <path d="M60 58 Q85 44 110 58" stroke="rgba(0,0,0,0.35)" strokeWidth={5} fill="none" />
      </svg>
    );
  }
  if (k.includes("placa")) {
    return (
      <svg width={190} height={180} viewBox="0 0 190 180">
        <rect x={52} y={92} width={14} height={86} fill={PROP_COLORS.woodDark} />
        <rect x={124} y={92} width={14} height={86} fill={PROP_COLORS.woodDark} />
        <rect x={10} y={20} width={170} height={92} rx={10} fill={PROP_COLORS.wood} stroke={PROP_COLORS.woodEdge} strokeWidth={6} />
        <rect x={34} y={48} width={122} height={10} rx={5} fill={PROP_COLORS.ink} opacity={0.7} />
        <rect x={50} y={72} width={90} height={10} rx={5} fill={PROP_COLORS.ink} opacity={0.7} />
      </svg>
    );
  }
  if (k.includes("menu")) {
    return (
      <svg width={180} height={180} viewBox="0 0 180 180">
        <rect x={8} y={8} width={164} height={164} rx={16} fill="#1a1230" stroke={GAME_COLORS.fortnite.blue} strokeWidth={5} />
        {[0, 1, 2].map((i) => (
          <rect key={i} x={30} y={36 + i * 44} width={120} height={30} rx={8} fill={i === 0 ? GAME_COLORS.fortnite.pink : GAME_COLORS.fortnite.blue} opacity={0.9} />
        ))}
      </svg>
    );
  }
  return <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: 120, color: COLORS.gold }}>?</div>;
};

/**
 * Lupa que passa por cartões (`items`), um por vez nos instantes `times[i]`; cada cartão
 * ganha um "?" vermelho. `times[n]` (opcional) acende todos juntos.
 */
export const MagnifierElement: React.FC<ElementProps> = ({ g, x, y, scale, sceneT, t, out, springAt, timeOf }) => {
  const items = g.items ?? [];
  const n = items.length;
  const GAP = 300;
  const nameSize = useFitSize(items.map((label) => `${(lines(label)[0] ?? "").replace(/\?+$/, "")}?`), 50, GAP - 20);
  const when = items.map((_, i) => timeOf(i, g.at + 0.4 + i * 1.5));
  const allAt = timeOf(n, Infinity);
  const cardX = (i: number) => (i - (n - 1) / 2) * GAP;
  // posição da lupa: entra pela direita e vai de cartão em cartão
  let lensX = 620;
  let lensY = -40;
  for (let i = 0; i < n; i++) {
    const k = springAt(when[i] - 0.25, MOTION.springSoft);
    const fromX = i === 0 ? 620 : cardX(i - 1);
    const fromY = i === 0 ? -40 : 0;
    if (sceneT >= when[i] - 0.25) {
      lensX = fromX + (cardX(i) - fromX) * k;
      lensY = fromY + (0 - fromY) * k;
    }
  }
  const allK = sceneT >= allAt ? springAt(allAt) : 0;
  const lensOut = 1 - progress(sceneT, allAt, allAt + 0.4);
  const pulse = allK > 0 ? 0.5 + 0.5 * Math.sin((sceneT - allAt) * 9) : 0;
  return (
    <At x={x} y={y} scale={scale} opacity={out}>
      <div style={{ position: "relative", width: GAP * n, height: 480 }}>
        {items.map((label, i) => {
          const c = springAt(g.at + i * 0.12);
          const inspected = sceneT >= when[i] + 0.3;
          const q = inspected ? springAt(when[i] + 0.3, BOUNCE) : 0;
          const red = Math.max(q > 0 ? 0.6 : 0, allK * (0.6 + pulse * 0.4));
          const [name] = lines(label);
          return (
            <div
              key={i}
              style={{
                position: "absolute",
                left: GAP * n * 0.5 + cardX(i) - 130,
                top: 0,
                width: 260,
                opacity: c,
                transform: `translateY(${(1 - c) * 80}px) rotate(${(i - 1) * 2}deg)`,
              }}
            >
              <div
                style={{
                  position: "relative",
                  height: 290,
                  borderRadius: 20,
                  padding: 5,
                  background: GRADIENTS.ironBorder,
                  boxShadow: `0 18px 40px rgba(0,0,0,0.7), 0 0 ${30 * red}px rgba(212,42,30,${red})`,
                }}
              >
                <div
                  style={{
                    width: "100%",
                    height: "100%",
                    borderRadius: 16,
                    background: GRADIENTS.ironPanel,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    boxShadow: `inset 0 0 0 ${red > 0 ? 4 : 0}px rgba(212,42,30,${red})`,
                  }}
                >
                  <ItemIcon label={name} />
                </div>
                {q > 0 ? (
                  <div
                    style={{
                      position: "absolute",
                      right: -26,
                      top: -30,
                      width: 92,
                      height: 92,
                      borderRadius: "50%",
                      background: `radial-gradient(circle at 35% 30%, ${COLORS.crimson}, ${COLORS.blood})`,
                      border: `4px solid ${COLORS.goldPale}`,
                      display: "flex",
                      alignItems: "center",
                      justifyContent: "center",
                      fontFamily: FONTS.title,
                      fontWeight: 900,
                      fontSize: 70,
                      color: "#fff",
                      transform: `scale(${q}) rotate(${(1 - q) * -40 + 8}deg)`,
                      boxShadow: "0 6px 16px rgba(0,0,0,0.6)",
                    }}
                  >
                    ?
                  </div>
                ) : null}
              </div>
              <div
                style={{
                  marginTop: 22,
                  textAlign: "center",
                  fontFamily: FONTS.title,
                  fontWeight: 900,
                  fontSize: nameSize,
                  color: COLORS.text,
                  textShadow: TEXT_SHADOW.strong,
                  whiteSpace: "nowrap",
                }}
              >
                {name.replace(/\?+$/, "")}
                <span style={{ color: inspected ? COLORS.crimson : COLORS.gold }}>?</span>
              </div>
            </div>
          );
        })}
        {/* Lupa */}
        <div
          style={{
            position: "absolute",
            left: GAP * n * 0.5 + lensX - 120,
            top: 145 + lensY - 120 + Math.sin(t * 4) * 6,
            width: 240,
            height: 240,
            opacity: lensOut,
            transform: `scale(${1 + (1 - lensOut) * 0.3})`,
            filter: "drop-shadow(0 16px 20px rgba(0,0,0,0.6))",
          }}
        >
          <svg width={420} height={420} viewBox="0 0 420 420" style={{ position: "absolute", left: -20, top: -20, overflow: "visible" }}>
            <defs>
              <linearGradient id="lens-ring" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0" stopColor="#fff1c9" />
                <stop offset="0.4" stopColor={COLORS.gold} />
                <stop offset="1" stopColor="#7a4a24" />
              </linearGradient>
              <radialGradient id="lens-glass" cx="40%" cy="35%" r="70%">
                <stop offset="0" stopColor="rgba(255,255,255,0.35)" />
                <stop offset="0.5" stopColor={PROP_COLORS.glass} />
                <stop offset="1" stopColor="rgba(120,180,255,0.12)" />
              </radialGradient>
            </defs>
            <rect x={225} y={226} width={46} height={170} rx={18} fill={PROP_COLORS.wood} stroke={PROP_COLORS.woodEdge} strokeWidth={5} transform="rotate(-45 248 311)" />
            <circle cx={140} cy={140} r={112} fill="url(#lens-glass)" stroke="url(#lens-ring)" strokeWidth={20} />
            <path d="M80 92 Q104 66 140 62" stroke="rgba(255,255,255,0.7)" strokeWidth={10} strokeLinecap="round" fill="none" />
          </svg>
        </div>
      </div>
    </At>
  );
};
