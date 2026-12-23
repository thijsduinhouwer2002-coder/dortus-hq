import { describe, expect, it } from "vitest";
import type { Figure, Surface } from "../model";
import { size, minus, type Vec } from "./cloth";
import { looks, LOOKS_LIMITS, ugly } from "./looks";
import { here, off, read, suitFor } from "./proefkleding";

describe.skipIf(!here)("uiterlijk", () => {
  const avatar = here ? read("HairSample_Female") : ({ surfaces: [], bones: [] } as unknown as Figure);
  const suit = suitFor(avatar);
  const bone = (name: string) => avatar.bones.findIndex((b) => b.human === name);
  const place = (name: string): Vec => {
    const { rest } = avatar.bones[bone(name)]!;
    return [rest[12]!, rest[13]!, rest[14]!];
  };
  const judge = (surfaces: Surface[], made = surfaces) =>
    looks(avatar, { ...avatar, surfaces: made }, { surfaces, milliseconds: 0, warnings: [] });

  /** Een klokrok van taille tot boven de knie. `legs` zegt of hij met de benen meedraait. */
  const bell = (legs: boolean): Surface => {
    const [, top, z] = place("hips");
    const around = 32;
    const down = 10;
    const positions: number[] = [];
    const joints: number[] = [];
    const indices: number[] = [];
    for (let r = 0; r <= down; r++)
      for (let i = 0; i < around; i++) {
        const angle = (i / around) * 2 * Math.PI;
        const wide = 0.15 + (0.12 * r) / down;
        const x = Math.cos(angle) * wide;
        positions.push(x, top - (0.35 * r) / down, z + Math.sin(angle) * wide);
        joints.push(bone(legs && r > 1 ? (x > 0 ? "leftUpperLeg" : "rightUpperLeg") : "hips"), 0, 0, 0);
        const next = (i + 1) % around;
        const [a, b] = [r * around + i, r * around + next];
        if (r < down) indices.push(a, b, a + around, b, b + around, a + around);
      }
    const n = positions.length / 3;
    return {
      name: "skirt",
      kind: "clothes",
      material: 0,
      positions: new Float32Array(positions),
      normals: new Float32Array(n * 3),
      uvs: new Float32Array(0),
      indices: new Uint32Array(indices),
      joints: new Uint16Array(joints),
      weights: Float32Array.from({ length: n * 4 }, (_, i) => (i % 4 ? 0 : 1)),
    };
  };

  it("vindt een rok die met de benen omhoog klapt, en niet een rok die blijft hangen", () => {
    const stiff = judge([bell(true)]);
    expect(stiff.board).toBeGreaterThan(0.4);
    expect(ugly(stiff)).toContain("rok");
    expect(judge([bell(false)]).board).toBeLessThan(0.02);
  });

  it("ziet een strak pak met broekspijpen niet als rok", () => {
    expect(judge(suit(off(0.008))).board).toBeUndefined();
  });

  it("vindt stof die bij de schouder uitgerekt is, maar niet een pak dat overal groter is", () => {
    const made = suit(off(0.008));
    const shoulder = place("leftUpperArm");
    const pulled = made.map((s) => {
      const positions = s.positions.slice();
      for (let i = 0; i < positions.length; i += 3) {
        const p: Vec = [positions[i]!, positions[i + 1]!, positions[i + 2]!];
        const d = size(minus(p, shoulder));
        // Vlak bij de schouder twee keer zo groot, verderop weer gewoon.
        const more = d < 0.08 ? 2 : d < 0.16 ? 0.16 / d : 1;
        for (let a = 0; a < 3; a++) positions[i + a] = shoulder[a]! + (p[a]! - shoulder[a]!) * more;
      }
      return { ...s, positions };
    });
    const good = judge(made);
    const bad = judge(pulled, made);
    expect(bad.pull).toBeGreaterThan(good.pull + 0.1);
    expect(bad.pull).toBeGreaterThan(LOOKS_LIMITS.pull);
    const small = made.map((s) => ({ ...s, positions: s.positions.map((v) => v * 0.7) }));
    expect(judge(made, small).pull).toBeCloseTo(good.pull, 1);
  });

  it("vindt een laag die door een andere laag steekt, behalve als de maker dat zo heeft gemaakt", () => {
    const inner = suit(off(0.008), "shirt");
    const outer = suit(off(0.02), "coat");
    const wavy = suit((p, n) => off(0.008 + 0.012 * Math.sin(p[1] * 150))(p, n), "coat");
    const good = judge([...inner, ...outer]);
    const bad = judge([...inner, ...wavy], [...inner, ...outer]);
    expect(bad.self).toBeGreaterThan(good.self + 0.1);
    expect(ugly(bad)).toContain("stof door stof");
    expect(judge([...inner, ...wavy]).self).toBeLessThan(bad.self / 2);
  });
});
