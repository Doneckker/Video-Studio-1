import catalogJson from "../../public/assets/pose-catalog/catalog.json";

export type PoseEntry = {
  id: string;
  src: string;
  label: string;
  category: string;
  width: number;
  height: number;
  bbox: { x: number; y: number; w: number; h: number };
  anchorX: number;
  heightFactor: number;
};

const poses = catalogJson.poses as PoseEntry[];
const byId = new Map(poses.map((p) => [p.id, p]));

export const DEFAULT_POSE = "maos-abertas";

/** Pose do catálogo; ids desconhecidos caem na pose padrão (nunca gera poses novas). */
export const getPose = (id: string): PoseEntry => byId.get(id) ?? byId.get(DEFAULT_POSE) ?? poses[0];

export const allPoses = poses;
