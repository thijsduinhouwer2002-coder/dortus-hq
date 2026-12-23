import { expect, test } from "vitest";
import { fileName } from "./file-name";

test.each([
  ["Emma", "maze-gift-emma"],
  ["Ñoño", "maze-gift-nono"],
  ["İpek Şahin", "maze-gift-ipek-sahin"],
  ["José & Zoë", "maze-gift-jose-zoe"],
  ["♥", "maze-gift"],
  ["", "maze-gift"],
])("bestandsnaam van %j is %s", (name, file) => expect(fileName(name)).toBe(file));
