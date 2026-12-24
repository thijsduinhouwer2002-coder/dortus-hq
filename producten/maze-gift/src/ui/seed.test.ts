import { expect, test } from "vitest";
import { randomSeed, readSeed } from "./seed";

const range = { min: 1, max: 9999 };

test.each([["1", 1], ["9999", 9999], [" 37 ", 37], ["0042", 42]])("%j is nummer %i", (text, seed) => {
  expect(readSeed(text, range)).toBe(seed);
});

test.each(["", " ", "0", "10000", "-5", "1.5", "1e3", "abc", "12a"])("%j is geen nummer", (text) => {
  expect(readSeed(text, range)).toBeUndefined();
});

test("een willekeurig nummer is heel, ligt binnen de grenzen en is nooit het oude", () => {
  const found = Array.from({ length: 500 }, () => randomSeed(range));
  for (const seed of found) expect(readSeed(String(seed), range)).toBe(seed);
  expect(new Set(found).size).toBeGreaterThan(400);
  for (let i = 0; i < 50; i++) expect(randomSeed({ min: 1, max: 2 }, 1)).toBe(2);
});
