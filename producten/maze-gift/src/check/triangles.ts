/**
 * Rekenwerk met losse driehoeken. Een driehoek is negen getallen op rij (x, y, z van drie punten),
 * aangewezen met een lijst en een beginplek. Zo hoeft er tijdens het meten niets aangemaakt te worden.
 */
type Numbers = ArrayLike<number>;

/** Zo ver moet een rand er aan beide kanten uitsteken voordat het doorsnijden heet, in mm. */
const PIERCE_DEPTH = 1e-4;

const EDGES = [0, 3, 3, 6, 6, 0] as const;

/** Kleinste afstand in het kwadraat tussen twee lijnstukken. */
function segmentsSquared(p: Numbers, p0: number, p1: number, q: Numbers, q0: number, q1: number): number {
  const ux = p[p1]! - p[p0]!, uy = p[p1 + 1]! - p[p0 + 1]!, uz = p[p1 + 2]! - p[p0 + 2]!;
  const vx = q[q1]! - q[q0]!, vy = q[q1 + 1]! - q[q0 + 1]!, vz = q[q1 + 2]! - q[q0 + 2]!;
  const wx = p[p0]! - q[q0]!, wy = p[p0 + 1]! - q[q0 + 1]!, wz = p[p0 + 2]! - q[q0 + 2]!;
  const a = ux * ux + uy * uy + uz * uz;
  const e = vx * vx + vy * vy + vz * vz;
  const f = vx * wx + vy * wy + vz * wz;
  let s = 0, t = 0;
  if (a === 0) {
    t = e === 0 ? 0 : Math.min(1, Math.max(0, f / e));
  } else {
    const c = ux * wx + uy * wy + uz * wz;
    if (e === 0) {
      s = Math.min(1, Math.max(0, -c / a));
    } else {
      const b = ux * vx + uy * vy + uz * vz;
      const denominator = a * e - b * b;
      s = denominator > 1e-12 * a * e ? Math.min(1, Math.max(0, (b * f - c * e) / denominator)) : 0;
      t = (b * s + f) / e;
      if (t < 0) {
        t = 0;
        s = Math.min(1, Math.max(0, -c / a));
      } else if (t > 1) {
        t = 1;
        s = Math.min(1, Math.max(0, (b - c) / a));
      }
    }
  }
  const dx = wx + ux * s - vx * t, dy = wy + uy * s - vy * t, dz = wz + uz * s - vz * t;
  return dx * dx + dy * dy + dz * dz;
}

// Vlak van een driehoek: richting loodrecht op het vlak en de plek langs die richting.
type Plane = { x: number; y: number; z: number; d: number };
const planeA: Plane = { x: 0, y: 0, z: 0, d: 0 };
const planeB: Plane = { x: 0, y: 0, z: 0, d: 0 };

/** Geeft false als de driehoek plat is en dus geen vlak heeft. */
function setPlane(out: Plane, t: Numbers, i: number): boolean {
  const ux = t[i + 3]! - t[i]!, uy = t[i + 4]! - t[i + 1]!, uz = t[i + 5]! - t[i + 2]!;
  const vx = t[i + 6]! - t[i]!, vy = t[i + 7]! - t[i + 1]!, vz = t[i + 8]! - t[i + 2]!;
  const x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx;
  const length = Math.sqrt(x * x + y * y + z * z); // veel sneller dan Math.hypot
  if (length < 1e-14) return false;
  out.x = x / length;
  out.y = y / length;
  out.z = z / length;
  out.d = out.x * t[i]! + out.y * t[i + 1]! + out.z * t[i + 2]!;
  return true;
}

const height = (p: Plane, t: Numbers, i: number) => p.x * t[i]! + p.y * t[i + 1]! + p.z * t[i + 2]! - p.d;

/** Ligt een punt dat op het vlak van de driehoek ligt ook binnen de driehoek? */
function insideOnPlane(plane: Plane, t: Numbers, i: number, x: number, y: number, z: number): boolean {
  for (let k = 0; k < 6; k += 2) {
    const a = i + EDGES[k]!, b = i + EDGES[k + 1]!;
    const ex = t[b]! - t[a]!, ey = t[b + 1]! - t[a + 1]!, ez = t[b + 2]! - t[a + 2]!;
    const px = x - t[a]!, py = y - t[a + 1]!, pz = z - t[a + 2]!;
    const side =
      plane.x * (ey * pz - ez * py) + plane.y * (ez * px - ex * pz) + plane.z * (ex * py - ey * px);
    if (side < 0) return false;
  }
  return true;
}

/** Prikt een rand van driehoek `e` door driehoek `t`? De hoogtes horen bij de punten van `e`. */
function pierces(
  e: Numbers, ei: number, h0: number, h1: number, h2: number,
  plane: Plane, t: Numbers, ti: number, depth: number,
): boolean {
  for (let k = 0; k < 3; k++) {
    const from = k === 0 ? h0 : k === 1 ? h1 : h2;
    const to = k === 0 ? h1 : k === 1 ? h2 : h0;
    if (!((from > depth && to < -depth) || (from < -depth && to > depth))) continue;
    const a = ei + EDGES[k * 2]!, b = ei + EDGES[k * 2 + 1]!;
    const s = from / (from - to);
    if (
      insideOnPlane(
        plane, t, ti,
        e[a]! + (e[b]! - e[a]!) * s,
        e[a + 1]! + (e[b + 1]! - e[a + 1]!) * s,
        e[a + 2]! + (e[b + 2]! - e[a + 2]!) * s,
      )
    ) return true;
  }
  return false;
}

/** Snijden twee driehoeken echt door elkaar heen? Alleen tegen elkaar aan liggen telt niet. */
export function trianglesCross(a: Numbers, ai: number, b: Numbers, bi: number): boolean {
  if (!setPlane(planeA, a, ai) || !setPlane(planeB, b, bi)) return false;
  return (
    pierces(b, bi, height(planeA, b, bi), height(planeA, b, bi + 3), height(planeA, b, bi + 6), planeA, a, ai, PIERCE_DEPTH) ||
    pierces(a, ai, height(planeB, a, ai), height(planeB, a, ai + 3), height(planeB, a, ai + 6), planeB, b, bi, PIERCE_DEPTH)
  );
}

/** Afstand van de hoekpunten van `o` tot het vlak van `t`, of 0 als een rand van `o` door `t` prikt. */
function cornersSquared(plane: Plane, t: Numbers, ti: number, o: Numbers, oi: number, best: number): number {
  const h0 = height(plane, o, oi), h1 = height(plane, o, oi + 3), h2 = height(plane, o, oi + 6);
  if (pierces(o, oi, h0, h1, h2, plane, t, ti, 0)) return 0;
  for (let k = 0; k < 3; k++) {
    const h = k === 0 ? h0 : k === 1 ? h1 : h2;
    if (h * h >= best) continue;
    const v = oi + k * 3;
    if (insideOnPlane(plane, t, ti, o[v]! - plane.x * h, o[v + 1]! - plane.y * h, o[v + 2]! - plane.z * h)) best = h * h;
  }
  return best;
}

/** Schrijft het vlak van elke driehoek op: vier getallen per stuk, allemaal 0 bij een platte driehoek. */
export function readPlanes(triangles: Numbers, planes: Float64Array): void {
  for (let i = 0, p = 0; p < planes.length; i += 9, p += 4) {
    const found = setPlane(planeA, triangles, i);
    planes[p] = found ? planeA.x : 0;
    planes[p + 1] = found ? planeA.y : 0;
    planes[p + 2] = found ? planeA.z : 0;
    planes[p + 3] = found ? planeA.d : 0;
  }
}

/** Ligt een driehoek helemaal aan één kant van een vlak, minstens de wortel van `limit` ver? */
export function clearOfPlane(planes: Float64Array, p: number, t: Float64Array, i: number, limit: number): boolean {
  const x = planes[p]!, y = planes[p + 1]!, z = planes[p + 2]!, d = planes[p + 3]!;
  const h0 = x * t[i]! + y * t[i + 1]! + z * t[i + 2]! - d;
  if (h0 * h0 < limit) return false;
  const h1 = x * t[i + 3]! + y * t[i + 4]! + z * t[i + 5]! - d;
  if (h1 * h1 < limit || h1 > 0 !== h0 > 0) return false;
  const h2 = x * t[i + 6]! + y * t[i + 7]! + z * t[i + 8]! - d;
  return h2 * h2 >= limit && h2 > 0 === h0 > 0;
}

/**
 * Kleinste afstand in het kwadraat tussen twee driehoeken, 0 als ze elkaar raken.
 * Is de afstand zeker niet kleiner dan `limit` (ook in het kwadraat), dan komt `limit` terug.
 */
export function trianglesSquared(a: Numbers, ai: number, b: Numbers, bi: number, limit: number): number {
  let best = limit;
  const flatA = !setPlane(planeA, a, ai);
  const flatB = !setPlane(planeB, b, bi);
  if (!flatB) best = cornersSquared(planeB, b, bi, a, ai, best);
  if (!flatA) best = cornersSquared(planeA, a, ai, b, bi, best);
  if (best === 0) return 0;
  for (let i = 0; i < 6; i += 2) {
    for (let j = 0; j < 6; j += 2) {
      const d = segmentsSquared(a, ai + EDGES[i]!, ai + EDGES[i + 1]!, b, bi + EDGES[j]!, bi + EDGES[j + 1]!);
      if (d < best) best = d;
    }
  }
  return best;
}

/** Kleinste hoogte van een driehoek: 0 als de drie punten op één lijn liggen. */
export function triangleHeight(t: Numbers, i: number): number {
  const ux = t[i + 3]! - t[i]!, uy = t[i + 4]! - t[i + 1]!, uz = t[i + 5]! - t[i + 2]!;
  const vx = t[i + 6]! - t[i]!, vy = t[i + 7]! - t[i + 1]!, vz = t[i + 8]! - t[i + 2]!;
  const longest = Math.max(Math.hypot(ux, uy, uz), Math.hypot(vx, vy, vz), Math.hypot(vx - ux, vy - uy, vz - uz));
  if (longest === 0) return 0;
  return Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx) / longest;
}
