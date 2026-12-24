import { expect, test } from "vitest";
import { boxFileName, fileName } from "./file-name";

test.each([
  ["Emma", "maze-gift-emma"],
  ["Ñoño", "maze-gift-nono"],
  ["İpek Şahin", "maze-gift-ipek-sahin"],
  ["José & Zoë", "maze-gift-jose-zoe"],
  ["♥", "maze-gift"],
  ["", "maze-gift"],
])("bestandsnaam van %j is %s", (name, file) => expect(fileName(name)).toBe(file));

test.each([
  ["Emma", { seed: 4321, difficulty: 3, size: 36, height: 85, gap: 0.4 }, "maze-gift-emma-4321-hard-36x85-gap04"],
  ["", { seed: 1, difficulty: 1, size: 56, height: 90, gap: 0.45 }, "maze-gift-1-easy-56x90-gap045"],
  ["Zoë", { seed: 9999, difficulty: 2, size: 30, height: 120, gap: 0.1 + 0.2 }, "maze-gift-zoe-9999-medium-30x120-gap03"],
])("naam van %j met %j is %s", (name, values, file) => expect(boxFileName(name, values)).toBe(file));
