import { expect, test } from "vitest";
import { fileName } from "../export/fileName";
import { nameHint, sizeText } from "./app";
import { MAX_NAME_LENGTH } from "../shape/name";

test("de bestandsnaam is veilig en herkenbaar", () => {
  expect(fileName("EMMA")).toBe("name-dragon-emma.stl");
  expect(fileName("ANNA & LEO")).toBe("name-dragon-anna-leo.stl");
  expect(fileName("ZOË SØREN")).toBe("name-dragon-zoe-soren.stl");
  expect(fileName("../")).toBe("name-dragon.stl");
});

test("de maat waarschuwt als hij niet op een groot bed past", () => {
  expect(sizeText([172, 153, 34], 401)).toBe("40 cm long. Prints curled up: 172 × 153 mm.");
  expect(sizeText([179, 154, 34], 450)).toContain("Too big for a 180 mm bed");
  expect(sizeText([180, 254, 34], 900)).toContain("Too big for a 256 mm bed");
});

test("de uitleg onder het naamveld klopt met wat er getypt is", () => {
  expect(nameHint("EMMA")).toBe("");
  expect(nameHint("  ")).toContain("Type a name");
  expect(nameHint("EM🦊MA")).toContain("🦊");
  expect(nameHint("A".repeat(MAX_NAME_LENGTH + 1))).toContain(String(MAX_NAME_LENGTH));
});
