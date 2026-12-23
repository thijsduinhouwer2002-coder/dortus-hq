import { ontwerp, DOPMATEN } from "../../../kern/ontwerp.js";
import { naamStreken } from "../../../kern/letters.js";
import { naarSTL } from "../../../kern/stl.js";
import { VORMEN } from "../../../kern/vormen.js";
import type { Matrix } from "../check";
import type { Part } from "../model";
import { mendFlat, type Point } from "./mend";
import type { FitId, Flick } from "./types";

/**
 * Wat elke uitschuifbare vorm nodig heeft, wat er ook omheen zit. Hier wordt niets aan de vorm uit de rekenkern
 * veranderd. Alleen een driehoek zonder oppervlak wordt weggewerkt, zie `mend.ts`.
 *
 * Dit bestand zit in alle pagina's. Haal hier dus niets binnen uit `index.ts` of de map `greep`.
 */

export type { Point } from "./mend";
export type Vorm = keyof typeof VORMEN;
export const GAP: Record<FitId, number> = { tight: 0.3, normal: 0.4, loose: 0.5 };

/** Zo ver blijven de delen op het scherm van klemmen af, in mm speling. */
export const ALMOST = 0.02;
const { voet: CAP_PLATE, pen: CAP_PLUG } = DOPMATEN;

export class NameTooLong extends Error {}

export type Design = ReturnType<typeof ontwerp>;
/** Alle maten van de buizen. Een te lange naam geeft `NameTooLong`. */
export function design(settings: Parameters<typeof ontwerp>[0]): Design {
  try {
    return ontwerp(settings);
  } catch (error) {
    if (error instanceof Error && error.message.includes("past niet leesbaar")) throw new NameTooLong(error.message);
    throw error;
  }
}

export type Look = {
  colors: [string, string];
  /** Kleur van de buitenste buis als die zelf het handvat is. Anders doet hij mee met `colors`. */
  handleColor?: string;
  /** Staat de naam op de buitenste buis? */
  named: boolean;
  skipped: string[];
};

/** Zet de buizen om in onderdelen voor het scherm, met de stand waarin ze in elkaar zitten. */
export function assemble(made: Design, { colors, handleColor, named, skipped }: Look): Flick {
  const height = made.maten.schaalLengte;
  const slide = made.maten.slag - ALMOST / made.maten.helling;
  const count = made.instellingen.schalen;
  const pieces = made.delen.map((deel) => ({ ...deel, driehoeken: mendFlat(deel.driehoeken as Point[]) }));
  const parts: Part[] = pieces.map((deel, i) => {
    if (deel.soort === "dop") return toPart("Cap", handleColor ?? colors[0], deel.driehoeken);
    if (i === 0) return toPart("Handle", handleColor ?? colors[0], deel.driehoeken);
    return toPart(i === count - 1 ? "Tip" : `Piece ${i}`, mix(colors, handleColor ? (i - 1) / (count - 2) : i / (count - 1)), deel.driehoeken);
  });
  const handle = parts[0]!;
  if (named) {
    // Onderaan is de koker dikker, daar loopt hij steiler. Zo ver staat de wand op elke hoogte naar binnen.
    const { helling, loop, hals, rand } = made.maten;
    const inset = (z: number) => (z < hals ? helling * z : loop * z + rand);
    handle.accent = findLetters(handle, height, (z) => inset(height) - inset(z));
  }

  handle.accentColor = "#ffd76a";
  // De kopse kant krijgt een lichte kleur, daaraan herken je de vorm als hij open is.
  const tip = parts[count - 1]!;
  tip.accent = findTop(tip);
  tip.accentColor = "#fff6e0";

  const turn = turnToFront(handle);
  const [asideX, asideY] = (made.dopVerschuiving ?? [0, 0]) as [number, number];
  const lift = CAP_PLUG + 0.2;
  return {
    print: { parts },
    file: () => naarSTL(pieces),
    pose(extended) {
      const result: Record<string, Matrix> = { Handle: place(turn, 0, 0, 0), Cap: place(turn, -asideX, -asideY, -CAP_PLATE - 0.05) };
      for (let i = 1; i < count; i++) result[parts[i]!.name] = place(turn, 0, 0, lift + extended * (i * slide - lift));
      return result;
    },
    turn,
    clearance: made.instellingen.speling,
    closedLength: CAP_PLATE + CAP_PLUG + height,
    openLength: CAP_PLATE + made.maten.totaal,
    skipped,
  };
}

/** Haalt tekens weg die de kern niet kent, zoals emoji, en onthoudt welke dat waren. */
export function readable(text: string): { name: string; skipped: string[] } {
  const skipped = new Set<string>();
  const good = (text.normalize("NFC").match(/\P{M}\p{M}*/gu) ?? []).filter((c) => {
    if (/^\s$/.test(c)) return true;
    try {
      naamStreken(c);
      return true;
    } catch {
      skipped.add(c);
      return false;
    }
  });
  return { name: good.join("").replace(/\s+/g, " ").trim(), skipped: [...skipped] };
}

export function toPart(name: string, color: string, corners: Point[]): Part {
  const seen = new Map<Point, number>();
  const positions: number[] = [];
  const indices = new Uint32Array(corners.length);
  corners.forEach((point, i) => {
    let at = seen.get(point);
    if (at === undefined) {
      at = seen.size;
      seen.set(point, at);
      positions.push(...point);
    }
    indices[i] = at;
  });
  return { name, color, positions: Float32Array.from(positions), indices };
}

/**
 * Zet alles waar `value` negatief is achteraan, zodat het op het scherm een eigen kleur krijgt.
 * Met `cut` knippen we driehoeken precies op de grens door. Dat geeft een gladde rand om de letters, maar ook smalle
 * driehoekjes. Daarom is dat alleen voor het beeld en nooit voor het bestand.
 */
export function colorLast(corners: Point[], value: (p: Point) => number, cut: boolean): { corners: Point[]; from: number } {
  const plain: Point[] = [], marked: Point[] = [];
  const known = new Map<Point, number>(), middles = new Map<Point, Map<Point, Point>>();
  const at = (p: Point) => {
    if (!known.has(p)) known.set(p, value(p));
    return known.get(p)!;
  };
  /** Een rand hoort bij twee driehoeken. Beide krijgen hetzelfde punt, anders ontstaat er een kier. */
  const between = (a: Point, b: Point): Point => {
    const done = middles.get(b)?.get(a) ?? middles.get(a)?.get(b);
    if (done) return done;
    const t = at(a) / (at(a) - at(b));
    const point = a.map((v, k) => v + (b[k]! - v) * t) as Point;
    if (!middles.has(a)) middles.set(a, new Map());
    middles.get(a)!.set(b, point);
    return point;
  };
  for (let i = 0; i < corners.length; i += 3) {
    const three = [corners[i]!, corners[i + 1]!, corners[i + 2]!] as const;
    const inside = three.map((p) => at(p) < 0), count = inside.filter(Boolean).length;
    if (!cut || count % 3 === 0) {
      const middle = [0, 1, 2].map((k) => (three[0][k]! + three[1][k]! + three[2][k]!) / 3) as Point;
      (cut ? count === 3 : value(middle) < 0) ? marked.push(...three) : plain.push(...three);
      continue;
    }
    // Een hoek ligt aan de ene kant, de andere twee aan de andere kant.
    const alone = inside.indexOf(count === 1);
    const a = three[alone]!, b = three[(alone + 1) % 3]!, c = three[(alone + 2) % 3]!;
    const ab = between(a, b), ac = between(a, c);
    const [tip, rest] = count === 1 ? [marked, plain] : [plain, marked];
    tip.push(a, ab, ac);
    rest.push(ab, b, c, ab, c, ac);
  }
  return { corners: [...plain, ...marked], from: plain.length };
}

/** De letters zitten vast aan het handvat. Alles wat duidelijk buiten de gladde wand uitsteekt, is een letter. */
function findLetters({ positions: p, indices }: Part, height: number, wall: (z: number) => number): [number, number][] {
  const onTop = (i: number) => p[i * 3 + 2]! > height - 1e-4;
  const edges: [number, number, number, number][] = [];
  for (let t = 0; t < indices.length; t += 3) {
    const top = [indices[t]!, indices[t + 1]!, indices[t + 2]!].filter(onTop);
    if (top.length === 2) edges.push([p[top[0]! * 3]!, p[top[0]! * 3 + 1]!, p[top[1]! * 3]!, p[top[1]! * 3 + 1]!]);
  }
  const out = new Float32Array(p.length / 3);
  for (let i = 0; i < out.length; i++) {
    const x = p[i * 3]!, y = p[i * 3 + 1]!;
    let nearest = Infinity;
    for (const [ax, ay, bx, by] of edges) {
      const vx = bx - ax, vy = by - ay;
      const t = Math.min(1, Math.max(0, ((x - ax) * vx + (y - ay) * vy) / (vx * vx + vy * vy || 1)));
      nearest = Math.min(nearest, (x - ax - t * vx) ** 2 + (y - ay - t * vy) ** 2);
    }
    out[i] = Math.sqrt(nearest) - wall(p[i * 3 + 2]!);
  }
  const ranges: [number, number][] = [];
  for (let t = 0; t < indices.length; t += 3) {
    const [a, b, c] = [indices[t]!, indices[t + 1]!, indices[t + 2]!];
    // Vlak op het bed en op de bovenrand telt de afronding van de voet niet mee.
    if (Math.min(p[a * 3 + 2]!, p[b * 3 + 2]!, p[c * 3 + 2]!) < 1 || out[a]! + out[b]! + out[c]! < 1) continue;
    const last = ranges.at(-1);
    if (last && last[1] === t) last[1] = t + 3;
    else ranges.push([t, t + 3]);
  }
  return ranges;
}

/** De platte bovenkant van het binnenste deel. */
function findTop({ positions: p, indices }: Part): [number, number][] {
  const height = p.reduce((high, v, i) => (i % 3 === 2 ? Math.max(high, v) : high), 0);
  const ranges: [number, number][] = [];
  for (let t = 0; t < indices.length; t += 3) {
    if ([0, 1, 2].every((k) => p[indices[t + k]! * 3 + 2]! > height - 1e-3)) ranges.push([t, t + 3]);
  }
  return ranges;
}

/** Hoek waarmee de naam naar voren (-y) komt te staan. */
function turnToFront({ positions: p, indices, accent }: Part): number {
  let x = 0, y = 0;
  for (const [from, to] of accent ?? []) {
    for (let t = from; t < to; t += 3) {
      const [a, b, c] = [indices[t]! * 3, indices[t + 1]! * 3, indices[t + 2]! * 3];
      const uy = p[b + 1]! - p[a + 1]!, uz = p[b + 2]! - p[a + 2]!, ux = p[b]! - p[a]!;
      const vy = p[c + 1]! - p[a + 1]!, vz = p[c + 2]! - p[a + 2]!, vx = p[c]! - p[a]!;
      x += uy * vz - uz * vy;
      y += uz * vx - ux * vz;
    }
  }
  return x || y ? -Math.PI / 2 - Math.atan2(y, x) : 0;
}

/** Eerst verschuiven, dan om de lengteas draaien. */
function place(turn: number, x: number, y: number, z: number): Matrix {
  const c = Math.cos(turn), s = Math.sin(turn);
  return [c, -s, 0, c * x - s * y, s, c, 0, s * x + c * y, 0, 0, 1, z];
}

export function mix([from, to]: [string, string], t: number): string {
  const read = (color: string) => [1, 3, 5].map((i) => parseInt(color.slice(i, i + 2), 16));
  const end = read(to);
  return `#${read(from).map((v, k) => Math.round(v + (end[k]! - v) * t).toString(16).padStart(2, "0")).join("")}`;
}

/** Doorsnede van een vorm als SVG-pad in een vlak van 24 x 24. */
export function outline(vorm: Vorm): string {
  const points = VORMEN[vorm]() as [number, number][];
  const xs = points.map(([x]) => x), ys = points.map(([, y]) => y);
  const [left, right, low, high] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
  const scale = 20 / Math.max(right - left, high - low);
  return `M${points.map(([x, y]) => `${(12 + (x - (left + right) / 2) * scale).toFixed(2)} ${(12 - (y - (low + high) / 2) * scale).toFixed(2)}`).join("L")}z`;
}
