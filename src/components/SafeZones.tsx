import { AbsoluteFill } from "remotion";
import { SAFE_ZONES, VIDEO } from "../config/video";

const zone = { position: "absolute", background: "rgba(255,0,0,0.25)", border: "2px dashed red" } as const;

/** Guias de revisão: áreas cobertas pela interface dos apps. */
export const SafeZones: React.FC = () => (
  <AbsoluteFill style={{ pointerEvents: "none" }}>
    <div style={{ ...zone, left: 0, top: 0, width: VIDEO.width, height: SAFE_ZONES.top }} />
    <div style={{ ...zone, left: 0, top: VIDEO.height - SAFE_ZONES.bottom, width: VIDEO.width, height: SAFE_ZONES.bottom }} />
    <div
      style={{
        ...zone,
        left: SAFE_ZONES.rightColumn.x,
        top: SAFE_ZONES.rightColumn.top,
        width: VIDEO.width - SAFE_ZONES.rightColumn.x,
        height: SAFE_ZONES.rightColumn.bottom - SAFE_ZONES.rightColumn.top,
      }}
    />
  </AbsoluteFill>
);
