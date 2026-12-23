import { expect, test } from "vitest";
import { Tree } from "./tree";
import { rotation } from "./motion";
import { trianglesSquared } from "./triangles";

/** Willekeurige getallen die elke keer hetzelfde zijn. */
function random(seed: number): () => number {
  return () => {
    seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const minus = (a: number[], b: number[]) => a.map((value, k) => value - b[k]!);
const dot = (a: number[], b: number[]) => a.reduce((sum, value, k) => sum + value * b[k]!, 0);
const along = (a: number[], d: number[], s: number) => a.map((value, k) => value + d[k]! * s);

/** Dichtstbijzijnde punt van driehoek abc bij p. */
function closest(p: number[], a: number[], b: number[], c: number[]): number[] {
  const ab = minus(b, a), ac = minus(c, a), ap = minus(p, a);
  const aa = dot(ab, ab), bb = dot(ab, ac), cc = dot(ac, ac), d = dot(ap, ab), e = dot(ap, ac);
  const v = (cc * d - bb * e) / (aa * cc - bb * bb), w = (aa * e - bb * d) / (aa * cc - bb * bb);
  if (v >= 0 && w >= 0 && v + w <= 1) return along(along(a, ab, v), ac, w);
  const sides = [[a, b], [b, c], [c, a]].map(([from, to]) => {
    const side = minus(to!, from!);
    return along(from!, side, Math.min(1, Math.max(0, dot(minus(p, from!), side) / dot(side, side))));
  });
  return sides.sort((x, y) => Math.hypot(...minus(x, p)) - Math.hypot(...minus(y, p)))[0]!;
}

/** Kleinste afstand op een heel andere manier: spring om en om naar het dichtstbijzijnde punt van de ander. */
function slowDistance(t: Float64Array): number {
  const corners = Array.from({ length: 6 }, (_, i) => [...t.subarray(i * 3, i * 3 + 3)]);
  const [a, b, c, d, e, f] = corners as [number[], number[], number[], number[], number[], number[]];
  let p = a, q = d;
  for (let round = 0; round < 2000; round++) {
    q = closest(p, d, e, f);
    p = closest(q, a, b, c);
  }
  return Math.hypot(...minus(p, q));
}

const triangles = (next: () => number, count: number, spread: number, size: number) => {
  const result = new Float64Array(count * 9);
  for (let i = 0; i < count; i++) {
    const center = [next() * spread, next() * spread, next() * spread];
    for (let k = 0; k < 9; k++) result[i * 9 + k] = center[k % 3]! + (next() - 0.5) * size;
  }
  return result;
};

test("afstand tussen driehoeken klopt met een andere rekenmanier", () => {
  const next = random(1);
  let apart = 0, touching = 0;
  for (let i = 0; i < 200; i++) {
    const pair = triangles(next, 2, 1, 2);
    const fast = Math.sqrt(trianglesSquared(pair, 0, pair, 9, Infinity));
    const slow = slowDistance(pair);
    expect(fast).toBeLessThanOrEqual(slow + 1e-6);
    // Om en om projecteren nadert de echte afstand langzaam van bovenaf.
    expect(slow - fast).toBeLessThan(0.002);
    if (fast > 0) apart++;
    else touching++;
  }
  expect(apart).toBeGreaterThan(20);
  expect(touching).toBeGreaterThan(20);
});

test("de boom vindt dezelfde afstand als alles met alles vergelijken, ook na draaien", () => {
  const next = random(2);
  for (let round = 0; round < 30; round++) {
    const a = triangles(next, 60, 10, 2);
    const b = triangles(next, 80, 10, 2).map((value, i) => (i % 3 === 0 ? value + 9 + next() * 4 : value));
    const tree = new Tree(a), original = new Tree(b), moved = original.clone();
    const matrix = rotation([12, 5, 5], [next() - 0.5, next() - 0.5, 1], next() * 40);
    moved.moveFrom(original, matrix);
    const turned = b.map((_, i) => {
      const row = (i % 3) * 4, from = i - (i % 3);
      return matrix[row]! * b[from]! + matrix[row + 1]! * b[from + 1]! + matrix[row + 2]! * b[from + 2]! + matrix[row + 3]!;
    });
    for (const [other, points] of [[original, b], [moved, turned]] as const) {
      let slow = Infinity;
      for (let i = 0; i < a.length; i += 9) {
        for (let j = 0; j < points.length; j += 9) slow = Math.min(slow, trianglesSquared(a, i, points, j, Infinity));
      }
      expect(tree.distance(other, 100).distance).toBeCloseTo(Math.sqrt(slow), 9);
    }
  }
});
