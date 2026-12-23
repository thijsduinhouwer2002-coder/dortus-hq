import { naamStreken } from "../../../kern/letters.js";
import { kokerUit } from "../../../greep/index.js";
import { DOPMATEN, ontwerp } from "../../../kern/ontwerp.js";
import { naarSTL } from "../../../kern/stl.js";
import { VORMEN } from "../../../kern/vormen.js";
import type { Matrix } from "../check";
import type { Part } from "../model";
import { mendFlat, type Point } from "./mend";
import { grips } from "./grips";
import type { FitId, Flick, MadeGrip, Options, Shape, SizeId } from "./types";

export { fitTest, gapFromTest } from "./fit-test";
export { gripFits, grips } from "./grips";
export * from "./types";

/**
 * Koppelt het scherm aan de rekenkern in `producten/flick-maker/kern`. Hier wordt niets aan de vorm
 * veranderd. Alleen een driehoek zonder oppervlak wordt weggewerkt, zie `mend.ts`.
 */

type Source = Shape & { vorm: keyof typeof VORMEN; colors: [string, string]; extra?: { maat: number; letterDiepte?: number } };

/** Alleen vormen met een greep die in een hand past. Poot, bliksem en boom worden 7 tot 11 cm breed. */
const sources: Source[] = [
  {
    id: "blade", name: "Blade", vorm: "kling", colors: ["#f06a3a", "#ffcd5c"], icon: outline("kling"),
  },
  {
    id: "staff", name: "Staff", vorm: "rond", colors: ["#2f7de0", "#8fe3f2"], icon: outline("rond"),
  },
  { id: "heart", name: "Heart", vorm: "hart", colors: ["#d81e4e", "#ff9db4"], icon: outline("hart"), showEnd: true, extra: { maat: 50 } },
  {
    id: "star", name: "Star", vorm: "ster", colors: ["#7a3fe0", "#ffc94d"], icon: outline("ster"), showEnd: true,
    // Op de standaardmaat lopen de letters in de kuil tussen twee punten door elkaar.
    extra: { maat: 52, letterDiepte: 0.6 },
  },
  { id: "clover", name: "Clover", vorm: "klaver", colors: ["#1f8f4d", "#b5e868"], icon: outline("klaver"), showEnd: true, extra: { maat: 50 } },
  { id: "crystal", name: "Crystal", vorm: "zeshoek", colors: ["#1aa3a3", "#d3b8ff"], icon: outline("zeshoek") },
];
export const shapes: Shape[] = sources;

const LENGTH: Record<SizeId, number> = { small: 470, medium: 600, large: 770 };
const PIECES = 6;
/**
 * Met zes delen blijft er van een hart, ster of klaver in het midden alleen een streepje over.
 * Met vier delen is de punt nog echt een hartje. Hij wordt wel korter: elk deel past net op een bed van 180 mm.
 */
const SHORT_LENGTH: Record<SizeId, number> = { small: 350, medium: 450, large: 540 };
const SHORT_PIECES = 4;
export const GAP: Record<FitId, number> = { tight: 0.3, normal: 0.4, loose: 0.5 };

/** Zo ver blijven de delen op het scherm van klemmen af, in mm speling. */
const ALMOST = 0.02;
const HANDLE = "#2f3b52";
const { voet: CAP_PLATE, pen: CAP_PLUG } = DOPMATEN;

export class NameTooLong extends Error {}

export function build({ shape, text, size, fit, grip, hand = "volwassen", gap = GAP[fit] }: Options): Flick {
  const source = sources.find((s) => s.id === shape);
  if (!source) throw new Error(`Unknown shape: ${shape}`);
  const handleKind = grips.find((g) => g.id === grip);
  if (!handleKind) throw new Error(`Unknown grip: ${grip}`);
  const { name, skipped } = readable(text);
  // Een losse greep voor een kinderhand krijgt een smallere kling: korter en met minder delen.
  const short = source.showEnd || (handleKind.style !== undefined && hand === "kind");
  let made: ReturnType<typeof ontwerp>;
  try {
    made = ontwerp({
      vorm: source.vorm, naam: handleKind.style ? "" : name, lengte: (short ? SHORT_LENGTH : LENGTH)[size],
      schalen: short ? SHORT_PIECES : PIECES, speling: gap, ...source.extra,
    });
  } catch (error) {
    if (error instanceof Error && error.message.includes("past niet leesbaar")) throw new NameTooLong(error.message);
    throw error;
  }

  const height = made.maten.schaalLengte;
  const slide = made.maten.slag - ALMOST / made.maten.helling;
  const count = made.instellingen.schalen;
  const pieces = made.delen.map((deel) => ({ ...deel, driehoeken: mendFlat(deel.driehoeken as Point[]) }));
  const parts: Part[] = pieces.map((deel, i) => {
    // Met een losse greep hoort de koker bij de kling. Zonder is hij zelf het handvat.
    const handleColor = handleKind.style ? source.colors[0] : HANDLE;
    if (deel.soort === "dop") return toPart("Cap", handleColor, deel.driehoeken);
    if (i === 0) return toPart("Handle", handleColor, deel.driehoeken);
    return toPart(i === count - 1 ? "Tip" : `Piece ${i}`, mix(source.colors, handleKind.style ? i / (count - 1) : (i - 1) / (count - 2)), deel.driehoeken);
  });
  const handle = parts[0]!;
  if (name && !handleKind.style) {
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
  const [asideX, asideY] = made.dopVerschuiving as [number, number];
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
    clearance: gap,
    closedLength: CAP_PLATE + CAP_PLUG + height,
    openLength: CAP_PLATE + made.maten.totaal,
    skipped,
    grip: handleKind.style ? { style: handleKind.style, hand, name, tube: kokerUit(made), color: handleKind.color, handle: naarSTL([pieces[0]!]) } : undefined,
  };
}

/** Voegt de losse greep toe aan wat er op het scherm staat. In het bestand van de kling komt hij niet. */
export function withGrip(flick: Flick, { part, pose, below }: MadeGrip): Flick {
  return {
    ...flick,
    print: { parts: [...flick.print.parts, part] },
    pose: (extended) => ({ ...flick.pose(extended), [part.name]: pose }),
    closedLength: flick.closedLength + below,
    openLength: flick.openLength + below,
  };
}

/** Haalt tekens weg die de kern niet kent, zoals emoji, en onthoudt welke dat waren. */
function readable(text: string): { name: string; skipped: string[] } {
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

function mix([from, to]: [string, string], t: number): string {
  const read = (color: string) => [1, 3, 5].map((i) => parseInt(color.slice(i, i + 2), 16));
  const end = read(to);
  return `#${read(from).map((v, k) => Math.round(v + (end[k]! - v) * t).toString(16).padStart(2, "0")).join("")}`;
}

/** Doorsnede van een vorm als SVG-pad in een vlak van 24 x 24. */
function outline(vorm: keyof typeof VORMEN): string {
  const points = VORMEN[vorm]() as [number, number][];
  const xs = points.map(([x]) => x), ys = points.map(([, y]) => y);
  const [left, right, low, high] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
  const scale = 20 / Math.max(right - left, high - low);
  return `M${points.map(([x, y]) => `${(12 + (x - (left + right) / 2) * scale).toFixed(2)} ${(12 - (y - (low + high) / 2) * scale).toFixed(2)}`).join("L")}z`;
}
