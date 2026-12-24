import { describe, expect, test } from "vitest";
import { modelToStl } from "../export/stl";
import type { Values } from "../model";
import { createDragon, readName, type Dragon } from "./index";
import { inspectFile, MIN_MOVING_CLEARANCE, MIN_WALL } from "./inspect";

const NORMAL: Values = { size: 100, tail: 8, clearance: 0.4 };
const TIGHT: Values = { size: 80, tail: 12, clearance: 0.3 };
const LARGE: Values = { size: 140, tail: 5, clearance: 0.6 };

const bytesOf = (dragon: Dragon) => modelToStl(dragon).arrayBuffer();

async function inspect(name: string, values: Values) {
  const dragon = createDragon(name).build(values);
  return { dragon, found: inspectFile(await bytesOf(dragon), dragon, values) };
}

/** Elke lengte van 2 tot en met 12 letters, en de namen die het snelst misgaan. */
const NAMES = [
  "Bo", "Mia", "Emma", "Lotte", "Joshua", "Charlie", "Isabella", "Sebastian", "Alessandra", "Christopher", "Maximilianus",
  "II", "WW", "WIWIWIWIWIWI", "WWWWWWWWWWWW", "IIIIIIIIIIII", "Aaliyah", "Otto", "Zoë", "Renée", "Åse", "Siân", "Łukasz", "Søren", "Đặng", "Mc'Coy", "J.R.", "Bo-Li",
];

describe("het printbestand zelf", () => {
  test.each(NAMES)("%s", { timeout: 120_000 }, async (name) => {
    const { dragon, found } = await inspect(name, NORMAL);
    expect(found.problems).toEqual([]);
    expect(found.ok).toBe(true);
    expect(found.bodies).toBe(dragon.parts.length);
    expect(dragon.parts.filter((part) => part.name.startsWith("Letter")).length).toBe(readName(name).links.length);
    expect(found.wall!).toBeGreaterThan(MIN_WALL);
    expect(found.letterWall!).toBeGreaterThan(MIN_WALL);
    expect(found.clearance!).toBeGreaterThan(0.39);
    expect(found.movingClearance).toBe(MIN_MOVING_CLEARANCE);
  });

  test.each([["klein en krap", TIGHT], ["groot en ruim", LARGE]] as const)("%s", { timeout: 120_000 }, async (_label, values) => {
    for (const name of ["WI", "ËÅŁ'ẶQ"]) expect((await inspect(name, values)).found.problems).toEqual([]);
  });
});

describe("de keuring ziet het als er iets mis is", () => {
  /** Een vers model, want deze tests maken het stuk. */
  const fresh = () => createDragon("Bo").build(NORMAL);

  test("een ontbrekende driehoek", async () => {
    const dragon = fresh();
    dragon.parts[4]!.indices = dragon.parts[4]!.indices.slice(3);
    expect(inspectFile(await bytesOf(dragon), dragon, NORMAL).ok).toBe(false);
  });

  test("een los stukje dat er niet bij hoort", async () => {
    const dragon = fresh();
    const copy = { ...dragon.parts[4]!, positions: dragon.parts[4]!.positions.map((v, i) => (i % 3 === 0 ? v + 300 : v)) };
    const file = await bytesOf({ ...dragon, parts: [...dragon.parts, copy] });
    expect(inspectFile(file, dragon, NORMAL).problems.join()).toContain("separate bodies");
  });

  test("een schakel die een halve millimeter verschoven is", async () => {
    const dragon = fresh();
    const part = dragon.parts[5]!;
    part.positions = part.positions.map((v, i) => (i % 3 === 0 ? v + 0.5 : v));
    expect(inspectFile(await bytesOf(dragon), dragon, NORMAL).ok).toBe(false);
  });

  test("een te dunne wand", async () => {
    const dragon = fresh();
    const tip = dragon.parts.at(-1)!, [x, y] = dragon.joints.at(-1)!.origin, p = tip.positions;
    // Alleen het blad van de staart platter, zodat het gewricht zijn ruimte houdt.
    for (let i = 0; i < p.length; i += 3) {
      const past = Math.min(1, Math.max(0, (Math.hypot(p[i]! - x, p[i + 1]! - y) - 10) / 6));
      p[i + 2]! *= 1 - 0.6 * past;
    }
    expect(inspectFile(await bytesOf(dragon), dragon, NORMAL).problems.join()).toContain("Tail tip has a wall of only");
  });

  test("een gewricht dat bij het buigen vastloopt", async () => {
    const dragon = fresh();
    dragon.joints[5]!.to = 45;
    expect(inspectFile(await bytesOf(dragon), dragon, NORMAL).problems.join()).toContain("when bent");
  });

  test("een schakel die los ligt", async () => {
    const dragon = fresh();
    const last = dragon.parts.at(-1)!;
    last.positions = last.positions.map((v, i) => (i % 3 === 0 ? v + 300 : v));
    expect(inspectFile(await bytesOf(dragon), dragon, NORMAL).problems.join()).toContain("is not held by");
  });

  test("een afgekapt bestand", async () => {
    const dragon = fresh();
    const file = await bytesOf(dragon);
    expect(() => inspectFile(file.slice(0, -50), dragon, NORMAL)).toThrow("length");
  });
});
