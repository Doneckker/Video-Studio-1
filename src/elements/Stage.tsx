import { interpolate } from "remotion";
import { COLORS, FONTS, GRADIENTS, MOTION, PROP_COLORS, TEXT_SHADOW } from "../config/theme";
import { flicker } from "../lib/motion";
import { useFitSize } from "../lib/use-fit-size";
import type { ElementProps } from "./core";
import { At, BOUNCE, clamp01, easeOutCubic, lines, progress } from "./core";

/** Microfone dourado no centro do palco, com canhão de luz e ondas de voz. */
export const MicElement: React.FC<ElementProps> = ({ g, x, y, scale, t, out, springAt }) => {
  const light = progress(t, 0, 0.35) * (0.85 + flicker(t, 4) * 0.2);
  const rise = springAt(g.at + 0.1, MOTION.springSoft);
  return (
    <At x={x} y={y} scale={scale} opacity={out}>
      <div style={{ position: "relative", width: 600, height: 720 }}>
        {/* canhão de luz */}
        <div
          style={{
            position: "absolute",
            left: 0,
            top: -260,
            width: 600,
            height: 980,
            clipPath: "polygon(40% 0, 60% 0, 100% 100%, 0 100%)",
            background: "linear-gradient(180deg, rgba(255,236,190,0.55) 0%, rgba(255,190,90,0.18) 60%, rgba(255,160,60,0) 100%)",
            mixBlendMode: "screen",
            opacity: light,
          }}
        />
        <div
          style={{
            position: "absolute",
            left: 60,
            top: 640,
            width: 480,
            height: 90,
            borderRadius: "50%",
            background: "radial-gradient(ellipse, rgba(255,210,130,0.5) 0%, rgba(0,0,0,0) 70%)",
            opacity: light,
          }}
        />
        {/* ondas de voz */}
        {[0, 1, 2].map((i) => {
          const k = ((t * 0.9 + i / 3) % 1) * progress(t, 0.4, 0.8);
          return (
            <div
              key={i}
              style={{
                position: "absolute",
                left: 300 - 90 - k * 150,
                top: 170 - 90 - k * 150,
                width: 180 + k * 300,
                height: 180 + k * 300,
                borderRadius: "50%",
                border: `4px solid rgba(242,184,75,${0.6 * (1 - k)})`,
              }}
            />
          );
        })}
        <svg
          width={600}
          height={720}
          viewBox="0 0 600 720"
          style={{ position: "absolute", left: 0, top: 0, transform: `translateY(${(1 - rise) * 260}px)`, opacity: clamp01(rise * 2), overflow: "visible" }}
        >
          <defs>
            <linearGradient id="mic-gold" x1="0" x2="1">
              <stop offset="0" stopColor="#7a4a1c" />
              <stop offset="0.35" stopColor="#ffd98a" />
              <stop offset="0.55" stopColor={COLORS.gold} />
              <stop offset="1" stopColor="#6b3a14" />
            </linearGradient>
            <linearGradient id="mic-grille" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#3a2a1a" />
              <stop offset="1" stopColor="#140d09" />
            </linearGradient>
          </defs>
          <rect x={286} y={300} width={28} height={330} fill="url(#mic-gold)" />
          <ellipse cx={300} cy={650} rx={130} ry={30} fill="url(#mic-gold)" />
          <ellipse cx={300} cy={640} rx={110} ry={22} fill="#ffd98a" opacity={0.5} />
          <rect x={250} y={262} width={100} height={46} rx={12} fill="url(#mic-gold)" />
          <rect x={222} y={70} width={156} height={210} rx={78} fill="url(#mic-gold)" />
          <rect x={238} y={86} width={124} height={178} rx={62} fill="url(#mic-grille)" />
          {new Array(7).fill(0).map((_, i) => (
            <line key={`h${i}`} x1={242} y1={108 + i * 24} x2={358} y2={108 + i * 24} stroke="rgba(242,184,75,0.55)" strokeWidth={4} />
          ))}
          {[270, 300, 330].map((lx) => (
            <line key={lx} x1={lx} y1={90} x2={lx} y2={262} stroke="rgba(242,184,75,0.35)" strokeWidth={3} />
          ))}
          <rect x={222} y={168} width={156} height={18} fill="url(#mic-gold)" />
          <path d="M250 110 Q262 90 285 86" stroke="rgba(255,255,255,0.6)" strokeWidth={8} strokeLinecap="round" fill="none" />
        </svg>
      </div>
    </At>
  );
};

/** Ficha de pôquer desenhada (borda listrada, texto no centro). */
const Chip: React.FC<{ text?: string; size?: number }> = ({ text, size = 230 }) => {
  const R = size / 2;
  const textSize = useFitSize(text ?? "", size * 0.19, size * 0.62);
  return (
    <svg width={size} height={size * 0.78 + 22} viewBox={`0 0 ${size} ${size * 0.78 + 22}`} style={{ overflow: "visible" }}>
      <g transform={`translate(${R} ${R * 0.78}) scale(1 0.78)`}>
        <circle cy={28} r={R} fill="#5a070c" />
        <circle r={R} fill={COLORS.blood} stroke="#2a0505" strokeWidth={4} />
        {new Array(8).fill(0).map((_, i) => {
          const a = (i / 8) * Math.PI * 2;
          return (
            <rect
              key={i}
              x={-14}
              y={-R + 2}
              width={28}
              height={R * 0.26}
              fill={COLORS.goldPale}
              transform={`rotate(${(a * 180) / Math.PI})`}
            />
          );
        })}
        <circle r={R * 0.68} fill="#2a0a0a" stroke={COLORS.gold} strokeWidth={7} />
        <circle r={R * 0.58} fill="none" stroke="rgba(242,184,75,0.45)" strokeWidth={3} strokeDasharray="10 8" />
      </g>
      {text ? (
        <text
          x={R}
          y={R * 0.78 + 14}
          textAnchor="middle"
          fontFamily={FONTS.title}
          fontWeight={900}
          fontSize={textSize}
          fill={COLORS.goldPale}
          style={{ paintOrder: "stroke" }}
          stroke="#2a0505"
          strokeWidth={4}
        >
          {text}
        </text>
      ) : null}
    </svg>
  );
};

/** Mesa de aposta: a ficha (`text`) é empurrada para o meio em `times[0]`. */
export const ChipElement: React.FC<ElementProps> = ({ g, x, y, scale, sceneT, t, out, springAt, timeOf }) => {
  const table = springAt(g.at, MOTION.springSoft);
  const pushAt = timeOf(0, g.at + 0.6);
  const slide = sceneT >= pushAt ? springAt(pushAt, { damping: 16, stiffness: 140, mass: 0.9 }) : 0;
  const chipX = interpolate(slide, [0, 1], [640, 0]);
  const spin = (1 - clamp01(slide)) * 300;
  const landed = progress(sceneT, pushAt + 0.35, pushAt + 0.7);
  const glow = landed * (0.6 + Math.sin(t * 5) * 0.25);
  return (
    <At x={x} y={y} scale={scale} opacity={out}>
      <div style={{ position: "relative", width: 1000, height: 360 }}>
        {/* tampo da mesa em perspectiva */}
        <div
          style={{
            position: "absolute",
            left: 0,
            top: 90,
            width: 1000,
            height: 260,
            clipPath: "polygon(14% 0, 86% 0, 100% 100%, 0 100%)",
            background: `${GRADIENTS.ironBorder}`,
            opacity: table,
            transform: `translateY(${(1 - table) * 120}px)`,
          }}
        >
          <div
            style={{
              position: "absolute",
              inset: 12,
              clipPath: "polygon(14% 0, 86% 0, 100% 100%, 0 100%)",
              background: "radial-gradient(ellipse at 50% 30%, #6e1418 0%, #3a0a0c 70%, #200506 100%)",
            }}
          />
        </div>
        {/* luz sobre a ficha */}
        <div
          style={{
            position: "absolute",
            left: 500 - 220,
            top: 60,
            width: 440,
            height: 300,
            borderRadius: "50%",
            background: "radial-gradient(ellipse, rgba(255,200,90,0.55) 0%, rgba(0,0,0,0) 70%)",
            opacity: glow,
            mixBlendMode: "screen",
          }}
        />
        {/* ficha empurrada */}
        {sceneT >= pushAt - 0.05 ? (
          <div
            style={{
              position: "absolute",
              left: 500 - 115 + chipX,
              top: 80,
              transform: `rotate(${spin * 0.08}deg)`,
              filter: "drop-shadow(0 18px 14px rgba(0,0,0,0.7))",
            }}
          >
            <Chip text={g.text ?? "ALL-IN"} />
          </div>
        ) : null}
      </div>
    </At>
  );
};

/** Balão de pensamento em nuvem, com bolinhas que levam até ele. */
export const ThoughtElement: React.FC<ElementProps> = ({ g, x, y, scale, t, out, springAt }) => {
  const dots = [0, 1, 2].map((i) => springAt(g.at + i * 0.12, BOUNCE));
  const cloud = springAt(g.at + 0.36, BOUNCE);
  const float = Math.sin(t * 1.6) * 8;
  const rows = lines(g.text);
  const W = 600;
  const H = 300;
  const size = useFitSize(rows, 50, W * 0.8);
  const bumps = 13;
  const circles = new Array(bumps).fill(0).map((_, i) => {
    const a = (i / bumps) * Math.PI * 2;
    return { cx: W / 2 + Math.cos(a) * W * 0.4, cy: H / 2 + Math.sin(a) * H * 0.36, r: 62 + ((i * 37) % 3) * 12 };
  });
  return (
    <At x={x} y={y + float} scale={scale} opacity={out}>
      <div style={{ position: "relative", width: W, height: H + 200 }}>
        {[
          { cx: 40, cy: H + 170, r: 16 },
          { cx: 88, cy: H + 112, r: 26 },
          { cx: 150, cy: H + 50, r: 38 },
        ]
          .map((d) => (g.variant === "direita" ? { ...d, cx: W - d.cx } : d))
          .map((d, i) => (
          <div
            key={i}
            style={{
              position: "absolute",
              left: d.cx - d.r,
              top: d.cy - d.r,
              width: d.r * 2,
              height: d.r * 2,
              borderRadius: "50%",
              background: COLORS.parchment,
              border: `5px solid ${PROP_COLORS.woodEdge}`,
              boxSizing: "border-box",
              transform: `scale(${dots[i]})`,
            }}
          />
        ))}
        <div style={{ position: "absolute", left: 0, top: 0, width: W, height: H, transform: `scale(${cloud})`, opacity: clamp01(cloud * 2) }}>
          <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", overflow: "visible", filter: "drop-shadow(0 14px 20px rgba(0,0,0,0.6))" }}>
            {circles.map((c, i) => (
              <circle key={`o${i}`} cx={c.cx} cy={c.cy} r={c.r + 5} fill={PROP_COLORS.woodEdge} />
            ))}
            <ellipse cx={W / 2} cy={H / 2} rx={W * 0.42} ry={H * 0.4} fill={PROP_COLORS.woodEdge} />
            {circles.map((c, i) => (
              <circle key={`i${i}`} cx={c.cx} cy={c.cy} r={c.r} fill={COLORS.parchment} />
            ))}
            <ellipse cx={W / 2} cy={H / 2} rx={W * 0.42} ry={H * 0.4} fill={COLORS.parchment} />
          </svg>
          <div style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
            {rows.map((r, i) => (
              <div key={i} style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: size, lineHeight: 1.1, color: PROP_COLORS.ink, textAlign: "center", whiteSpace: "nowrap" }}>
                {r}
              </div>
            ))}
          </div>
        </div>
      </div>
    </At>
  );
};

/**
 * Calendário de folhas: vira de `value − 4` até o dia `value`, chegando nele em `times[0]`.
 * `text` = mês, `sub` = ano.
 */
export const CalendarElement: React.FC<ElementProps> = ({ g, x, y, scale, sceneT, out, springAt, timeOf }) => {
  const target = parseInt(g.value ?? "1", 10) || 1;
  const first = Math.max(1, target - 4);
  const flips = target - first;
  const arrive = timeOf(0, g.at + 0.8);
  const enter = springAt(g.at, BOUNCE);
  const span = Math.max(0.2, arrive - g.at - 0.15);
  const step = flips ? span / flips : 1;
  const done = Math.min(flips, Math.max(0, Math.floor((sceneT - g.at - 0.15) / step)));
  const flipK = done < flips ? clamp01(((sceneT - g.at - 0.15) % step) / step) : 1;
  const day = first + done;
  const landed = sceneT >= arrive ? springAt(arrive, BOUNCE) : 0;
  const Page: React.FC<{ n: number }> = ({ n }) => (
    <div
      style={{
        position: "absolute",
        inset: 0,
        borderRadius: "0 0 18px 18px",
        background: `linear-gradient(180deg, ${COLORS.parchment} 0%, #dcc79f 100%)`,
        boxShadow: "inset 0 0 40px rgba(120,80,30,0.35)",
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
      }}
    >
      <div style={{ fontFamily: FONTS.title, fontWeight: 900, fontSize: 250, lineHeight: 0.95, color: PROP_COLORS.ink }}>{n}</div>
      {g.sub ? <div style={{ fontFamily: FONTS.title, fontWeight: 800, fontSize: 38, color: "rgba(42,22,8,0.6)", letterSpacing: 6 }}>{g.sub}</div> : null}
    </div>
  );
  return (
    <At x={x} y={y + (1 - enter) * -200} scale={scale * (1 + landed * 0.06 - (sceneT >= arrive ? 0.06 : 0))} rotate={-3} opacity={clamp01(enter * 2) * out}>
      <div style={{ position: "relative", width: 440, height: 520, filter: "drop-shadow(0 24px 30px rgba(0,0,0,0.7))" }}>
        <div
          style={{
            position: "absolute",
            left: 0,
            top: 30,
            width: 440,
            height: 110,
            borderRadius: "18px 18px 0 0",
            background: `linear-gradient(180deg, ${COLORS.crimson} 0%, ${COLORS.blood} 100%)`,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            fontFamily: FONTS.title,
            fontWeight: 900,
            fontSize: 54,
            color: COLORS.goldPale,
            letterSpacing: 4,
            textShadow: TEXT_SHADOW.strong,
          }}
        >
          {g.text}
        </div>
        <div style={{ position: "absolute", left: 0, top: 140, width: 440, height: 380, perspective: 900 }}>
          <Page n={day + (done < flips ? 1 : 0)} />
          {done < flips ? (
            <div style={{ position: "absolute", inset: 0, transformOrigin: "50% 0", transform: `rotateX(${easeOutCubic(flipK) * 110}deg)`, opacity: 1 - progress(flipK, 0.6, 1) }}>
              <Page n={day} />
            </div>
          ) : null}
          {landed > 0 ? (
            <div
              style={{
                position: "absolute",
                inset: -6,
                borderRadius: "0 0 22px 22px",
                boxShadow: `0 0 ${40 * landed}px rgba(255,170,60,0.9)`,
                border: `5px solid rgba(242,184,75,${landed})`,
              }}
            />
          ) : null}
        </div>
        {[110, 330].map((rx) => (
          <div
            key={rx}
            style={{
              position: "absolute",
              left: rx - 16,
              top: 0,
              width: 32,
              height: 72,
              borderRadius: 16,
              background: GRADIENTS.ironBorder,
              boxShadow: "0 4px 6px rgba(0,0,0,0.6)",
            }}
          />
        ))}
      </div>
    </At>
  );
};
