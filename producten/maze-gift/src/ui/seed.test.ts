import { expect, test } from "vitest";
import { readSeed } from "./seed";

const range = { min: 1, max: 9999 };

test.each([["1", 1], ["9999", 9999], [" 37 ", 37], ["0042", 42]])("%j is nummer %i", (text, seed) => {
  expect(readSeed(text, range)).toBe(seed);
});

test.each(["", " ", "0", "10000", "-5", "1.5", "1e3", "abc", "12a"])("%j is geen nummer", (text) => {
  expect(readSeed(text, range)).toBeUndefined();
});
