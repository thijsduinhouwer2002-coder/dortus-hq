import type { Surface } from "../model";

export type Vec = [number, number, number];

export const at = (points: ArrayLike<number>, i: number): Vec => [points[i * 3]!, points[i * 3 + 1]!, points[i * 3 + 2]!];
export const minus = (a: Vec, b: Vec): Vec => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
export const plus = (a: Vec, b: Vec, times = 1): Vec => [a[0] + b[0] * times, a[1] + b[1] * times, a[2] + b[2] * times];
export const dot = (a: Vec, b: Vec) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
export const size = (a: Vec) => Math.sqrt(dot(a, a));

export type Joined = { points: Float32Array; joints: Uint16Array; weights: Float32Array; triangles: Uint32Array };

export function join(surfaces: Surface[]): Joined {
  const count = surfaces.reduce((n, s) => n + s.positions.length / 3, 0);
  const all: Joined = {
    points: new Float32Array(count * 3),
    joints: new Uint16Array(count * 4),
    weights: new Float32Array(count * 4),
    triangles: new Uint32Array(surfaces.reduce((n, s) => n + s.indices.length, 0)),
  };
  let point = 0;
  let index = 0;
  for (const s of surfaces) {
    all.points.set(s.positions, point * 3);
    all.joints.set(s.joints, point * 4);
    all.weights.set(s.weights, point * 4);
    for (const i of s.indices) all.triangles[index++] = i + point;
    point += s.positions.length / 3;
  }
  return all;
}
