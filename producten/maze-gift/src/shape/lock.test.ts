import { beforeAll, describe, expect, test } from "vitest";
import { defaultValues, type Values } from "../model";
import { assembly, BOX, COVER, mazeGift, ready } from "./index";
import { findPin, place, reach } from "./probe";

const text = { name: "", message: "" };
const start = defaultValues(mazeGift(text));

beforeAll(() => ready);

/**
 * Zoekt met de driehoeken van het bestand alle plekken waar de pen kan komen. De pen krijgt hier elk
 * voordeel: hij is zo dun als een lijn, en de deksel hangt de volle speling scheef zodat de pen zo
 * ver mogelijk uit de groef steekt.
 */
function explore(values: Values) {
  const model = mazeGift(text).build(values);
  const { closed, path } = assembly(text, values);
  const part = (name: string) => place(model.parts.find((p) => p.name === name)!, closed[name]!);
  const box = part(BOX);
  const pin = findPin(part(COVER));

  const angles = Math.ceil((2 * Math.PI * pin.radius) / 0.4);
  const step = 0.4;
  const boxTop = box.positions.reduce((most, value, i) => (i % 3 === 2 ? Math.max(most, value) : most), 0);
  // Net naast het rooster van het doolhof, zodat geen meetlijn precies langs een rand scheert.
  const heights = Array.from({ length: Math.ceil((boxTop - 9.2) / step) + 1 }, (_, i) => 9.2137 + i * step);
  const { far } = reach(box, angles, heights);
  const free = far.map((r) => (r < pin.radius + values.gap! ? 1 : 0));

  const cellAt = (turn: number, lift: number) => {
    const column = Math.round(((pin.angle + turn) / (2 * Math.PI)) * angles);
    const row = Math.round((pin.height + lift - heights[0]!) / step);
    return row * angles + (((column % angles) + angles) % angles);
  };
  const escapes = (blocked: Set<number>, down = true): boolean => {
    const seen = new Uint8Array(free.length);
    const list = [cellAt(0, 0)];
    seen[list[0]!] = 1;
    while (list.length > 0) {
      const at = list.pop()!;
      const column = at % angles, row = at - column;
      if (at >= free.length - angles) return true;
      for (const next of [row + ((column + 1) % angles), row + ((column + angles - 1) % angles), at + angles, at - angles]) {
        if (!down && next === at - angles) continue;
        if (next < 0 || seen[next] || !free[next] || blocked.has(next)) continue;
        seen[next] = 1;
        list.push(next);
      }
    }
    return false;
  };

  /** Alle meetpunten in een groef dwars over de weg, halverwege stap `i`. */
  const gate = (i: number): Set<number> => {
    const from = path[i - 1]!, to = path[i]!;
    const middle = cellAt((from.turn + to.turn) / 2, i === path.length - 1 ? from.lift + 2.5 : (from.lift + to.lift) / 2);
    const alongRing = from.turn === to.turn;
    const column = middle % angles, row = middle - column;
    const line = new Set<number>();
    for (const direction of [1, -1]) {
      for (let k = 0; k < 12; k++) {
        const at = alongRing ? row + ((column + direction * k + angles) % angles) : middle + direction * k * angles;
        if (!free[at]) break;
        line.add(at);
      }
    }
    return line;
  };
  return { escapes, gate, path, free, cellAt };
}

const cases: Values[] = [];
for (const size of [30, 36, 44, 52, 60]) {
  for (let i = 0; i < 20; i++) {
    cases.push({
      ...start, size, seed: 100 * size + i, difficulty: (i % 3) + 1,
      height: [40, 60, 80, 120][i % 4]!, gap: [0.2, 0.3, 0.4, 0.5, 0.45][i % 5]!,
    });
  }
}

describe("100 doosjes in vijf maten", () => {
  test.each([30, 36, 44, 52, 60])("binnenmaat %i gaat open via de oplossing en op geen enkele andere manier", { timeout: 120_000 }, (size) => {
    for (const values of cases.filter((c) => c.size === size)) {
      const label = JSON.stringify(values);
      const { escapes, gate, path, free, cellAt } = explore(values);
      expect(free[cellAt(0, 0)], label).toBe(1);
      expect(escapes(new Set()), label).toBe(true);
      // Wie alleen trekt en draait, en nooit terug omlaag gaat, komt er niet uit.
      expect(escapes(new Set(), false), label).toBe(false);
      // Zet één plek van de oplossing dicht: dan mag er geen enkele andere uitweg zijn.
      for (let i = 1; i < path.length; i++) {
        const blocked = gate(i);
        expect(blocked.size, label).toBeGreaterThan(0);
        expect(escapes(blocked), `${label}, step ${i}`).toBe(false);
      }
    }
  });
});

test("de pen blijft ook bij de grootste speling minstens 1 mm in de groef", () => {
  for (const gap of [0.2, 0.35, 0.5]) {
    const values = { ...start, gap };
    const model = mazeGift(text).build(values);
    const { closed } = assembly(text, values);
    const pin = findPin(place(model.parts.find((p) => p.name === COVER)!, closed[COVER]!));
    const box = place(model.parts.find((p) => p.name === BOX)!, closed[BOX]!);
    // De bovenrand van het doolhof is op de uitgang na overal een dichte wand.
    const { far } = reach(box, 360, [81.5]);
    const wall = [...far].sort((a, b) => a - b)[180]!;
    expect(wall - (pin.radius + gap)).toBeGreaterThan(1);
  }
});
