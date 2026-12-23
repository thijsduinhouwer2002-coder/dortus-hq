import { describe, expect, it } from "vitest";
import { leesSTL } from "../../../kern/stl.js";
import { checkModel } from "../check";
import { build, NameTooLong, paint, palettes, shapes, type Options } from "./toys";

const options: Options = { shape: "rose", text: "Emma", size: "medium", fit: "normal", grip: "smooth" };
const cases: Partial<Options>[] = [
  { shape: "wand" }, { shape: "wand", text: "Zoë", hand: "kind", fit: "tight" }, { shape: "wand", text: "Alexander", fit: "loose" },
  {}, { text: "Zoë", second: "14-02-2027", hand: "kind", fit: "tight" }, { text: "Anne-Fleur", gap: 0.7 }, { text: "", hand: "kind", gap: 0.2 },
];

describe("speelgoed", () => {
  it.each(cases)("komt door de keuring en raakt niets bij het uitschuiven: %o", (change) => {
    const toy = build({ ...options, ...change }, true);
    expect(toy.faults()).toEqual([]);
    const names = toy.print.parts.map(({ name }) => name);
    expect(new Set(names).size).toBe(names.length);
    expect(Object.keys(toy.pose(0)).sort()).toEqual([...names].sort());
    const poses = Array.from({ length: 21 }, (_, i) => ({ label: `${i / 20}`, parts: toy.pose(i / 20) }));
    const report = checkModel(toy.print, { minClearance: 0.01, motions: [{ name: "Popping out", poses }] });
    expect(report.issues).toEqual([]);
  }, 200_000);

  it("geeft per kleur een bestand dat plat op een bed van 180 mm past", () => {
    const files = build(options, true).files();
    expect(files.map(({ what }) => what)).toEqual(["stem", "vase", "rose"]);
    for (const { bytes } of files) {
      const points = leesSTL(bytes).flatMap(({ p }) => p as [number, number, number][]);
      const size = [0, 1, 2].map((k) => {
        const all = points.map((p) => p[k]!);
        return [all.reduce((a, b) => Math.min(a, b)), all.reduce((a, b) => Math.max(a, b))] as const;
      });
      expect(size[2]![0]).toBeCloseTo(0, 1);
      for (const [low, high] of size) expect(high - low).toBeLessThan(180);
    }
  }, 100_000);

  it("wordt langer als hij uitschiet, met de naam op de vaas", () => {
    const toy = build(options);
    expect(toy.openLength - toy.closedLength).toBeGreaterThan(250);
    const vase = toy.print.parts.find(({ name }) => name === "Vase")!;
    expect(vase.accent!.length).toBe(1);
    const nameless = build({ ...options, text: "" });
    expect(nameless.print.parts.find(({ name }) => name === "Vase")!.accent).toBeUndefined();
  }, 60_000);

  it("weigert een naam die niet leesbaar op de vaas past", () => {
    expect(() => build({ ...options, text: "Wilhelmina-Maximiliaan" })).toThrow(NameTooLong);
    expect(() => build({ ...options, second: "Forever and ever and ever" })).toThrow(NameTooLong);
  });

  it("geeft elke kleurenset aan alle onderdelen, zonder opnieuw te rekenen", () => {
    for (const { id: shape } of shapes) {
      const { parts } = build({ ...options, shape }).print;
      expect(palettes[shape]!.length).toBeGreaterThanOrEqual(3);
      for (const palette of palettes[shape]!) {
        paint(parts, palette);
        expect(parts.every(({ color }) => /^#[0-9a-f]{6}$/.test(color))).toBe(true);
        expect(parts.filter(({ color }) => color === palette.top).length).toBeGreaterThanOrEqual(1);
      }
    }
  }, 60_000);

  it("heeft voor elke vorm een plaatje", () => {
    for (const { icon } of shapes) expect(icon).toMatch(/^M/);
  });
});
