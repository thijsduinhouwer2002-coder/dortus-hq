import { beforeAll, expect, test } from "vitest";
import { checkModel } from "../check";
import { box, lathe } from "../check/shapes";
import { defaultValues, type Part } from "../model";
import { CARD, CONTENTS, ROLL, ROOM, whatFits } from "./contents";
import { assembly, mazeGift, ready } from "./index";
import { place } from "./probe";
import { settings } from "./size";

const empty = { name: "", message: "" };
const start = defaultValues(mazeGift(empty));

beforeAll(() => ready);

/** Het cadeau als los blok, rechtop in het midden van het doosje, `lift` boven de bodem. */
function gift(id: string, lift: number): Part {
  if (id === "card") return box("Gift", [CARD.width, CARD.thick, CARD.tall], [0, 0, 2 + lift + CARD.tall / 2]);
  const r = ROLL.across / 2;
  return lathe("Gift", [[0, 2 + lift], [r, 2 + lift], [r, 2 + lift + ROLL.tall], [0, 2 + lift + ROLL.tall]]);
}

/** Legt het cadeau in het dichte doosje en meet aan de driehoeken of het nergens raakt. */
function touches(id: string, values: Record<string, number>): string[] {
  const model = mazeGift(empty).build(values);
  const { closed } = assembly(empty, values);
  const parts = model.parts.map((part) => place(part, closed[part.name]!));
  // Een haar boven de bodem en een haar onder de rand: de speling zit dan aan beide kanten.
  return checkModel({ parts: [...parts, gift(id, ROOM / 2)] }, { minClearance: ROOM / 2 }).issues.map((issue) => issue.message);
}

test.each(CONTENTS.map((c) => [c.id, c] as const))("%s past in het dichte doosje dat erbij hoort", { timeout: 300_000 }, (id, content) => {
  for (const gap of [0.3, 0.6]) expect(touches(id, { ...start, ...content.values, gap })).toEqual([]);
  expect(whatFits({ ...start, ...content.values }).map((c) => c.id)).toContain(id);
});

test("de maten van elk cadeau staan precies op een stand van de schuiven", () => {
  for (const { values } of CONTENTS) {
    for (const key of ["size", "height"] as const) {
      const { min, max, step } = settings.find((s) => s.key === key)!;
      expect(values[key]).toBeGreaterThanOrEqual(min);
      expect(values[key]).toBeLessThanOrEqual(max);
      expect((values[key] - min) % step).toBe(0);
    }
  }
});

test("te klein wordt ook te klein genoemd, en dat klopt met de driehoeken", { timeout: 300_000 }, () => {
  const ids = (size: number, height: number) => whatFits({ ...start, size, height }).map((c) => c.id);
  expect(ids(54, 90)).toEqual(["cash"]);
  expect(ids(56, 85)).toEqual(["cash"]);
  expect(ids(36, 85)).toEqual(["cash"]);
  // Oude biljetten van 100 en 200 euro zijn 82 mm breed, dus 80 is te laag.
  expect(ROLL.tall).toBe(82);
  expect(ids(36, 80)).toEqual([]);
  expect(ids(60, 120)).toEqual(["cash", "card"]);
  expect(touches("card", { ...start, size: 54, height: 90 })).not.toEqual([]);
  expect(touches("card", { ...start, size: 56, height: 85 })).not.toEqual([]);
  expect(touches("cash", { ...start, size: 36, height: 80 })).not.toEqual([]);
});
