import type { TriangleTree } from "./bvh";
import type { Mesh } from "./mesh";

/** Per punt van de stof: welke punten van het lijf eronder tellen mee, en hoe zwaar. */
export type Influence = {
  from: Uint32Array;
  index: Uint32Array;
  weight: Float64Array;
  /** Afstand tot het lijf. */
  distance: Float64Array;
};

/**
 * Vlak op het lijf telt precies de driehoek eronder. Verder weg (rok, wijde mouw) een steeds grotere, vloeiende vlek,
 * zodat een rok niet in tweeën springt op de plek waar het linker- en rechterbeen even ver weg zijn.
 */
export function influences(points: ArrayLike<number>, count: number, skip: Uint8Array, body: Mesh, parts: Uint8Array, tree: TriangleTree, height: number): Influence {
  const grid = new PointGrid(body.positions, body.count, height * 0.03);
  const from = new Uint32Array(count + 1);
  const index: number[] = [];
  const weight: number[] = [];
  const distance = new Float64Array(count);
  for (let i = 0; i < count; i++) {
    const x = points[i * 3];
    const y = points[i * 3 + 1];
    const z = points[i * 3 + 2];
    const hit = tree.closest(x, y, z, Infinity, skip[i]) ?? tree.closest(x, y, z);
    if (!hit) {
      distance[i] = Infinity;
      from[i + 1] = index.length;
      continue;
    }
    const near = hit.distance;
    distance[i] = near;
    const far = smooth((near / height - 0.012) / 0.03);
    if (far < 1) {
      const t = hit.tri * 3;
      index.push(body.indices[t], body.indices[t + 1], body.indices[t + 2]);
      weight.push(hit.u * (1 - far), hit.v * (1 - far), hit.w * (1 - far));
    }
    if (far > 0) {
      const spread = 0.006 * height + 0.25 * near;
      const begin = index.length;
      let sum = 0;
      grid.within(x, y, z, Math.sqrt(near * near + 7 * spread * spread), (j, squared) => {
        if (parts[j] & skip[i]) return;
        const w = body.areas[j] * Math.exp(-(squared - near * near) / (2 * spread * spread));
        index.push(j);
        weight.push(w);
        sum += w;
      });
      for (let k = begin; k < weight.length; k++) weight[k] *= far / (sum || 1);
    }
    from[i + 1] = index.length;
  }
  return { from, index: Uint32Array.from(index), weight: Float64Array.from(weight), distance };
}

const smooth = (t: number) => (t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t));

class PointGrid {
  private readonly cells = new Map<number, number[]>();
  private readonly points: ArrayLike<number>;
  private readonly size: number;
  constructor(points: ArrayLike<number>, count: number, size: number) {
    this.points = points;
    this.size = size;
    for (let i = 0; i < count; i++) {
      const key = this.key(this.cell(points[i * 3]), this.cell(points[i * 3 + 1]), this.cell(points[i * 3 + 2]));
      const list = this.cells.get(key);
      if (list) list.push(i);
      else this.cells.set(key, [i]);
    }
  }
  private cell(v: number): number {
    return Math.floor(v / this.size);
  }
  private key(x: number, y: number, z: number): number {
    return (x + 1024) * 4194304 + (y + 1024) * 2048 + (z + 1024);
  }
  within(x: number, y: number, z: number, radius: number, visit: (point: number, squared: number) => void): void {
    const p = this.points;
    const r2 = radius * radius;
    for (let a = this.cell(x - radius); a <= this.cell(x + radius); a++)
      for (let b = this.cell(y - radius); b <= this.cell(y + radius); b++)
        for (let c = this.cell(z - radius); c <= this.cell(z + radius); c++)
          for (const i of this.cells.get(this.key(a, b, c)) ?? []) {
            const d = (p[i * 3] - x) ** 2 + (p[i * 3 + 1] - y) ** 2 + (p[i * 3 + 2] - z) ** 2;
            if (d <= r2) visit(i, d);
          }
  }
}

/** Gewichten van het lijf overnemen, de vier zwaarste, samen 1. */
export function takeWeights(field: Influence, body: Mesh, count: number): { joints: Uint16Array; weights: Float64Array } {
  const joints = new Uint16Array(count * 4);
  const weights = new Float64Array(count * 4);
  const mass = new Map<number, number>();
  for (let i = 0; i < count; i++) {
    mass.clear();
    for (let k = field.from[i]; k < field.from[i + 1]; k++) {
      const j = field.index[k];
      for (let c = 0; c < 4; c++) {
        const w = body.weights[j * 4 + c] * field.weight[k];
        if (w > 0) mass.set(body.joints[j * 4 + c], (mass.get(body.joints[j * 4 + c]) ?? 0) + w);
      }
    }
    putTop(mass, joints, weights, i);
  }
  return { joints, weights };
}

export function putTop(mass: Map<number, number>, joints: Uint16Array, weights: Float64Array, i: number): void {
  const top = [...mass].sort((a, b) => b[1] - a[1]).slice(0, 4);
  const sum = top.reduce((s, [, w]) => s + w, 0);
  for (let c = 0; c < 4; c++) {
    joints[i * 4 + c] = top[c]?.[0] ?? 0;
    weights[i * 4 + c] = sum > 0 ? (top[c]?.[1] ?? 0) / sum : c === 0 ? 1 : 0;
  }
}

/** Verschuif de stof met een verschuiving die per punt van het lijf bekend is. */
export function follow(field: Influence, shift: Float64Array, points: Float64Array): void {
  for (let i = 0; i * 3 < points.length; i++)
    for (let k = field.from[i]; k < field.from[i + 1]; k++) {
      const w = field.weight[k];
      const j = field.index[k] * 3;
      points[i * 3] += w * shift[j];
      points[i * 3 + 1] += w * shift[j + 1];
      points[i * 3 + 2] += w * shift[j + 2];
    }
}
