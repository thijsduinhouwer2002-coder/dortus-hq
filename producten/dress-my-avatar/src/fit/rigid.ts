import type { Figure } from "../model";
import { putTop } from "./field";
import type { Mesh } from "./mesh";

const HARD = /button|buckle|metal|zip|buttn|ring|badge|pin\b|stud|plastic|gear|armor|armour|glass|chain|ボタン|金具|バックル|金属/i;
const SOFT = /skirt|spring|ribbon|cloth_only/i;

/**
 * Losse stukjes die niet mogen vervormen, als lijsten met punten. Een los stuk is hard als het klein is (knoop, gesp),
 * of als het materiaal naar metaal of plastic heet en het niet om het lijf heen zit.
 */
export function hardParts(cloth: Mesh, garment: Figure, height: number): number[][] {
  const named = new Uint8Array(cloth.count);
  for (const { surface, map } of cloth.origin) {
    const s = garment.surfaces[surface];
    const name = `${garment.materials[s.material]?.name ?? ""} ${s.name}`;
    if (HARD.test(name) && !SOFT.test(name)) for (const at of map) if (at >= 0) named[at] = 1;
  }
  const seen = new Uint8Array(cloth.count);
  const out: number[][] = [];
  for (let s = 0; s < cloth.count; s++) {
    if (seen[s]) continue;
    seen[s] = 1;
    const part = [s];
    for (let q = 0; q < part.length; q++)
      for (let k = cloth.from[part[q]]; k < cloth.from[part[q] + 1]; k++) {
        const j = cloth.links[k];
        if (!seen[j]) {
          seen[j] = 1;
          part.push(j);
        }
      }
    if (part.length < 3) continue;
    const low = [Infinity, Infinity, Infinity];
    const high = [-Infinity, -Infinity, -Infinity];
    let hard = 0;
    for (const i of part) {
      hard += named[i];
      for (let k = 0; k < 3; k++) {
        low[k] = Math.min(low[k], cloth.positions[i * 3 + k]);
        high[k] = Math.max(high[k], cloth.positions[i * 3 + k]);
      }
    }
    const size = Math.hypot(high[0] - low[0], high[1] - low[1], high[2] - low[2]);
    if (size < 0.035 * height || (hard > part.length / 2 && size < 0.3 * height)) out.push(part);
  }
  return out;
}

/** Legt elk hard stuk in zijn oude vorm terug: alleen verplaatst, gedraaid en als geheel geschaald. */
export function keepShape(parts: number[][], before: ArrayLike<number>, points: Float64Array): void {
  for (const part of parts) {
    const a = [0, 0, 0];
    const b = [0, 0, 0];
    for (const i of part)
      for (let k = 0; k < 3; k++) {
        a[k] += before[i * 3 + k] / part.length;
        b[k] += points[i * 3 + k] / part.length;
      }
    const h = new Float64Array(9);
    let from = 0;
    let to = 0;
    for (const i of part)
      for (let r = 0; r < 3; r++) {
        const u = before[i * 3 + r] - a[r];
        from += u * u;
        to += (points[i * 3 + r] - b[r]) ** 2;
        for (let c = 0; c < 3; c++) h[r * 3 + c] += u * (points[i * 3 + c] - b[c]);
      }
    if (from <= 0 || to <= 0) continue;
    const scale = Math.sqrt(to / from);
    const m = bestTurn(h);
    for (const i of part) {
      const x = before[i * 3] - a[0];
      const y = before[i * 3 + 1] - a[1];
      const z = before[i * 3 + 2] - a[2];
      for (let r = 0; r < 3; r++) points[i * 3 + r] = b[r] + scale * (m[r * 3] * x + m[r * 3 + 1] * y + m[r * 3 + 2] * z);
    }
  }
}

/** Eén gewicht voor het hele stuk, anders verbuigt het alsnog zodra de figuur beweegt. */
export function oneWeight(parts: number[][], joints: Uint16Array, weights: Float64Array): void {
  const mass = new Map<number, number>();
  for (const part of parts) {
    mass.clear();
    for (const i of part)
      for (let c = 0; c < 4; c++) {
        const w = weights[i * 4 + c];
        if (w > 0) mass.set(joints[i * 4 + c], (mass.get(joints[i * 4 + c]) ?? 0) + w);
      }
    putTop(mass, joints, weights, part[0]);
    for (const i of part) {
      joints.copyWithin(i * 4, part[0] * 4, part[0] * 4 + 4);
      weights.copyWithin(i * 4, part[0] * 4, part[0] * 4 + 4);
    }
  }
}

/** Beste draaiing volgens Horn: de grootste eigenvector van een 4 bij 4 matrix, hier met Jacobi. */
function bestTurn(h: Float64Array): number[] {
  const [xx, xy, xz, yx, yy, yz, zx, zy, zz] = h;
  const n = [
    [xx + yy + zz, yz - zy, zx - xz, xy - yx],
    [yz - zy, xx - yy - zz, xy + yx, zx + xz],
    [zx - xz, xy + yx, yy - xx - zz, yz + zy],
    [xy - yx, zx + xz, yz + zy, zz - xx - yy],
  ];
  const v = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]];
  for (let sweep = 0; sweep < 20; sweep++)
    for (let p = 0; p < 3; p++)
      for (let q = p + 1; q < 4; q++) {
        if (Math.abs(n[p][q]) < 1e-18) continue;
        const theta = (n[q][q] - n[p][p]) / (2 * n[p][q]);
        const t = (theta >= 0 ? 1 : -1) / (Math.abs(theta) + Math.sqrt(theta * theta + 1));
        const c = 1 / Math.sqrt(t * t + 1);
        const s = t * c;
        for (let k = 0; k < 4; k++) {
          const a = n[k][p];
          const b = n[k][q];
          n[k][p] = c * a - s * b;
          n[k][q] = s * a + c * b;
        }
        for (let k = 0; k < 4; k++) {
          const a = n[p][k];
          const b = n[q][k];
          n[p][k] = c * a - s * b;
          n[q][k] = s * a + c * b;
          const d = v[k][p];
          const e = v[k][q];
          v[k][p] = c * d - s * e;
          v[k][q] = s * d + c * e;
        }
      }
  let best = 0;
  for (let k = 1; k < 4; k++) if (n[k][k] > n[best][best]) best = k;
  const [w, x, y, z] = [v[0][best], v[1][best], v[2][best], v[3][best]];
  return [
    1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w),
    2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w),
    2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y),
  ];
}
