import { beforeAll, expect, test } from "vitest";
import { checkModel } from "../check";
import { defaultValues, type Part, type Values } from "../model";
import { assembly, BOX, COVER, mazeGift, ready } from "./index";
import { openingMotion, place } from "./probe";
import { measure } from "./size";
import { travel } from "./travel";

const text = { name: "Emma", message: "" };
const start: Values = { ...defaultValues(mazeGift(text)), size: 30, height: 40, difficulty: 1 };

beforeAll(() => ready);

function setUp(values: Values) {
  const model = mazeGift(text).build(values);
  const moves = assembly(text, values);
  const part = (name: string) => place(model.parts.find((p) => p.name === name)!, moves.closed[name]!);
  return { model, moves, box: part(BOX), cover: part(COVER), size: measure(values) };
}

/** Schuift of draait de deksel een beetje scheef op zijn plek. */
const shift = (part: Part, x: number, y: number, z: number): Part => place(part, [1, 0, 0, x, 0, 1, 0, y, 0, 0, 1, z]);

test("overal is minstens de gekozen ruimte, op de afronding van de ronde wand na", { timeout: 300_000 }, () => {
  for (const gap of [0.3, 0.45, 0.6]) {
    const { box, cover, moves, size } = setUp({ ...start, gap });
    for (const [where, room] of Object.entries(travel(box, cover, moves.path, size))) {
      expect(room, where).toBeGreaterThan(gap - 0.03);
      expect(room, where).toBeLessThan(gap + 0.03);
    }
  }
});

test("de snelle meting zegt hetzelfde als de volledige controle van alle driehoeken", { timeout: 600_000 }, () => {
  const { model, moves, box, cover, size } = setUp(start);
  const quick = Math.min(...Object.values(travel(box, cover, moves.path, size)));
  const full = (minClearance: number) => checkModel(model, { motions: [openingMotion(moves, 6, 3)], minClearance }).ok;
  expect(full(quick - 0.005)).toBe(true);
  expect(full(quick + 0.02)).toBe(false);
});

test("een deksel die ergens klemt valt door de mand", { timeout: 300_000 }, () => {
  const { box, cover, moves, size } = setUp(start);
  const room = (part: Part) => travel(box, part, moves.path, size);
  expect(room(shift(cover, 0, 0, 0.2)).pin).toBeLessThan(size.gap - 0.1);
  expect(room(shift(cover, 0, 0, -0.2)).roof).toBeLessThan(size.gap - 0.1);
  // Uit het midden: de wand die te ver naar binnen komt, wordt net als de pen helemaal gevolgd.
  const aside = room(shift(cover, 0.2, 0, 0));
  expect(Math.min(aside.wall, aside.roof, aside.pin)).toBeCloseTo(size.gap - 0.2, 1);
  // Een pen die door de wand van een ander doolhof moet, raakt.
  const other = assembly(text, { ...start, seed: 2 }).path;
  expect(travel(box, cover, other, size).pin).toBe(0);
  expect(() => travel(box, cover, [{ turn: 0, lift: -1 }], size)).toThrow("lower than closed");
});
