import { clearOfPlane, readPlanes, trianglesCross, trianglesSquared } from "./triangles";

const LEAF = 4;

/** Een verplaatsing en draaiing: drie rijen van vier getallen, de vierde is de verschuiving. */
export type Matrix = readonly number[];

/**
 * Driehoeken in een boom van dozen. Daarmee vind je snel welke driehoeken dicht bij elkaar liggen,
 * zonder elk stel te hoeven meten.
 */
export class Tree {
  /** Negen getallen per driehoek, op volgorde van de boom. */
  readonly triangles: Float64Array;
  /** Vier getallen per driehoek: het vlak waar hij in ligt. */
  private readonly planes: Float64Array;
  /** Welke oorspronkelijke driehoek op elke plek staat. */
  readonly order: Uint32Array;
  readonly count: number;
  /** Per doos: laagste x, y, z en hoogste x, y, z. */
  readonly boxes: Float64Array;
  /** Per doos: eerste driehoek en aantal. Aantal 0 betekent dat er twee dozen onder zitten. */
  private readonly first: Uint32Array;
  private readonly size: Uint32Array;
  /** Per doos met dozen eronder: nummer van de tweede. De eerste staat er altijd direct na. */
  private readonly second: Uint32Array;
  private nodes = 0;

  constructor(source: Float64Array) {
    const count = source.length / 9;
    this.count = count;
    this.order = Uint32Array.from({ length: count }, (_, i) => i);
    const limit = Math.max(1, 2 * count);
    this.boxes = new Float64Array(limit * 6);
    this.first = new Uint32Array(limit);
    this.size = new Uint32Array(limit);
    this.second = new Uint32Array(limit);

    const centers = new Float64Array(count * 3);
    for (let t = 0; t < count; t++) {
      for (let k = 0; k < 3; k++) {
        centers[t * 3 + k] = source[t * 9 + k]! + source[t * 9 + 3 + k]! + source[t * 9 + 6 + k]!;
      }
    }
    this.split(centers, 0, count);

    this.triangles = new Float64Array(source.length);
    for (let i = 0; i < count; i++) {
      const from = this.order[i]! * 9;
      this.triangles.set(source.subarray(from, from + 9), i * 9);
    }
    this.planes = new Float64Array(count * 4);
    this.fit();
  }

  private split(centers: Float64Array, from: number, to: number): number {
    const node = this.nodes++;
    this.first[node] = from;
    if (to - from <= LEAF) {
      this.size[node] = to - from;
      return node;
    }
    let axis = 0, widest = -1;
    for (let k = 0; k < 3; k++) {
      let low = Infinity, high = -Infinity;
      for (let i = from; i < to; i++) {
        const c = centers[this.order[i]! * 3 + k]!;
        if (c < low) low = c;
        if (c > high) high = c;
      }
      if (high - low > widest) {
        widest = high - low;
        axis = k;
      }
    }
    const middle = (from + to) >> 1;
    this.order.subarray(from, to).sort((a, b) => centers[a * 3 + axis]! - centers[b * 3 + axis]!);
    this.split(centers, from, middle);
    this.second[node] = this.split(centers, middle, to);
    return node;
  }

  /** Rekent de vlakken uit en maakt alle dozen weer precies passend om de driehoeken. */
  private fit(): void {
    const { boxes, triangles } = this;
    readPlanes(triangles, this.planes);
    for (let node = this.nodes - 1; node >= 0; node--) {
      const box = node * 6;
      const size = this.size[node]!;
      if (size > 0 || this.count === 0) {
        for (let k = 0; k < 3; k++) {
          let low = Infinity, high = -Infinity;
          const start = this.first[node]! * 9;
          for (let i = start + k; i < start + size * 9; i += 3) {
            const value = triangles[i]!;
            if (value < low) low = value;
            if (value > high) high = value;
          }
          boxes[box + k] = low;
          boxes[box + 3 + k] = high;
        }
      } else {
        const a = (node + 1) * 6, b = this.second[node]! * 6;
        for (let k = 0; k < 3; k++) {
          boxes[box + k] = Math.min(boxes[a + k]!, boxes[b + k]!);
          boxes[box + 3 + k] = Math.max(boxes[a + 3 + k]!, boxes[b + 3 + k]!);
        }
      }
    }
  }

  /** Een kopie die met `moveFrom` telkens in een andere stand gezet kan worden. */
  clone(): Tree {
    return Object.assign(Object.create(Tree.prototype) as Tree, this, {
      triangles: this.triangles.slice(),
      planes: this.planes.slice(),
      boxes: this.boxes.slice(),
    });
  }

  /** Zet deze kopie neer als `original`, verplaatst met `m`. */
  moveFrom(original: Tree, m: Matrix): void {
    const from = original.triangles, to = this.triangles;
    const [a, b, c, d, e, f, g, h, i, j, k, l] = m as number[] as [
      number, number, number, number, number, number, number, number, number, number, number, number,
    ];
    for (let n = 0; n < from.length; n += 3) {
      const x = from[n]!, y = from[n + 1]!, z = from[n + 2]!;
      to[n] = a * x + b * y + c * z + d;
      to[n + 1] = e * x + f * y + g * z + h;
      to[n + 2] = i * x + j * y + k * z + l;
    }
    this.fit();
  }

  /** Ligt een punt binnen het dichte lichaam? Telt in drie richtingen hoe vaak je de wand kruist. */
  contains(x: number, y: number, z: number): boolean {
    const b = this.boxes;
    if (x < b[0]! || y < b[1]! || z < b[2]! || x > b[3]! || y > b[4]! || z > b[5]!) return false;
    let votes = 0;
    votes += this.crossings(x, y, z, 0.5773, 0.6123, 0.5402) & 1;
    votes += this.crossings(x, y, z, -0.7071, 0.3187, 0.6312) & 1;
    if (votes !== 1) return votes === 2;
    return (this.crossings(x, y, z, 0.2113, -0.8419, -0.4965) & 1) === 1;
  }

  private crossings(x: number, y: number, z: number, dx: number, dy: number, dz: number): number {
    const { boxes, triangles: t } = this;
    const stack = [0];
    let hits = 0;
    while (stack.length > 0) {
      const node = stack.pop()!;
      const box = node * 6;
      const x0 = (boxes[box]! - x) / dx, x1 = (boxes[box + 3]! - x) / dx;
      const y0 = (boxes[box + 1]! - y) / dy, y1 = (boxes[box + 4]! - y) / dy;
      const z0 = (boxes[box + 2]! - z) / dz, z1 = (boxes[box + 5]! - z) / dz;
      const enter = Math.max(0, Math.min(x0, x1), Math.min(y0, y1), Math.min(z0, z1));
      const leave = Math.min(Math.max(x0, x1), Math.max(y0, y1), Math.max(z0, z1));
      if (enter > leave + 1e-9) continue;
      const size = this.size[node]!;
      if (size === 0) {
        stack.push(node + 1, this.second[node]!);
        continue;
      }
      const start = this.first[node]! * 9;
      for (let i = start; i < start + size * 9; i += 9) {
        const ux = t[i + 3]! - t[i]!, uy = t[i + 4]! - t[i + 1]!, uz = t[i + 5]! - t[i + 2]!;
        const vx = t[i + 6]! - t[i]!, vy = t[i + 7]! - t[i + 1]!, vz = t[i + 8]! - t[i + 2]!;
        const px = dy * vz - dz * vy, py = dz * vx - dx * vz, pz = dx * vy - dy * vx;
        const determinant = ux * px + uy * py + uz * pz;
        if (determinant === 0) continue;
        const wx = x - t[i]!, wy = y - t[i + 1]!, wz = z - t[i + 2]!;
        const u = (wx * px + wy * py + wz * pz) / determinant;
        if (u < 0 || u > 1) continue;
        const qx = wy * uz - wz * uy, qy = wz * ux - wx * uz, qz = wx * uy - wy * ux;
        const v = (dx * qx + dy * qy + dz * qz) / determinant;
        if (v < 0 || u + v > 1) continue;
        if ((vx * qx + vy * qy + vz * qz) / determinant > 0) hits++;
      }
    }
    return hits;
  }

  /** De eerste driehoek die een straal raakt tussen `from` en `limit`, met de afstand. De richting moet lengte 1 hebben. */
  firstHit(origin: readonly number[], direction: readonly number[], from: number, limit = Infinity): { distance: number; at: number } | undefined {
    const { boxes, triangles: t } = this;
    const [x, y, z] = origin as [number, number, number];
    // Precies langs een as zou delen door nul geven.
    const [dx, dy, dz] = direction.map((d) => (Math.abs(d) < 1e-12 ? 1e-12 : d)) as [number, number, number];
    const stack = [0];
    let best = limit, at = -1;
    while (stack.length > 0) {
      const node = stack.pop()!;
      const box = node * 6;
      const x0 = (boxes[box]! - x) / dx, x1 = (boxes[box + 3]! - x) / dx;
      const y0 = (boxes[box + 1]! - y) / dy, y1 = (boxes[box + 4]! - y) / dy;
      const z0 = (boxes[box + 2]! - z) / dz, z1 = (boxes[box + 5]! - z) / dz;
      const enter = Math.max(from, Math.min(x0, x1), Math.min(y0, y1), Math.min(z0, z1));
      const leave = Math.min(best, Math.max(x0, x1), Math.max(y0, y1), Math.max(z0, z1));
      if (enter > leave + 1e-9) continue;
      const size = this.size[node]!;
      if (size === 0) {
        stack.push(node + 1, this.second[node]!);
        continue;
      }
      const start = this.first[node]! * 9;
      for (let i = start; i < start + size * 9; i += 9) {
        const ux = t[i + 3]! - t[i]!, uy = t[i + 4]! - t[i + 1]!, uz = t[i + 5]! - t[i + 2]!;
        const vx = t[i + 6]! - t[i]!, vy = t[i + 7]! - t[i + 1]!, vz = t[i + 8]! - t[i + 2]!;
        const px = dy * vz - dz * vy, py = dz * vx - dx * vz, pz = dx * vy - dy * vx;
        const determinant = ux * px + uy * py + uz * pz;
        if (determinant === 0) continue;
        const wx = x - t[i]!, wy = y - t[i + 1]!, wz = z - t[i + 2]!;
        const u = (wx * px + wy * py + wz * pz) / determinant;
        if (u < -1e-9 || u > 1 + 1e-9) continue;
        const qx = wy * uz - wz * uy, qy = wz * ux - wx * uz, qz = wx * uy - wy * ux;
        const v = (dx * qx + dy * qy + dz * qz) / determinant;
        if (v < -1e-9 || u + v > 1 + 1e-9) continue;
        const distance = (vx * qx + vy * qy + vz * qz) / determinant;
        if (distance > from && distance < best) {
          best = distance;
          at = i;
        }
      }
    }
    return at < 0 ? undefined : { distance: best, at };
  }

  /**
   * Kleinste afstand tot een andere boom, 0 als ze elkaar raken.
   * Is er nergens minder ruimte dan `limit`, dan komt `limit` terug.
   */
  distance(other: Tree, limit: number): { distance: number; at: number } {
    if (this.count === 0 || other.count === 0) return { distance: limit, at: 0 };
    let best = limit * limit;
    let at = 0;
    const visit = (a: number, b: number): void => {
      const sizeA = this.size[a]!, sizeB = other.size[b]!;
      if (sizeA > 0 && sizeB > 0) {
        const endA = (this.first[a]! + sizeA) * 9, endB = (other.first[b]! + sizeB) * 9;
        for (let i = this.first[a]! * 9; i < endA; i += 9) {
          for (let j = other.first[b]! * 9; j < endB; j += 9) {
            // Bijna altijd ligt de een ver genoeg van het vlak van de ander. Dat is snel te zien.
            if (clearOfPlane(this.planes, (i / 9) * 4, other.triangles, j, best)) continue;
            if (clearOfPlane(other.planes, (j / 9) * 4, this.triangles, i, best)) continue;
            const d = trianglesSquared(this.triangles, i, other.triangles, j, best);
            if (d < best) {
              best = d;
              at = i;
              if (best === 0) return;
            }
          }
        }
        return;
      }
      let a1 = a, a2 = a, b1 = b, b2 = b;
      if (sizeB > 0 || (sizeA === 0 && extent(this.boxes, a) >= extent(other.boxes, b))) {
        a1 = a + 1;
        a2 = this.second[a]!;
      } else {
        b1 = b + 1;
        b2 = other.second[b]!;
      }
      const d1 = boxesSquared(this.boxes, a1, other.boxes, b1);
      const d2 = boxesSquared(this.boxes, a2, other.boxes, b2);
      if (d1 <= d2) {
        if (d1 < best) visit(a1, b1);
        if (d2 < best) visit(a2, b2);
      } else {
        if (d2 < best) visit(a2, b2);
        if (d1 < best) visit(a1, b1);
      }
    };
    if (boxesSquared(this.boxes, 0, other.boxes, 0) < best) visit(0, 0);
    return { distance: Math.sqrt(best), at };
  }

  /**
   * Zoekt een plek waar dit lichaam door zichzelf heen gaat. `corners` geeft per oorspronkelijke
   * driehoek drie puntnummers: driehoeken die een punt delen zijn buren en tellen niet mee.
   */
  crossesItself(corners: Uint32Array): number | undefined {
    const visit = (a: number, b: number): number | undefined => {
      if (a !== b && boxesSquared(this.boxes, a, this.boxes, b) > 0) return undefined;
      const sizeA = this.size[a]!, sizeB = this.size[b]!;
      if (sizeA > 0 && sizeB > 0) {
        for (let i = this.first[a]!; i < this.first[a]! + sizeA; i++) {
          for (let j = a === b ? i + 1 : this.first[b]!; j < this.first[b]! + sizeB; j++) {
            if (neighbours(corners, this.order[i]!, this.order[j]!)) continue;
            if (trianglesCross(this.triangles, i * 9, this.triangles, j * 9)) return i * 9;
          }
        }
        return undefined;
      }
      if (a === b) {
        const right = this.second[a]!;
        return visit(a + 1, a + 1) ?? visit(right, right) ?? visit(a + 1, right);
      }
      if (sizeB > 0 || (sizeA === 0 && extent(this.boxes, a) >= extent(this.boxes, b))) {
        return visit(a + 1, b) ?? visit(this.second[a]!, b);
      }
      return visit(a, b + 1) ?? visit(a, this.second[b]!);
    };
    return this.count > 0 ? visit(0, 0) : undefined;
  }
}

function neighbours(corners: Uint32Array, a: number, b: number): boolean {
  for (let i = a * 3; i < a * 3 + 3; i++) {
    for (let j = b * 3; j < b * 3 + 3; j++) if (corners[i] === corners[j]) return true;
  }
  return false;
}

function extent(boxes: Float64Array, node: number): number {
  const i = node * 6;
  return Math.max(boxes[i + 3]! - boxes[i]!, boxes[i + 4]! - boxes[i + 1]!, boxes[i + 5]! - boxes[i + 2]!);
}

function boxesSquared(a: Float64Array, nodeA: number, b: Float64Array, nodeB: number): number {
  const i = nodeA * 6, j = nodeB * 6;
  let sum = 0;
  for (let k = 0; k < 3; k++) {
    const gap = Math.max(a[i + k]! - b[j + 3 + k]!, b[j + k]! - a[i + 3 + k]!);
    if (gap > 0) sum += gap * gap;
  }
  return sum;
}
