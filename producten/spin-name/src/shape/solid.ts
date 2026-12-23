import Module, { type CrossSection, type Manifold, type ManifoldToplevel } from "manifold-3d";
import wasmUrl from "manifold-3d/manifold.wasm?url";
import type { Part } from "../model";

let library: ManifoldToplevel | undefined;

/** Laadt de rekenbibliotheek. Daarna werkt al het bouwen direct, zonder wachten. */
export const ready: Promise<void> = load();

async function load(): Promise<void> {
  // Buiten de browser vindt de bibliotheek zijn eigen bestand.
  const loaded = await Module(typeof window === "undefined" ? undefined : { locateFile: () => wasmUrl });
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

export function toPart(name: string, color: string, solid: Manifold): Part {
  const simple = solid.simplify(TOLERANCE);
  const mesh = simple.getMesh();
  simple.delete();
  const positions = new Float32Array(mesh.numVert * 3);
  for (let i = 0; i < mesh.numVert; i++) {
    for (let k = 0; k < 3; k++) positions[i * 3 + k] = mesh.vertProperties[i * mesh.numProp + k]!;
  }
  const indices = new Uint32Array(mesh.triVerts);
  turnFlatTriangles(positions, indices);
  return { name, color, positions, indices };
}

/** Lager dan dit (in mm) is een driehoek zo plat dat een slicer hem kan laten vallen. */
const FLAT = 5e-4;

/**
 * Ligt een punt precies op een rechte rand, dan ontstaat een driehoek zonder oppervlak. Die verdwijnt als
 * je de lange zijde vervangt door de andere diagonaal met de buurman. De vorm zelf verandert niet.
 */
function turnFlatTriangles(positions: Float32Array, indices: Uint32Array): void {
  const points = positions.length / 3;
  const key = (a: number, b: number) => a * points + b;
  /** Bij elke gerichte rand de plek in `indices` waar hij begint. */
  const edges = new Map<number, number>();
  const next = (at: number) => (at % 3 === 2 ? at - 2 : at + 1);
  const list = (triangle: number) => {
    for (let at = triangle; at < triangle + 3; at++) edges.set(key(indices[at]!, indices[next(at)]!), at);
  };
  const height = (a: number, b: number, c: number) => {
    const p = [a, b, c].map((i) => positions.subarray(i * 3, i * 3 + 3));
    const side = (u: Float32Array, v: Float32Array) => [v[0]! - u[0]!, v[1]! - u[1]!, v[2]! - u[2]!] as const;
    const u = side(p[0]!, p[1]!), v = side(p[0]!, p[2]!), w = side(p[1]!, p[2]!);
    const area = Math.hypot(u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]);
    return area / Math.max(Math.hypot(...u), Math.hypot(...v), Math.hypot(...w), 1e-12);
  };
  const long = (at: number) => {
    const a = indices[at]! * 3, b = indices[next(at)]! * 3;
    return Math.hypot(positions[a]! - positions[b]!, positions[a + 1]! - positions[b + 1]!, positions[a + 2]! - positions[b + 2]!);
  };
  for (let triangle = 0; triangle < indices.length; triangle += 3) list(triangle);

  for (let round = 0; round < 8; round++) {
    let changed = false;
    for (let triangle = 0; triangle < indices.length; triangle += 3) {
      const before = height(indices[triangle]!, indices[triangle + 1]!, indices[triangle + 2]!);
      if (before >= FLAT) continue;
      const at = [triangle, triangle + 1, triangle + 2].sort((a, b) => long(b) - long(a))[0]!;
      const a = indices[at]!, b = indices[next(at)]!, c = indices[next(next(at))]!;
      const other = edges.get(key(b, a));
      if (other === undefined) continue;
      const d = indices[next(next(other))]!;
      if (c === d || edges.has(key(c, d)) || edges.has(key(d, c))) continue;
      const after = Math.min(height(a, d, c), height(d, b, c));
      if (after <= before) continue;
      const neighbour = other - (other % 3);
      for (const start of [triangle, neighbour]) {
        for (let i = start; i < start + 3; i++) edges.delete(key(indices[i]!, indices[next(i)]!));
      }
      indices.set([a, d, c], triangle);
      indices.set([d, b, c], neighbour);
      list(triangle);
      list(neighbour);
      changed = true;
    }
    if (!changed) return;
  }
}

export type { CrossSection, Manifold };
