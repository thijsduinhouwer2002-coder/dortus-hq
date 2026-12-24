import { Tree } from "../check/tree";
import type { Part } from "../model";
import type { Step } from "./index";
import type { Size } from "./size";

type Triangle = [number, number, number, number, number, number, number, number, number];

/** Kleinste ruimte in mm tussen doos en deksel over de hele weg, per plek waar het krap kan worden. */
export type Travel = { wall: number; roof: number; pin: number };

const EPS = 1e-3;

/**
 * Meet hoeveel ruimte de deksel onderweg houdt. `box` en `cover` staan in de dichte stand om de z-as.
 *
 * De deksel draait om de as en gaat nooit lager dan dicht. Daarom kan het in drieën:
 * - de wand: het verschil in straal geldt bij elke draai en elke hoogte tegelijk;
 * - dak en onderrand: het verschil in hoogte is het kleinst als het doosje dicht is;
 * - de pen, en al het andere dat verder naar binnen steekt dan de wand hoort: dat volgen we door de
 *   groef, in stappen van hooguit `mm` millimeter.
 * Elke driehoek hoort bij een van de drie, dus er blijft niets ongemeten.
 */
export function travel(box: Part, cover: Part, path: Step[], size: Size, mm = 1): Travel {
  if (path.some((step) => step.lift < -EPS)) throw new Error("The lid can not go lower than closed.");
  let widest = 0, boxTop = -Infinity, footTop = -Infinity;
  const maze: Triangle[] = [];
  for (const t of triangles(box)) {
    const high = Math.max(t[2], t[5], t[8]);
    boxTop = Math.max(boxTop, high);
    // De brede voet ligt helemaal onder de onderrand van de deksel.
    if (high <= size.base + EPS) {
      footTop = Math.max(footTop, high);
      continue;
    }
    maze.push(t);
    widest = Math.max(widest, Math.hypot(t[0], t[1]), Math.hypot(t[3], t[4]), Math.hypot(t[6], t[7]));
  }

  let narrowest = Infinity, roofLow = Infinity, coverLow = Infinity;
  const pin: Triangle[] = [];
  const flat = size.sleeve * Math.cos(Math.PI / 144) - 0.02;
  for (const t of triangles(cover)) {
    const low = Math.min(t[2], t[5], t[8]);
    coverLow = Math.min(coverLow, low);
    if (low >= size.ceiling - EPS) roofLow = Math.min(roofLow, low);
    else if (Math.min(Math.hypot(t[0], t[1]), Math.hypot(t[3], t[4]), Math.hypot(t[6], t[7])) < flat) pin.push(t);
    else narrowest = Math.min(narrowest, toAxis(t));
  }
  if (pin.length === 0) throw new Error("The lid has no pin.");

  const still = new Tree(Float64Array.from(pin.flat())), moving = still.clone();
  const grooves = new Tree(Float64Array.from(maze.flat()));
  let nearest = size.gap + 1;
  for (const { turn, lift } of along(path, size.outer, mm)) {
    const c = Math.cos(turn), s = Math.sin(turn);
    moving.moveFrom(still, [c, -s, 0, 0, s, c, 0, 0, 0, 0, 1, lift]);
    nearest = moving.distance(grooves, nearest).distance;
    if (nearest === 0) break;
  }
  return { wall: narrowest - widest, roof: Math.min(roofLow - boxTop, coverLow - footTop), pin: nearest };
}

function* triangles({ positions: p, indices }: Part): Generator<Triangle> {
  for (let i = 0; i < indices.length; i += 3) {
    const a = indices[i]! * 3, b = indices[i + 1]! * 3, c = indices[i + 2]! * 3;
    yield [p[a]!, p[a + 1]!, p[a + 2]!, p[b]!, p[b + 1]!, p[b + 2]!, p[c]!, p[c + 1]!, p[c + 2]!];
  }
}

/** Afstand van een driehoek tot de z-as, van bovenaf gezien. Ligt de as erin, dan is het 0. */
function toAxis(t: Triangle): number {
  let nearest = Infinity, left = 0, right = 0;
  for (let k = 0; k < 3; k++) {
    const x = t[k * 3]!, y = t[k * 3 + 1]!, n = ((k + 1) % 3) * 3;
    const dx = t[n]! - x, dy = t[n + 1]! - y;
    const f = Math.min(1, Math.max(0, -(x * dx + y * dy) / (dx * dx + dy * dy || 1)));
    nearest = Math.min(nearest, Math.hypot(x + f * dx, y + f * dy));
    const side = x * dy - y * dx;
    if (side > 0) left++;
    if (side < 0) right++;
  }
  return left === 3 || right === 3 ? 0 : nearest;
}

/** De hele weg in kleine stappen, met begin, eind en elke bocht erbij. */
function* along(path: Step[], radius: number, mm: number): Generator<Step> {
  yield path[0]!;
  for (let i = 1; i < path.length; i++) {
    const a = path[i - 1]!, b = path[i]!;
    const count = Math.max(1, Math.ceil(Math.hypot((b.turn - a.turn) * radius, b.lift - a.lift) / mm));
    for (let k = 1; k <= count; k++) yield { turn: a.turn + ((b.turn - a.turn) * k) / count, lift: a.lift + ((b.lift - a.lift) * k) / count };
  }
}
