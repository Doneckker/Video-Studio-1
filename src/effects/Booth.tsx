import { COLORS, FONTS } from "../config/theme";

/**
 * Estande de feira medieval (toldo listrado, balcão e lanterna). `light` 0..1 é a
 * intensidade da lanterna; apagado, o estande fica na sombra.
 */
export const Booth: React.FC<{ x: number; y: number; w: number; h: number; light: number; sign?: string }> = ({
  x,
  y,
  w,
  h,
  light,
  sign = "DEMO",
}) => {
  const awning = h * 0.22;
  const counterH = h * 0.26;
  const on = Math.max(0, Math.min(1.6, light));
  return (
    <div style={{ position: "absolute", left: x, top: y, width: w, height: h }}>
      {/* luz da lanterna no chão e no interior */}
      <div
        style={{
          position: "absolute",
          left: -w * 0.3,
          top: awning * 0.4,
          width: w * 1.6,
          height: h,
          background: "radial-gradient(ellipse 50% 45% at 50% 30%, rgba(255,170,70,0.55) 0%, rgba(255,110,30,0.18) 45%, rgba(0,0,0,0) 75%)",
          opacity: on,
          mixBlendMode: "screen",
        }}
      />
      {/* fundo do estande */}
      <div
        style={{
          position: "absolute",
          left: w * 0.06,
          right: w * 0.06,
          top: awning * 0.8,
          bottom: counterH * 0.6,
          background: `linear-gradient(180deg, rgba(60,30,14,${0.75 + on * 0.15}) 0%, rgba(20,10,6,0.9) 100%)`,
        }}
      />
      {/* postes */}
      {[0.06, 0.9].map((p) => (
        <div
          key={p}
          style={{
            position: "absolute",
            left: w * p,
            width: w * 0.04,
            top: awning * 0.6,
            bottom: 0,
            background: "linear-gradient(90deg, #2a170b 0%, #6b4220 50%, #2a170b 100%)",
          }}
        />
      ))}
      {/* toldo listrado */}
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: 0,
          height: awning,
          clipPath: "polygon(8% 0, 92% 0, 100% 100%, 0 100%)",
          background: `repeating-linear-gradient(90deg, ${COLORS.blood} 0 ${w / 8}px, ${COLORS.parchment} ${w / 8}px ${w / 4}px)`,
          boxShadow: "inset 0 -12px 18px rgba(0,0,0,0.45)",
          filter: `brightness(${0.45 + on * 0.55})`,
        }}
      />
      {/* lanterna */}
      <div style={{ position: "absolute", left: w / 2 - 1, top: awning, width: 2, height: h * 0.08, background: "#1a0f08" }} />
      <div
        style={{
          position: "absolute",
          left: w / 2 - 15,
          top: awning + h * 0.08,
          width: 30,
          height: 40,
          borderRadius: 6,
          border: "4px solid #2a1a10",
          background: on > 0.05 ? `radial-gradient(circle, rgba(255,250,210,${on}) 0%, rgba(255,170,60,${on * 0.9}) 55%, rgba(120,50,10,0.9) 100%)` : "#1a120c",
          boxShadow: on > 0.05 ? `0 0 ${30 * on}px ${12 * on}px rgba(255,150,50,${0.6 * Math.min(1, on)})` : "none",
        }}
      />
      {/* balcão */}
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          bottom: 0,
          height: counterH,
          borderRadius: 6,
          background: "repeating-linear-gradient(180deg, #5a361a 0 18px, #3e2412 18px 21px)",
          boxShadow: "0 10px 18px rgba(0,0,0,0.7), inset 0 6px 0 rgba(255,200,140,0.12)",
          filter: `brightness(${0.4 + Math.min(1, on) * 0.6})`,
        }}
      />
      {/* placa */}
      <div
        style={{
          position: "absolute",
          left: w * 0.22,
          right: w * 0.22,
          bottom: counterH * 0.22,
          height: counterH * 0.56,
          borderRadius: 6,
          background: `linear-gradient(180deg, ${COLORS.parchment} 0%, #cdb48a 100%)`,
          border: "3px solid #3a2414",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontFamily: FONTS.title,
          fontWeight: 900,
          fontSize: counterH * 0.36,
          color: "#3a2414",
          letterSpacing: 2,
          filter: `brightness(${0.35 + Math.min(1, on) * 0.65})`,
        }}
      >
        {sign}
      </div>
    </div>
  );
};
