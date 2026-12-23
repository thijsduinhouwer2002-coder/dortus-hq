import { existsSync, readFileSync } from "node:fs";
import { describe, expect, test } from "vitest";
import { readFigure } from "../load";
import { TriangleTree } from "./bvh";
import { fit } from "./index";
import { gather } from "./mesh";
import { hardParts } from "./rigid";

const folder = new URL("../../modellen/", import.meta.url).pathname;
const list = JSON.parse(readFileSync(`${folder}modellen.json`, "utf8")) as { role: string; name: string; file: string }[];
const load = (name: string) => readFigure(new Uint8Array(readFileSync(`${folder}bestanden/${list.find((m) => m.name === name)!.file}`)), name);

test("de zoekboom vindt hetzelfde als alles nalopen", () => {
  let seed = 7;
  const random = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const points = Float64Array.from({ length: 900 }, random);
  const indices = Uint32Array.from({ length: 300 }, (_, i) => i);
  const whole = new TriangleTree(points, indices);
  const single = Array.from({ length: 100 }, (_, t) => new TriangleTree(points, indices.slice(t * 3, t * 3 + 3)));
  for (let k = 0; k < 200; k++) {
    const p = [random() * 2 - 0.5, random() * 2 - 0.5, random() * 2 - 0.5] as const;
    expect(whole.closest(...p)!.distance).toBeCloseTo(Math.min(...single.map((s) => s.closest(...p)!.distance)), 12);
    const d = [random() - 0.5, random() - 0.5, random() - 0.5];
    const l = Math.hypot(...d);
    const cast = (tree: TriangleTree) => tree.ray(...p, d[0]! / l, d[1]! / l, d[2]! / l, 10);
    const hits = single.map(cast).filter((h) => h >= 0);
    expect(cast(whole)).toBeCloseTo(hits.length ? Math.min(...hits) : -1, 12);
  }
});

/** Draait alleen als `node modellen/haal.mjs` gedaan is. */
describe.skipIf(!existsSync(`${folder}bestanden`))("echte figuren", () => {
  const outfits = list.filter((m) => m.role === "outfit").map((m) => m.name);
  test.each(list.filter((m) => m.role === "avatar").flatMap((a) => outfits.map((o) => [a.name, o])))(
    "%s in %s",
    (avatarName, outfitName) => {
      const avatar = load(avatarName!);
      const garment = load(outfitName!);
      const before = garment.surfaces.map((s) => s.positions.slice());
      const fitted = fit(avatar, garment);
      expect(garment.surfaces.map((s) => s.positions)).toEqual(before);
      expect(fitted.surfaces.length).toBe(garment.surfaces.filter((s) => s.kind === "clothes").length);
      expect(fitted.milliseconds).toBeLessThan(60_000);
      for (const s of fitted.surfaces) {
        expect(s.positions.every(Number.isFinite)).toBe(true);
        expect(s.normals.every(Number.isFinite)).toBe(true);
        expect(s.joints.every((j) => j < avatar.bones.length)).toBe(true);
        for (let i = 0; i < s.weights.length; i += 4)
          if (Math.abs(s.weights[i]! + s.weights[i + 1]! + s.weights[i + 2]! + s.weights[i + 3]! - 1) > 1e-4) throw new Error("gewichten zijn samen geen 1");
      }

      // Knopen, gespen en andere harde stukken: alle onderlinge afstanden schalen gelijk, en ze volgen als geheel dezelfde botten.
      const cloth = gather(garment, ["clothes"]);
      const parts = hardParts(cloth, garment, 1.6);
      const at = new Map<number, [number, number]>();
      cloth.origin.forEach(({ map }, s) => map.forEach((w, i) => w >= 0 && at.set(w, [s, i])));
      const point = (w: number) => {
        const [s, i] = at.get(w)!;
        return [...fitted.surfaces[s]!.positions.subarray(i * 3, i * 3 + 3)];
      };
      const follows = (w: number) => {
        const [s, i] = at.get(w)!;
        return [...fitted.surfaces[s]!.joints.subarray(i * 4, i * 4 + 4), ...fitted.surfaces[s]!.weights.subarray(i * 4, i * 4 + 4)];
      };
      const gap = (a: ArrayLike<number>, b: ArrayLike<number>) => Math.hypot(a[0]! - b[0]!, a[1]! - b[1]!, a[2]! - b[2]!);
      for (const part of parts) {
        const old = (w: number) => cloth.positions.subarray(w * 3, w * 3 + 3);
        const first = part[0]!;
        const far = part.reduce((best, w) => (gap(old(w), old(first)) > gap(old(best), old(first)) ? w : best), first);
        const scale = gap(point(far), point(first)) / gap(old(far), old(first));
        for (const w of part) {
          expect(Math.abs(gap(point(w), point(first)) - scale * gap(old(w), old(first)))).toBeLessThan(2e-5);
          expect(follows(w)).toEqual(follows(first));
        }
      }
      if (outfitName === "Seed-san") expect(parts.length).toBeGreaterThan(5);
    },
    60_000,
  );

  test.each(outfits)("%s zonder lijf erbij: links blijft aan links", (outfitName) => {
    const avatar = load("masc_vroid");
    const garment = load(outfitName);
    garment.surfaces = garment.surfaces.filter((s) => s.kind === "clothes");
    const fitted = fit(avatar, garment);
    // Per punt hoeveel gewicht er aan het linker- en rechterbeen hangt.
    const legs = (bones: typeof avatar.bones, joints: Uint16Array, weights: Float32Array, i: number) => {
      const sum = { left: 0, right: 0 };
      for (let k = 0; k < 4; k++) {
        let b = joints[i * 4 + k]!;
        while (b >= 0 && !bones[b]!.human) b = bones[b]!.parent;
        const leg = b >= 0 ? /^(left|right)(LowerLeg|Foot|Toes)/.exec(bones[b]!.human!) : null;
        if (leg) sum[leg[1] as "left" | "right"] += weights[i * 4 + k]!;
      }
      return sum;
    };
    fitted.surfaces.forEach((s, n) => {
      const from = garment.surfaces[n]!;
      for (const i of new Set(from.indices)) {
        const old = legs(garment.bones, from.joints, from.weights, i);
        const now = legs(avatar.bones, s.joints, s.weights, i);
        if (old.left > 0.9) expect(now.right).toBeLessThan(0.2);
        if (old.right > 0.9) expect(now.left).toBeLessThan(0.2);
      }
    });
  }, 60_000);
});
