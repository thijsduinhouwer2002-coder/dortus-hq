import type { Values } from "../model";
import type { Motion } from "../check";
import { MAX_ANGLE, poseDragon, type Dragon } from "./index";

/** De uiterste schuifstanden waar het het snelst misgaat, plus de standaardstand. */
export const EXTREMES: Values[] = [
  { size: 100, tail: 8, clearance: 0.4 },
  { size: 80, tail: 12, clearance: 0.3 },
  { size: 80, tail: 5, clearance: 0.6 },
  { size: 140, tail: 5, clearance: 0.3 },
  { size: 140, tail: 12, clearance: 0.6 },
];

export const label = (values: Values) => `${values.size}%, staart ${values.tail}, ruimte ${values.clearance}`;

/** Draait de gewrichten van uiterst links naar uiterst rechts. `way` zegt welke kant elk gewricht op gaat. */
export function swing(dragon: Dragon, name: string, names: string[], step: number, way: (joint: number) => number): Motion {
  const steps = Math.round((2 * MAX_ANGLE) / step);
  const poses = Array.from({ length: steps + 1 }, (_, i) => {
    const angle = -MAX_ANGLE + i * step;
    const all = poseDragon(dragon, dragon.joints.map((_, joint) => angle * way(joint)));
    return { label: `${angle}°`, parts: Object.fromEntries(names.map((part) => [part, all[part]!])) };
  });
  return { name, poses };
}
