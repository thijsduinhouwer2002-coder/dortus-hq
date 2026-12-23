import { describe, expect, test } from "vitest";
import { checkModel } from "../check";
import { GLYPHS } from "./glyphs";
import { cleanName, createDragon, MAX_NAME_LENGTH, readName, type Dragon } from "./index";
import { joint } from "./joint";
import { Flat, scope, solidFrom } from "./kernel";
import { LETTER_HEIGHT } from "./link";
import { outline } from "./name";

const NORMAL = { size: 100, tail: 5, clearance: 0.4 };
const SMALL = { size: 80, tail: 5, clearance: 0.4 };

const pieces = (flat: Flat) => flat.decompose().filter((piece) => piece.area() > 0.01).length;
const holes = (flat: Flat) => flat.toPolygons().filter((line) => new Flat([[...line].reverse()]).area() > 0.01).length;

/** Snijdt de letter in het klare onderdeel doormidden en legt hem naast de bedoelde vorm. */
function compare(dragon: Dragon, part: string, sign: string, size: number) {
  return scope(() => {
    const { positions, indices } = dragon.parts.find((p) => p.name === part)!;
    const at = dragon.joints.findIndex((j) => j.part === part);
    const [x, y] = dragon.joints[at]!.origin, [nx, ny] = dragon.joints[at + 1]!.origin;
    const heading = (Math.atan2(ny - y, nx - x) * 180) / Math.PI;
    const solid = solidFrom(positions, indices).translate(-x, -y, 0).rotate(0, 0, -heading);
    const top = joint(size, 0.4).top;

    // Waar de letter zit, volgt uit de driehoeken met de letterkleur.
    const c = Math.cos((-heading * Math.PI) / 180), s = Math.sin((-heading * Math.PI) / 180);
    const low = [Infinity, Infinity], high = [-Infinity, -Infinity];
    for (const [start, count] of dragon.accents[part]!) {
      for (let i = start; i < start + count; i++) {
        const px = positions[indices[i]! * 3]! - x, py = positions[indices[i]! * 3 + 1]! - y;
        [px * c - py * s, px * s + py * c].forEach((value, k) => {
          low[k] = Math.min(low[k]!, value);
          high[k] = Math.max(high[k]!, value);
        });
      }
    }
    const wide = high[0]! - low[0]!, tall = high[1]! - low[1]!, margin = 0.4;
    const window = Flat.square([wide + 2 * margin, tall + 2 * margin]).translate([low[0]! - margin, low[1]! - margin]);
    const found = solid.slice(top + LETTER_HEIGHT / 2).intersect(window);
    const under = solid.slice(top - 0.05);

    const drawn = Flat.nonZero(outline(sign)), box = drawn.bounds();
    const sx = wide / (box.max[0] - box.min[0]), sy = tall / (box.max[1] - box.min[1]);
    const wanted = drawn.translate([-box.min[0], -box.min[1]]).scale([sx, sy]).translate([low[0]!, low[1]!]);
    const thin = 0.4 * size;
    return {
      sign,
      wrong: (found.subtract(wanted).area() + wanted.subtract(found).area()) / wanted.area(),
      floating: found.subtract(under).area(),
      pieces: pieces(found), wantedPieces: pieces(wanted),
      holes: holes(found), wantedHoles: holes(wanted),
      // Wat overblijft als je overal 0,4 mm afhaalt. Een lijn die dan breekt, is te dun voor de printer.
      sturdy: pieces(found.offset(-thin, "Round", 2, 16)) >= pieces(wanted),
      squeeze: sx / sy,
      tall,
      capital: box.max[1] - box.min[1] >= 900,
    };
  });
}

const signs = Object.keys(GLYPHS);
const groups = Array.from({ length: Math.ceil(signs.length / MAX_NAME_LENGTH) }, (_, i) => signs.slice(i * MAX_NAME_LENGTH, (i + 1) * MAX_NAME_LENGTH));

describe.each([["normaal", NORMAL], ["klein", SMALL]] as const)("%s", (_label, values) => {
  test.each(groups.map((group) => [group.join("")]))("letters blijven heel en leesbaar: %s", { timeout: 60_000 }, (text) => {
    const dragon = createDragon(text).build(values);
    const { links } = readName(text);
    const size = values.size / 100;
    const wrong = links.map((sign, i) => compare(dragon, `Letter ${i + 1}`, sign, size)).filter((r) =>
      r.wrong > 0.02 || r.floating > 0.02 || r.pieces !== r.wantedPieces || r.holes !== r.wantedHoles || !r.sturdy
      || r.squeeze < 0.75 || r.squeeze > 1.001 || (r.capital && r.tall < 9 * size));
    expect(wrong).toEqual([]);
    expect(checkModel(dragon).issues).toEqual([]);
  });
});

test("de naam leest van kop naar staart, met een lege schakel voor een spatie", () => {
  const names = createDragon("Jan P").build(NORMAL).parts.map((part) => part.name);
  const from = names.indexOf("Letter 1");
  expect(names.slice(from, from + 5)).toEqual(["Letter 1", "Letter 2", "Letter 3", "Body 1", "Letter 4"].map((name) =>
    name === "Body 1" ? names[from + 3]! : name));
  expect(names[from + 3]).toMatch(/^Body/);
  expect(new Set(names).size).toBe(names.length);
});

test.each([
  ["Zoë", "ZOË"], ["José", "JOSÉ"], ["Zoe\u0308", "ZOË"], ["Weiß", "WEISS"], ["O’Neil", "O'NEIL"], ["Anne–Fleur", "ANNE-FLEUR"],
  ["  Bo   Li ", "BO LI"], ["Łukasz", "ŁUKASZ"], ["Søren", "SØREN"], ["Жанна", "ЖАННА"], ["Νίκος", "ΝΊΚΟΣ"], ["Thảo", "THẢO"], ["❤️ Mia", "♥ MIA"],
])("%s wordt %s", (typed, shown) => {
  expect(readName(typed)).toEqual({ links: Array.from(shown), unsupported: [], problem: undefined });
});

test("een Hebreeuwse naam begint bij de staart, zodat je hem van rechts naar links leest", () => {
  expect(readName("נועה").links.join("")).toBe("העונ");
});

test("zegt eerlijk welke tekens niet kunnen", () => {
  const { unsupported, problem } = readName("李a🐉");
  expect(unsupported).toEqual(["李", "🐉"]);
  expect(problem).toContain("李 🐉");
  expect(cleanName("李a🐉")).toBe("A");
  expect(() => createDragon("李").build(NORMAL)).toThrow("李");
  expect(readName("   ").problem).toBeTruthy();
  expect(readName("A".repeat(MAX_NAME_LENGTH + 1)).problem).toBeTruthy();
  expect(readName("constructor").unsupported).toEqual([]);
});

test.each(["I", "Bo", "Emma", "Wilhelmina", "Maximiliaan-Alexander", "W".repeat(MAX_NAME_LENGTH), "I".repeat(MAX_NAME_LENGTH)])(
  "%s past opgerold op een printbed van 256 mm", { timeout: 60_000 }, (name) => {
    const dragon = createDragon(name).build({ size: 100, tail: 12, clearance: 0.4 });
    expect(Math.max(dragon.size[0], dragon.size[1])).toBeLessThan(250);
    expect(checkModel(dragon).issues).toEqual([]);
  });
