import type { Pose } from "../model";

type Turn = [number, number, number, number];
const turn = (axis: 0 | 1 | 2, degrees: number): Turn => {
  const half = (degrees * Math.PI) / 360;
  const out: Turn = [0, 0, 0, Math.cos(half)];
  out[axis] = Math.sin(half);
  return out;
};

/** Alleen om te bekijken. Het meten heeft zijn eigen acht houdingen. */
export const POSES: Pose[] = [
  { name: "Stand", turns: { leftUpperArm: turn(2, -65), rightUpperArm: turn(2, 65) } },
  { name: "T-pose", turns: {} },
  { name: "Arms up", turns: { leftUpperArm: turn(2, 60), rightUpperArm: turn(2, -60) } },
  { name: "Sit", turns: {
    leftUpperArm: turn(2, -60), rightUpperArm: turn(2, 60), leftUpperLeg: turn(0, -85), rightUpperLeg: turn(0, -85),
    leftLowerLeg: turn(0, 85), rightLowerLeg: turn(0, 85),
  } },
  { name: "Walk", turns: {
    leftUpperArm: turn(2, -60), rightUpperArm: turn(2, 60), leftUpperLeg: turn(0, -40), rightUpperLeg: turn(0, 25), rightLowerLeg: turn(0, 35),
  } },
];
