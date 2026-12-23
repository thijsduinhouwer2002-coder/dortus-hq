import { describe, expect, test } from "vitest";
import { checkModel, type Motion } from "../check";
import { modelToStl } from "../export/stl";
import { kern, type FitId, type SizeId } from "./index";

const sizes: SizeId[] = ["small", "medium", "large"];
const fits: FitId[] = ["tight", "normal", "loose"];

/** Alleen echte fouten, met uitleg als het misgaat. */
const errors = (report: ReturnType<typeof checkModel>) =>
  report.issues.filter((issue) => issue.severity === "error").map((issue) => issue.message);

for (const shape of kern.shapes) {
  describe(shape.name, () => {
    for (const size of sizes) {
      for (const fit of fits) {
        test(`${size}, ${fit}: closed parts with room between them`, async () => {
          const flick = await kern.build({ shape: shape.id, text: "EMMA", size, fit });
          // Vijf honderdste mm marge, want een ronding bestaat uit rechte stukjes.
          const report = checkModel(flick.print, { minClearance: flick.clearance - 0.05 });
          expect(errors(report)).toEqual([]);
          for (const part of flick.print.parts) {
            const lowest = part.positions.reduce((low, v, i) => (i % 3 === 2 ? Math.min(low, v) : low), Infinity);
            expect(lowest, part.name).toBeCloseTo(0, 4);
          }
        });
      }
    }

    test("nothing touches while it slides out", async () => {
      const flick = await kern.build({ shape: shape.id, text: "EMMA", size: "medium", fit: "normal" });
      const slide = (from: number, to: number): Motion => ({
        name: "Sliding out",
        poses: Array.from({ length: 6 }, (_, i) => from + ((to - from) * i) / 5).map((t) => ({ label: `${t}`, parts: flick.pose(t) })),
      });
      // Halverwege is nog minstens de helft van de ruimte over, bij klemmen bijna niets meer.
      // De bodem hoort tegen het handvat aan te zitten. Dat hij er niet in steekt, test de tweede regel.
      const attached: [string, string][] = [["Handle", "Cap"]];
      expect(errors(checkModel(flick.print, { minClearance: 0.15, motions: [slide(0, 0.5)], attached }))).toEqual([]);
      expect(errors(checkModel(flick.print, { minClearance: 0.005, motions: [slide(0.5, 1)] }))).toEqual([]);
    });

    test("ends up at least three times as long", async () => {
      const flick = await kern.build({ shape: shape.id, text: "", size: "medium", fit: "normal" });
      expect(flick.openLength / flick.closedLength).toBeGreaterThan(3);
    });
  });
}

describe("names", () => {
  for (const text of ["", "I", "Bo", "Jo & Zoë", "WWWWWWWWWWWW", "gypsy jgq", "Łukasz", "i.i.i:;%", "8@#0Ø"]) {
    test(`"${text}" gives a closed handle`, async () => {
      const flick = await kern.build({ shape: "sword", text, size: "small", fit: "normal" });
      expect(errors(checkModel(flick.print, { minClearance: flick.clearance - 0.05 }))).toEqual([]);
      expect(flick.skipped).toEqual([]);
      expect(Boolean(flick.print.parts[0]!.accent)).toBe(text !== "");
    });
  }

  test("tells which letters do not fit", async () => {
    const flick = await kern.build({ shape: "heart", text: "Mia 🦄", size: "small", fit: "normal" });
    expect(flick.skipped).toEqual(["🦄"]);
  });
});

test("the file holds every triangle", async () => {
  const flick = await kern.build({ shape: "heart", text: "EMMA", size: "small", fit: "normal" });
  const bytes = await modelToStl(flick.print).arrayBuffer();
  const count = new DataView(bytes).getUint32(80, true);
  expect(bytes.byteLength).toBe(84 + count * 50);
  expect(count).toBeGreaterThan(500);
});
