import { beforeAll, describe, expect, test } from "vitest";
import type { Point2 } from "./gear";
import { meshedPhase, pitchRadius, tipRadius } from "./gear";
import { looseness, maxLetters, place, plan, printedOutline, ready } from "./index";
import { withKit } from "./solid";
import { start } from "./testing";

/**
 * Hoe de tandwielen staan hangt alleen af van het aantal letters en van welke letters op hun kop hetzelfde zijn.
 * Met H (wel) en A (niet) lopen we daarom elke naam van 2 tot 10 letters langs.
 */
const LETTERS = [10, 14, 22];
const GAPS = [0.3, 0.45];
const BEDS = [170, 240];
const LONGEST = 10;
/** Graden per stap van het aandrijvende tandwiel. */
const STEP = 0.25;

type Pair = { driver: number; driven: number; module: number; gap: number };
const pairs = new Map<string, Pair>();
const facts = { names: 0, apart: Infinity, open: 0, wide: -Infinity, play: 0 };

beforeAll(async () => {
  await ready;
  for (const bed of BEDS) for (const gap of GAPS) for (const letter of LETTERS) {
    for (let count = 2; count <= Math.min(LONGEST, maxLetters(bed)); count++) {
      for (let bits = 0; bits < 2 ** count; bits++) {
        const name = Array.from({ length: count }, (_, i) => ((bits >> i) & 1 ? "H" : "A")).join("");
        look(name, { bed, gap, letter });
      }
    }
  }
}, 600_000);

function look(name: string, values: { bed: number; gap: number; letter: number }): void {
  const { gap, letters, teeth, module, rise } = plan(name, values);
  const placed = place(letters, teeth, module, rise, gap);
  const reach = (count: number) => tipRadius(count, module) - gap / 2;
  facts.names++;
  // Bij kleinere letters of meer ruimte zakt een lange naam verder. Dan waarschuwt de pagina, zie `leanNote`.
  if (gap === start.gap && values.letter === start.letter) facts.play = Math.max(facts.play, ...placed.map(looseness));
  facts.wide = Math.max(facts.wide, 2 * Math.max(...placed.map((gear) => Math.abs(gear.x) + reach(gear.teeth))) - values.bed);
  for (const gear of placed) {
    const { parent } = gear;
    if (parent) {
      pairs.set([parent.teeth, gear.teeth, module, gap].join(), { driver: parent.teeth, driven: gear.teeth, module, gap });
    }
    const open: [number, number][] = [];
    for (const other of placed) {
      if (other === gear) continue;
      const between = Math.hypot(other.x - gear.x, other.y - gear.y);
      if (other !== parent && other.parent !== gear) {
        facts.apart = Math.min(facts.apart, between - reach(gear.teeth) - reach(other.teeth));
        continue;
      }
      // Hier snijdt de kamer van de buur, met de weggeknipte punt erbij, een stuk uit de lip die dit tandwiel vasthoudt.
      const a = reach(gear.teeth), b = reach(other.teeth) + gap + 1.5;
      const half = Math.acos((a * a + between * between - b * b) / (2 * a * between));
      const middle = Math.atan2(other.y - gear.y, other.x - gear.x);
      open.push([middle - half, middle + half]);
    }
    facts.open = Math.max(facts.open, widestArc(open));
  }
}

/** Grootste stuk rand zonder lip, in graden. Openingen die in elkaar overlopen tellen als één. */
function widestArc(arcs: [number, number][]): number {
  const turn = 2 * Math.PI;
  const sorted = arcs.map(([from, to]): [number, number] => {
    const begin = ((from % turn) + turn) % turn;
    return [begin, begin + to - from];
  }).sort((a, b) => a[0] - b[0]);
  // Twee keer rond, zodat een opening over de nul heen ook meetelt.
  let widest = 0, from = -1, to = -1;
  for (const [begin, end] of [...sorted, ...sorted.map(([b, e]): [number, number] => [b + turn, e + turn])]) {
    if (begin > to) [from, to] = [begin, end];
    else to = Math.max(to, end);
    widest = Math.max(widest, to - from);
  }
  return (Math.min(widest, turn) * 180) / Math.PI;
}

test("alle patronen van 2 tot 10 letters zijn bekeken", () => {
  // 2² + ... + 2⁹ op het kleine bed, en 2¹⁰ erbij op het grote.
  expect(facts.names).toBe((1020 + 2044) * GAPS.length * LETTERS.length);
});

test("tandwielen die geen buren zijn komen nooit bij elkaar", () => {
  expect(facts.apart).toBeGreaterThan(5);
});

test("de lijst houdt elk tandwiel rondom vast: nergens is een halve rand open", () => {
  expect(facts.open).toBeLessThan(180);
});

test("elke naam past op het bed en de losste letter zakt met de gewone schuiven niet verder dan 25 graden", () => {
  expect(facts.wide).toBeLessThan(0);
  expect(facts.play).toBeLessThan(25);
});

describe("elk stel tandwielen dat voorkomt, per kwart graad over een hele tand", () => {
  test("houdt overal de gevraagde ruimte, klemt niet als het naar elkaar schuift en slaat niet over", { timeout: 1_800_000 }, () => {
    expect(pairs.size).toBeGreaterThan(100);
    const wrong: string[] = [];
    for (const pair of pairs.values()) {
      const { free, close, hits } = measure(pair);
      if (free < pair.gap - 0.005 || close <= 0 || hits < 5) wrong.push(`${JSON.stringify(pair)}: ${free} ${close} ${hits}`);
    }
    expect(wrong).toEqual([]);
  });
});

/** `free`: ruimte midden in de tanden. `close`: ruimte als alle speling eruit is. `hits`: hoe vaak ze elkaar raken als ze zo ver mogelijk uit elkaar staan. */
function measure({ driver, driven, module, gap }: Pair): { free: number; close: number; hits: number } {
  const between = pitchRadius(driver, module) + pitchRadius(driven, module);
  return withKit((kit) => {
    const outline = (teeth: number, phase: number) => printedOutline(kit, teeth, phase, module, gap).toPolygons()[0] as Point2[];
    const a = outline(driver, 0), b = outline(driven, meshedPhase({ teeth: driver, phase: 0 }, driven, 0));
    const steps = Math.ceil(360 / driver / STEP);
    let free = Infinity, close = Infinity, hits = 0;
    for (let i = 0; i <= steps; i++) {
      const degrees = (i / steps) * (360 / driver);
      const left = near(turned(a, degrees, 0), between, module), at = (x: number) => near(turned(b, (-degrees * driver) / driven, x), between, module);
      free = Math.min(free, distance(left, at(between)));
      close = Math.min(close, distance(left, at(between - 2 * gap + 0.02)));
    }
    // De buur staat stil en het wiel draait een hele tand door: dan moeten ze elkaar tegenkomen.
    const still = near(turned(b, 0, between + 2 * gap), between, module);
    for (let i = 0; i < 24; i++) if (distance(near(turned(a, (i / 24) * (360 / driver), 0), between, module), still) === 0) hits++;
    return { free, close, hits };

    /** Alleen de lijnen rond de plek waar de tanden in elkaar grijpen. */
    function near(points: Point2[], middle: number, size: number): number[] {
      const x = (middle * driver) / (driver + driven), lines: number[] = [];
      points.forEach((p, i) => {
        const q = points[(i + 1) % points.length]!;
        if (Math.min(Math.hypot(p[0] - x, p[1]), Math.hypot(q[0] - x, q[1])) < 4 * size) lines.push(p[0], p[1], q[0], q[1]);
      });
      return lines;
    }
  });
}

function turned(points: Point2[], degrees: number, x: number): Point2[] {
  const c = Math.cos((degrees * Math.PI) / 180), s = Math.sin((degrees * Math.PI) / 180);
  return points.map(([px, py]) => [c * px - s * py + x, s * px + c * py]);
}

/** Kleinste afstand tussen twee rijen lijnen, 0 als ze elkaar kruisen. */
function distance(a: number[], b: number[]): number {
  let least = Infinity;
  for (let i = 0; i < a.length; i += 4) {
    const ax = a[i]!, ay = a[i + 1]!, bx = a[i + 2]!, by = a[i + 3]!;
    for (let j = 0; j < b.length; j += 4) {
      const cx = b[j]!, cy = b[j + 1]!, dx = b[j + 2]!, dy = b[j + 3]!;
      // Verder weg dan wat we al vonden: overslaan.
      if (Math.min(cx, dx) - Math.max(ax, bx) >= least || Math.min(ax, bx) - Math.max(cx, dx) >= least) continue;
      if (Math.min(cy, dy) - Math.max(ay, by) >= least || Math.min(ay, by) - Math.max(cy, dy) >= least) continue;
      const side = (px: number, py: number, qx: number, qy: number, rx: number, ry: number) => (qx - px) * (ry - py) - (qy - py) * (rx - px);
      if (side(ax, ay, bx, by, cx, cy) * side(ax, ay, bx, by, dx, dy) <= 0 && side(cx, cy, dx, dy, ax, ay) * side(cx, cy, dx, dy, bx, by) <= 0) return 0;
      least = Math.min(least, toLine(ax, ay, cx, cy, dx, dy), toLine(bx, by, cx, cy, dx, dy), toLine(cx, cy, ax, ay, bx, by), toLine(dx, dy, ax, ay, bx, by));
    }
  }
  return least;
}

function toLine(x: number, y: number, ax: number, ay: number, bx: number, by: number): number {
  const ux = bx - ax, uy = by - ay;
  const along = Math.min(1, Math.max(0, ((x - ax) * ux + (y - ay) * uy) / (ux * ux + uy * uy)));
  return Math.hypot(ax + along * ux - x, ay + along * uy - y);
}
