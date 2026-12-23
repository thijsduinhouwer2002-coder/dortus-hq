import { beforeAll, describe, expect, test } from "vitest";
import type { Values } from "../model";
import { design, FRAME, ready, WHEEL } from "./index";
import { apart, Loose, pairs, partOf, start, treeOf } from "./testing";

const SMALLEST: Values = { letter: 10, gap: 0.45, bed: 170 };
const LARGEST: Values = { letter: 22, gap: 0.3, bed: 350 };

beforeAll(() => ready);

describe("aandrijving", () => {
  const cases: [string, Values][] = [["EMMA", start], ["BARTHOLOMEUS", start], ["EMMA", SMALLEST], ["BARTHOLOMEUS", SMALLEST], ["ANNE", LARGEST]];

  test.each(cases)("%s %j: de tanden duwen elkaar echt vooruit", { timeout: 300_000 }, (name, values) => {
    const made = design(name, values);
    for (const [driver, driven] of pairs(made)) {
      for (const way of [1, -1]) {
        // Een hele tand lang, en aan het eind van de draai.
        for (const turn of [...Array.from({ length: 27 }, (_, i) => 0.4 + i / 360), 1]) {
          const angles = made.angles(way * turn);
          const a = angles[driver.gear.part]!, b = angles[driven.gear.part]!;
          // In de berekende stand liggen de tanden tegen elkaar aan, zonder in elkaar te zitten.
          const touching = driver.at(a).distance(driven.at(b - Math.sign(b) * -0.02));
          expect(touching, `${driven.gear.part} bij ${turn}`).toBeLessThan(0.03);
          // Draait de buur door en blijft deze staan, dan botsen ze. Dus hij moet mee.
          expect(driver.at(a + Math.sign(a) * 1).distance(driven.at(b)), `${driven.gear.part} bij ${turn}`).toBe(0);
        }
      }
    }
  });

  test.each(cases)("%s %j: ook met alle speling uit elkaar slaat er geen tand over", { timeout: 300_000 }, (name, values) => {
    const made = design(name, values);
    for (const [driver, driven] of pairs(made)) {
      const [dx, dy] = apart(driver.gear, driven.gear);
      driven.at(0, dx * 2 * values.gap!, dy * 2 * values.gap!);
      const tooth = 360 / driver.gear.teeth;
      const hits = Array.from({ length: 24 }, (_, i) => driver.at((i / 24) * tooth).distance(driven)).filter((d) => d === 0);
      expect(hits.length, driven.gear.part).toBeGreaterThan(4);
    }
  });

  test.each(cases)("%s %j: tegen elkaar geschoven klemmen de tanden niet", { timeout: 300_000 }, (name, values) => {
    const made = design(name, values);
    for (const [driver, driven] of pairs(made)) {
      const [dx, dy] = apart(driver.gear, driven.gear);
      const close = 2 * values.gap! - 0.02;
      for (let degrees = 0; degrees < 360 / driver.gear.teeth; degrees++) {
        driven.at(degrees * (driven.gear.ratio / driver.gear.ratio), -dx * close, -dy * close);
        expect(driver.at(degrees).distance(driven), `${driven.gear.part} bij ${degrees}°`).toBeGreaterThan(0);
      }
    }
  });

  test.each(cases)("%s %j: geen tandwiel kan uit de lijst vallen", { timeout: 300_000 }, (name, values) => {
    const made = design(name, values);
    const frame = treeOf(partOf(made, FRAME));
    for (const gear of made.gears) {
      const loose = new Loose(made, gear);
      for (const z of [-2, 2]) {
        for (let i = 0; i < 16; i++) {
          const angle = (i / 16) * 2 * Math.PI;
          for (const shift of [0, values.gap!]) {
            loose.at(i * 7, shift * Math.cos(angle), shift * Math.sin(angle), z);
            expect(frame.distance(loose.tree, 5).distance, `${gear.part} ${z} mm omhoog`).toBe(0);
          }
        }
      }
    }
  });

  /**
   * Draait alleen het wiel en laat elk volgend tandwiel net zo ver opschuiven tot het niet meer in zijn buur zit.
   * Dit gebruikt de overbrenging niet: het zijn de tanden zelf die de naam rechtzetten.
   */
  test.each(["EMMA", "MAXIMILIAAN"])("%s: wie alleen aan het wiel draait, krijgt de naam recht", { timeout: 900_000 }, (name) => {
    const made = design(name, start);
    const linked = pairs(made);
    const angle: Record<string, number> = Object.fromEntries(made.gears.map((gear) => [gear.part, 0]));
    for (let wheel = 0; wheel <= 360; wheel += 2) {
      angle[WHEEL] = -wheel;
      for (const [driver, driven] of linked) {
        driver.at(angle[driver.gear.part]!);
        const from = angle[driven.gear.part]!;
        if (driver.distance(driven.at(from)) > 0) continue;
        const way = Math.sign(-angle[driver.gear.part]!);
        // Eerst met kleine stapjes tot hij vrij is, want te ver duwen raakt de volgende tand.
        let low = 0, high = 0.5;
        while (high < 5 && driver.distance(driven.at(from + way * high)) === 0) [low, high] = [high, high + 0.5];
        expect(high, `${driven.gear.part} zit vast bij ${wheel}°`).toBeLessThan(5);
        while (high - low > 0.005) {
          const middle = (low + high) / 2;
          if (driver.distance(driven.at(from + way * middle)) > 0) high = middle;
          else low = middle;
        }
        angle[driven.gear.part] = from + way * high;
      }
    }
    const final = made.angles(1);
    for (const { part } of made.gears) expect(Math.abs(angle[part]! - final[part]!), part).toBeLessThan(1);
  });
});
