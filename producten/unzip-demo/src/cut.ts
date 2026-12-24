/** Knipt een model open langs de voorkant en zoekt waar de rits moet lopen. Alleen rekenwerk, geen beeld. */
import type { Vec3 } from "./warp";

/** Losse driehoeken: per hoek een plek, een richting en vrije extra waarden (kleur, plek op de textuur). */
export interface Soup {
  position: Float32Array;
  normal: Float32Array;
  extra: Float32Array;
  extraSize: number;
}

export interface CutPart extends Soup {
  /** Per hoek: aan welke kant van de rits, -1 of 1. */
  side: Float32Array;
  /** Per hoek: z van de middellijn op die hoogte. */
  axis: Float32Array;
}

export interface Seam {
  /** Punten van boven naar beneden, met de richting die van het model af wijst. */
  points: { at: Vec3; out: Vec3 }[];
  length: number;
}

export interface Axis {
  (y: number): number;
}

export const MAX_TRIANGLES = 260_000;

/** Middellijn van het model: op elke hoogte het midden tussen voor- en achterkant, sterk gladgestreken. */
export function findAxis(parts: Soup[], bins = 96): Axis {
  let low = Infinity, high = -Infinity;
  for (const { position } of parts) {
    for (let i = 1; i < position.length; i += 3) {
      low = Math.min(low, position[i]!);
      high = Math.max(high, position[i]!);
    }
  }
  const front = new Float64Array(bins).fill(-Infinity), back = new Float64Array(bins).fill(Infinity);
  const step = (high - low) / bins || 1;
  for (const { position } of parts) {
    eachCrossing(position, (a, b) => {
      const from = Math.floor((Math.min(a[1], b[1]) - low) / step), to = Math.floor((Math.max(a[1], b[1]) - low) / step);
      for (let bin = Math.max(0, from); bin <= Math.min(bins - 1, to); bin++) {
        front[bin] = Math.max(front[bin]!, a[2], b[2]);
        back[bin] = Math.min(back[bin]!, a[2], b[2]);
      }
    });
  }
  const middle = Array.from(front, (f, i) => (f > -Infinity ? (f + back[i]!) / 2 : NaN));
  const known = middle.map((value, i) => [i, value] as const).filter(([, value]) => !Number.isNaN(value));
  if (known.length === 0) return () => 0;
  const filled = middle.map((value, i) => {
    if (!Number.isNaN(value)) return value;
    return known.reduce((best, next) => (Math.abs(next[0] - i) < Math.abs(best[0] - i) ? next : best))[1];
  });
  const width = bins * 0.06;
  const smooth = filled.map((_, i) => {
    let sum = 0, weight = 0;
    for (let j = 0; j < bins; j++) {
      const w = Math.exp(-(((i - j) / width) ** 2));
      sum += w * filled[j]!;
      weight += w;
    }
    return sum / weight;
  });
  return (y) => {
    const t = Math.min(Math.max((y - low) / step - 0.5, 0), bins - 1);
    const i = Math.min(Math.floor(t), bins - 2);
    return smooth[i]! + (smooth[i + 1]! - smooth[i]!) * (t - i);
  };
}

/** Loopt alle stukjes langs waar een driehoek door x = 0 gaat. */
function eachCrossing(position: Float32Array, visit: (a: Vec3, b: Vec3, triangle: number) => void): void {
  for (let t = 0; t < position.length; t += 9) {
    const hits: Vec3[] = [];
    for (let e = 0; e < 3; e++) {
      const i = t + e * 3, j = t + ((e + 1) % 3) * 3;
      const xi = position[i]!, xj = position[j]!;
      if (xi === 0 && xj === 0) {
        hits.length = 0;
        hits.push([0, position[i + 1]!, position[i + 2]!], [0, position[j + 1]!, position[j + 2]!]);
        break;
      }
      if (xi === 0) hits.push([0, position[i + 1]!, position[i + 2]!]);
      else if (xi * xj < 0) {
        const f = xi / (xi - xj);
        hits.push([0, position[i + 1]! + f * (position[j + 1]! - position[i + 1]!), position[i + 2]! + f * (position[j + 2]! - position[i + 2]!)]);
      }
    }
    if (hits.length >= 2) visit(hits[0]!, hits[1]!, t / 9);
  }
}

/** Hoekpunten die bijna op de ritslijn liggen, gaan er precies op. Dat voorkomt splinters. */
export function snap(part: Soup, near = 1e-4): void {
  for (let i = 0; i < part.position.length; i += 3) if (Math.abs(part.position[i]!) < near) part.position[i] = 0;
}

type Corner = number[];

/** Knipt op x = 0 en maakt grote driehoeken kleiner, zodat het model soepel kan buigen. */
export function cut(part: Soup, axis: Axis, maxEdge: number): CutPart {
  const { extraSize } = part;
  const size = 6 + extraSize;
  let queue = corners(part);

  // Eerst knippen.
  const next: Corner[] = [];
  for (let t = 0; t < queue.length; t += 3) {
    const tri = [queue[t]!, queue[t + 1]!, queue[t + 2]!];
    const signs = tri.map((c) => Math.sign(c[0]!));
    if (!(signs.includes(1) && signs.includes(-1))) {
      next.push(...tri);
      continue;
    }
    const polygons: Corner[][] = [[], []];
    for (let e = 0; e < 3; e++) {
      const a = tri[e]!, b = tri[(e + 1) % 3]!;
      if (a[0]! >= 0) polygons[0]!.push(a);
      if (a[0]! <= 0) polygons[1]!.push(a);
      if (a[0]! * b[0]! < 0) {
        const middle = between(a, b, a[0]! / (a[0]! - b[0]!));
        middle[0] = 0;
        polygons[0]!.push(middle);
        polygons[1]!.push(middle);
      }
    }
    for (const polygon of polygons) for (let i = 2; i < polygon.length; i++) next.push(polygon[0]!, polygon[i - 1]!, polygon[i]!);
  }
  queue = refine(next, maxEdge);

  const count = queue.length;
  const out: CutPart = {
    position: new Float32Array(count * 3), normal: new Float32Array(count * 3), extra: new Float32Array(count * extraSize), extraSize,
    side: new Float32Array(count), axis: new Float32Array(count),
  };
  for (let t = 0; t < count; t += 3) {
    const side = queue[t]![0]! + queue[t + 1]![0]! + queue[t + 2]![0]! < 0 ? -1 : 1;
    for (let v = t; v < t + 3; v++) {
      const corner = queue[v]!;
      out.position.set(corner.slice(0, 3), v * 3);
      out.normal.set(corner.slice(3, 6), v * 3);
      out.extra.set(corner.slice(6, size), v * extraSize);
      out.side[v] = side;
      out.axis[v] = axis(corner[1]!);
    }
  }
  return out;
}

const between = (a: Corner, b: Corner, f: number): Corner => a.map((value, k) => value + (b[k]! - value) * f);

function corners(part: Soup): Corner[] {
  return Array.from({ length: part.position.length / 3 }, (_, v) => [
    ...part.position.subarray(v * 3, v * 3 + 3), ...part.normal.subarray(v * 3, v * 3 + 3), ...part.extra.subarray(v * part.extraSize, (v + 1) * part.extraSize),
  ]);
}

/** Maakt grote driehoeken kleiner, zonder te knippen. */
export function divide(part: Soup, maxEdge: number): Soup {
  const queue = refine(corners(part), maxEdge), size = part.extraSize;
  const out: Soup = { position: new Float32Array(queue.length * 3), normal: new Float32Array(queue.length * 3), extra: new Float32Array(queue.length * size), extraSize: size };
  queue.forEach((corner, v) => {
    out.position.set(corner.slice(0, 3), v * 3);
    out.normal.set(corner.slice(3, 6), v * 3);
    out.extra.set(corner.slice(6), v * size);
  });
  return out;
}

/** Een rand wordt altijd in het midden gedeeld, dus buren blijven precies op elkaar passen. */
function refine(queue: Corner[], maxEdge: number): Corner[] {
  for (let round = 0; round < 7 && queue.length / 3 < MAX_TRIANGLES; round++) {
    const next: Corner[] = [];
    let split = false;
    const long = (a: Corner, b: Corner) => Math.hypot(a[0]! - b[0]!, a[1]! - b[1]!, a[2]! - b[2]!) > maxEdge;
    for (let t = 0; t < queue.length; t += 3) {
      let [a, b, c] = [queue[t]!, queue[t + 1]!, queue[t + 2]!];
      const ab = long(a, b), bc = long(b, c), ca = long(c, a);
      const count = +ab + +bc + +ca;
      if (count === 0) {
        next.push(a, b, c);
        continue;
      }
      split = true;
      if (count === 3) {
        const p = between(a, b, 0.5), q = between(b, c, 0.5), r = between(c, a, 0.5);
        next.push(a, p, r, p, b, q, r, q, c, p, q, r);
      } else if (count === 1) {
        if (bc) [a, b, c] = [b, c, a];
        else if (ca) [a, b, c] = [c, a, b];
        const p = between(a, b, 0.5);
        next.push(a, p, c, p, b, c);
      } else {
        // Draai zo dat alleen ca kort is.
        if (!ab) [a, b, c] = [b, c, a];
        else if (!bc) [a, b, c] = [c, a, b];
        const p = between(a, b, 0.5), q = between(b, c, 0.5);
        next.push(p, b, q, a, p, q, a, q, c);
      }
    }
    queue = next;
    if (!split) break;
  }

  return queue;
}

/** Richting per plek, gemiddeld over alle driehoeken die daar samenkomen. Nodig om een gelijkmatige binnenkant te maken. */
export function smoothNormals(position: Float32Array, grid = 2e4): Float32Array {
  const ids = new Uint32Array(position.length / 3), found = new Map<string, number>(), sums: number[] = [];
  for (let v = 0; v < ids.length; v++) {
    const key = `${Math.round(position[v * 3]! * grid)},${Math.round(position[v * 3 + 1]! * grid)},${Math.round(position[v * 3 + 2]! * grid)}`;
    let id = found.get(key);
    if (id === undefined) {
      id = found.size;
      found.set(key, id);
      sums.push(0, 0, 0);
    }
    ids[v] = id;
  }
  for (let t = 0; t < ids.length; t += 3) {
    const p = (v: number, k: number) => position[(t + v) * 3 + k]!;
    const ux = p(1, 0) - p(0, 0), uy = p(1, 1) - p(0, 1), uz = p(1, 2) - p(0, 2);
    const vx = p(2, 0) - p(0, 0), vy = p(2, 1) - p(0, 1), vz = p(2, 2) - p(0, 2);
    const n = [uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx];
    for (let v = 0; v < 3; v++) for (let k = 0; k < 3; k++) sums[ids[t + v]! * 3 + k]! += n[k]!;
  }
  const out = new Float32Array(position.length);
  for (let v = 0; v < ids.length; v++) {
    const at = ids[v]! * 3;
    const length = Math.hypot(sums[at]!, sums[at + 1]!, sums[at + 2]!) || 1;
    for (let k = 0; k < 3; k++) out[v * 3 + k] = sums[at + k]! / length;
  }
  return out;
}

/** Hoe dik de stof per hoekpunt mag zijn. Op dunne delen (oren, vinnen) zou hij anders aan de andere kant naar buiten steken. */
function thinness(position: Float32Array, normal: Float32Array, thickness: number): Float32Array {
  const reach = thickness * 2.6, cells = new Map<number, number[]>(), out = new Float32Array(position.length / 3).fill(thickness);
  const cell = (x: number, y: number, z: number) => Math.floor(x / reach + 200) * 160000 + Math.floor(y / reach + 200) * 400 + Math.floor(z / reach + 200);
  const at = (v: number) => [position[v * 3]!, position[v * 3 + 1]!, position[v * 3 + 2]!] as const;
  const seen = new Map<string, number>();
  const first = (v: number) => at(v).map((k) => Math.round(k * 2e4)).join();
  for (let v = 0; v < out.length; v++) {
    const key = first(v);
    if (seen.has(key)) continue;
    seen.set(key, v);
    const id = cell(...at(v)), list = cells.get(id);
    if (list) list.push(v);
    else cells.set(id, [v]);
  }
  for (let v = 0; v < out.length; v++) {
    const same = seen.get(first(v))!;
    if (same < v) {
      out[v] = out[same]!;
      continue;
    }
    const [x, y, z] = at(v);
    for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) for (let dz = -1; dz <= 1; dz++) {
      for (const w of cells.get(cell(x + dx * reach, y + dy * reach, z + dz * reach)) ?? []) {
        if (normal[v * 3]! * normal[w * 3]! + normal[v * 3 + 1]! * normal[w * 3 + 1]! + normal[v * 3 + 2]! * normal[w * 3 + 2]! > -0.2) continue;
        // Alleen wat achter dit punt ligt, telt als andere kant.
        const [a, b, c] = [position[w * 3]! - x, position[w * 3 + 1]! - y, position[w * 3 + 2]! - z];
        if (a * normal[v * 3]! + b * normal[v * 3 + 1]! + c * normal[v * 3 + 2]! > 0) continue;
        out[v] = Math.min(out[v]!, Math.max(Math.hypot(a, b, c) * 0.3, 0.001));
      }
    }
  }
  return out;
}

/** Binnenkant van de stof: het model iets naar binnen, omgekeerd, met een rand langs de rits. */
export function lining(part: CutPart, thickness: number): { position: Float32Array; side: Float32Array; axis: Float32Array; rim: Float32Array } {
  const normal = smoothNormals(part.position), room = thinness(part.position, normal, thickness);
  const inner = (v: number): Vec3 => {
    const at: Vec3 = [0, 0, 0];
    for (let k = 0; k < 3; k++) at[k] = part.position[v * 3 + k]! - normal[v * 3 + k]! * room[v]!;
    // Op de ritslijn alleen in het vlak naar binnen, anders schuift de rand over de lijn.
    if (part.position[v * 3] === 0) at[0] = 0;
    return at;
  };
  const position: number[] = [], side: number[] = [], axis: number[] = [], rim: number[] = [];
  const add = (at: ArrayLike<number>, v: number, isRim: number) => {
    position.push(at[0]!, at[1]!, at[2]!);
    side.push(part.side[v]!);
    axis.push(part.axis[v]!);
    rim.push(isRim);
  };
  const outer = (v: number) => part.position.subarray(v * 3, v * 3 + 3);
  for (let t = 0; t < part.side.length; t += 3) {
    add(inner(t), t, 0);
    add(inner(t + 2), t + 2, 0);
    add(inner(t + 1), t + 1, 0);
    for (let e = 0; e < 3; e++) {
      const a = t + e, b = t + ((e + 1) % 3);
      if (part.position[a * 3] !== 0 || part.position[b * 3] !== 0) continue;
      if (part.position[a * 3 + 2]! < part.axis[a]! && part.position[b * 3 + 2]! < part.axis[b]!) continue;
      add(outer(a), a, 1); add(inner(b), b, 1); add(outer(b), b, 1);
      add(outer(a), a, 1); add(inner(a), a, 1); add(inner(b), b, 1);
    }
  }
  return { position: Float32Array.from(position), side: Float32Array.from(side), axis: Float32Array.from(axis), rim: Float32Array.from(rim) };
}

/** Zoekt de buitenste lijn over de voorkant, van boven naar beneden, met punten op gelijke afstand. */
export function findSeam(parts: Soup[], axis: Axis, spacing: number): Seam {
  const key = (p: Vec3) => `${Math.round(p[1] * 2e3)},${Math.round(p[2] * 2e3)}`;
  const nodes = new Map<string, { at: Vec3; next: Set<string> }>();
  const node = (p: Vec3) => {
    const id = key(p);
    let found = nodes.get(id);
    if (!found) nodes.set(id, (found = { at: p, next: new Set() }));
    return found;
  };
  const segments: [Vec3, Vec3][] = [];
  for (const { position } of parts) {
    eachCrossing(position, (a, b) => {
      if (a[2] < axis(a[1]) && b[2] < axis(b[1])) return;
      const from = key(a), to = key(b);
      if (from === to) return;
      node(a).next.add(to);
      node(b).next.add(from);
      segments.push([a, b]);
    });
  }
  // Buitenste rand per hoogte, om binnenwanden niet voor de buitenkant aan te zien.
  let low = Infinity, high = -Infinity;
  for (const [a, b] of segments) { low = Math.min(low, a[1], b[1]); high = Math.max(high, a[1], b[1]); }
  const bins = 160, step = (high - low) / bins || 1;
  const front = new Float64Array(bins + 1).fill(-Infinity);
  for (const [a, b] of segments) {
    for (let bin = Math.floor((Math.min(a[1], b[1]) - low) / step); bin <= Math.floor((Math.max(a[1], b[1]) - low) / step); bin++) {
      const f = b[1] === a[1] ? 0 : Math.min(Math.max(((low + (bin + 0.5) * step) - a[1]) / (b[1] - a[1]), 0), 1);
      front[bin] = Math.max(front[bin]!, a[2] + f * (b[2] - a[2]));
    }
  }
  let best: Vec3[] = [], score = 0, hidden = 0;
  const seen = new Set<string>();
  for (const start of nodes.keys()) {
    if (seen.has(start)) continue;
    const group: string[] = [start];
    seen.add(start);
    for (let i = 0; i < group.length; i++) for (const id of nodes.get(group[i]!)!.next) if (!seen.has(id)) { seen.add(id); group.push(id); }
    const path = longestPath(nodes, group);
    // Een punt achter een ánder onderdeel telt niet als buitenkant. Achter het eigen onderdeel (onder een kin) mag wel.
    const own = new Float64Array(bins + 1).fill(-Infinity);
    for (const id of group) {
      const [, y, z] = nodes.get(id)!.at, bin = Math.floor((y - low) / step);
      own[bin] = Math.max(own[bin]!, z);
    }
    let outside = 0;
    for (const p of path) {
      const bin = Math.floor((p[1] - low) / step);
      if (Math.max(own[bin]!, p[2]) > front[bin]! - 0.05) outside++;
    }
    const value = lengthOf(path) * (outside / path.length);
    if (value > score) { score = value; best = path; hidden = 1 - outside / path.length; }
  }
  if (best.length < 2) return { points: [], length: 0 };
  // Veel losse onderdelen (kleding, pantser): dan is de rand om alles heen beter dan de lijn over één onderdeel.
  const around = envelope(front, low, step);
  if (around.length > 1 && (hidden > 0.12 || lengthOf(best) < 0.6 * lengthOf(around))) best = around;
  if (best[0]![1] < best.at(-1)![1]) best.reverse();
  const even = resample(best, spacing);
  const points = even.map((at, i) => {
    const a = even[Math.max(0, i - 2)]!, b = even[Math.min(even.length - 1, i + 2)]!;
    // De lijn loopt naar beneden met het model achter zich, dus buiten is een kwartslag gedraaid.
    let out: Vec3 = [0, b[2] - a[2], a[1] - b[1]];
    const length = Math.hypot(out[1], out[2]) || 1;
    out = [0, out[1] / length, out[2] / length];
    return { at, out };
  });
  return { points, length: spacing * (points.length - 1) };
}

/** De buitenste lijn over alle onderdelen samen, iets gladgestreken. Voor modellen die uit losse stukken bestaan. */
function envelope(front: Float64Array, low: number, step: number): Vec3[] {
  let path: Vec3[] = [], run: Vec3[] = [];
  for (let i = 0; i <= front.length; i++) {
    const z = front[i] ?? -Infinity;
    if (z > -Infinity) {
      run.push([0, low + (i + 0.5) * step, z]);
      continue;
    }
    if (run.length > path.length) path = run;
    run = [];
  }
  return path.map((p, i) => {
    const near = path.slice(Math.max(0, i - 2), i + 3);
    return [0, p[1], near.reduce((sum, q) => sum + q[2], 0) / near.length];
  });
}

const lengthOf = (path: Vec3[]): number => path.reduce((sum, p, i) => (i ? sum + Math.hypot(p[1] - path[i - 1]![1], p[2] - path[i - 1]![2]) : 0), 0);

/** Kortste weg tussen het hoogste en het laagste punt van een groep. Zijtakken en lussen vallen zo vanzelf weg. */
function longestPath(nodes: Map<string, { at: Vec3; next: Set<string> }>, group: string[]): Vec3[] {
  let top = group[0]!, bottom = group[0]!;
  for (const id of group) {
    if (nodes.get(id)!.at[1] > nodes.get(top)!.at[1]) top = id;
    if (nodes.get(id)!.at[1] < nodes.get(bottom)!.at[1]) bottom = id;
  }
  const from = new Map<string, string>(), cost = new Map([[top, 0]]);
  const open: [number, string][] = [[0, top]];
  const push = (item: [number, string]) => {
    let i = open.push(item) - 1;
    while (i > 0) {
      const up = (i - 1) >> 1;
      if (open[up]![0] <= open[i]![0]) break;
      [open[up], open[i]] = [open[i]!, open[up]!];
      i = up;
    }
  };
  const pop = (): [number, string] => {
    const first = open[0]!, last = open.pop()!;
    if (open.length) {
      open[0] = last;
      for (let i = 0; ;) {
        let small = i;
        for (const child of [2 * i + 1, 2 * i + 2]) if (child < open.length && open[child]![0] < open[small]![0]) small = child;
        if (small === i) break;
        [open[small], open[i]] = [open[i]!, open[small]!];
        i = small;
      }
    }
    return first;
  };
  while (open.length) {
    const [d, id] = pop();
    if (id === bottom) break;
    if (d > cost.get(id)!) continue;
    const { at, next } = nodes.get(id)!;
    for (const to of next) {
      const other = nodes.get(to)!.at;
      const total = d + Math.hypot(at[1] - other[1], at[2] - other[2]);
      if (total < (cost.get(to) ?? Infinity)) {
        cost.set(to, total);
        from.set(to, id);
        push([total, to]);
      }
    }
  }
  const path = [nodes.get(bottom)!.at];
  for (let id = bottom; id !== top;) {
    const back = from.get(id);
    if (!back) break;
    id = back;
    path.push(nodes.get(id)!.at);
  }
  return path;
}

function resample(path: Vec3[], spacing: number): Vec3[] {
  const total = lengthOf(path), count = Math.max(2, Math.round(total / spacing));
  const out: Vec3[] = [];
  let i = 0, walked = 0;
  for (let n = 0; n <= count; n++) {
    const goal = (n / count) * total;
    for (;;) {
      const piece = Math.hypot(path[i + 1]![1] - path[i]![1], path[i + 1]![2] - path[i]![2]);
      if (walked + piece >= goal || i >= path.length - 2) {
        const f = piece ? Math.min((goal - walked) / piece, 1) : 0;
        out.push([0, path[i]![1] + f * (path[i + 1]![1] - path[i]![1]), path[i]![2] + f * (path[i + 1]![2] - path[i]![2])]);
        break;
      }
      walked += piece;
      i++;
    }
  }
  return out;
}

export const triangles3 = (parts: Soup[]): number => parts.reduce((sum, { position }) => sum + position.length / 9, 0);

/**
 * De binnenkant: een glad lijf dat de vorm van het model volgt, maar overal vrij blijft van de helften die eromheen
 * schuiven. Een helft die draait, komt met zijn eigen straal op een nieuwe hoek. Het lijf blijft daar dus onder.
 */
export function core(parts: CutPart[], axis: Axis, angle: number, top: number, rows = 90, columns = 96): Float32Array {
  const { low, high, radius } = clearance(parts, angle);
  const from = low + 0.03, to = Math.min(high, top) - 0.05;
  const corner = (row: number, column: number): Vec3 => {
    const y = to + ((from - to) * row) / rows, phi = (column / columns) * 2 * Math.PI;
    // Boven en onder rond afgesloten.
    const round = Math.min(1, Math.sqrt(1 - Math.max(0, 1 - Math.min(row, rows - row) / 9) ** 2));
    const r = round * radius(y, phi > Math.PI ? phi - 2 * Math.PI : phi);
    return [Math.sin(phi) * r, y, axis(y) + Math.cos(phi) * r];
  };
  const out: number[] = [];
  for (let r = 0; r < rows; r++) for (let c = 0; c < columns; c++) {
    const a = corner(r, c), b = corner(r + 1, c), d = corner(r + 1, (c + 1) % columns), e = corner(r, (c + 1) % columns);
    if (r < rows - 1) out.push(...a, ...b, ...d);
    if (r > 0) out.push(...a, ...d, ...e);
  }
  return Float32Array.from(out);
}

function clearance(parts: CutPart[], angle: number, rows = 72, columns = 96): { low: number; high: number; radius(y: number, phi: number): number } {
  let low = Infinity, high = -Infinity;
  for (const { position } of parts) for (let i = 1; i < position.length; i += 3) { low = Math.min(low, position[i]!); high = Math.max(high, position[i]!); }
  const rowOf = (y: number) => ((y - low) / (high - low || 1)) * (rows - 1);
  const columnOf = (phi: number) => (phi / (2 * Math.PI) + 0.5) * columns;
  const wrap = (c: number) => ((c % columns) + columns) % columns;
  // Eerste buitenwand gezien vanaf de middellijn, zodat holtes en uitstekende delen vrij blijven.
  let radius = new Float64Array(rows * columns);
  for (const { position, normal, axis } of parts) {
    for (let v = 0; v < axis.length; v++) {
      const x = position[v * 3]!, z = position[v * 3 + 2]! - axis[v]!;
      const at = Math.round(rowOf(position[v * 3 + 1]!)) * columns + wrap(Math.floor(columnOf(Math.atan2(x, z))));
      const r = Math.hypot(x, z);
      if (r < 0.01 || (normal[v * 3]! * x + normal[v * 3 + 2]! * z) / r < 0.3) continue;
      radius[at] = radius[at] ? Math.min(radius[at], r) : r;
    }
  }
  // Lege vakjes krijgen de waarde van hun buren.
  for (let round = 0; round < columns && radius.includes(0); round++) {
    const next = radius.slice();
    for (let r = 0; r < rows; r++) for (let c = 0; c < columns; c++) {
      if (radius[r * columns + c]) continue;
      const near = [radius[r * columns + wrap(c - 1)]!, radius[r * columns + wrap(c + 1)]!, r ? radius[(r - 1) * columns + c]! : 0, r < rows - 1 ? radius[(r + 1) * columns + c]! : 0].filter(Boolean);
      if (near.length) next[r * columns + c] = Math.min(...near);
    }
    radius = next;
  }
  // Kleinste straal van alles wat hier langs kan schuiven: van de ritskant tot deze hoek.
  const least = radius.slice(), reach = Math.ceil((angle / (2 * Math.PI)) * columns);
  for (let r = 0; r < rows; r++) for (let c = 0; c < columns; c++) {
    const off = c + 0.5 - columns / 2, toward = off > 0 ? -1 : 1;
    let value = Infinity;
    for (let k = -1; k <= Math.min(reach, Math.abs(off) + 1); k++) for (const row of [r - 1, r, r + 1]) {
      if (row >= 0 && row < rows) value = Math.min(value, radius[row * columns + wrap(c + k * toward)]!);
    }
    least[r * columns + c] = value;
  }
  let smooth = least;
  for (let round = 0; round < 12; round++) {
    const next = smooth.slice();
    for (let r = 0; r < rows; r++) for (let c = 0; c < columns; c++) {
      let sum = 0;
      for (const [dr, dc] of [[0, 0], [0, 1], [0, -1], [1, 0], [-1, 0]] as const) sum += smooth[Math.min(Math.max(r + dr, 0), rows - 1) * columns + wrap(c + dc)]!;
      next[r * columns + c] = Math.min(sum / 5, least[r * columns + c]! * 1.12);
    }
    smooth = next;
  }
  return { low, high, radius(y, phi) {
    const r = Math.min(Math.max(rowOf(y), 0), rows - 1), c = columnOf(phi) - 0.5;
    const r0 = Math.floor(r), r1 = Math.min(r0 + 1, rows - 1), c0 = Math.floor(c), fr = r - r0, fc = c - c0;
    const at = (row: number, column: number) => smooth[row * columns + wrap(column)]!;
    const value = (at(r0, c0) * (1 - fc) + at(r0, c0 + 1) * fc) * (1 - fr) + (at(r1, c0) * (1 - fc) + at(r1, c0 + 1) * fc) * fr;
    return Math.max(value * 0.95 - 0.045, value * 0.4);
  } };
}

/** Vult de binnenkant met balletjes: midden en straal per balletje. Steeds dezelfde uitkomst voor hetzelfde model. */
export function balls(inside: Float32Array, axis: Axis, bottom: number, radius: number): { at: Vec3; radius: number }[] {
  let seed = 7;
  const random = () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646;
  const sums: number[] = [];
  let total = 0;
  for (let t = 0; t < inside.length; t += 9) {
    const p = (i: number) => inside[t + i]!;
    const u = [p(3) - p(0), p(4) - p(1), p(5) - p(2)], v = [p(6) - p(0), p(7) - p(1), p(8) - p(2)];
    total += Math.hypot(u[1]! * v[2]! - u[2]! * v[1]!, u[2]! * v[0]! - u[0]! * v[2]!, u[0]! * v[1]! - u[1]! * v[0]!);
    sums.push(total);
  }
  const out: { at: Vec3; radius: number }[] = [];
  for (let tries = 0; tries < 6000 && total > 0; tries++) {
    const goal = random() * total;
    let low = 0, high = sums.length - 1;
    while (low < high) {
      const middle = (low + high) >> 1;
      if (sums[middle]! < goal) low = middle + 1;
      else high = middle;
    }
    let a = random(), b = random();
    if (a + b > 1) [a, b] = [1 - a, 1 - b];
    const mix = (k: number) => inside[low * 9 + k]! + a * (inside[low * 9 + 3 + k]! - inside[low * 9 + k]!) + b * (inside[low * 9 + 6 + k]! - inside[low * 9 + k]!);
    const x = mix(0), y = mix(1), z = mix(2), middle = axis(y), r = Math.hypot(x, z - middle);
    let size = Math.min(radius * (0.85 + 0.3 * random()), r);
    if (size < radius * 0.4 || y < bottom + size) continue;
    const place = (f: number): Vec3 => [x * f, y, middle + (z - middle) * f];
    const free = (at: Vec3) => out.every((ball) => Math.hypot(ball.at[0] - at[0], ball.at[1] - at[1], ball.at[2] - at[2]) > (ball.radius + size) * 0.86);
    const room = (at: Vec3) => {
      let nearest = Infinity;
      for (let i = 0; i < inside.length; i += 3) nearest = Math.min(nearest, (inside[i]! - at[0]) ** 2 + (inside[i + 1]! - at[1]) ** 2 + (inside[i + 2]! - at[2]) ** 2);
      return Math.sqrt(nearest);
    };
    // Where the wall leans over, a ball right against it would stick out above: move it in until it fits.
    let f = (r - size) / (r || 1), at = place(f), space = 0;
    for (let step = 0; step < 6 && free(at); step++) {
      space = room(at);
      if (space >= size * 0.98 || f <= 0) break;
      f = Math.max(0, f - (size - space) / r);
      at = place(f);
    }
    if (free(at) && space > 0) {
      size = Math.min(size, room(at));
      if (size >= radius * 0.4) out.push({ at, radius: size });
    }
  }
  return out;
}
