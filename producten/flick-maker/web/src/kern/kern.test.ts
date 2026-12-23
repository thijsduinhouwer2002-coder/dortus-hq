import { describe, expect, test } from "vitest";
import { toets } from "../../../kern/toetsen.js";
import { checkModel, type Motion } from "../check";
import { build, grips, NameTooLong, shapes, type FitId, type Options, type SizeId } from "./index";

const sizes: SizeId[] = ["small", "medium", "large"];
const fits: FitId[] = ["tight", "normal", "loose"];
const base: Options = { shape: "blade", text: "EMMA", size: "medium", fit: "normal", grip: "smooth" };

/** Alleen echte fouten, met uitleg als het misgaat. */
const errors = (report: ReturnType<typeof checkModel>) =>
  report.issues.filter((issue) => issue.severity === "error").map((issue) => issue.message);

for (const shape of shapes) {
  describe(shape.name, () => {
    for (const size of sizes) {
      for (const fit of fits) {
        test(`${size}, ${fit}: closed parts with room between them`, () => {
          const flick = build({ ...base, shape: shape.id, size, fit });
          expect(errors(checkModel(flick.print, { minClearance: flick.clearance - 0.002 }))).toEqual([]);
          expect(flick.print.parts).toHaveLength(shape.showEnd ? 5 : 7);
        });
      }
      test(`${size}: the file passes the kernel's own inspection`, () => {
        const flick = build({ ...base, shape: shape.id, size });
        const wanted = { schalen: shape.showEnd ? 4 : 6, speling: 0.4, overlap: 20, dop: true, wand: 1.2, bed: 180, maxHoogte: 180 };
        expect(toets(flick.file(), wanted).fouten).toEqual([]);
      }, 30_000);
    }

    test("different names give a clean handle", () => {
      for (const text of ["SAM", "ZOË", "ALEXANDER", "LUCAS 7", "NOOR ♥", "ŞÜKRÜ"]) {
        const handle = build({ ...base, shape: shape.id, text, size: "small" }).print.parts[0]!;
        expect(errors(checkModel({ parts: [handle] })), text).toEqual([]);
      }
    }, 30_000);

    test("nothing touches while it slides out on screen", () => {
      const flick = build({ ...base, shape: shape.id });
      const slide = (from: number, to: number): Motion => ({
        name: "Sliding out",
        poses: Array.from({ length: 6 }, (_, i) => from + ((to - from) * i) / 5).map((t) => ({ label: `${t}`, parts: flick.pose(t) })),
      });
      // De bodem hoort tegen het handvat aan te zitten. Dat hij er niet in steekt, test de tweede regel.
      const attached: [string, string][] = [["Handle", "Cap"]];
      expect(errors(checkModel(flick.print, { minClearance: 0.15, motions: [slide(0, 0.5)], attached }))).toEqual([]);
      expect(errors(checkModel(flick.print, { minClearance: 0.005, motions: [slide(0.5, 1)] }))).toEqual([]);
    }, 30_000);
  });
}

describe("grips", () => {
  test("every grip has its own name", () => {
    expect(new Set(grips.map(({ id }) => id)).size).toBe(grips.length);
    expect(new Set(grips.map(({ name }) => name)).size).toBe(grips.length);
  });

  for (const grip of grips) {
    test(`${grip.name}: closed on every shape, and really in the file`, () => {
      for (const { id } of shapes) {
        const flick = build({ ...base, shape: id, grip: grip.id });
        expect(errors(checkModel(flick.print, { minClearance: flick.clearance - 0.002 })), id).toEqual([]);
        if (grip.id === "smooth") continue;
        const smooth = build({ ...base, shape: id }).file();
        expect(flick.file(), id).not.toEqual(smooth);
      }
    }, 30_000);
  }

  test("refuses a grip that is not in the list", () => {
    expect(() => build({ ...base, grip: "guard" })).toThrow("Unknown grip");
  });
});

describe("names", () => {
  for (const text of ["", "I", "Bo", "Zoë", "Łukasz", "MAXIMILIAAN", "Noor ♥", "Şükrü"]) {
    test(`"${text}" gives a closed handle with its letters marked`, () => {
      const flick = build({ ...base, text });
      expect(errors(checkModel(flick.print, { minClearance: flick.clearance - 0.002 }))).toEqual([]);
      expect(flick.skipped).toEqual([]);
      const marked = (flick.print.parts[0]!.accent ?? []).reduce((sum, [from, to]) => sum + to - from, 0);
      if (text) expect(marked).toBeGreaterThan(300);
      else expect(marked).toBe(0);
    });
  }

  test("tells which letters do not fit", () => {
    expect(build({ ...base, text: "Mia 🦄" }).skipped).toEqual(["🦄"]);
    expect(build({ ...base, text: "王" }).skipped).toEqual(["王"]);
  });

  test("says so when a name is too long for the shape", () => {
    expect(() => build({ ...base, shape: "staff", size: "small", text: "W".repeat(30) })).toThrow(NameTooLong);
  });
});
