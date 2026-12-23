import { describe, expect, test } from "vitest";
import type { Options } from "../kern";
import { makeFiles, makeTest, makeView } from "./make";

const base: Options = { shape: "blade", text: "EMMA", size: "medium", fit: "normal", grip: "pirate", hand: "kind" };

describe("what the screen asks for", () => {
  test("a view is plain data, so it can leave the worker", () => {
    const result = makeView(base);
    expect("view" in result && structuredClone(result).view.parts.map(({ name }) => name)).toContain("Grip");
  });

  test("a name that is too long is left off the handle, and the view says so", () => {
    const long = makeView({ ...base, text: "MAXIMILIAAN" });
    expect("view" in long && long.view.nameless).toBe(true);
    const short = makeView(base);
    expect("view" in short && short.view.nameless).toBe(false);
  });

  test("a loose handle gives two files that lie next to each other", () => {
    const result = makeFiles(base);
    if (!("made" in result)) throw new Error(result.failure);
    const [blade, handle] = result.made.files;
    expect([blade!.name, handle!.name]).toEqual(["blade-blade-emma.stl", "handle-pirate-emma.stl"]);
    const range = (stl: Uint8Array) => {
      const view = new DataView(stl.buffer), x: number[] = [];
      for (let at = 84; at < stl.length; at += 50) for (const corner of [12, 24, 36]) x.push(view.getFloat32(at + corner, true));
      return [x.reduce((a, b) => Math.min(a, b)), x.reduce((a, b) => Math.max(a, b))] as const;
    };
    expect(range(handle!.bytes)[0]).toBeGreaterThan(range(blade!.bytes)[1]);
  }, 60_000);

  test("the smooth handle gives one file, the test piece too", () => {
    for (const result of [makeFiles({ ...base, grip: "smooth" }), makeTest()]) {
      expect("made" in result && result.made.files.length).toBe(1);
    }
  });
});
