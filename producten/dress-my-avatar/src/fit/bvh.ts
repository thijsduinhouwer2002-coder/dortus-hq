/** Zoekboom over driehoeken: dichtstbijzijnde punt en straal. Werkt op losse getallenlijsten. */

export type Hit = { tri: number; distance: number; x: number; y: number; z: number; u: number; v: number; w: number };

const LEAF = 6;

export class TriangleTree {
  private readonly order: Uint32Array;
  /** Zes getallen per knoop: kleinste en grootste hoek. */
  private readonly boxes: Float64Array;
  /** Per knoop: begin in `order` en aantal (blad), of nummer van het tweede kind en 0. */
  private readonly start: Int32Array;
  private readonly count: Int32Array;
  private used = 0;
  private readonly stack = new Int32Array(128);
  private readonly stackDistance = new Float64Array(128);
  readonly hit: Hit = { tri: -1, distance: Infinity, x: 0, y: 0, z: 0, u: 0, v: 0, w: 0 };
  /** Waar de laatste straal insloeg. */
  readonly struck = { tri: -1, v: 0, w: 0 };
  readonly positions: ArrayLike<number>;
  readonly indices: ArrayLike<number>;
  /** Eigenschappen per driehoek als bits; een zoekopdracht kan bits overslaan. */
  readonly classes: Uint8Array | undefined;

  constructor(positions: ArrayLike<number>, indices: ArrayLike<number>, classes?: Uint8Array) {
    this.positions = positions;
    this.indices = indices;
    this.classes = classes;
    const n = Math.floor(indices.length / 3);
    this.order = new Uint32Array(n);
    const centers = new Float64Array(n * 3);
    for (let t = 0; t < n; t++) {
      this.order[t] = t;
      for (let k = 0; k < 3; k++)
        centers[t * 3 + k] =
          positions[indices[t * 3] * 3 + k] + positions[indices[t * 3 + 1] * 3 + k] + positions[indices[t * 3 + 2] * 3 + k];
    }
    const nodes = Math.max(1, 2 * n);
    this.boxes = new Float64Array(nodes * 6);
    this.start = new Int32Array(nodes);
    this.count = new Int32Array(nodes);
    if (n > 0) this.build(0, n, centers);
  }

  private build(from: number, to: number, centers: Float64Array): number {
    const node = this.used++;
    const { boxes, order, positions, indices } = this;
    const b = node * 6;
    for (let k = 0; k < 3; k++) {
      boxes[b + k] = Infinity;
      boxes[b + 3 + k] = -Infinity;
    }
    const low = [Infinity, Infinity, Infinity];
    const high = [-Infinity, -Infinity, -Infinity];
    for (let i = from; i < to; i++) {
      const t = order[i];
      for (let k = 0; k < 3; k++) {
        for (let c = 0; c < 3; c++) {
          const x = positions[indices[t * 3 + c] * 3 + k];
          if (x < boxes[b + k]) boxes[b + k] = x;
          if (x > boxes[b + 3 + k]) boxes[b + 3 + k] = x;
        }
        const m = centers[t * 3 + k];
        if (m < low[k]) low[k] = m;
        if (m > high[k]) high[k] = m;
      }
    }
    if (to - from <= LEAF) {
      this.start[node] = from;
      this.count[node] = to - from;
      return node;
    }
    let axis = 0;
    if (high[1] - low[1] > high[axis] - low[axis]) axis = 1;
    if (high[2] - low[2] > high[axis] - low[axis]) axis = 2;
    order.subarray(from, to).sort((p, q) => centers[p * 3 + axis] - centers[q * 3 + axis] || p - q);
    const middle = (from + to) >> 1;
    this.build(from, middle, centers);
    this.start[node] = this.build(middle, to, centers);
    this.count[node] = 0;
    return node;
  }

  private boxDistance(node: number, x: number, y: number, z: number): number {
    const b = this.boxes;
    const o = node * 6;
    const dx = x < b[o] ? b[o] - x : x > b[o + 3] ? x - b[o + 3] : 0;
    const dy = y < b[o + 1] ? b[o + 1] - y : y > b[o + 4] ? y - b[o + 4] : 0;
    const dz = z < b[o + 2] ? b[o + 2] - z : z > b[o + 5] ? z - b[o + 5] : 0;
    return dx * dx + dy * dy + dz * dz;
  }

  /** Dichtstbijzijnde punt binnen `reach`. Het antwoord staat in `this.hit` tot de volgende vraag. */
  closest(x: number, y: number, z: number, reach = Infinity, skip = 0): Hit | undefined {
    if (this.used === 0) return undefined;
    const { stack, stackDistance, hit, order, indices, positions, classes } = this;
    let best = reach * reach;
    let found = false;
    let top = 0;
    stack[top] = 0;
    stackDistance[top++] = this.boxDistance(0, x, y, z);
    while (top > 0) {
      const node = stack[--top];
      if (stackDistance[top] >= best) continue;
      if (this.count[node] === 0) {
        const left = node + 1;
        const right = this.start[node];
        const dl = this.boxDistance(left, x, y, z);
        const dr = this.boxDistance(right, x, y, z);
        const near = dl <= dr ? left : right;
        const far = dl <= dr ? right : left;
        if (Math.max(dl, dr) < best) {
          stack[top] = far;
          stackDistance[top++] = Math.max(dl, dr);
        }
        if (Math.min(dl, dr) < best) {
          stack[top] = near;
          stackDistance[top++] = Math.min(dl, dr);
        }
        continue;
      }
      for (let i = this.start[node], e = i + this.count[node]; i < e; i++) {
        const t = order[i];
        if (skip && classes && classes[t] & skip) continue;
        const d = closestOnTriangle(positions, indices[t * 3], indices[t * 3 + 1], indices[t * 3 + 2], x, y, z);
        if (d < best) {
          best = d;
          found = true;
          hit.tri = t;
          hit.x = near3.x;
          hit.y = near3.y;
          hit.z = near3.z;
          hit.u = near3.u;
          hit.v = near3.v;
          hit.w = near3.w;
        }
      }
    }
    if (!found) return undefined;
    hit.distance = Math.sqrt(best);
    return hit;
  }

  /** Eerste snijpunt langs een straal (richting met lengte 1), tot `reach`. Geeft de afstand, of -1. */
  ray(ox: number, oy: number, oz: number, dx: number, dy: number, dz: number, reach: number): number {
    if (this.used === 0) return -1;
    const { stack, order, indices, positions: p, boxes } = this;
    const ix = 1 / dx;
    const iy = 1 / dy;
    const iz = 1 / dz;
    let best = reach;
    let found = false;
    let top = 0;
    stack[top++] = 0;
    while (top > 0) {
      const node = stack[--top];
      const b = node * 6;
      const x1 = (boxes[b] - ox) * ix;
      const x2 = (boxes[b + 3] - ox) * ix;
      const y1 = (boxes[b + 1] - oy) * iy;
      const y2 = (boxes[b + 4] - oy) * iy;
      const z1 = (boxes[b + 2] - oz) * iz;
      const z2 = (boxes[b + 5] - oz) * iz;
      const enter = Math.max(Math.min(x1, x2), Math.min(y1, y2), Math.min(z1, z2), 0);
      const leave = Math.min(Math.max(x1, x2), Math.max(y1, y2), Math.max(z1, z2), best);
      if (enter > leave) continue;
      if (this.count[node] === 0) {
        stack[top++] = this.start[node];
        stack[top++] = node + 1;
        continue;
      }
      for (let i = this.start[node], e = i + this.count[node]; i < e; i++) {
        const t = order[i] * 3;
        const a = indices[t] * 3;
        const c = indices[t + 1] * 3;
        const d = indices[t + 2] * 3;
        const e1x = p[c] - p[a];
        const e1y = p[c + 1] - p[a + 1];
        const e1z = p[c + 2] - p[a + 2];
        const e2x = p[d] - p[a];
        const e2y = p[d + 1] - p[a + 1];
        const e2z = p[d + 2] - p[a + 2];
        const px = dy * e2z - dz * e2y;
        const py = dz * e2x - dx * e2z;
        const pz = dx * e2y - dy * e2x;
        const det = e1x * px + e1y * py + e1z * pz;
        if (Math.abs(det) < 1e-14) continue;
        const inv = 1 / det;
        const tx = ox - p[a];
        const ty = oy - p[a + 1];
        const tz = oz - p[a + 2];
        const u = (tx * px + ty * py + tz * pz) * inv;
        if (u < -1e-6 || u > 1 + 1e-6) continue;
        const qx = ty * e1z - tz * e1y;
        const qy = tz * e1x - tx * e1z;
        const qz = tx * e1y - ty * e1x;
        const v = (dx * qx + dy * qy + dz * qz) * inv;
        if (v < -1e-6 || u + v > 1 + 1e-6) continue;
        const s = (e2x * qx + e2y * qy + e2z * qz) * inv;
        if (s >= 0 && s < best) {
          best = s;
          found = true;
          this.struck.tri = order[i];
          this.struck.v = u;
          this.struck.w = v;
        }
      }
    }
    return found ? best : -1;
  }
}

const near3 = { x: 0, y: 0, z: 0, u: 0, v: 0, w: 0 };

/** Afstand in het kwadraat van een punt tot een driehoek; het punt zelf komt in `near3`. */
function closestOnTriangle(p: ArrayLike<number>, ia: number, ib: number, ic: number, x: number, y: number, z: number): number {
  const a = ia * 3;
  const b = ib * 3;
  const c = ic * 3;
  const abx = p[b] - p[a];
  const aby = p[b + 1] - p[a + 1];
  const abz = p[b + 2] - p[a + 2];
  const acx = p[c] - p[a];
  const acy = p[c + 1] - p[a + 1];
  const acz = p[c + 2] - p[a + 2];
  const apx = x - p[a];
  const apy = y - p[a + 1];
  const apz = z - p[a + 2];
  const d1 = abx * apx + aby * apy + abz * apz;
  const d2 = acx * apx + acy * apy + acz * apz;
  let v = 0;
  let w = 0;
  if (d1 > 0 || d2 > 0) {
    const bpx = x - p[b];
    const bpy = y - p[b + 1];
    const bpz = z - p[b + 2];
    const d3 = abx * bpx + aby * bpy + abz * bpz;
    const d4 = acx * bpx + acy * bpy + acz * bpz;
    const cpx = x - p[c];
    const cpy = y - p[c + 1];
    const cpz = z - p[c + 2];
    const d5 = abx * cpx + aby * cpy + abz * cpz;
    const d6 = acx * cpx + acy * cpy + acz * cpz;
    const vc = d1 * d4 - d3 * d2;
    const vb = d5 * d2 - d1 * d6;
    const va = d3 * d6 - d5 * d4;
    if (d3 >= 0 && d4 <= d3) v = 1;
    else if (d6 >= 0 && d5 <= d6) w = 1;
    else if (vc <= 0 && d1 >= 0 && d3 <= 0) v = d1 / (d1 - d3 || 1);
    else if (vb <= 0 && d2 >= 0 && d6 <= 0) w = d2 / (d2 - d6 || 1);
    else if (va <= 0 && d4 - d3 >= 0 && d5 - d6 >= 0) {
      w = (d4 - d3) / (d4 - d3 + (d5 - d6) || 1);
      v = 1 - w;
    } else {
      const sum = va + vb + vc || 1;
      v = vb / sum;
      w = vc / sum;
    }
  }
  near3.x = p[a] + abx * v + acx * w;
  near3.y = p[a + 1] + aby * v + acy * w;
  near3.z = p[a + 2] + abz * v + acz * w;
  near3.u = 1 - v - w;
  near3.v = v;
  near3.w = w;
  const dx = x - near3.x;
  const dy = y - near3.y;
  const dz = z - near3.z;
  return dx * dx + dy * dy + dz * dz;
}
