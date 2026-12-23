import { beforeAll, expect, test } from "vitest";
import { checkModel } from "../check";
import { defaultValues, type Values } from "../model";
import { assembly, COVER, mazeGift, ready } from "./index";
import { openingMotion } from "./probe";

const text = { name: "Emma", message: "Happy birthday" };
const start = defaultValues(mazeGift(text));

beforeAll(() => ready);

const cases: [string, Values][] = [
  ["standaard", {}],
  ["klein, krappe speling", { size: 30, height: 40, gap: 0.2, difficulty: 3, seed: 2 }],
  ["klein, ruime speling", { size: 30, height: 60, gap: 0.5, difficulty: 3, seed: 3 }],
  ["groot, krappe speling", { size: 60, height: 60, gap: 0.2, difficulty: 2, seed: 4 }],
  ["groot, ruime speling", { size: 60, height: 40, gap: 0.5, difficulty: 3, seed: 5 }],
  ["hoog en moeilijk", { size: 36, height: 120, gap: 0.4, difficulty: 3, seed: 6 }],
];

test.each(cases)("de pen heeft de hele weg lang ruimte: %s", { timeout: 120_000 }, (_label, change) => {
  const values = { ...start, ...change };
  const model = mazeGift(text).build(values);
  const moves = assembly(text, values);
  const motion = openingMotion(moves, 2, 1);
  const { issues, poses } = checkModel(model, { motions: [motion], minClearance: values.gap! - 0.03 });
  expect(issues.map((issue) => issue.message)).toEqual([]);
  expect(poses).toBeGreaterThan(50);
});

test("aan het eind is de deksel helemaal van de doos af", () => {
  const values = start;
  const [box, cover] = mazeGift(text).build(values).parts;
  const { path, closed, moving } = assembly(text, values);
  expect(moving).toEqual([COVER]);
  expect(path[0]).toEqual({ turn: 0, lift: 0 });
  const heights = (positions: Float32Array) => positions.filter((_, i) => i % 3 === 2);
  const boxTop = Math.max(...heights(box!.positions));
  const m = closed[COVER]!;
  const lowest = Math.min(...Array.from(heights(cover!.positions), (z) => m[10]! * z + m[11]!));
  expect(lowest + path.at(-1)!.lift).toBeGreaterThan(boxTop);
});
