import Module, { type CrossSection, type Manifold, type ManifoldToplevel } from "manifold-3d";
import wasmUrl from "manifold-3d/manifold.wasm?url";
import { Tree } from "../check/tree";
import type { Part } from "../model";

let library: ManifoldToplevel | undefined;

/** Laadt de rekenbibliotheek. Daarna werkt al het bouwen direct, zonder wachten. */
export const ready: Promise<void> = load();

async function load(): Promise<void> {
  // Buiten de browser vindt de bibliotheek zijn eigen bestand.
  const loaded = await Module("location" in globalThis ? { locateFile: () => wasmUrl } : undefined);
  loaded.setup();
  library = loaded;
}

type Freeable = { delete(): void };
export type Kit = {
  lib: ManifoldToplevel;
  /** Onthoudt een vorm, zodat het geheugen na het bouwen vrijkomt. */
  keep<T extends Freeable>(shape: T): T;
};

/** Voert `work` uit en ruimt daarna alle tussenvormen op. */
export function withKit<T>(work: (kit: Kit) => T): T {
  if (!library) throw new Error("The shape library is still loading. Wait for `ready` first.");
  const used = new Set<Freeable>();
  try {
    return work({
      lib: library,
      keep(shape) {
        used.add(shape);
        return shape;
      },
    });
  } finally {
    for (const shape of used) shape.delete();
  }
}

/** Afronding in mm waarmee we splinters uit het net halen. */
const TOLERANCE = 0.002;

/** `levels` zijn de hoogtes van de vlakke lagen. Afronding daar trekken we recht, zodat alles echt plat ligt. */
export function toPart(name: string, color: string, solid: Manifold, levels: number[]): Part {
  const simple = solid.simplify(TOLERANCE);
  const mesh = simple.getMesh();
  simple.delete();
  const positions = new Float32Array(mesh.numVert * 3);
  for (let i = 0; i < mesh.numVert; i++) {
    for (let k = 0; k < 3; k++) positions[i * 3 + k] = mesh.vertProperties[i * mesh.numProp + k]!;
  }
  for (let i = 2; i < positions.length; i += 3) {
    const level = levels.find((z) => Math.abs(positions[i]! - z) < 2 * TOLERANCE);
    if (level !== undefined) positions[i] = level;
  }
  const indices = new Uint32Array(mesh.triVerts);
  return { name, color, ...withoutSplinters(positions, indices) };
}

/** Punten die dichter bij elkaar liggen dan dit (in mm) worden er één. */
const SHORT = 1e-3;
/** Lager dan dit (in mm) keurt src/check een driehoek af: een slicer kan hem laten vallen. */
const TOO_FLAT = 1e-4;
/** Ruim daarboven beginnen we al met herstellen. */
const FLAT = 5e-4;

/** Een net met een driehoek die we niet konden herstellen. Met een iets andere maat lukt het dan wel. */
export class SplinterError extends Error {}

/**
 * Door afronding blijven er soms driehoeken zonder oppervlak over: twee punten op bijna dezelfde plek,
 * of een punt precies op een rechte rand. Die halen we weg zonder dat de vorm verandert.
 */
function withoutSplinters(positions: Float32Array, indices: Uint32Array): Pick<Part, "positions" | "indices"> {
  const net = new Net(positions, indices);
  for (let round = 0; round < 10; round++) {
    const dropped = net.dropLoosePoints();
    const joined = net.joinClosePoints();
    const turned = net.turnFlatTriangles();
    if (!dropped && !joined && !turned) break;
    net.changed = true;
  }
  if (net.hasSplinters()) throw new SplinterError("A triangle without any area is left.");
  const mended = net.result();
  if (net.changed && crossesItself(mended)) throw new SplinterError("Mending made the surface cross itself.");
  return mended;
}

function crossesItself({ positions, indices }: Pick<Part, "positions" | "indices">): boolean {
  const triangles = new Float64Array(indices.length * 3);
  indices.forEach((point, i) => {
    for (let k = 0; k < 3; k++) triangles[i * 3 + k] = positions[point * 3 + k]!;
  });
  return new Tree(triangles).crossesItself(indices) !== undefined;
}

type Triangle = [number, number, number];

class Net {
  private readonly points: number;
  /** Een weggehaalde driehoek is leeg. */
  private readonly triangles: (Triangle | undefined)[] = [];
  /** Bij elke gerichte rand het nummer van zijn driehoek. */
  private readonly edges = new Map<number, number>();

  /** Is er iets hersteld? */
  changed = false;

  constructor(private readonly positions: Float32Array, indices: Uint32Array) {
    this.points = positions.length / 3;
    for (let i = 0; i < indices.length; i += 3) this.put(i / 3, [indices[i]!, indices[i + 1]!, indices[i + 2]!]);
  }

  private key(a: number, b: number): number {
    return a * this.points + b;
  }

  private put(at: number, triangle: Triangle | undefined): void {
    const old = this.triangles[at];
    if (old) for (let k = 0; k < 3; k++) {
      const key = this.key(old[k]!, old[(k + 1) % 3]!);
      if (this.edges.get(key) === at) this.edges.delete(key);
    }
    this.triangles[at] = triangle;
    if (triangle) for (let k = 0; k < 3; k++) this.edges.set(this.key(triangle[k]!, triangle[(k + 1) % 3]!), at);
  }

  private length(a: number, b: number): number {
    const p = this.positions;
    return Math.hypot(p[a * 3]! - p[b * 3]!, p[a * 3 + 1]! - p[b * 3 + 1]!, p[a * 3 + 2]! - p[b * 3 + 2]!);
  }

  /** Staat loodrecht op de driehoek, met twee keer het oppervlak als lengte. */
  private normal(a: number, b: number, c: number): Triangle {
    const p = this.positions;
    const [ux, uy, uz] = [0, 1, 2].map((k) => p[b * 3 + k]! - p[a * 3 + k]!) as Triangle;
    const [vx, vy, vz] = [0, 1, 2].map((k) => p[c * 3 + k]! - p[a * 3 + k]!) as Triangle;
    return [uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx];
  }

  private height(a: number, b: number, c: number): number {
    const longest = Math.max(this.length(a, b), this.length(b, c), this.length(c, a));
    return longest === 0 ? 0 : Math.hypot(...this.normal(a, b, c)) / longest;
  }

  private third(triangle: Triangle, a: number, b: number): number {
    return triangle.find((point) => point !== a && point !== b)!;
  }

  joinClosePoints(): boolean {
    let around: Map<number, Set<number>> | undefined;
    let changed = false;
    for (let at = 0; at < this.triangles.length; at++) {
      for (let k = 0; k < 3; k++) {
        const triangle = this.triangles[at];
        if (!triangle) break;
        const a = triangle[k]!, b = triangle[(k + 1) % 3]!;
        if (this.length(a, b) >= SHORT) continue;
        around ??= this.trianglesPerPoint();
        const near = (point: number) => new Set([...around!.get(point)!].flatMap((t) => this.triangles[t]!));
        const nearB = near(b);
        const shared = [...near(a)].filter((point) => point !== a && point !== b && nearB.has(point));
        // Meer dan twee gedeelde buren: samenvoegen zou de huid dichtknijpen.
        if (shared.length !== 2) continue;
        for (const t of [...around.get(b)!]) {
          const old = this.triangles[t]!;
          for (const point of old) around.get(point)!.delete(t);
          this.put(t, undefined);
          if (old.includes(a)) continue;
          const moved = old.map((point) => (point === b ? a : point)) as Triangle;
          this.put(t, moved);
          for (const point of moved) around.get(point)!.add(t);
        }
        changed = true;
      }
    }
    return changed;
  }

  /** Haalt een punt weg dat midden in een vlak ligt, met maar drie driehoeken eromheen waarvan er een plat is. */
  dropLoosePoints(): boolean {
    let around: Map<number, Set<number>> | undefined;
    let changed = false;
    for (let at = 0; at < this.triangles.length; at++) {
      const flat = this.triangles[at];
      if (!flat || this.height(...flat) >= FLAT) continue;
      around ??= this.trianglesPerPoint();
      for (const point of flat) {
        const three = [...around.get(point)!];
        if (three.length !== 3) continue;
        // De buitenrand van de drie driehoeken samen is de nieuwe driehoek.
        const next = new Map(three.map((t) => {
          const triangle = this.triangles[t]!, k = triangle.indexOf(point);
          return [triangle[(k + 1) % 3]!, triangle[(k + 2) % 3]!] as const;
        }));
        const a = flat.find((other) => other !== point)!, b = next.get(a), c = b === undefined ? undefined : next.get(b);
        if (b === undefined || c === undefined || next.get(c) !== a) continue;
        // De nieuwe driehoek kan zelf ook plat zijn, dus het vlak lezen we af aan de grootste oude.
        const wall = three.map((t) => this.normal(...this.triangles[t]!)).sort((u, v) => Math.hypot(...v) - Math.hypot(...u))[0]!;
        const size = Math.hypot(...wall);
        const p = this.positions;
        const away = [0, 1, 2].reduce((sum, k) => sum + (p[point * 3 + k]! - p[a * 3 + k]!) * wall[k]!, 0) / size;
        if (!(Math.abs(away) < FLAT)) continue;
        for (const t of three) {
          for (const corner of this.triangles[t]!) around.get(corner)!.delete(t);
          this.put(t, undefined);
        }
        this.put(at, [a, b, c]);
        for (const corner of [a, b, c]) around.get(corner)!.add(at);
        changed = true;
        break;
      }
    }
    return changed;
  }

  private trianglesPerPoint(): Map<number, Set<number>> {
    const around = new Map<number, Set<number>>();
    this.triangles.forEach((triangle, t) => triangle?.forEach((point) => {
      const list = around.get(point);
      if (list) list.add(t);
      else around.set(point, new Set([t]));
    }));
    return around;
  }

  /** Vervangt een zijde van een platte driehoek door de andere diagonaal met de buurman. */
  turnFlatTriangles(): boolean {
    let changed = false;
    for (let at = 0; at < this.triangles.length; at++) {
      const triangle = this.triangles[at];
      if (!triangle) continue;
      const low = this.height(...triangle);
      if (low >= FLAT) continue;
      const lengths = [0, 1, 2].map((k) => this.length(triangle[k]!, triangle[(k + 1) % 3]!));
      let best: { score: number; a: number; b: number; c: number; d: number; other: number } | undefined;
      for (let k = 0; k < 3; k++) {
        const a = triangle[k]!, b = triangle[(k + 1) % 3]!, c = triangle[(k + 2) % 3]!;
        const other = this.edges.get(this.key(b, a));
        if (other === undefined) continue;
        const neighbour = this.triangles[other]!;
        const d = this.third(neighbour, a, b);
        if (c === d || this.edges.has(this.key(c, d)) || this.edges.has(this.key(d, c))) continue;
        const score = Math.min(this.height(a, d, c), this.height(d, b, c));
        if (score <= low || (best && score <= best.score)) continue;
        // De nieuwe driehoeken moeten in hetzelfde vlak liggen en dezelfde kant op wijzen als de buurman.
        const wall = this.normal(...neighbour), size = Math.hypot(...wall);
        const same = [this.normal(a, d, c), this.normal(d, b, c)].every((n) =>
          (n[0] * wall[0] + n[1] * wall[1] + n[2] * wall[2]) / (Math.hypot(...n) * size) > 0.999);
        if (!same && lengths[k]! < Math.max(...lengths)) continue;
        best = { score, a, b, c, d, other };
      }
      if (!best) continue;
      const { a, b, c, d, other } = best;
      this.put(at, undefined);
      this.put(other, undefined);
      this.put(at, [a, d, c]);
      this.put(other, [d, b, c]);
      changed = true;
    }
    return changed;
  }

  /** Zit er nog een driehoek in die te plat is om te bewaren? */
  hasSplinters(): boolean {
    return this.triangles.some((triangle) => triangle && this.height(...triangle) < 1.5 * TOO_FLAT);
  }

  result(): Pick<Part, "positions" | "indices"> {
    const place = new Map<number, number>();
    const positions: number[] = [], indices: number[] = [];
    for (const triangle of this.triangles) {
      for (const point of triangle ?? []) {
        let index = place.get(point);
        if (index === undefined) {
          place.set(point, (index = place.size));
          for (let k = 0; k < 3; k++) positions.push(this.positions[point * 3 + k]!);
        }
        indices.push(index);
      }
    }
    return { positions: new Float32Array(positions), indices: new Uint32Array(indices) };
  }
}

export type { CrossSection, Manifold };
