/** Zoekt snel waar een rechte lijn door de stof gaat. De indeling wordt een keer gemaakt en per houding bijgewerkt. */
export type Crossing = {
  /** Plek op de lijn: 0 is het begin, 1 het eind. */
  t: number;
  /** Waar: de lijn gaat van binnen naar buiten door de stof. Onwaar: van buiten naar binnen. */
  out: boolean;
  triangle: number;
};

const LEAF = 4;

export class Cloth {
  readonly triangles: Uint32Array;
  points: Float32Array;
  private readonly order: Uint32Array;
  /** Per vak: links, rechts (of -1 en het begin in `order`), aantal. */
  private readonly nodes: Int32Array;
  private readonly boxes: Float32Array;
  private count = 0;

  constructor(points: Float32Array, triangles: Uint32Array) {
    this.points = points;
    this.triangles = triangles;
    const n = triangles.length / 3;
    this.order = Uint32Array.from({ length: n }, (_, i) => i);
    this.nodes = new Int32Array(Math.max(1, 2 * n) * 3);
    this.boxes = new Float32Array(Math.max(1, 2 * n) * 6);
    const middles = new Float32Array(n * 3);
    for (let i = 0; i < n; i++)
      for (let a = 0; a < 3; a++)
        middles[i * 3 + a] =
          (points[triangles[i * 3]! * 3 + a]! +
            points[triangles[i * 3 + 1]! * 3 + a]! +
            points[triangles[i * 3 + 2]! * 3 + a]!) /
          3;
    if (n) this.split(0, n, middles);
    this.move(points);
  }

  private split(from: number, to: number, middles: Float32Array): number {
    const node = this.count++;
    if (to - from <= LEAF) {
      this.nodes.set([-1, from, to - from], node * 3);
      return node;
    }
    let axis = 0;
    let widest = -1;
    for (let a = 0; a < 3; a++) {
      let low = Infinity;
      let high = -Infinity;
      for (let i = from; i < to; i++) {
        const v = middles[this.order[i]! * 3 + a]!;
        if (v < low) low = v;
        if (v > high) high = v;
      }
      if (high - low > widest) {
        widest = high - low;
        axis = a;
      }
    }
    this.order.subarray(from, to).sort((p, q) => middles[p * 3 + axis]! - middles[q * 3 + axis]!);
    const half = (from + to) >> 1;
    const left = this.split(from, half, middles);
    const right = this.split(half, to, middles);
    this.nodes.set([left, right, 0], node * 3);
    return node;
  }

  /** Zelfde stof, andere houding. */
  move(points: Float32Array) {
    this.points = points;
    const { nodes, boxes, order, triangles } = this;
    for (let node = this.count - 1; node >= 0; node--) {
      const left = nodes[node * 3]!;
      const right = nodes[node * 3 + 1]!;
      for (let a = 0; a < 3; a++) {
        let low = Infinity;
        let high = -Infinity;
        if (left < 0) {
          const end = right + nodes[node * 3 + 2]!;
          for (let i = right; i < end; i++)
            for (let k = 0; k < 3; k++) {
              const v = points[triangles[order[i]! * 3 + k]! * 3 + a]!;
              if (v < low) low = v;
              if (v > high) high = v;
            }
        } else {
          low = Math.min(boxes[left * 6 + a]!, boxes[right * 6 + a]!);
          high = Math.max(boxes[left * 6 + a + 3]!, boxes[right * 6 + a + 3]!);
        }
        boxes[node * 6 + a] = low - 1e-6;
        boxes[node * 6 + a + 3] = high + 1e-6;
      }
    }
  }

  /** Alle plekken waar de lijn van `from` met richting en lengte `along` door de stof gaat, op volgorde. */
  along(from: ArrayLike<number>, along: ArrayLike<number>): Crossing[] {
    const found: Crossing[] = [];
    if (!this.count) return found;
    const { nodes, boxes, order, triangles: tri, points: p } = this;
    const stack = [0];
    const dx = along[0]!;
    const dy = along[1]!;
    const dz = along[2]!;
    while (stack.length) {
      const node = stack.pop()!;
      let near = 0;
      let far = 1;
      for (let a = 0; a < 3 && near <= far; a++) {
        const d = along[a]!;
        const low = boxes[node * 6 + a]! - from[a]!;
        const high = boxes[node * 6 + a + 3]! - from[a]!;
        if (d === 0) {
          if (low > 0 || high < 0) near = 2;
        } else {
          near = Math.max(near, Math.min(low / d, high / d));
          far = Math.min(far, Math.max(low / d, high / d));
        }
      }
      if (near > far) continue;
      const left = nodes[node * 3]!;
      if (left >= 0) {
        stack.push(left, nodes[node * 3 + 1]!);
        continue;
      }
      const start = nodes[node * 3 + 1]!;
      const end = start + nodes[node * 3 + 2]!;
      for (let i = start; i < end; i++) {
        const triangle = order[i]!;
        const a = tri[triangle * 3]! * 3;
        const b = tri[triangle * 3 + 1]! * 3;
        const c = tri[triangle * 3 + 2]! * 3;
        const e1x = p[b]! - p[a]!;
        const e1y = p[b + 1]! - p[a + 1]!;
        const e1z = p[b + 2]! - p[a + 2]!;
        const e2x = p[c]! - p[a]!;
        const e2y = p[c + 1]! - p[a + 1]!;
        const e2z = p[c + 2]! - p[a + 2]!;
        const nx = e1y * e2z - e1z * e2y;
        const ny = e1z * e2x - e1x * e2z;
        const nz = e1x * e2y - e1y * e2x;
        const facing = nx * dx + ny * dy + nz * dz;
        if (facing === 0) continue;
        const sx = from[0]! - p[a]!;
        const sy = from[1]! - p[a + 1]!;
        const sz = from[2]! - p[a + 2]!;
        const t = -(nx * sx + ny * sy + nz * sz) / facing;
        if (t < 0 || t > 1) continue;
        const qx = sy * dz - sz * dy;
        const qy = sz * dx - sx * dz;
        const qz = sx * dy - sy * dx;
        const u = -(e2x * qx + e2y * qy + e2z * qz) / facing;
        const v = (e1x * qx + e1y * qy + e1z * qz) / facing;
        // Een lijn precies over een naad telt liever bij twee driehoeken dan bij geen enkele.
        if (u < -1e-5 || v < -1e-5 || u + v > 1 + 1e-5) continue;
        found.push({ t, out: facing > 0, triangle });
      }
    }
    return found.sort((a, b) => a.t - b.t);
  }
}
