import type { Matrix } from "./tree";
import type { Point } from "./mesh";

/** Eén stand: welke onderdelen waarheen zijn verplaatst. Wat er niet in staat, blijft liggen. */
export type Pose = { label: string; parts: Record<string, Matrix> };

/** Een beweging die getest moet worden, als een rij standen. */
export type Motion = { name: string; poses: Pose[] };

/** Een onderdeel dat om een as draait. */
export type Turning = {
  part: string;
  /** Een punt op de as. */
  origin: Point;
  /** Richting van de as. */
  axis: Point;
  /** Hoeveel het meedraait: 1 is even snel, -0.5 is half zo snel de andere kant op. */
  ratio?: number;
};

export function rotation(origin: Point, axis: Point, degrees: number): Matrix {
  const length = Math.hypot(...axis);
  if (!(length > 0)) throw new Error("The axis has no direction.");
  const [x, y, z] = axis.map((value) => value / length) as Point;
  const angle = (degrees * Math.PI) / 180;
  const c = Math.cos(angle), s = Math.sin(angle), t = 1 - c;
  const [ox, oy, oz] = origin;
  const rows = [
    [t * x * x + c, t * x * y - s * z, t * x * z + s * y],
    [t * x * y + s * z, t * y * y + c, t * y * z - s * x],
    [t * x * z - s * y, t * y * z + s * x, t * z * z + c],
  ];
  return rows.flatMap(([a, b, d], i) => [a!, b!, d!, origin[i]! - a! * ox - b! * oy - d! * oz]);
}

/** Draait onderdelen samen rond, zoals tandwielen of een scharnier. Begin en eind doen allebei mee. */
export function turning(
  name: string,
  parts: Turning[],
  { from = 0, to = 360, step = 1 }: { from?: number; to?: number; step?: number } = {},
): Motion {
  if (!(step > 0) || !(to >= from)) throw new Error("The motion needs a positive step and an end after its start.");
  const steps = Math.ceil((to - from) / step - 1e-9);
  const poses = Array.from({ length: steps + 1 }, (_, i): Pose => {
    const degrees = Math.min(to, from + i * step);
    return {
      label: `${Number(degrees.toFixed(3))}°`,
      parts: Object.fromEntries(
        parts.map(({ part, origin, axis, ratio = 1 }) => [part, rotation(origin, axis, degrees * ratio)]),
      ),
    };
  });
  return { name, poses };
}

const STILL: Matrix = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0];

/** Hoe `b` staat, gezien vanaf `a`. Niets als ze ten opzichte van elkaar stilstaan. */
export function relative(a: Matrix = STILL, b: Matrix = STILL): Matrix | undefined {
  if (a === b) return undefined;
  const result: number[] = [];
  for (let row = 0; row < 3; row++) {
    for (let column = 0; column < 4; column++) {
      let sum = 0;
      for (let k = 0; k < 3; k++) {
        sum += a[k * 4 + row]! * (b[k * 4 + column]! - (column === 3 ? a[k * 4 + 3]! : 0));
      }
      result.push(sum);
    }
  }
  return result.every((value, i) => Math.abs(value - STILL[i]!) < 1e-12) ? undefined : result;
}
