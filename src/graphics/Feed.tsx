import { AbsoluteFill, interpolate } from "remotion";
import { IllustrativeSeal } from "../components/MediaView";
import { Panel } from "../components/Panel";
import { GRAPHIC_LAYOUTS } from "../config/layout";
import { COLORS, FONTS, GAME_COLORS } from "../config/theme";
import { clamp } from "../lib/motion";
import { useFitSize } from "../lib/use-fit-size";
import type { GraphicProps } from "./common";
import { AlertIcon, Chip, SPRINGS, useGraphicClock } from "./common";
import { NeonCity } from "./NeonCity";

const V = GAME_COLORS.viceCity;
const BACKDROP_H = 520;
const PHONE = { w: 420, h: 860, dx: 500, dy: 70 };
const POST_H = 300;
const POST_GAP = 14;
const AVATARS = [V.pink, V.cyan, COLORS.ember];

/** Defeito mostrado no "depois" de cada post: borrado, sem distância de visão, prédios surgindo. */
const FLAWS = [
  { farBlur: 7, fog: 0, popIn: 1, css: 1.6 },
  { farBlur: 2, fog: 0.9, popIn: 1, css: 0.6 },
  { farBlur: 0, fog: 0, popIn: 0.35, css: 0 },
];

const Heart: React.FC<{ size: number }> = ({ size }) => (
  <svg width={size} height={size} viewBox="0 0 24 24">
    <path d="M12 21 C5 15 2 12 2 8 A5 5 0 0 1 12 6 A5 5 0 0 1 22 8 C22 12 19 15 12 21 Z" fill={COLORS.crimson} />
  </svg>
);
const Bubble: React.FC<{ size: number }> = ({ size }) => (
  <svg width={size} height={size} viewBox="0 0 24 24">
    <path d="M3 5 H21 V16 H10 L5 20 V16 H3 Z" fill="none" stroke={COLORS.textMuted} strokeWidth={2.2} strokeLinejoin="round" />
  </svg>
);

const Post: React.FC<{ index: number; text: string; age: number; t: number }> = ({ index, text, age, t }) => {
  const flaw = FLAWS[index % FLAWS.length];
  const likes = Math.round(interpolate(age, [0, 3], [12, 2400 + index * 1300], clamp));
  const comments = Math.round(interpolate(age, [0, 3], [2, 380 + index * 210], clamp));
  const mini = { w: 176, h: 112 };
  return (
    <div
      style={{
        width: "100%",
        height: POST_H,
        boxSizing: "border-box",
        padding: "14px 16px",
        borderRadius: 18,
        background: "linear-gradient(180deg, #1d1420 0%, #150e17 100%)",
        border: "1px solid rgba(255,255,255,0.08)",
      }}
    >
      <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
        <div style={{ width: 44, height: 44, borderRadius: "50%", background: `radial-gradient(circle at 35% 35%, #fff6 0%, ${AVATARS[index % 3]} 45%, #2a0f22 100%)` }} />
        <div>
          <div style={{ width: 130, height: 12, borderRadius: 6, background: "rgba(255,255,255,0.55)" }} />
          <div style={{ width: 80, height: 10, borderRadius: 5, marginTop: 7, background: "rgba(255,255,255,0.25)" }} />
        </div>
      </div>
      <div style={{ marginTop: 10, fontFamily: FONTS.body, fontWeight: 900, fontSize: 27, lineHeight: 1.1, color: COLORS.text }}>{text}</div>
      <div style={{ display: "flex", gap: 6, marginTop: 10 }}>
        {[0, 1].map((side) => (
          <div key={side} style={{ position: "relative", width: mini.w, height: mini.h, borderRadius: 8, overflow: "hidden" }}>
            <div style={{ position: "absolute", inset: 0, filter: side ? `blur(${flaw.css}px)` : undefined }}>
              <NeonCity
                id={`post-${index}-${side}`}
                width={mini.w}
                height={mini.h}
                t={t}
                farBlur={side ? flaw.farBlur : 0}
                fog={side ? flaw.fog : 0}
                popIn={side ? flaw.popIn : 1}
              />
            </div>
            <div
              style={{
                position: "absolute",
                left: 6,
                top: 6,
                padding: "1px 7px",
                borderRadius: 5,
                background: side ? COLORS.blood : "rgba(0,0,0,0.65)",
                fontFamily: FONTS.body,
                fontWeight: 900,
                fontSize: 15,
                color: COLORS.text,
              }}
            >
              {side ? "PATCH" : "LANÇAMENTO"}
            </div>
          </div>
        ))}
      </div>
      <div style={{ display: "flex", gap: 22, marginTop: 10, alignItems: "center", fontFamily: FONTS.body, fontWeight: 800, fontSize: 22, color: COLORS.textMuted }}>
        <span style={{ display: "flex", alignItems: "center", gap: 6 }}>
          <Heart size={24} /> {likes.toLocaleString("pt-BR")}
        </span>
        <span style={{ display: "flex", alignItems: "center", gap: 6 }}>
          <Bubble size={24} /> {comments.toLocaleString("pt-BR")}
        </span>
      </div>
    </div>
  );
};

/**
 * Feed de comparações: celular com posts entrando um a um, cidade ao fundo que borra,
 * perde a distância de visão e ganha prédios surgindo do nada.
 * titulo: #tag no alto do celular · rotulos: textos dos posts (na ordem em que entram) · itens: alertas na tela
 * (o 1º borra o fundo, o 2º faz prédios surgirem; entre eles a visão encurta).
 */
export const Feed: React.FC<GraphicProps> = ({ graphic, durationInFrames }) => {
  const { t, pop, lin } = useGraphicClock(durationInFrames);
  const box = GRAPHIC_LAYOUTS.feed.content;
  const posts = graphic.labels ?? [];
  const alerts = graphic.items ?? [];
  const blurAt = alerts[0]?.at ?? 2;
  const popAt = alerts[1]?.at ?? 4;
  // entre os dois alertas, a distância de visão encurta (neblina no horizonte)
  const fogAt = (blurAt + popAt) / 2;
  const enter = pop(0);
  const tagSize = useFitSize(graphic.title?.text ?? "", 32, PHONE.w - 60, { family: FONTS.body, tracking: 1 });
  const phoneIn = pop(0.15, SPRINGS.punch);

  // posts novos entram no topo e empurram os anteriores
  const shown = posts.map((p) => pop(p.at - 0.1));
  const offsets = posts.map((_, k) => shown.slice(k + 1).reduce((sum, v) => sum + v * (POST_H + POST_GAP), 0));

  return (
    <AbsoluteFill>
      <Panel style={{ left: box.x, top: box.y, width: box.w, height: BACKDROP_H, opacity: enter, transform: `translateY(${(1 - enter) * -60}px)` }}>
        <NeonCity
          id="feed-bg"
          width={box.w - 10}
          height={BACKDROP_H - 10}
          t={t}
          farBlur={lin(blurAt, 0.8) * 12}
          fog={lin(fogAt, 0.9) * 0.85}
          popIn={lin(popAt - 0.15, 1.1)}
        />
        <IllustrativeSeal style={{ top: "auto", bottom: 14 }} />
      </Panel>

      {/* alertas */}
      <div style={{ position: "absolute", left: box.x + 10, top: box.y + BACKDROP_H + 40, width: PHONE.dx - 40, display: "flex", flexDirection: "column", gap: 22 }}>
        {alerts.map((a, i) => {
          const p = pop(a.at, SPRINGS.punch);
          return (
            <div key={i} style={{ opacity: Math.min(1, p * 1.4), transform: `translateX(${(1 - p) * -120}px) rotate(${(1 - p) * -6 - 1.5}deg)`, transformOrigin: "left center" }}>
              <Chip tone="alert" size={40} style={{ maxWidth: PHONE.dx - 60 }}>
                <AlertIcon size={40} />
                <span>{a.text}</span>
              </Chip>
            </div>
          );
        })}
      </div>

      {/* celular */}
      <div
        style={{
          position: "absolute",
          left: box.x + PHONE.dx,
          top: box.y + PHONE.dy,
          width: PHONE.w,
          height: PHONE.h,
          borderRadius: 54,
          padding: 14,
          boxSizing: "border-box",
          background: "linear-gradient(160deg, #3a2a20 0%, #120b08 60%, #2a1a12 100%)",
          border: `3px solid ${COLORS.ironLight}`,
          boxShadow: "0 30px 70px rgba(0,0,0,0.8), 0 0 40px rgba(255,46,136,0.25)",
          transform: `translateX(${(1 - phoneIn) * 520}px) rotate(${3 + (1 - phoneIn) * 10}deg)`,
        }}
      >
        <div style={{ position: "relative", width: "100%", height: "100%", borderRadius: 42, overflow: "hidden", background: "#0d080e" }}>
          <div
            style={{
              height: 74,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              fontFamily: FONTS.body,
              fontWeight: 900,
              fontSize: tagSize,
              color: V.pink,
              letterSpacing: 1,
              textShadow: `0 0 14px ${V.magenta}`,
              borderBottom: "1px solid rgba(255,255,255,0.08)",
            }}
          >
            {graphic.title?.text}
          </div>
          <IllustrativeSeal text="Posts ilustrativos" style={{ top: 84, left: "50%", transform: "translateX(-50%)" }} />
          <div style={{ position: "absolute", left: 12, right: 12, top: 126 }}>
            {posts.map((p, k) => {
              const s = shown[k];
              if (s <= 0.001) return null;
              return (
                <div
                  key={k}
                  style={{
                    position: "absolute",
                    left: 0,
                    right: 0,
                    top: offsets[k],
                    opacity: Math.min(1, s * 1.3),
                    transform: `translateY(${(1 - s) * -40}px) scale(${0.92 + s * 0.08})`,
                  }}
                >
                  <Post index={k} text={p.text} age={t - p.at} t={t} />
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
