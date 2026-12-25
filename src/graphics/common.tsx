import type { CSSProperties, ReactNode } from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { COLORS, FONTS, GRADIENTS, MOTION } from "../config/theme";
import { clamp, exitFactor } from "../lib/motion";
import type { Graphic, Scene } from "../types";
import { useFitSize } from "../lib/use-fit-size";

export type GraphicProps = { scene: Scene; graphic: Graphic; durationInFrames: number };

/** Gráficos saem quase em corte seco (o clarão de brasa faz a transição). */
const GRAPHIC_EXIT_FRAMES = 3;

/**
 * Relógio da cena para os gráficos: `pop(at)` é uma mola que começa no instante `at`
 * (segundos desde o início da cena, como os Beats do video.json); `lin(at, dur)` é linear.
 */
type SpringConfig = { damping: number; stiffness: number; mass: number };

/** Molas dos gráficos: entrada padrão, "pancada" (carimbo, título) e salto elástico. */
export const SPRINGS = {
  enter: MOTION.spring as SpringConfig,
  slam: { damping: 13, stiffness: 320, mass: 0.6 } as SpringConfig,
  punch: { damping: 11, stiffness: 190, mass: 0.7 } as SpringConfig,
  bouncy: { damping: 9, stiffness: 160, mass: 0.6 } as SpringConfig,
};

export const useGraphicClock = (durationInFrames: number) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const out = exitFactor(frame, durationInFrames, GRAPHIC_EXIT_FRAMES);
  const pop = (at: number, config: SpringConfig = SPRINGS.enter) =>
    spring({ frame: frame - Math.round(at * fps), fps, config }) * out;
  const lin = (at: number, dur: number) => interpolate(t, [at, at + dur], [0, 1], clamp);
  return { frame, fps, t, out, pop, lin, seconds: durationInFrames / fps };
};

/**
 * Título em duas partes: "PARTE 1 / PARTE 2" ou "PARTE 1: PARTE 2" (o ":" fica na 1ª).
 * A 2ª parte é a que ganha destaque.
 */
export const splitTitle = (text: string): [string, string] => {
  const slash = text.split(/\s+\/\s+/);
  if (slash.length > 1) return [slash[0].trim(), slash.slice(1).join(" ").trim()];
  const i = text.indexOf(":");
  return i > 0 ? [text.slice(0, i + 1).trim(), text.slice(i + 1).trim()] : ["", text.trim()];
};

/** Tremor de tela que decai depois de `at` (s). */
export const shake = (t: number, at: number, amp = 18, dur = 0.45) => {
  const k = t - at;
  if (k < 0 || k > dur) return { x: 0, y: 0 };
  const decay = 1 - k / dur;
  return { x: Math.sin(k * 90) * amp * decay, y: Math.cos(k * 71) * amp * 0.7 * decay };
};

/** Texto grande com preenchimento em degradê (fogo, alerta, Vice City). */
export const GradientText: React.FC<{
  children: ReactNode;
  size: number;
  gradient?: string;
  family?: string;
  glow?: string;
  /** Largura disponível: texto maior que isso diminui até caber. */
  maxWidth?: number;
  style?: CSSProperties;
}> = ({ children, size, gradient = GRADIENTS.fireText, family = FONTS.title, glow = "rgba(255,110,30,0.55)", maxWidth = 980, style }) => {
  const fontSize = useFitSize(typeof children === "string" ? children : "", size, maxWidth, { family, uppercase: true });
  return (
    <span
      style={{
        fontFamily: family,
        fontWeight: 900,
        fontSize,
        lineHeight: 1.05,
        textTransform: "uppercase",
        backgroundImage: gradient,
        backgroundClip: "text",
        WebkitBackgroundClip: "text",
        color: "transparent",
        filter: `drop-shadow(0 5px 0 rgba(0,0,0,0.9)) drop-shadow(0 0 22px ${glow})`,
        display: "inline-block",
        whiteSpace: "nowrap",
        ...style,
      }}
    >
      {children}
    </span>
  );
};

/** Carimbo de tinta que bate na tela (`progress` 0..1 vindo de uma mola rápida). */
export const Stamp: React.FC<{
  text: string;
  progress: number;
  x: number;
  y: number;
  size?: number;
  /** Largura disponível para o carimbo inteiro. */
  maxWidth?: number;
  color?: string;
  rotate?: number;
}> = ({ text, progress, x, y, size: maxSize = 120, maxWidth = 920, color = COLORS.crimson, rotate = -12 }) => {
  const size = useFitSize(text, maxSize, maxWidth - maxSize * 0.7, { tracking: maxSize * 0.04 });
  if (progress <= 0.001) return null;
  const scale = interpolate(progress, [0, 1], [2.4, 1]);
  return (
    <div
      style={{
        position: "absolute",
        left: x,
        top: y,
        transform: `translate(-50%, -50%) rotate(${rotate}deg) scale(${scale})`,
        opacity: interpolate(progress, [0, 0.35], [0, 1], clamp),
        padding: `${size * 0.08}px ${size * 0.28}px`,
        border: `${Math.max(6, size * 0.07)}px solid ${color}`,
        borderRadius: size * 0.16,
        boxShadow: `inset 0 0 0 ${size * 0.03}px rgba(0,0,0,0.25), 0 0 40px rgba(0,0,0,0.6)`,
        background: "rgba(20,6,4,0.35)",
        fontFamily: FONTS.title,
        fontWeight: 900,
        fontSize: size,
        lineHeight: 1,
        color,
        letterSpacing: size * 0.04,
        textShadow: "0 3px 0 rgba(0,0,0,0.6)",
        whiteSpace: "nowrap",
        // falhas de tinta do carimbo
        WebkitMaskImage:
          "repeating-linear-gradient(115deg, rgba(0,0,0,1) 0 14px, rgba(0,0,0,0.78) 14px 17px, rgba(0,0,0,1) 17px 31px)",
      }}
    >
      {text}
    </div>
  );
};

/** Etiqueta de alerta (vermelho) ou destaque (dourado). */
export const Chip: React.FC<{ children: ReactNode; tone?: "alert" | "gold" | "dark"; size?: number; style?: CSSProperties }> = ({
  children,
  tone = "alert",
  size = 40,
  style,
}) => {
  const bg =
    tone === "alert"
      ? `linear-gradient(180deg, ${COLORS.crimson} 0%, ${COLORS.blood} 100%)`
      : tone === "gold"
        ? `linear-gradient(180deg, ${COLORS.goldPale} 0%, ${COLORS.gold} 55%, #b07a26 100%)`
        : "linear-gradient(180deg, rgba(38,24,16,0.96) 0%, rgba(18,11,8,0.98) 100%)";
  return (
    <div
      style={{
        display: "inline-flex",
        alignItems: "center",
        gap: size * 0.3,
        padding: `${size * 0.22}px ${size * 0.5}px`,
        borderRadius: size * 0.3,
        background: bg,
        border: `3px solid ${tone === "gold" ? "#7a4a16" : COLORS.gold}`,
        boxShadow: "0 10px 30px rgba(0,0,0,0.6), 0 0 24px rgba(255,90,30,0.35)",
        fontFamily: FONTS.body,
        fontWeight: 900,
        fontSize: size,
        lineHeight: 1.05,
        color: tone === "gold" ? "#2a1606" : COLORS.text,
        textTransform: "uppercase",
        letterSpacing: 1.5,
        textShadow: tone === "gold" ? "none" : "0 2px 0 rgba(0,0,0,0.6)",
        ...style,
      }}
    >
      {children}
    </div>
  );
};

/** Triângulo de alerta desenhado (sem depender de emoji). */
export const AlertIcon: React.FC<{ size: number; color?: string }> = ({ size, color = COLORS.goldPale }) => (
  <svg width={size} height={size} viewBox="0 0 24 24">
    <path d="M12 2 L23 21 H1 Z" fill={color} stroke="rgba(0,0,0,0.5)" strokeWidth={1} />
    <rect x={11} y={8} width={2.2} height={7} rx={1} fill="#2a0806" />
    <circle cx={12.1} cy={17.6} r={1.3} fill="#2a0806" />
  </svg>
);

/** Marca de verificação desenhada traço a traço (`progress` 0..1). */
export const CheckMark: React.FC<{ size: number; progress: number; color?: string }> = ({ size, progress, color = COLORS.gold }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" style={{ overflow: "visible" }}>
    <path
      d="M4 12.5 L9.5 18 L20 6"
      fill="none"
      stroke={color}
      strokeWidth={3.6}
      strokeLinecap="round"
      strokeLinejoin="round"
      pathLength={1}
      strokeDasharray={1}
      strokeDashoffset={1 - progress}
      style={{ filter: "drop-shadow(0 0 4px rgba(255,180,60,0.8))" }}
    />
  </svg>
);

/** X vermelho desenhado em dois traços (`progress` 0..1). */
export const CrossMark: React.FC<{ size: number; progress: number; color?: string }> = ({ size, progress, color = COLORS.crimson }) => {
  const a = interpolate(progress, [0, 0.5], [0, 1], clamp);
  const b = interpolate(progress, [0.5, 1], [0, 1], clamp);
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" style={{ overflow: "visible" }}>
      {[
        { d: "M4 4 L20 20", k: a },
        { d: "M20 4 L4 20", k: b },
      ].map((l) => (
        <path
          key={l.d}
          d={l.d}
          fill="none"
          stroke={color}
          strokeWidth={4.2}
          strokeLinecap="round"
          pathLength={1}
          strokeDasharray={1}
          strokeDashoffset={1 - l.k}
        />
      ))}
    </svg>
  );
};
