import { describe, expect, test } from "vitest";
import { checkModel, rotation, turning, type Issue, type Options } from "./index";
import { box, flip, gear, join, lathe, model, move, part, socket, sphere } from "./shapes";
import type { Model } from "../model";

const errors = (m: Model, options?: Options): string[] =>
  checkModel(m, options).issues.filter((i) => i.severity === "error").map((i) => i.problem);
const only = (m: Model, options?: Options): Issue => {
  const { issues } = checkModel(m, options);
  expect(issues).toHaveLength(1);
  return issues[0]!;
};

describe("goede modellen komen erdoor", () => {
  test("blok, bol, kom en tandwiel", () => {
    for (const shape of [box("A", [10, 10, 10]), sphere("A", 8), socket("A", 8.3, 11), gear("A", 14, 20, 6, [0, 0])]) {
      expect(checkModel(model(shape))).toEqual({ ok: true, issues: [], clearance: undefined, poses: 0 });
    }
  });

  test("kogel los in een kom, met de ruimte erbij", () => {
    const report = checkModel(model(sphere("Ball", 8), socket("Socket", 8.3, 11)));
    expect(report.issues).toEqual([]);
    expect(report.clearance).toBeGreaterThan(0.28);
    expect(report.clearance).toBeLessThanOrEqual(0.3001);
  });

  test("blok met een holte, en een los blokje in die holte", () => {
    const hollow = join("Shell", box("a", [20, 20, 20]), flip(box("b", [16, 16, 16])));
    expect(checkModel(model(hollow)).issues).toEqual([]);
    const report = checkModel(model(hollow, box("Rattle", [10, 10, 10])));
    expect(report.issues).toEqual([]);
    expect(report.clearance).toBeCloseTo(3, 5);
  });

  test("losse punten per driehoek, zoals in een STL", () => {
    const { positions, indices } = sphere("A", 8);
    const loose = [...indices].flatMap((i) => [...positions.subarray(i * 3, i * 3 + 3)]);
    expect(checkModel(model(part("A", loose, loose.slice(0, loose.length / 3).map((_, i) => i)))).issues).toEqual([]);
  });

  test("precies de kleinste ruimte mag", () => {
    const pair = model(box("A", [10, 10, 10]), box("B", [10, 10, 10], [10.25, 0, 0]));
    expect(checkModel(pair).issues).toEqual([]);
  });
});

describe("kapotte onderdelen worden gevonden", () => {
  const ball = sphere("A", 8);

  test("één driehoek weg is een gat", () => {
    const issue = only(model({ ...ball, indices: ball.indices.slice(3) }));
    expect(issue).toMatchObject({ problem: "hole", severity: "error", parts: ["A"], message: "A is not closed: 3 open edges." });
    expect(Math.hypot(...issue.at!)).toBeCloseTo(8, 4);
  });

  test("een punt dat er een haar naast ligt is een kier", () => {
    const { positions, indices } = ball;
    const loose = [...indices].flatMap((i) => [...positions.subarray(i * 3, i * 3 + 3)]);
    loose[300] = loose[300]! + 0.0002;
    expect(errors(model(part("A", loose, loose.slice(0, loose.length / 3).map((_, i) => i))))).toEqual(["crack"]);
  });

  test("één omgekeerde driehoek", () => {
    const indices = ball.indices.slice();
    [indices[300], indices[301]] = [indices[301]!, indices[300]!];
    expect(errors(model({ ...ball, indices }))).toEqual(["flipped"]);
  });

  test("binnenstebuiten", () => {
    expect(errors(model(flip(ball)))).toEqual(["inside-out"]);
  });

  test("platte driehoek in een verder dicht net", () => {
    // Punt 8 ligt midden op een rand van het blok. Aan één kant is de rand netjes in tweeën
    // gedeeld, aan de andere kant vult een platte driehoek het verschil op. Alle randen kloppen.
    const cube = box("A", [10, 10, 10]);
    const indices = [...cube.indices];
    const at = indices.findIndex((v, i) => i % 3 === 0 && v === 0 && indices[i + 1] === 1 && indices[i + 2] === 5);
    indices.splice(at, 3, 0, 8, 5, 8, 1, 5, 0, 1, 8);
    const issue = only(model(part("A", [...cube.positions, 0, -5, -5], indices)));
    expect(issue).toMatchObject({ problem: "flat-triangles", severity: "error" });
  });

  test("driehoek met twee keer hetzelfde punt", () => {
    expect(errors(model({ ...ball, indices: Uint32Array.from([...ball.indices, 5, 5, 6]) }))).toEqual(["flat-triangles"]);
  });

  test("een vorm die door zichzelf heen gaat", () => {
    // De binnenlijn schiet door de buitenlijn heen. Alle randen kloppen, de vorm niet.
    const crossed = lathe("A", [[5, 0], [10, 0], [10, 5], [12, 6], [12, 10], [5, 10], [5, 8], [11, 3], [5, 2]]);
    expect(errors(model(crossed))).toEqual(["self-crossing"]);
  });

  test("onbruikbare getallen", () => {
    expect(errors(model())).toEqual(["invalid"]);
    expect(errors(model(part("A", [], [])))).toEqual(["invalid"]);
    expect(errors(model(part("A", [0, 0, 0], [0, 1, 2])))).toEqual(["invalid"]);
    expect(errors(model(part("A", [0, 0, 0, 1, 0, 0, 0, NaN, 0], [0, 1, 2])))).toEqual(["invalid"]);
    expect(errors(model(part("A", [0, 0, 0, 1, 0, 0, 0, 1, 0], [0, 1])))).toEqual(["invalid"]);
  });

  test("twee blokken die alleen een rand delen geven een waarschuwing", () => {
    const pair = join("A", box("a", [10, 10, 10]), box("b", [10, 10, 10], [10, 10, 0]));
    const report = checkModel(model(pair));
    expect(report.ok).toBe(true);
    expect(report.issues.map((i) => i.problem)).toContain("shared-edge");
  });
});

describe("delen die te dicht op elkaar zitten worden gevonden", () => {
  test("twee delen in elkaar", () => {
    expect(only(model(box("A", [10, 10, 10]), sphere("B", 6)))).toMatchObject({ problem: "touching", distance: 0, parts: ["A", "B"] });
  });

  test("twee delen met de vlakken precies tegen elkaar", () => {
    expect(errors(model(box("A", [10, 10, 10]), box("B", [4, 4, 4], [7, 0, 0])))).toEqual(["touching"]);
  });

  test("twee keer hetzelfde deel op dezelfde plek", () => {
    expect(errors(model(box("A", [10, 10, 10]), box("B", [10, 10, 10])))).toEqual(["touching"]);
  });

  test("een deel helemaal binnen een ander deel, in beide volgordes", () => {
    const big = box("Big", [20, 20, 20]), small = sphere("Small", 3);
    expect(errors(model(big, small))).toEqual(["enclosed"]);
    expect(errors(model(small, big))).toEqual(["enclosed"]);
  });

  test("te weinig ruimte, en de grens is in te stellen", () => {
    const pair = model(box("A", [10, 10, 10]), box("B", [10, 10, 10], [10.2, 0, 0]));
    const issue = only(pair);
    expect(issue).toMatchObject({ problem: "clearance", severity: "error" });
    expect(issue.distance).toBeCloseTo(0.2, 5);
    expect(errors(pair, { minClearance: 0.15 })).toEqual([]);
    expect(errors(pair, { minClearance: 0.4 })).toEqual(["clearance"]);
  });

  test("kogel die net uit het midden ligt", () => {
    const pair = (x: number) => model(move(sphere("Ball", 8), x, 0, 0), socket("Socket", 8.4, 11));
    expect(errors(pair(0.1))).toEqual([]);
    expect(errors(pair(0.25))).toEqual(["clearance"]);
    expect(errors(pair(0.6))).toEqual(["touching"]);
  });

  test("losse stukken binnen hetzelfde onderdeel", () => {
    expect(errors(model(join("A", box("a", [10, 10, 10]), box("b", [10, 10, 10], [10.1, 0, 0]))))).toEqual(["clearance"]);
    const fused = checkModel(model(join("A", box("a", [10, 10, 10]), box("b", [10, 10, 10], [6, 1, 1]))));
    expect(fused).toMatchObject({ ok: true, issues: [{ problem: "touching", severity: "warning" }] });
  });

  test("delen die bewust vastzitten mag je uitzonderen", () => {
    const plate = model(box("Plate", [30, 30, 2]), box("Name", [10, 5, 1], [0, 0, 1.5]));
    expect(errors(plate)).toEqual(["touching"]);
    expect(errors(plate, { attached: [["Name", "Plate"]] })).toEqual([]);
    expect(() => checkModel(plate, { attached: [["Naem", "Plate"]] })).toThrow("Naem");
  });
});

describe("bewegende delen", () => {
  test("een arm die bij 90 graden tegen een paal komt", () => {
    const scene = model(move(box("Arm", [20, 2, 2]), 11, 0, 0), box("Post", [2, 2, 2], [0, 15, 0]));
    expect(errors(scene)).toEqual([]);
    const motions = [turning("Turn", [{ part: "Arm", origin: [0, 0, 0], axis: [0, 0, 1] }], { to: 180 })];
    const report = checkModel(scene, { motions });
    expect(report.poses).toBe(181);
    expect(report.issues).toHaveLength(1);
    expect(report.issues[0]).toMatchObject({ problem: "touching", motion: { name: "Turn" } });
    const first = parseInt(report.issues[0]!.motion!.first);
    expect(first).toBeGreaterThan(75);
    expect(first).toBeLessThan(90);
    expect(errors(scene, { motions: [turning("Turn", [{ part: "Arm", origin: [0, 0, 0], axis: [0, 0, 1] }], { to: 45 })] })).toEqual([]);
  });

  // Twee tandwielen van 14 en 21 tanden. In de beginstand staat een tand precies in een gat.
  const gears = (extra: number) =>
    model(gear("Small", 14, 20, 6, [0, 0]), gear("Large", 21, 30, 6, [50 + extra, 0], Math.PI + Math.PI / 21));
  const turn = (ratio: number, extra: number) =>
    turning("Full turn", [
      { part: "Small", origin: [0, 0, 0], axis: [0, 0, 1] },
      { part: "Large", origin: [50 + extra, 0, 0], axis: [0, 0, 1], ratio },
    ]);

  test("tandwielen draaien een hele ronde vrij", () => {
    const report = checkModel(gears(1), { motions: [turn(-14 / 21, 1)] });
    expect(report.issues).toEqual([]);
    expect(report.poses).toBe(361);
  });

  test("tandwielen met de verkeerde verhouding lopen vast", () => {
    expect(errors(gears(1), { motions: [turn(-15 / 21, 1)] })).toEqual(["touching"]);
  });

  test("tandwielen die stil genoeg ruimte hebben maar draaiend niet", () => {
    // Stil is er 0,387 mm ruimte, tijdens het draaien zakt dat naar 0,340 mm.
    const strict = { minClearance: 0.36 };
    expect(errors(gears(-0.8), strict)).toEqual([]);
    const report = checkModel(gears(-0.8), { ...strict, motions: [turn(-14 / 21, -0.8)] });
    expect(report.issues.map((i) => i.problem)).toEqual(["clearance"]);
    expect(report.issues[0]!.distance).toBeCloseTo(0.34, 2);
    // Elke tand komt langs, dus het gaat vaker dan één keer mis.
    expect(report.issues[0]!.motion!.failed).toBeGreaterThan(14);
  });

  test("delen die samen bewegen, blijven even ver van elkaar", () => {
    const m = rotation([3, 4, 5], [1, 2, 3], 70);
    const scene = model(sphere("Ball", 8), socket("Socket", 8.3, 11));
    expect(errors(scene, { motions: [{ name: "Move", poses: [{ label: "end", parts: { Ball: m, Socket: m } }] }] })).toEqual([]);
  });

  test("een onbekend onderdeel in een beweging is een fout van de maker", () => {
    const motions = [turning("Turn", [{ part: "Nope", origin: [0, 0, 0], axis: [0, 0, 1] }])];
    expect(() => checkModel(model(box("A", [1, 1, 1])), { motions })).toThrow("Nope");
  });
});
