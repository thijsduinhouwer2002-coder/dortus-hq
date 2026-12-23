import type { Part } from "../model";
import { triangleHeight } from "./triangles";

export type Point = [number, number, number];

/** Een aaneengesloten huid van een onderdeel. */
export type Shell = {
  /** Negen getallen per driehoek. */
  triangles: Float64Array;
  /** Drie puntnummers per driehoek. */
  corners: Uint32Array;
  /** Inhoud in mm³. Negatief als de huid naar binnen wijst, zoals de wand van een holte. */
  volume: number;
  closed: boolean;
};

export type Surface = {
  /** Randen waar maar aan één kant een driehoek zit: daar is een gat. */
  holes: number;
  /** Gaten die verdwijnen als je punten samenvoegt die bijna op dezelfde plek liggen. */
  cracks: number;
  /** Randen waar twee buren een andere kant op wijzen. */
  flipped: number;
  /** Randen waar meer dan twee driehoeken samenkomen. */
  shared: number;
  /** Driehoeken zonder oppervlak. */
  flat: number;
  holeAt?: Point;
  flippedAt?: Point;
  sharedAt?: Point;
  flatAt?: Point;
  shells: Shell[];
};

/** Zegt wat er mis is met de getallen zelf, of niets als ze bruikbaar zijn. */
export function invalidReason(part: Part): string | undefined {
  const { positions, indices } = part;
  if (indices.length === 0) return "has no triangles";
  if (positions.length % 3 !== 0 || indices.length % 3 !== 0) return "has an incomplete point or triangle";
  const points = positions.length / 3;
  for (const index of indices) if (index >= points) return "uses a point that does not exist";
  for (const value of positions) if (!Number.isFinite(value)) return "has a point without a valid position";
  return undefined;
}

/** Geeft punten op precies dezelfde plek hetzelfde nummer, zoals een slicer dat bij een STL doet. */
function mergeExact(positions: Float32Array): Uint32Array {
  const count = positions.length / 3;
  const clean = positions.map((value) => value + 0); // -0 wordt 0
  const bits = new Int32Array(clean.buffer, clean.byteOffset, clean.length);
  let slots = 16;
  while (slots < count * 2) slots *= 2;
  const table = new Int32Array(slots).fill(-1);
  const result = new Uint32Array(count);
  for (let i = 0; i < count; i++) {
    const x = bits[i * 3]!, y = bits[i * 3 + 1]!, z = bits[i * 3 + 2]!;
    let hash = Math.imul(x, 73856093) ^ Math.imul(y, 19349663) ^ Math.imul(z, 83492791);
    hash = Math.imul(hash ^ (hash >>> 15), 0x2c1b3c6d);
    let slot = (hash ^ (hash >>> 13)) & (slots - 1);
    for (;;) {
      const found = table[slot]!;
      if (found < 0) {
        table[slot] = i;
        result[i] = i;
        break;
      }
      if (bits[found * 3] === x && bits[found * 3 + 1] === y && bits[found * 3 + 2] === z) {
        result[i] = found;
        break;
      }
      slot = (slot + 1) & (slots - 1);
    }
  }
  return result;
}

/** Voegt ook punten samen die hooguit `distance` van elkaar liggen. */
function mergeNear(positions: Float32Array, distance: number): Uint32Array {
  const count = positions.length / 3;
  const result = new Uint32Array(count);
  const cells = new Map<string, number[]>();
  const cell = (i: number, k: number) => Math.floor(positions[i * 3 + k]! / distance);
  for (let i = 0; i < count; i++) {
    const x = cell(i, 0), y = cell(i, 1), z = cell(i, 2);
    let match = -1;
    for (let n = 0; n < 27 && match < 0; n++) {
      const near = cells.get(`${x + (n % 3) - 1},${y + (Math.floor(n / 3) % 3) - 1},${z + Math.floor(n / 9) - 1}`);
      match = near?.find((j) =>
        Math.hypot(
          positions[i * 3]! - positions[j * 3]!,
          positions[i * 3 + 1]! - positions[j * 3 + 1]!,
          positions[i * 3 + 2]! - positions[j * 3 + 2]!,
        ) <= distance) ?? -1;
    }
    result[i] = match < 0 ? i : match;
    if (match >= 0) continue;
    const key = `${x},${y},${z}`;
    const list = cells.get(key);
    if (list) list.push(i);
    else cells.set(key, [i]);
  }
  return result;
}

type Edges = { holes: number[]; flipped: number[]; shared: number[]; owner: Uint32Array };

/** Loopt alle randen langs. De lijsten bevatten steeds een puntnummer waar het misgaat. */
function readEdges(corners: Uint32Array, points: number): Edges {
  const triangles = corners.length / 3;
  const owner = Uint32Array.from({ length: triangles }, (_, i) => i);
  const root = (i: number): number => {
    while (owner[i] !== i) i = owner[i] = owner[owner[i]!]!;
    return i;
  };
  const seen = new Map<number, number>();
  const forward: number[] = [], backward: number[] = [], first: number[] = [];
  for (let t = 0; t < triangles; t++) {
    for (let k = 0; k < 3; k++) {
      const a = corners[t * 3 + k]!, b = corners[t * 3 + ((k + 1) % 3)]!;
      if (a === b) continue;
      const key = a < b ? a * points + b : b * points + a;
      let edge = seen.get(key);
      if (edge === undefined) {
        edge = first.length;
        seen.set(key, edge);
        first.push(t);
        forward.push(0);
        backward.push(0);
      } else {
        owner[root(t)] = root(first[edge]!);
      }
      if (a < b) forward[edge]!++;
      else backward[edge]!++;
    }
  }
  const holes: number[] = [], flipped: number[] = [], shared: number[] = [];
  for (const [key, edge] of seen) {
    const there = forward[edge]!, back = backward[edge]!;
    const point = key % points;
    if ((there + back) % 2 === 1) holes.push(point);
    else if (there !== back) flipped.push(point);
    else if (there > 1) shared.push(point);
  }
  for (let t = 0; t < triangles; t++) owner[t] = root(t);
  return { holes, flipped, shared, owner };
}

export function readSurface(part: Part, options: { flatHeight: number; crackWidth: number }): Surface {
  const { positions, indices } = part;
  const points = positions.length / 3;
  const place = (i: number | undefined): Point | undefined =>
    i === undefined ? undefined : [positions[i * 3]!, positions[i * 3 + 1]!, positions[i * 3 + 2]!];

  const merged = mergeExact(positions);
  const corners = indices.map((i) => merged[i]!);
  const edges = readEdges(corners, points);

  let cracks = 0;
  if (edges.holes.length > 0) {
    const near = mergeNear(positions, options.crackWidth);
    cracks = Math.max(0, edges.holes.length - readEdges(indices.map((i) => near[i]!), points).holes.length);
  }

  const triangles = corners.length / 3;
  const soup = new Float64Array(triangles * 9);
  let flat = 0;
  let flatAt: Point | undefined;
  const groups = new Map<number, number[]>();
  for (let t = 0; t < triangles; t++) {
    for (let k = 0; k < 3; k++) {
      const from = corners[t * 3 + k]! * 3;
      soup[t * 9 + k * 3] = positions[from]!;
      soup[t * 9 + k * 3 + 1] = positions[from + 1]!;
      soup[t * 9 + k * 3 + 2] = positions[from + 2]!;
    }
    if (triangleHeight(soup, t * 9) < options.flatHeight) {
      flat++;
      flatAt ??= place(corners[t * 3]);
    }
    const list = groups.get(edges.owner[t]!);
    if (list) list.push(t);
    else groups.set(edges.owner[t]!, [t]);
  }

  const broken = new Set([...edges.holes, ...edges.flipped]);
  const shells = [...groups.values()].map((list): Shell => {
    const shell: Shell = {
      triangles: new Float64Array(list.length * 9),
      corners: new Uint32Array(list.length * 3),
      volume: 0,
      closed: true,
    };
    list.forEach((t, i) => {
      shell.triangles.set(soup.subarray(t * 9, t * 9 + 9), i * 9);
      for (let k = 0; k < 3; k++) {
        const corner = corners[t * 3 + k]!;
        shell.corners[i * 3 + k] = corner;
        if (broken.has(corner)) shell.closed = false;
      }
    });
    shell.volume = volume(shell.triangles);
    return shell;
  });

  return {
    holes: edges.holes.length - cracks,
    cracks,
    flipped: edges.flipped.length,
    shared: edges.shared.length,
    flat,
    holeAt: place(edges.holes[0]),
    flippedAt: place(edges.flipped[0]),
    sharedAt: place(edges.shared[0]),
    flatAt,
    shells,
  };
}

/** Inhoud, gemeten vanaf een punt op de huid zelf zodat afronding klein blijft. */
function volume(t: Float64Array): number {
  const ox = t[0]!, oy = t[1]!, oz = t[2]!;
  let sum = 0;
  for (let i = 0; i < t.length; i += 9) {
    const ax = t[i]! - ox, ay = t[i + 1]! - oy, az = t[i + 2]! - oz;
    const bx = t[i + 3]! - ox, by = t[i + 4]! - oy, bz = t[i + 5]! - oz;
    const cx = t[i + 6]! - ox, cy = t[i + 7]! - oy, cz = t[i + 8]! - oz;
    sum += ax * (by * cz - bz * cy) - ay * (bx * cz - bz * cx) + az * (bx * cy - by * cx);
  }
  return sum / 6;
}
