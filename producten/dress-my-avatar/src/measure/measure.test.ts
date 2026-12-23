import { existsSync, readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { readFigure } from "../load";
import type { Figure, Fitted, Surface } from "../model";
import { LIMITS, measure, trial } from ".";
import { moves, posesFor } from "./poses";

// Expres goede en slechte kleding op een echt lijf, zodat het antwoord vooraf bekend is.
const file = (name: string) => new URL(`../../modellen/bestanden/${name}.vrm`, import.meta.url);
const here = existsSync(file("HairSample_Female"));
const read = (name: string) => readFigure(new Uint8Array(readFileSync(file(name))), name);

type Vec = [number, number, number];
type Change = (point: Vec, normal: Vec) => Vec;

describe.skipIf(!here)("meten", () => {
  const avatar = here ? read("HairSample_Female") : ({ surfaces: [], bones: [] } as unknown as Figure);
  const bare = avatar.surfaces.filter((s) => s.kind === "body");
  const names = avatar.bones.map((_, b) => {
    let at = b;
    while (at >= 0 && !avatar.bones[at]!.human) at = avatar.bones[at]!.parent;
    return avatar.bones[at]?.human ?? "";
  });

  /** Naden in de textuur hebben twee punten op een plek. Zelfde plek, zelfde richting, anders scheurt de stof open. */
  const smooth = (s: Surface) => {
    const sum = new Map<string, Vec>();
    const key = (t: Surface, i: number) => [0, 1, 2].map((a) => Math.round(t.positions[i * 3 + a]! * 1e5)).join();
    for (const t of bare)
      for (let i = 0; i < t.positions.length / 3; i++) {
        const n = sum.get(key(t, i)) ?? [0, 0, 0];
        for (let a = 0; a < 3; a++) n[a]! += t.normals[i * 3 + a]!;
        sum.set(key(t, i), n);
      }
    return (i: number): Vec => {
      const n = sum.get(key(s, i))!;
      const long = Math.hypot(...n) || 1;
      return [n[0] / long, n[1] / long, n[2] / long];
    };
  };

  /** Een pak dat precies het lijf volgt, zonder hoofd, handen en voeten. */
  const suit = (change: Change, name = "suit"): Surface[] =>
    bare.map((s) => {
      const normal = smooth(s);
      const positions = s.positions.slice();
      for (let i = 0; i < positions.length / 3; i++)
        positions.set(change([positions[i * 3]!, positions[i * 3 + 1]!, positions[i * 3 + 2]!], normal(i)), i * 3);
      const inside = (i: number) => /Leg|hips|spine|hest|Shoulder|Arm/.test(names[s.joints[i * 4]!]!);
      const indices: number[] = [];
      for (let t = 0; t < s.indices.length; t += 3) {
        const corners = [...s.indices.subarray(t, t + 3)];
        if (corners.every(inside)) indices.push(...corners);
      }
      return { ...s, name, kind: "clothes" as const, positions, indices: new Uint32Array(indices) };
    });
  const off = (distance: number): Change => (p, n) => [p[0] + n[0] * distance, p[1] + n[1] * distance, p[2] + n[2] * distance];
  const garment = (surfaces: Surface[]): Figure => ({ ...avatar, surfaces });
  const worn = (surfaces: Surface[], milliseconds = 1000): Fitted => ({ surfaces, milliseconds, warnings: [] });
  const judge = (surfaces: Surface[], made = surfaces) => measure(avatar, garment(made), worn(surfaces));
  const worst = (r: { poses: { through: number }[] }) => Math.max(...r.poses.map((p) => p.through));

  it("keurt een pak goed dat overal 8 mm buiten het lijf ligt", () => {
    const r = judge(suit(off(0.008)));
    expect(r.reasons).toEqual([]);
    expect(r.passed).toBe(true);
    expect(r.poses).toHaveLength(8);
    expect(r.covered).toBeGreaterThan(1500);
    expect(r.stretch99).toBeLessThan(2);
  });

  it("telt een bekend stuk dat 5 mm onder de huid ligt even groot terug", () => {
    // Het linkerbeen tussen knie en lies.
    const sunk = (p: Vec) => p[0] > 0.02 && p[1] > 0.45 && p[1] < 0.7;
    const r = judge(suit((p, n) => off(sunk(p) ? -0.005 : 0.008)(p, n)));
    const all = new Set<string>();
    const wrong = new Set<string>();
    for (const s of suit((p) => p))
      for (const i of s.indices) {
        const p: Vec = [s.positions[i * 3]!, s.positions[i * 3 + 1]!, s.positions[i * 3 + 2]!];
        const key = p.map((v) => Math.round(v * 1e5)).join();
        all.add(key);
        if (sunk(p)) wrong.add(key);
      }
    const expected = wrong.size / all.size;
    expect(expected).toBeGreaterThan(0.02);
    for (const { through } of r.poses) expect(Math.abs(through - expected)).toBeLessThan(0.01);
    expect(r.passed).toBe(false);
  });

  it("keurt stof af die niet met de armen en benen meebeweegt", () => {
    const stiff = suit(off(0.008)).map((s) => {
      const weights = s.weights.map((_, i) => (i % 4 === 0 ? 1 : 0));
      const hips = avatar.bones.findIndex((bone) => bone.human === "hips");
      return { ...s, weights, joints: s.joints.map(() => hips) };
    });
    const r = judge(stiff);
    for (const { name, through } of r.poses) expect(through, name).toBeGreaterThan(0.1);
  });

  it("keurt mouwen en pijpen af die naast de arm of het been hangen", () => {
    for (const shift of [0.03, 0.08]) {
      const r = judge(suit((p, n) => off(0.008)([p[0], p[1] + shift, p[2] + shift], n)));
      expect(worst(r), `${shift} m`).toBeGreaterThan(0.1);
      expect(r.passed).toBe(false);
    }
  });

  it("keurt een te smal pak af en een ruime jas niet", () => {
    expect(worst(judge(suit(off(-0.004))))).toBeGreaterThan(0.9);
    expect(worst(judge(suit(off(0.02))))).toBeLessThan(LIMITS.through);
  });

  it("telt een gat in de binnenste laag niet als er een laag overheen zit", () => {
    // Alleen het lijf, niet tot aan de zoom en de oksels: daar is de buitenlaag zelf ook open of dichtgeknepen.
    const shirt = suit(off(-0.004), "shirt").map((s) => ({
      ...s,
      indices: s.indices.filter((_, i) => {
        const t = i - (i % 3);
        return [0, 1, 2].every((k) => {
          const [x, y] = s.positions.subarray(s.indices[t + k]! * 3);
          return Math.abs(x!) < 0.08 && y! > 0.3 && y! < 1.15;
        });
      }),
    }));
    expect(worst(judge(shirt))).toBeGreaterThan(0.5);
    const r = judge([...shirt, ...suit(off(0.012), "coat")]);
    expect(worst(r)).toBeLessThan(LIMITS.through);
  });

  it("laat zich niet foppen door ontbrekende, omgekeerde of kapotte stof", () => {
    const good = suit(off(0.008));
    expect(judge([], good).passed).toBe(false);
    expect(judge(good.slice(1), good).passed).toBe(false);
    expect(judge(good.map((s) => ({ ...s, indices: s.indices.slice().reverse() }))).passed).toBe(false);
    expect(judge(good.map((s) => ({ ...s, positions: s.positions.map((v, i) => (i === 7 ? NaN : v)) })), good).passed).toBe(false);
    expect(judge(good.map((s) => ({ ...s, weights: s.weights.map((w) => w / 2) })), good).passed).toBe(false);
  });

  it("meet rek tegen de stof zoals die gemaakt is", () => {
    const made = suit(off(0.008));
    const bigger = made.map((s) => ({ ...s, positions: s.positions.map((v) => v * 1.25) }));
    const same = judge(made);
    const r = judge(bigger, made);
    expect(r.stretch.median / same.stretch.median).toBeCloseTo(1.25, 1);
    expect(r.stretch.worst).toBeGreaterThan(r.stretch.median);
  });

  it("keurt af bij 60 seconden, ook als het passen zelf een lagere tijd opgeeft", () => {
    const good = suit(off(0.008));
    expect(measure(avatar, garment(good), worn(good, 59_999)).passed).toBe(true);
    expect(measure(avatar, garment(good), worn(good, 60_000)).passed).toBe(false);
    expect(measure(avatar, garment(good), worn(good, NaN)).passed).toBe(false);
    const slow = () => {
      const start = performance.now();
      while (performance.now() - start < 50);
      return worn(good, 0);
    };
    expect(trial(slow, avatar, garment(good)).milliseconds).toBeGreaterThanOrEqual(50);
  });

  it("zet de figuur echt in de houding die de naam zegt", () => {
    for (const name of ["HairSample_Female", "Seed-san"]) {
      const figure = read(name);
      const place = (pose: string, human: string) => {
        const m = moves(figure.bones, posesFor(figure).find((p) => p.name === pose)!.turns);
        const b = figure.bones.findIndex((bone) => bone.human === human);
        const [x, y, z] = figure.bones[b]!.rest.slice(12);
        return [0, 1, 2].map((a) => m[b * 16 + a]! * x! + m[b * 16 + 4 + a]! * y! + m[b * 16 + 8 + a]! * z! + m[b * 16 + 12 + a]!);
      };
      for (const side of ["left", "right"]) {
        const out = side === "left" ? 1 : -1;
        expect(place("stand", `${side}Hand`)[1]!, name).toBeLessThan(place("stand", `${side}UpperArm`)[1]! - 0.2);
        expect(place("arms-up", `${side}Hand`)[1]!).toBeGreaterThan(place("arms-up", `${side}UpperArm`)[1]! + 0.2);
        expect(place("arms-forward", `${side}Hand`)[2]!).toBeGreaterThan(place("arms-forward", `${side}UpperArm`)[2]! + 0.2);
        expect(place("sit", `${side}LowerLeg`)[2]!).toBeGreaterThan(place("sit", `${side}UpperLeg`)[2]! + 0.2);
        expect(place("squat", `${side}LowerLeg`)[0]! * out).toBeGreaterThan(place("stand", `${side}LowerLeg`)[0]! * out);
        const hand = place("hands-on-hips", `${side}Hand`);
        const elbow = place("hands-on-hips", `${side}LowerArm`);
        expect(hand[0]! * out).toBeLessThan(elbow[0]! * out);
      }
    }
  });
});
