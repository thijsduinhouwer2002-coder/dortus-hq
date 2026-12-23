import { expect, test } from "vitest";
import { box, join, lathe, move } from "./check/shapes";
import type { Part } from "./model";
import { fouten, leesStl, stukken } from "./stl";
import { klemmen } from "./uitschuiven";

// Bewijst dat de controles kapotte modellen vangen en goede doorlaten.

function alsStl(part: Part) {
  const b = Buffer.alloc(84 + (part.indices.length / 3) * 50);
  b.writeUInt32LE(part.indices.length / 3, 80);
  part.indices.forEach((punt, i) => {
    for (let k = 0; k < 3; k++) b.writeFloatLE(part.positions[punt * 3 + k]!, 84 + Math.floor(i / 3) * 50 + 12 + (i % 3) * 12 + k * 4);
  });
  return leesStl({ naam: "proef.stl", inhoud: b });
}

/** Een taps toelopende koker van 80 mm hoog: onder wijder dan boven. */
const koker = (straal: number, taps: number): Part =>
  lathe("koker", [[straal, 0], [straal - taps, 80], [straal - taps - 1.6, 80], [straal - 1.6, 0]]);

test("losse, dichte stukken zijn goed", () => {
  const stl = alsStl(join("proef", box("a", [10, 10, 10]), move(box("b", [10, 10, 10]), 10.4, 0, 0)));
  expect(fouten([stl])).toEqual([]);
  expect(stukken(stl)).toHaveLength(2);
});

test("een gat, rakende stukken en te weinig ruimte worden gevangen", () => {
  const blok = box("a", [10, 10, 10]);
  expect(fouten([alsStl({ ...blok, indices: blok.indices.slice(3) })]).map((f) => f.problem)).toContain("hole");
  const naast = (x: number) => fouten([alsStl(join("proef", blok, move(blok, x, 0, 0)))]).map((f) => f.problem);
  expect(naast(8)).toContain("touching");
  expect(naast(10.1)).toContain("clearance");
});

test("tapse kokers klemmen, rechte kokers schieten eruit", () => {
  // Ruimte 0,4 en 1 mm taps over 80 mm: klemt na ongeveer 32 mm.
  const [goed] = klemmen(stukken(alsStl(join("proef", koker(15, 1), koker(13, 1)))));
  expect(goed!.slag).toBeGreaterThan(29);
  expect(goed!.slag).toBeLessThan(35);
  expect(goed!.overlap! + goed!.slag!).toBeCloseTo(80);
  const [krap] = klemmen(stukken(alsStl(join("proef", koker(15, 1), koker(13, 1)))), 0.1);
  expect(krap!.slag).toBeLessThan(goed!.slag! - 5);
  expect(klemmen(stukken(alsStl(join("proef", koker(15, 0), koker(13, 0)))))).toEqual([{}]);
});

test("een losse dop ernaast verstoort de meting niet", () => {
  const dop = move(box("dop", [29, 29, 9]), 60, 0, 4.5);
  expect(klemmen(stukken(alsStl(join("proef", koker(15, 1), dop, koker(13, 1), koker(11, 1)))))).toHaveLength(2);
});
