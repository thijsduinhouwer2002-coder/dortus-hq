import { existsSync, readFileSync } from "node:fs";
import { beforeAll, describe, expect, test, vi } from "vitest";
import { missingBones, readFigure } from "../load";
import type { Figure } from "../model";
import { readPackage, type Outfit } from ".";

const files = new URL("../../modellen/bestanden/", import.meta.url).pathname;
const read = (name: string) => new Uint8Array(readFileSync(files + name));
vi.stubGlobal("document", { createElementNS: () => ({ addEventListener() {}, removeEventListener() {} }) });

test("zegt het als het bestand geen pakket is", async () => {
  await expect(readPackage(new Uint8Array(100))).rejects.toThrow("not a Unity package");
  await expect(readPackage(Uint8Array.of(0x1f, 0x8b, 8, 0, 1, 2, 3))).rejects.toThrow("damaged");
});

/** Draait alleen na modellen/pakket.py. */
describe.skipIf(!existsSync(`${files}testpakket.unitypackage`))("testpakket", () => {
  let outfits: Outfit[];
  const load = (label: string) => outfits.find((o) => o.label === label)!.load();
  beforeAll(async () => {
    outfits = await readPackage(read("testpakket.unitypackage"));
  });
  const box = ({ surfaces }: Figure) => [0, 1, 2].map((axis) => {
    const all = surfaces.filter((s) => s.kind === "clothes").flatMap((s) => [...s.positions.filter((_, i) => i % 3 === axis)]);
    return [all.reduce((a, b) => Math.min(a, b)), all.reduce((a, b) => Math.max(a, b))];
  });

  test("toont elke prefab, en een FBX alleen als er geen prefab van is", () => {
    expect(outfits.map((o) => o.label)).toEqual(["Dress_BodyA", "Dress_BodyA_Black", "Hoodie_BodyB", "Jacket"]);
  });

  test.each([["Dress_BodyA", "Victoria_Rubin.vrm"], ["Hoodie_BodyB", "HairSample_Male.vrm"]])("%s staat waar het origineel staat", async (label, original) => {
    const { figure, on, notes } = await load(label);
    expect(notes).toEqual([]);
    expect(on.every(Boolean)).toBe(true);
    expect(missingBones(figure)).toEqual([]);
    const source = readFigure(read(original), original);
    box(figure).flat().forEach((v, i) => expect(v).toBeCloseTo(box(source).flat()[i]!, 2));
    const at = (f: Figure, human: string) => f.bones.find((b) => b.human === human)!.rest.slice(12, 15);
    for (const human of ["hips", "head", "leftHand", "rightFoot"]) at(figure, human).forEach((v, i) => expect(v).toBeCloseTo(at(source, human)[i]!, 2));
    expect(figure.materials.every((m) => m.image?.mime === "image/png")).toBe(true);
  });

  test("neemt lilToon over", async () => {
    const { figure } = await load("Dress_BodyA");
    const { alpha, doubleSided, toon } = figure.materials[0]!;
    expect([alpha, doubleSided]).toEqual(["mask", true]);
    expect(toon!.outline!.width).toBeCloseTo(0.0005);
    expect(toon!.shift).toBeCloseTo(0);
    expect(toon!.toony).toBeCloseTo(0.9);
    expect(toon!.shade[0]).toBeCloseTo(0.638, 2);
  });

  test("een prefab op een prefab verandert stof en zet delen uit", async () => {
    const { figure, on } = await load("Dress_BodyA_Black");
    const shoes = figure.surfaces.findIndex((s) => s.name.startsWith("Shoes"));
    expect(on).toEqual(figure.surfaces.map((_, i) => i !== shoes));
    const top = figure.surfaces.find((s) => !s.name.startsWith("Shoes"))!;
    expect(figure.materials[top.material]!.name).toBe("M_Black");
  });

  test("neemt Poiyomi over", async () => {
    const { figure } = await load("Hoodie_BodyB");
    for (const { alpha, toon } of figure.materials) {
      expect(alpha).toBe("mask");
      expect(toon!.outline!.width).toBeCloseTo(0.001);
      expect(toon!.shade[0]).toBeGreaterThan(0.638);
    }
  });

  test("gebruikt de stof die bij de FBX zelf is ingesteld", async () => {
    const { figure } = await load("Jacket");
    expect(figure.materials.map((m) => m.name).sort()).toEqual(["Jacket_Buttons_red", "Jacket_red"]);
    expect(figure.materials[0]!.color[0]).toBeCloseTo(0.604, 2);
  });
});
