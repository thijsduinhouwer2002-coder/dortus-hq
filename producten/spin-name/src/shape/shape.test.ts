import { beforeAll, describe, expect, test } from "vitest";
import { checkModel, rotation } from "../check";
import { cleanName, design, MAX_LETTERS, maxLetters, ready, RELIEF, skippedCharacters, THICKNESS, WHEEL } from "./index";
import { GLYPHS } from "./letters/glyphs";
import { distanceToLines, NAMES, partOf, start } from "./testing";
import { letterOutline } from "./text";

beforeAll(() => ready);

describe.each(NAMES)("%s", (name) => {
  test("alle letters staan recht na één draai", { timeout: 60_000 }, () => {
    const made = design(name, start);
    const final = made.angles(1);
    for (const gear of made.gears) {
      if (!gear.letter.trim()) continue;
      const { positions } = partOf(made, gear.part);
      const [a, b, , d, e, f, , h] = rotation(gear.origin, gear.axis, final[gear.part]!) as number[];
      const top: [number, number][] = [];
      for (let i = 0; i < positions.length; i += 3) {
        const x = positions[i]!, y = positions[i + 1]!;
        if (positions[i + 2]! < THICKNESS + RELIEF - 0.01) continue;
        top.push([a! * x + b! * y + d! - gear.origin[0], e! * x + f! * y + h! - gear.origin[1]]);
      }
      const lines = letterOutline(gear.letter, made.letterHeight, 1e9);
      const upright = lines.flat();
      const width = (points: [number, number][], k: 0 | 1) => Math.max(...points.map((p) => p[k])) - Math.min(...points.map((p) => p[k]));
      // Brede letters zijn verkleind, verder moet elk punt op de lijn van de rechte letter liggen.
      const scale = width(top, 1) / width(upright, 1);
      expect(scale).toBeGreaterThan(0.5);
      expect(scale).toBeLessThan(1.001);
      const off = top.map(([x, y]) => distanceToLines([x / scale, y / scale], lines));
      expect(Math.max(...off), gear.part).toBeLessThan(0.05);
    }
  });

  test("begint door elkaar", () => {
    const made = design(name, start);
    const final = made.angles(1);
    for (const { part, letter } of made.gears) {
      if (part === WHEEL || letter === " " || letter === "O") continue;
      // Een H of een S staat na een halve slag weer goed, een M niet.
      const round = "HINSXZ".includes(letter) ? 180 : 360;
      const turned = ((final[part]! % round) + round) % round;
      expect(Math.min(turned, round - turned), `${part} (${letter})`).toBeGreaterThan(40);
    }
  });
});

describe("maat", () => {
  test.each([170, 180, 250])("past binnen %i mm, ook met twaalf brede letters", { timeout: 60_000 }, (bed) => {
    for (const name of ["WWWWWWWWWWWW", "BARTHOLOMEUS", "HHHHHHHHHHHH", "A"]) {
      const { size, model } = design(name, { ...start, letter: 22, bed });
      expect(Math.max(size[0], size[1]), name).toBeLessThanOrEqual(bed + 0.01);
      for (const part of model.parts) {
        for (let k = 0; k < 2; k++) {
          const values = part.positions.filter((_, i) => i % 3 === k);
          expect(values.reduce((most, value) => Math.max(most, Math.abs(value)), 0)).toBeLessThanOrEqual(bed / 2 + 0.01);
        }
      }
    }
  });

  test("de losste letter kan niet verder dan 25 graden zakken", { timeout: 60_000 }, () => {
    for (const bed of [170, 240]) {
      for (const letters of ["ABCDEFGPQRTU", "HHHHHHHHHHHH", "AHAHAHAHAHAH", "BARTHOLOMEUS"]) {
        const name = letters.slice(0, maxLetters(bed));
        expect(design(name, { ...start, bed }).play, `${name} ${bed}`).toBeLessThan(25);
      }
    }
  });

  test("een naam die past krijgt de gevraagde letterhoogte", () => {
    expect(design("EMMA", { ...start, letter: 16 }).letterHeight).toBeCloseTo(16, 6);
  });
});

describe("letters", () => {
  test("elk teken dat we aanbieden geeft een goed printbestand", { timeout: 900_000 }, () => {
    const all = [...Object.keys(GLYPHS), "♥"];
    for (let i = 0; i < all.length; i += MAX_LETTERS) {
      const name = all.slice(i, i + MAX_LETTERS).join("");
      expect(cleanName(name)).toBe(name);
      expect(checkModel(design(name, start).model).issues, name).toEqual([]);
    }
  });

  test("staan niet gespiegeld of op hun kop", () => {
    const width = (letter: string, keep: (y: number) => boolean) => {
      const xs = letterOutline(letter, 14, 99).flat().filter(([, y]) => keep(y)).map(([x]) => x);
      return [Math.min(...xs), Math.max(...xs)] as const;
    };
    const [, topRight] = width("L", (y) => y > 5), [, bottomRight] = width("L", (y) => y < -5);
    expect(bottomRight).toBeGreaterThan(topRight + 3);
  });

  test("een naam wordt netjes omgezet", () => {
    expect(cleanName("  zoë  ")).toBe("ZOË");
    expect(cleanName("zoe\u0308")).toBe("ZOË");
    expect(cleanName("mary   ann")).toBe("MARY ANN");
    expect(cleanName("I❤️U")).toBe("I♥U");
    expect(cleanName("d’arcy")).toBe("D'ARCY");
    expect(cleanName("Strauß")).toBe("STRAUSS");
    expect(cleanName("a 🎉 b")).toBe("A B");
    expect(cleanName("bartholomeus de grote")).toBe("BARTHOLOMEUS");
    expect(cleanName("🎉")).toBe("");
    expect(skippedCharacters("a🎉b山🎉")).toEqual(["🎉", "山"]);
    expect(skippedCharacters("Zoë ❤️")).toEqual([]);
    expect(() => design(" ", start)).toThrow("at least one letter");
  });
});
