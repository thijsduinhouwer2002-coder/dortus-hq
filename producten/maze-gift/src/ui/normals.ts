import type { Part } from "../model";

/** Lange driehoeken die lager zijn dan dit (mm) hebben door afronding geen betrouwbare richting. */
const SLIVER = 0.15;
const LONG = 40;

/**
 * Losse driehoeken met een lichtrichting per hoek: vloeiend over ronde vlakken, scherp op randen
 * die sterker knikken dan `crease` (radialen). Grote driehoeken tellen zwaarder mee.
 */
export function shade({ positions: p, indices }: Part, crease: number): { positions: Float32Array; normals: Float32Array } {
  const triangles = indices.length / 3;
  const face = new Float64Array(indices.length);
  const area = new Float64Array(triangles);
  const thin = new Uint8Array(triangles);
  const start = new Uint32Array(p.length / 3 + 1);
  for (let t = 0; t < triangles; t++) {
    const a = indices[t * 3]! * 3, b = indices[t * 3 + 1]! * 3, c = indices[t * 3 + 2]! * 3;
    const ux = p[b]! - p[a]!, uy = p[b + 1]! - p[a + 1]!, uz = p[b + 2]! - p[a + 2]!;
    const vx = p[c]! - p[a]!, vy = p[c + 1]! - p[a + 1]!, vz = p[c + 2]! - p[a + 2]!;
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
    const size = Math.hypot(nx, ny, nz);
    const longest = Math.max(Math.hypot(ux, uy, uz), Math.hypot(vx, vy, vz), Math.hypot(vx - ux, vy - uy, vz - uz));
    face.set([nx / (size || 1), ny / (size || 1), nz / (size || 1)], t * 3);
    area[t] = size;
    thin[t] = size === 0 || (size < SLIVER * longest && size * LONG < longest * longest) ? 1 : 0;
    for (let k = 0; k < 3; k++) start[indices[t * 3 + k]! + 1]!++;
  }
  for (let i = 1; i < start.length; i++) start[i]! += start[i - 1]!;
  const around = new Uint32Array(indices.length);
  const filled = start.slice();
  for (let i = 0; i < indices.length; i++) around[filled[indices[i]!]!++] = Math.floor(i / 3);

  // Een dun driehoekje neemt de richting over van de buur aan zijn langste rand.
  const guide = Uint32Array.from({ length: triangles }, (_, t) => {
    let at = t;
    for (let hop = 0; hop < 12 && thin[at]; hop++) {
      const next = acrossLongestEdge(at);
      if (next === undefined) break;
      at = next;
    }
    return at;
  });

  function acrossLongestEdge(t: number): number | undefined {
    let longest = -1, from = 0, to = 0;
    for (let k = 0; k < 3; k++) {
      const a = indices[t * 3 + k]!, b = indices[t * 3 + ((k + 1) % 3)]!;
      const length = Math.hypot(p[a * 3]! - p[b * 3]!, p[a * 3 + 1]! - p[b * 3 + 1]!, p[a * 3 + 2]! - p[b * 3 + 2]!);
      if (length > longest) [longest, from, to] = [length, a, b];
    }
    for (let k = start[from]!; k < start[from + 1]!; k++) {
      const other = around[k]!;
      if (other !== t && indices.subarray(other * 3, other * 3 + 3).includes(to)) return other;
    }
    return undefined;
  }

  const limit = Math.cos(crease);
  const outPositions = new Float32Array(indices.length * 3);
  const normals = new Float32Array(indices.length * 3);
  for (let i = 0; i < indices.length; i++) {
    const own = guide[Math.floor(i / 3)]! * 3;
    const point = indices[i]!;
    let x = 0, y = 0, z = 0;
    for (let k = start[point]!; k < start[point + 1]!; k++) {
      const t = around[k]!;
      const fx = face[t * 3]!, fy = face[t * 3 + 1]!, fz = face[t * 3 + 2]!;
      const same = fx * face[own]! + fy * face[own + 1]! + fz * face[own + 2]! >= limit;
      if (thin[t] || !same) continue;
      x += fx * area[t]!;
      y += fy * area[t]!;
      z += fz * area[t]!;
    }
    if (x === 0 && y === 0 && z === 0) [x, y, z] = [face[own]!, face[own + 1]!, face[own + 2]!];
    const length = Math.hypot(x, y, z) || 1;
    normals.set([x / length, y / length, z / length], i * 3);
    outPositions.set([p[point * 3]!, p[point * 3 + 1]!, p[point * 3 + 2]!], i * 3);
  }
  return { positions: outPositions, normals };
}
