import type { CSSProperties, ReactNode } from "react";
import { COLORS, GRADIENTS } from "../config/theme";

/** Painel de ferro envelhecido com borda dourada e brilho de brasa. */
export const Panel: React.FC<{ children: ReactNode; style?: CSSProperties; padding?: number }> = ({
  children,
  style,
  padding = 0,
}) => (
  <div
    style={{
      position: "absolute",
      padding: 5,
      borderRadius: 22,
      background: GRADIENTS.ironBorder,
      boxShadow: "0 0 40px rgba(255,110,30,0.35), 0 24px 60px rgba(0,0,0,0.75)",
      ...style,
    }}
  >
    <div
      style={{
        width: "100%",
        height: "100%",
        borderRadius: 18,
        background: GRADIENTS.ironPanel,
        overflow: "hidden",
        position: "relative",
        padding,
        boxSizing: "border-box",
        boxShadow: `inset 0 0 0 2px rgba(0,0,0,0.6), inset 0 0 60px rgba(0,0,0,0.7)`,
        color: COLORS.text,
      }}
    >
      {children}
    </div>
  </div>
);
