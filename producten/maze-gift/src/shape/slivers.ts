/** Punten die dichter bij elkaar liggen dan dit (in mm) worden er één. */
const CLOSE = 0.0005;
/** Lager dan dit (in mm) is een driehoek zo plat dat we hem wegwerken. */
const THIN = 0.005;
/** Van een driehoek lager dan dit zegt de richting niets meer, dat is vooral afronding. */
const UNCLEAR = 0.005;

/**
 * Werkt driehoeken weg die bijna geen oppervlak hebben. Ze ontstaan waar een letter net langs een
 * vouw van de wand snijdt. De vorm verschuift hooguit `THIN` en elke rand houdt precies twee
 * driehoeken, dus een dicht onderdeel blijft dicht.
 */
export function removeSlivers(positions: Float32Array, indices: Uint32Array): Uint32Array {
  const kept = mergeShortEdges(positions, indices);
  flipLongEdges(positions, kept);
  return kept;
}

/** Twee punten die bijna op elkaar liggen worden er één. De twee driehoeken ertussen vervallen. */
function mergeShortEdges(positions: Float32Array, source: Uint32Array): Uint32Array {
  const indices = source.slice();
  const around = new Map<number, number[]>();
  for (let i = 0; i < indices.length; i++) {
    const list = around.get(indices[i]!);
    if (list) list.push(i - (i % 3));
    else around.set(indices[i]!, [i - (i % 3)]);
  }
  const removed = new Set<number>();
  const trianglesOf = (point: number) => around.get(point)!.filter((t) => !removed.has(t));
  const neighboursOf = (triangles: number[]) => new Set(triangles.flatMap((t) => [indices[t]!, indices[t + 1]!, indices[t + 2]!]));

  for (let i = 0; i < indices.length; i++) {
    const t = i - (i % 3);
    const a = indices[i]!, b = indices[t + ((i + 1) % 3)]!;
    if (removed.has(t) || Math.hypot(...between(positions, a, b)) >= CLOSE) continue;
    const fromA = trianglesOf(a), fromB = trianglesOf(b);
    // Alleen als er precies twee driehoeken tussen zitten. Anders zou de huid aan zichzelf vastgroeien.
    const nearB = neighboursOf(fromB);
    const shared = [...neighboursOf(fromA)].filter((point) => point !== a && point !== b && nearB.has(point));
    const both = fromA.filter((t2) => fromB.includes(t2));
    if (shared.length !== 2 || both.length !== 2) continue;
    for (const gone of both) removed.add(gone);
    for (const moved of fromA) {
      if (removed.has(moved)) continue;
      for (let k = 0; k < 3; k++) if (indices[moved + k] === a) indices[moved + k] = b;
      around.get(b)!.push(moved);
    }
  }
  return indices.filter((_, i) => !removed.has(i - (i % 3)));
}

/**
 * Ligt een hoek bijna op de overliggende rand, dan wordt die rand vervangen door de andere diagonaal
 * van de twee driehoeken eromheen.
 */
function flipLongEdges(positions: Float32Array, indices: Uint32Array): void {
  const points = positions.length / 3;
  const triangleAt = new Map<number, number>();
  const edge = (from: number, to: number) => from * points + to;
  const link = (t: number) => {
    for (let k = 0; k < 3; k++) triangleAt.set(edge(indices[t + k]!, indices[t + ((k + 1) % 3)]!), t);
  };
  for (let t = 0; t < indices.length; t += 3) link(t);

  for (let round = 0; round < 10; round++) {
    let changed = false;
    for (let t = 0; t < indices.length; t += 3) {
      const { height, longest } = flatness(positions, indices[t]!, indices[t + 1]!, indices[t + 2]!);
      if (height >= THIN) continue;
      const a = indices[t + longest]!, b = indices[t + ((longest + 1) % 3)]!, c = indices[t + ((longest + 2) % 3)]!;
      const other = triangleAt.get(edge(b, a));
      if (other === undefined) continue;
      const d = indices[other]! + indices[other + 1]! + indices[other + 2]! - a - b;
      if (triangleAt.has(edge(c, d)) || triangleAt.has(edge(d, c))) continue;
      const after = Math.min(flatness(positions, a, d, c).height, flatness(positions, d, b, c).height);
      if (after <= height) continue;
      // Klapt een van de twee nieuwe driehoeken om, dan zou de huid door zichzelf heen gaan.
      const clear = flatness(positions, b, a, d).height > UNCLEAR;
      if (clear && !(sameSide(positions, [b, a, d], [a, d, c]) && sameSide(positions, [b, a, d], [d, b, c]))) continue;
      triangleAt.delete(edge(a, b));
      triangleAt.delete(edge(b, a));
      indices.set([a, d, c], t);
      indices.set([d, b, c], other);
      link(t);
      link(other);
      changed = true;
    }
    if (!changed) return;
  }
}

type Triangle = [number, number, number];

function sameSide(p: Float32Array, one: Triangle, two: Triangle): boolean {
  const n = normal(p, ...one), m = normal(p, ...two);
  return n[0] * m[0] + n[1] * m[1] + n[2] * m[2] > 0;
}

function between(p: Float32Array, i: number, j: number): Triangle {
  return [p[j * 3]! - p[i * 3]!, p[j * 3 + 1]! - p[i * 3 + 1]!, p[j * 3 + 2]! - p[i * 3 + 2]!];
}

/** Loodrecht op de driehoek, met als lengte twee keer het oppervlak. */
function normal(p: Float32Array, a: number, b: number, c: number): Triangle {
  const u = between(p, a, b), v = between(p, b, c);
  return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
}

/** Kleinste hoogte van een driehoek, en bij welke hoek zijn langste rand begint. */
function flatness(p: Float32Array, a: number, b: number, c: number): { height: number; longest: number } {
  const lengths = [between(p, a, b), between(p, b, c), between(p, c, a)].map((side) => Math.hypot(...side));
  const longest = lengths.indexOf(Math.max(...lengths));
  return { height: Math.hypot(...normal(p, a, b, c)) / lengths[longest]!, longest };
}
