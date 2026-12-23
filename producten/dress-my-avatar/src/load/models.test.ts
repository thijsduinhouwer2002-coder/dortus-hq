import { existsSync, readFileSync } from "node:fs";
import { describe, expect, test, vi } from "vitest";
import { missingBones, readFigure } from "./index";

const folder = new URL("../../modellen/", import.meta.url).pathname;
const list = JSON.parse(readFileSync(`${folder}modellen.json`, "utf8")) as { role: string; name: string; file: string }[];

// FBXLoader maakt een plaatje aan om een textuur op te halen. In Node is er geen pagina, dus een leeg ding volstaat.
vi.stubGlobal("document", { createElementNS: () => ({ addEventListener() {}, removeEventListener() {} }) });

/** Draait alleen als `node modellen/haal.mjs` gedaan is. */
describe.skipIf(!existsSync(`${folder}bestanden`))("echte figuren", () => {
  test.each(list.filter((m) => m.role !== "extra"))("$name staat goed en is compleet", ({ role, name, file }) => {
    const figure = readFigure(new Uint8Array(readFileSync(`${folder}bestanden/${file}`)), name);
    expect(missingBones(figure)).toEqual([]);
    const at = (human: string) => figure.bones.find((bone) => bone.human === human)!.rest;
    // Rechtop, in meters, kijkend naar +Z, met links aan +X.
    expect(at("head")[13]).toBeGreaterThan(1);
    expect(at("head")[13]).toBeLessThan(2.2);
    expect(at("leftHand")[12]).toBeGreaterThan(0.3);
    expect(at("rightHand")[12]).toBeLessThan(-0.3);
    expect(at("leftToes")[14]! - at("leftFoot")[14]!).toBeGreaterThan(0.03);
    // Dit FBX-bestand is één oppervlak zonder naam die iets zegt.
    if (role !== "fbx") expect(figure.surfaces.some((s) => s.kind === (role === "avatar" ? "body" : "clothes"))).toBe(true);
    for (const s of figure.surfaces) {
      const count = s.positions.length / 3;
      expect(s.positions.every(Number.isFinite)).toBe(true);
      expect(s.indices.every((v) => v < count)).toBe(true);
      for (let i = 0; i < count; i++) {
        const sum = s.weights[i * 4]! + s.weights[i * 4 + 1]! + s.weights[i * 4 + 2]! + s.weights[i * 4 + 3]!;
        if (Math.abs(sum - 1) > 1e-3) throw new Error(`${s.name}: gewichten zijn samen ${sum}`);
      }
      expect(s.material).toBeLessThan(figure.materials.length);
    }
    if (figure.format.startsWith("vrm")) {
      const toons = figure.materials.flatMap((m) => m.toon ?? []);
      expect(toons.length).toBeGreaterThan(0);
      for (const { toony, shift, shade } of toons) {
        expect(toony).toBeGreaterThanOrEqual(0);
        expect(toony).toBeLessThanOrEqual(1);
        expect(Math.abs(shift)).toBeLessThanOrEqual(2);
        expect(shade.every((c) => c >= 0 && c <= 1)).toBe(true);
      }
      expect(toons.some((t) => t.shadeImage)).toBe(true);
    }
    figure.bones.forEach((bone, i) => expect(bone.parent).toBeLessThan(i));
  });
});
