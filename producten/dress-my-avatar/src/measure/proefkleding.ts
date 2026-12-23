import { existsSync, readFileSync } from "node:fs";
import { readFigure } from "../load";
import type { Figure, Surface } from "../model";
import type { Vec } from "./cloth";

// Expres goede en slechte kleding op een echt lijf, zodat het antwoord vooraf bekend is.
const file = (name: string) => new URL(`../../modellen/bestanden/${name}.vrm`, import.meta.url);
export const here = existsSync(file("HairSample_Female"));
export const read = (name: string) => readFigure(new Uint8Array(readFileSync(file(name))), name);

export type Change = (point: Vec, normal: Vec) => Vec;

export const off = (distance: number): Change => (p, n) => [p[0] + n[0] * distance, p[1] + n[1] * distance, p[2] + n[2] * distance];

/** Maakt kleding die precies het lijf van deze figuur volgt. */
export function suitFor(avatar: Figure) {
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
  return (change: Change, name = "suit"): Surface[] =>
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
}
