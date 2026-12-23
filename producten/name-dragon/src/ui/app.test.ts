import { expect, test } from "vitest";
import { fileName, nameHint, sizeText } from "./app";
import * as shape from "./stub";

test("de bestandsnaam is veilig en herkenbaar", () => {
  expect(fileName("EMMA")).toBe("name-dragon-emma.stl");
  expect(fileName("ANNA & LEO")).toBe("name-dragon-anna-leo.stl");
  expect(fileName("../")).toBe("name-dragon-blank.stl");
});

test("de maat zegt eerlijk op welk bed hij past", () => {
  expect(sizeText([170, 120, 14])).toContain("Fits a 180 mm bed");
  expect(sizeText([120, 200, 14])).toContain("Fits a 256 mm bed");
  expect(sizeText([254, 40, 14])).toContain("Needs a bed larger than 256 mm");
});

test("de uitleg onder het naamveld klopt met wat er getypt is", () => {
  expect(nameHint("EMMA", shape)).toBe("");
  expect(nameHint("  ", shape)).toContain("Type a name");
  expect(nameHint("EM#MA", shape)).toContain("#");
  expect(nameHint("A".repeat(shape.MAX_NAME_LENGTH + 1), shape)).toContain(String(shape.MAX_NAME_LENGTH));
});
