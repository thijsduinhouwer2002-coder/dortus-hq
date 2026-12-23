import { describe, expect, test } from "vitest";
import { checkModel } from "../check";
import { build, fitTest, gapFromTest, shapes, type Options } from "./index";

const errors = (report: ReturnType<typeof checkModel>) => report.issues.filter((i) => i.severity === "error").map((i) => i.message);

describe("fit test", () => {
  test("three closed tubes, each with a loose core and its own room", () => {
    const { print, file } = fitTest();
    expect(print.parts.map(({ name }) => name)).toEqual(["Tube 0.3", "Core 0.3", "Tube 0.4", "Core 0.4", "Tube 0.5", "Core 0.5"]);
    expect(errors(checkModel(print, { minClearance: 0.29 }))).toEqual([]);
    expect(errors(checkModel(print, { minClearance: 0.45 }))).toHaveLength(2);
    expect(file().length).toBeGreaterThan(84);
  });

  test("reads the room from what sticks out", () => {
    expect(gapFromTest([{ gap: 0.3, up: 15 }, { gap: 0.4, up: 20 }])).toEqual({ gap: 0.4, sure: true });
    expect(gapFromTest([{ gap: 0.4, up: 16 }])).toEqual({ gap: 0.48, sure: false });
    expect(gapFromTest([])).toEqual({ problem: "nothing-moved" });
    expect(gapFromTest([{ gap: 0.5, up: 2 }])).toEqual({ problem: "printer-off" });
  });

  test("every shape can be made with any room the test can give", () => {
    const base: Options = { shape: "blade", text: "EMMA", size: "medium", fit: "normal", grip: "smooth" };
    for (const { id } of shapes) {
      for (const gap of [0.2, 0.33, 0.48, 0.6, 0.7]) {
        const flick = build({ ...base, shape: id, gap });
        expect(errors(checkModel(flick.print, { minClearance: gap - 0.002 })), `${id} ${gap}`).toEqual([]);
      }
    }
  }, 60_000);
});
