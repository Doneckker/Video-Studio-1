import { random } from "remotion";
import { Booth } from "./Booth";
import type { EffectProps } from "./types";

// Dev em pixel art (desenho próprio, 12 × 18): cabelo, rosto, capuz e um cartaz "DEMO".
const SPRITE = [
  "....hhhh....",
  "...hhhhhh...",
  "..hhhhhhhh..",
  "..hsssssh...",
  "..sEssEss...",
  "..ssssssss..",
  "...sssmss...",
  "....ssss....",
  "..cccccccc..",
  ".cccccccccc.",
  ".cscccccccs.",
  ".cscccccc.s.",
  "..ccccccc...",
  "..pppppppp..",
  "..ppp..ppp..",
  "..ppp..ppp..",
  "..ppp..ppp..",
  ".bbbb..bbbb.",
];
const COLORS: Record<string, string> = {
  h: "#2a1810",
  s: "#e2a878",
  E: "#1a1010",
  m: "#8a4a3a",
  c: "#7a2a22",
  p: "#2a2a36",
  b: "#120c08",
};
const PX = 11;

/** Dev pixelado, parado sozinho na frente de um estande vazio e apagado. */
export const PixelDev: React.FC<EffectProps> = ({ box, t }) => {
  const bw = Math.min(330, box.w * 0.78);
  const bh = bw * 1.1;
  const bx = box.x + (box.w - bw) / 2;
  const by = box.y + box.h - bh - 30;
  const blink = random(`blink-${Math.floor(t * 2.2)}`) > 0.8 && (t * 2.2) % 1 < 0.25;
  const bob = Math.floor(t * 2) % 2 === 0 ? 0 : PX;
  const look = Math.floor(t * 0.7) % 2 === 0 ? 0 : 1;
  const w = SPRITE[0].length * PX;
  const h = SPRITE.length * PX;
  const dx = bx + bw / 2 - w / 2;
  const dy = by + bh - h + 24;
  return (
    <>
      <Booth x={bx} y={by} w={bw} h={bh} light={0} />
      {/* teia de aranha no canto do estande vazio */}
      <svg style={{ position: "absolute", left: bx + bw * 0.08, top: by + bh * 0.2 }} width={90} height={90}>
        {[30, 55, 80].map((r) => (
          <path key={r} d={`M0 ${r} Q ${r * 0.45} ${r * 0.45} ${r} 0`} stroke="rgba(220,210,200,0.35)" strokeWidth={2} fill="none" />
        ))}
        {[0, 30, 60, 90].map((a) => (
          <line key={a} x1={0} y1={0} x2={Math.cos((a * Math.PI) / 180) * 85} y2={Math.sin((a * Math.PI) / 180) * 85} stroke="rgba(220,210,200,0.35)" strokeWidth={2} />
        ))}
      </svg>
      <div style={{ position: "absolute", left: dx - 14, top: dy + h - 12, width: w + 28, height: 22, borderRadius: "50%", background: "rgba(0,0,0,0.55)" }} />
      <div style={{ position: "absolute", left: dx, top: dy + bob, width: w, height: h }}>
        {SPRITE.flatMap((row, r) =>
          row.split("").map((ch, c) => {
            if (ch === ".") return null;
            const color = ch === "E" ? (blink ? COLORS.s : COLORS.E) : COLORS[ch];
            const shift = ch === "E" && !blink ? look : 0;
            return <div key={`${r}-${c}`} style={{ position: "absolute", left: (c + shift * 0.3) * PX, top: r * PX, width: PX, height: PX, background: color }} />;
          }),
        )}
      </div>
    </>
  );
};
