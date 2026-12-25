import { AbsoluteFill, Img, OffthreadVideo, interpolate, useCurrentFrame } from "remotion";
import { COLORS, FONTS, MOTION, TYPE } from "../config/theme";
import { resolveAsset } from "../lib/assets";
import { clamp } from "../lib/motion";
import type { MediaItem } from "../types";

const TRANSITION = 12;

/**
 * Sequência de mídias que preenche a área do pai. Cada item ocupa uma fatia do
 * tempo da cena, com Ken Burns e transição de deslize + fusão.
 */
export const MediaSequence: React.FC<{ items: MediaItem[]; durationInFrames: number; showCredit?: boolean }> = ({
  items,
  durationInFrames,
  showCredit = true,
}) => {
  const frame = useCurrentFrame();
  if (!items.length) return null;
  const slice = durationInFrames / items.length;
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: COLORS.night }}>
      {items.map((item, i) => {
        const start = i * slice;
        const end = start + slice;
        if (frame < start - TRANSITION || frame > end + TRANSITION) return null;
        const appear = i === 0 ? 1 : interpolate(frame, [start - TRANSITION / 2, start + TRANSITION / 2], [0, 1], clamp);
        const local = frame - start;
        return (
          <AbsoluteFill
            key={`${item.src}-${i}`}
            style={{ opacity: appear, transform: `translateX(${(1 - appear) * 60}px)` }}
          >
            <MediaFrameContent item={item} local={local} length={slice} index={i} />
            {showCredit ? <MediaLabels item={item} /> : null}
          </AbsoluteFill>
        );
      })}
    </AbsoluteFill>
  );
};

const MediaFrameContent: React.FC<{ item: MediaItem; local: number; length: number; index: number }> = ({
  item,
  local,
  length,
  index,
}) => {
  const k = interpolate(local, [0, length + TRANSITION], [0, 1], clamp);
  const zoomIn = index % 2 === 0;
  const scale = 1 + MOTION.kenBurnsZoom * (zoomIn ? k : 1 - k);
  const fx = item.focusX ?? 0.5;
  const fy = item.focusY ?? 0.4;
  const pan = (index % 2 === 0 ? 1 : -1) * 18 * k;
  const src = resolveAsset(item.src);
  const fit = item.fit ?? "cover";
  const common = {
    width: "100%",
    height: "100%",
    objectFit: fit,
    objectPosition: `${fx * 100}% ${fy * 100}%`,
    transform: `scale(${scale}) translateX(${pan}px)`,
    transformOrigin: `${fx * 100}% ${fy * 100}%`,
  } as const;

  if (item.kind === "video") {
    return <OffthreadVideo src={src} muted style={common} startFrom={0} pauseWhenBuffering={false} />;
  }
  return (
    <>
      {fit === "contain" ? (
        <Img
          src={src}
          style={{ ...common, objectFit: "cover", position: "absolute", filter: "blur(28px) brightness(0.45)", transform: "scale(1.2)" }}
        />
      ) : null}
      <Img src={src} style={{ ...common, position: "absolute" }} />
      {/* Grade de cor quente leve para integrar ao cenário */}
      <AbsoluteFill
        style={{
          background: "linear-gradient(180deg, rgba(255,140,60,0.06) 0%, rgba(0,0,0,0) 40%, rgba(0,0,0,0.35) 100%)",
          boxShadow: "inset 0 0 80px rgba(0,0,0,0.6)",
        }}
      />
    </>
  );
};

/** Selo para o que não é registro do fato narrado (imagens e ilustrações). */
export const IllustrativeSeal: React.FC<{ text?: string; style?: React.CSSProperties }> = ({
  text = "Imagem ilustrativa",
  style,
}) => (
  <div
    style={{
      position: "absolute",
      top: 14,
      left: 14,
      padding: "6px 12px",
      borderRadius: 8,
      background: "rgba(0,0,0,0.7)",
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
    {text}
  </div>
);

/** Crédito da fonte e selo "Imagem ilustrativa" quando aplicável. */
export const MediaLabels: React.FC<{ item: MediaItem }> = ({ item }) => (
  <>
    {item.illustrative ? <IllustrativeSeal /> : null}
    {item.credit ? (
      <div
        style={{
          position: "absolute",
          bottom: 12,
          right: 14,
          maxWidth: "80%",
          padding: "4px 10px",
          borderRadius: 6,
          background: "rgba(0,0,0,0.62)",
          color: COLORS.textMuted,
          fontFamily: FONTS.body,
          fontWeight: 700,
          fontSize: TYPE.credit,
          whiteSpace: "nowrap",
          overflow: "hidden",
          textOverflow: "ellipsis",
        }}
      >
        {item.credit}
      </div>
    ) : null}
  </>
);
