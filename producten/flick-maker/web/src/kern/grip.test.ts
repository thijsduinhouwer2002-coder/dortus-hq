import { describe, expect, test } from "vitest";
import { checkModel } from "../check";
import { makeGrip } from "./grip";
import { build, gripFits, grips, shapes, withGrip, type HandId, type Options } from "./index";

const base: Options = { shape: "blade", text: "EMMA", size: "medium", fit: "normal", grip: "knight" };
const hands: HandId[] = ["volwassen", "kind"];

describe("loose grips", () => {
  for (const hand of hands) {
    for (const { id, name } of grips.filter((g) => g.style)) {
      const shape = shapes.find((s) => gripFits(id, s.id, hand))!.id;
      test(`${name}, ${hand}, ${shape}: passes its inspection and sits around the closed and open blade`, () => {
        const flick = build({ ...base, shape, grip: id, hand });
        const made = makeGrip(flick.grip!, true);
        expect(made.faults).toEqual([]);
        const shown = withGrip(flick, made);
        const motions = [{ name: "Sliding out", poses: [0, 1].map((t) => ({ label: `${t}`, parts: shown.pose(t) })) }];
        const report = checkModel({ parts: shown.print.parts }, { minClearance: 0.01, motions, attached: [["Handle", "Cap"]] });
        const grip = report.issues.filter(({ parts, message }) => parts.includes("Grip") && message.startsWith("Sliding out"));
        expect(grip.map(({ message }) => message)).toEqual([]);
        expect(shown.closedLength).toBeGreaterThan(flick.closedLength + 50);
      }, 60_000);
    }
  }

  // Op het eerste rooster liep hier een vlakje door een ander heen.
  for (const [grip, shape, hand] of [["katana", "staff", "kind"], ["pirate", "staff", "volwassen"]] as const) {
    for (const text of ["EMMA", "", "Noah"]) {
      test(`${grip} on ${shape}, ${hand}, "${text}": no face goes through another`, () => {
        const made = makeGrip(build({ ...base, shape, grip, hand, text }).grip!, true);
        expect(made.faults).toEqual([]);
        expect(checkModel({ parts: [made.part] }).ok).toBe(true);
      }, 60_000);
    }
  }

  test("the name moves from the handle to the grip", () => {
    const flick = build(base);
    expect(flick.grip!.name).toBe("EMMA");
    expect(flick.file()).toEqual(build({ ...base, text: "" }).file());
    expect(makeGrip(flick.grip!, false).file).not.toEqual(makeGrip({ ...flick.grip!, name: "" }, false).file);
  }, 30_000);

  test("the letters on the grip get their own color, on both sides", () => {
    const { part } = makeGrip(build(base).grip!, false);
    const [[from, to]] = part.accent as [[number, number]];
    expect(to).toBe(part.indices.length);
    expect(to - from).toBeGreaterThan(300);
    expect(part.accentColor).not.toBe(part.color);
    const depth = Array.from(part.indices.subarray(from, to), (i) => part.positions[i * 3 + 1]!);
    expect(Math.min(...depth)).toBeLessThan(-10);
    expect(Math.max(...depth)).toBeGreaterThan(10);
    expect(makeGrip(build({ ...base, text: "" }).grip!, false).part.accent).toEqual([]);
  }, 30_000);

  test("the inspection notices a grip that is made for another handle", () => {
    const thin = build({ ...base, size: "small" }).grip!, wide = build({ ...base, size: "large" }).grip!;
    expect(makeGrip({ ...thin, handle: wide.handle }, true).faults).not.toEqual([]);
  }, 30_000);

  test("a kid's grip gets a smaller blade", () => {
    const width = (hand: HandId) => Math.max(...build({ ...base, hand }).grip!.tube.omtrek.map(([x]) => x!));
    expect(width("kind")).toBeLessThan(width("volwassen") - 3);
  });
});
