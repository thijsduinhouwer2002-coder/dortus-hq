import { beforeAll, expect, test } from "vitest";
import { readSurface } from "../check/mesh";
import { modelToStl } from "../export";
import { defaultValues, type Part, type Values } from "../model";
import { CONTENTS } from "./contents";
import { assembly, BOX, COVER, mazeGift, ready, type GiftText } from "./index";
import { faults } from "./inspect";
import { place, reach } from "./probe";
import { measure, settings } from "./size";

/**
 * 240 willekeurige doosjes, 80 per moeilijkheid. Alles wordt gemeten aan de driehoeken die in het bestand
 * komen. Alleen voor waar de vakjes liggen gebruiken we de maten. Dit zegt niets over hoe een print draait.
 */
const COUNT = 240;
const NAMES = ["Emma", "Noah", "Zoë", "Jean-Pierre", "Mia & Tom", "Łukasz", "Oma", "Bo", "D'Arcy", "Sofía", "Max", "Ты", "José ♥", "Q", "Lily 2026"];
const MESSAGES = ["", "Happy birthday", "Merry Christmas", "For you ♥", "Open me", "Congrats!"];

/** Eigen dobbelsteen, los van die in het doolhof (Park-Miller). */
function dice(seed: number) {
  let state = seed;
  return (count: number) => {
    state = (state * 48271) % 2147483647;
    return state % count;
  };
}

type Case = { text: GiftText; values: Values };

const roll = dice(20261223);
const cases = Array.from({ length: COUNT }, (_, i): Case => {
  const values: Values = Object.fromEntries(settings.map(({ key, min, max, step }) =>
    [key, Number((min + roll(Math.round((max - min) / step) + 1) * step).toFixed(6))]));
  values.difficulty = (i % 3) + 1;
  // Twee op de vijf doosjes krijgen een maat van de pagina: om en om briefgeld en een cadeaukaart.
  if (i % 5 < 2) Object.assign(values, CONTENTS[i % 5]!.values);
  return { text: { name: NAMES[roll(NAMES.length)]!, message: MESSAGES[roll(MESSAGES.length)]! }, values };
});

beforeAll(() => ready);

/** Leest het doolhof terug uit de vorm: waar is tussen twee vakjes materiaal weg? */
function readMaze(box: Part, values: Values) {
  const { columns, rows, firstRow, rowStep, outer, depth, top, base } = measure(values);
  const angles = columns * 8;
  // Een haar naast de rasterlijnen, zodat geen meetlijn precies langs een rand scheert.
  const middles = Array.from({ length: rows }, (_, row) => firstRow + row * rowStep + 0.0137);
  const heights = [base + 0.3, ...middles, ...middles.slice(1).map((z) => z - rowStep / 2), top - 0.3].sort((a, b) => a - b);
  const { far } = reach(box, angles, heights);
  const isGroove = (angle: number, z: number) => {
    const at = heights.indexOf(z) * angles + (((angle % angles) + angles) % angles);
    return far[at]! < outer - depth / 2;
  };
  // Kolom 0 zit aan de voorkant, op driekwart van de cirkel.
  const front = (angles * 3) / 4;
  const links: [number, number][] = [];
  let solid = 0;
  for (let row = 0; row < rows; row++) {
    for (let column = 0; column < columns; column++) {
      const cell = row * columns + column, angle = front + column * 8;
      if (!isGroove(angle, middles[row]!)) solid++;
      if (isGroove(angle + 4, middles[row]!)) links.push([cell, row * columns + ((column + 1) % columns)]);
      if (row + 1 < rows && isGroove(angle, middles[row + 1]! - rowStep / 2)) links.push([cell, cell + columns]);
    }
  }
  /** Losse openingen in een hele ring, met de kolom waar ze zitten. */
  const openings = (z: number) => {
    const found: number[] = [];
    for (let i = 0; i < angles; i++) {
      if (!isGroove(front + i, z) || isGroove(front + i - 1, z)) continue;
      let width = 1;
      while (width < angles && isGroove(front + i + width, z)) width++;
      found.push(Math.round((i + (width - 1) / 2) / 8) % columns);
    }
    return found;
  };
  return { cells: columns * rows, columns, rows, solid, links, exits: openings(top - 0.3), leaks: openings(base + 0.3) };
}

/** Lost het teruggelezen doolhof op, zonder iets van de maker van het doolhof te gebruiken. */
function solve(cells: number, links: [number, number][], from: number, to: number) {
  const next = Array.from({ length: cells }, (): number[] => []);
  for (const [a, b] of links) {
    next[a]!.push(b);
    next[b]!.push(a);
  }
  const cameFrom = new Map([[from, -1]]);
  for (const [at] of cameFrom) for (const n of next[at]!) if (!cameFrom.has(n)) cameFrom.set(n, at);
  const route: number[] = [];
  for (let at = cameFrom.has(to) ? to : -1; at !== -1; at = cameFrom.get(at)!) route.push(at);
  return { reached: cameFrom.size, route: route.reverse() };
}

/** Alles wat er mis is met het doolhof in deze vorm. Leeg is goed. */
function mazeProblems(box: Part, values: Values, path: { turn: number; lift: number }[]): string[] {
  const maze = readMaze(box, values);
  const { rowStep, columnStep } = measure(values);
  const wrong: string[] = [];
  if (maze.solid > 0) wrong.push(`${maze.solid} cells without a groove`);
  if (maze.exits.length !== 1) wrong.push(`${maze.exits.length} exits`);
  if (maze.leaks.length !== 0) wrong.push("a way out at the bottom");
  const target = (maze.rows - 1) * maze.columns + (maze.exits[0] ?? 0);
  const { reached, route } = solve(maze.cells, maze.links, 0, target);
  if (route.length === 0) wrong.push("no way out");
  // Alles bereikbaar met één verbinding minder dan vakjes: dan bestaat er tussen twee vakjes precies één route.
  if (reached !== maze.cells) wrong.push(`${maze.cells - reached} cells cut off`);
  if (maze.links.length !== maze.cells - 1) wrong.push(`${maze.links.length} links for ${maze.cells} cells`);
  // De laatste stap van de beweging is recht omhoog, het doolhof uit.
  const told = path.slice(0, -1).map(({ turn, lift }) => {
    const column = Math.round(turn / columnStep), row = Math.round(lift / rowStep);
    return row * maze.columns + (((column % maze.columns) + maze.columns) % maze.columns);
  });
  if (told.join() !== route.join()) wrong.push("the shown solution is not the way out");
  return wrong;
}

/** Leest het bestand terug zoals een slicer dat doet: losse driehoeken, zonder te weten wat bij wat hoort. */
async function readStl(blob: Blob): Promise<Part> {
  const view = new DataView(await blob.arrayBuffer());
  const count = view.getUint32(80, true);
  const positions = new Float32Array(count * 9);
  for (let t = 0; t < count; t++) for (let i = 0; i < 9; i++) positions[t * 9 + i] = view.getFloat32(84 + t * 50 + 12 + i * 4, true);
  return { name: "File", color: "#888888", positions, indices: Uint32Array.from({ length: count * 3 }, (_, i) => i) };
}

const width = (part: Part, axis: number) => {
  let low = Infinity, high = -Infinity;
  for (let i = axis; i < part.positions.length; i += 3) {
    low = Math.min(low, part.positions[i]!);
    high = Math.max(high, part.positions[i]!);
  }
  return high - low;
};

/** Steeds 40 doosjes per test, zodat je ziet hoe ver hij is. */
const batches = Array.from({ length: COUNT / 40 }, (_, i) => i * 40);

test.each(batches)("doosje %i en de 39 erna: dicht, op te lossen, één uitgang, en de pen past overal", { timeout: 3_600_000 }, async (first) => {
  const wrong: string[] = [];
  for (const { text, values } of cases.slice(first, first + 40)) {
    const say = (what: string) => wrong.push(`${JSON.stringify({ ...text, ...values })}: ${what}`);
    const model = mazeGift(text).build(values);
    const moves = assembly(text, values);
    mazeProblems(place(model.parts.find((p) => p.name === BOX)!, moves.closed[BOX]!), values, moves.path).forEach(say);
    // Dezelfde keuring als op de pagina: allebei de delen heel, en de deksel houdt de hele weg zijn ruimte.
    const { shape, lid } = faults(model, moves, values);
    [...shape, ...lid].forEach(say);
    // Het bestand zelf: dicht, zonder platte of omgekeerde driehoeken, precies twee losse delen.
    const file = await readStl(modelToStl(model));
    const { holes, cracks, flipped, shared, flat, shells } = readSurface(file, { flatHeight: 1e-4, crackWidth: 1e-3 });
    if (holes + cracks + flipped + shared + flat > 0) say(`STL: ${JSON.stringify({ holes, cracks, flipped, shared, flat })}`);
    if (shells.filter((shell) => shell.volume > 0).length !== 2) say(`STL: ${shells.length} pieces`);
    if (Math.max(width(file, 0), width(file, 1), width(file, 2)) > 180) say("does not fit a 180 mm printer");
  }
  expect(wrong).toEqual([]);
});

test("de proef heeft 80 doosjes per moeilijkheid, elk anders", () => {
  for (const level of [1, 2, 3]) expect(cases.filter((c) => c.values.difficulty === level)).toHaveLength(80);
  expect(new Set(cases.map((c) => JSON.stringify(c))).size).toBe(COUNT);
});

test("de proef ziet een kapot doosje ook echt", { timeout: 300_000 }, () => {
  const text = { name: "", message: "" };
  const values: Values = { ...defaultValues(mazeGift(text)), size: 44 };
  const { path, closed } = assembly(text, values);
  const model = mazeGift(text).build(values);
  const box = place(model.parts.find((p) => p.name === BOX)!, closed[BOX]!);
  expect(mazeProblems(box, values, path)).toEqual([]);
  // Het doolhof van een ander nummer: de getoonde oplossing klopt dan niet.
  const other = mazeGift(text).build({ ...values, seed: 2 }).parts.find((p) => p.name === BOX)!;
  expect(mazeProblems(place(other, closed[BOX]!), values, path)).toContain("the shown solution is not the way out");

  const maze = readMaze(box, values);
  const target = (maze.rows - 1) * maze.columns + maze.exits[0]!;
  const { route } = solve(maze.cells, maze.links, 0, target);
  // Een dichte plek op de route: geen uitweg meer.
  const blocked = maze.links.filter(([a, b]) => !(route.includes(a) && route.includes(b)));
  expect(solve(maze.cells, blocked, 0, target).route).toEqual([]);
  // Een pen die 0,2 millimeter te hoog zit, heeft te weinig ruimte in de groef.
  const high = { path, moving: [COVER], closed: { ...closed, [COVER]: closed[COVER]!.map((v, i) => (i === 11 ? v + 0.2 : v)) } };
  expect(faults(model, high, values).lid).toHaveLength(1);
  expect(faults(model, { path, moving: [COVER], closed }, values)).toEqual({ shape: [], lid: [] });
});
