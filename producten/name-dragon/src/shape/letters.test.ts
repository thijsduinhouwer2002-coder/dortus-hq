import { expect, test } from "vitest";
import { wallMeter } from "../check/wall";
import { GLYPHS } from "./glyphs";
import { createDragon, readName } from "./index";
import { MIN_WALL } from "./inspect";
import { MAX_NAME_LENGTH } from "./name";

const signs = Object.keys(GLYPHS);

test.each([80, 100])("elk teken heeft op %i%% lijnen die dik genoeg zijn", { timeout: 300_000 }, (size) => {
  const thin: string[] = [];
  let measured = 0;
  for (let i = 0; i < signs.length; i += MAX_NAME_LENGTH) {
    const text = signs.slice(i, i + MAX_NAME_LENGTH).join("");
    const dragon = createDragon(text).build({ size, tail: 5, clearance: 0.4 });
    readName(text).links.forEach((sign, k) => {
      const part = dragon.parts.find(({ name }) => name === `Letter ${k + 1}`)!;
      const wall = wallMeter(part)((t) => dragon.accents[part.name]!.some(([start, count]) => t * 3 >= start && t * 3 < start + count));
      measured++;
      if (wall && wall.thickness < MIN_WALL) thin.push(`${sign} ${wall.thickness.toFixed(2)}`);
    });
  }
  expect(thin).toEqual([]);
  expect(measured).toBe(signs.length);
});
