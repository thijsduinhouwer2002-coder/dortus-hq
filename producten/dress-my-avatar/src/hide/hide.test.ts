import { existsSync, readFileSync } from "node:fs";
import { describe, expect, test } from "vitest";
import { TriangleTree } from "../fit/bvh";
import { readFigure } from "../load";
import type { Figure, Material, Surface } from "../model";
import { writePng } from "../package/picture";
import { save } from "../save";
import { readGlb } from "../save/glb";
import { readAlpha } from "./alpha";
import { hide, ownClothes, without } from "./index";

const folder = new URL("../../modellen/bestanden/", import.meta.url).pathname;
const bytes = (name: string) => new Uint8Array(readFileSync(`${folder}${name}.vrm`));
const read = (name: string) => readFigure(bytes(name), name);
const cloth: Material = { name: "stof", color: [1, 1, 1, 1], alpha: "opaque", doubleSided: true };

/** Het menselijke bot dat het hardst aan het eerste punt van een driehoek trekt. */
function humanAt(figure: Figure, s: Surface, triangle: number): string {
  const v = s.indices[triangle * 3]! * 4;
  let best = v;
  for (let k = v; k < v + 4; k++) if (s.weights[k]! > s.weights[best]!) best = k;
  let bone = figure.bones[s.joints[best]!]!;
  while (!bone.human && bone.parent >= 0) bone = figure.bones[bone.parent]!;
  return bone.human ?? "";
}

/** Stof met de vorm van de huid zelf, `offset` buiten de huid. Onder nul ligt de stof dus in het lijf en steekt alle huid erdoor. */
function tight(figure: Figure, part: RegExp, offset: number): Surface[] {
  return figure.surfaces.filter((s) => s.kind === "body").map((s) => ({
    ...s, kind: "clothes" as const, material: 0,
    positions: s.positions.map((value, i) => value + s.normals[i]! * offset),
    indices: s.indices.filter((_, i) => part.test(humanAt(figure, s, Math.floor(i / 3)))),
  }));
}

/**
 * Een handschoen die een millimeter te krap is, zonder stof voor de nagels. Een nagel is een plaatje dunner dan een millimeter:
 * een millimeter naar binnen komt daar aan de andere kant weer uit, en dan zit de stof er juist buitenom.
 */
function tightGlove(figure: Figure, part: RegExp): Surface[] {
  return tight(figure, part, -0.001).map((glove) => {
    const { positions: p, normals: n, indices } = figure.surfaces.find((s) => s.positions.length === glove.positions.length && s.kind === "body" && s.uvs === glove.uvs)!;
    const tree = new TriangleTree(p, indices);
    const middle = (list: Float32Array, t: number, k: number) => (list[glove.indices[t]! * 3 + k]! + list[glove.indices[t + 1]! * 3 + k]! + list[glove.indices[t + 2]! * 3 + k]!) / 3;
    const thin = (t: number) => {
      const [x, y, z] = [0, 1, 2].map((k) => middle(p, t, k)), d = [0, 1, 2].map((k) => -middle(n, t, k));
      const length = Math.hypot(...d);
      const [i, j, l] = d.map((value) => value / length);
      return tree.ray(x! + i! * 1e-4, y! + j! * 1e-4, z! + l! * 1e-4, i!, j!, l!, 0.0025) >= 0;
    };
    return { ...glove, indices: glove.indices.filter((_, i) => !thin(i - (i % 3))) };
  });
}

function count(figure: Figure, triangles: Map<number, Uint32Array>, part: RegExp) {
  let gone = 0, all = 0;
  figure.surfaces.forEach((s, number) => {
    if (s.kind !== "body") return;
    const list = new Set(triangles.get(number));
    for (let t = 0; t < s.indices.length / 3; t++) {
      if (!part.test(humanAt(figure, s, t))) continue;
      all++;
      if (list.has(t)) gone++;
    }
  });
  return { gone, all, share: gone / all };
}

/** Draait alleen als `node modellen/haal.mjs` gedaan is. */
describe.skipIf(!existsSync(folder))("huid onder kleding", () => {
  const FINGERS = /Thumb|Index|Middle|Ring|Little/;
  const HAND = /Hand|Thumb|Index|Middle|Ring|Little/;

  test("vingers die door een te krappe handschoen steken gaan weg, de rest van het lijf blijft", async () => {
    const figure = read("HairSample_Female");
    const { triangles } = await hide(figure, [{ surfaces: tightGlove(figure, HAND), materials: [cloth] }]);
    expect(count(figure, triangles, FINGERS).share).toBeGreaterThan(0.8);
    expect(count(figure, triangles, /Leg|hips|chest|Chest|Foot|Toes|UpperArm/).gone).toBe(0);
  });

  test("door doorzichtige stof heen blijft de huid staan", async () => {
    const figure = read("HairSample_Female");
    const pixels = new Uint8Array(4 * 4 * 4).fill(255).map((value, i) => (i % 4 === 3 ? 40 : value));
    const lace: Material = { ...cloth, alpha: "mask", image: { mime: "image/png", data: await writePng(4, 4, pixels) } };
    const { triangles } = await hide(figure, [{ surfaces: tight(figure, HAND, 0.002), materials: [lace] }]);
    expect(triangles.size).toBe(0);
  });

  test.each(["HairSample_Male", "Sendagaya_Shibu", "Seed-san"])("%s met de eigen kleding aan: opslaan en weer openen", async (name) => {
    const file = bytes(name);
    const figure = readFigure(file, name);
    const hidden = await hide(figure, [ownClothes(figure)]);
    expect(count(figure, hidden.triangles, /chest|Chest|spine|hips/).gone).toBeGreaterThan(100);
    // Blote handen en alles wat aan het hoofd vastzit blijft staan.
    expect(count(figure, hidden.triangles, HAND).gone).toBe(0);
    expect(count(figure, hidden.triangles, /head|Eye|jaw/).gone).toBe(0);
    for (const number of hidden.triangles.keys()) expect(figure.surfaces[number]!.kind).toBe("body");

    const saved = save(file, figure, figure, { surfaces: [], milliseconds: 0, warnings: [] }, [], hidden);
    const again = readFigure(saved, name);
    const wanted = without(figure.surfaces, hidden);
    expect(again.surfaces.length).toBe(wanted.length);
    // De punten zelf krijgen bij het inlezen andere nummers, dus we vergelijken de plek van elke hoek.
    const corners = ({ indices, positions }: Surface) => Array.from(indices, (i) => positions.subarray(i * 3, i * 3 + 3).join());
    wanted.forEach((s, i) => expect(corners(again.surfaces[i]!)).toEqual(corners(s)));

    // Op de lijsten met driehoeken na is de beschrijving gelijk: uitdrukkingen, botten, haar, stoffen en licentie.
    const before = readGlb(file).json, after = readGlb(saved).json;
    for (const key of ["extensions", "nodes", "skins", "materials", "textures", "images", "scenes"]) expect(after[key]).toEqual(before[key]);
    const shapes = (json: typeof before) => json.meshes.map((m: any) => ({ ...m, primitives: m.primitives.map((p: any) => ({ ...p, indices: 0 })) }));
    expect(shapes(after)).toEqual(shapes(before));
  }, 60_000);
});

test("leest de doorzichtigheid uit een PNG", async () => {
  const pixels = Uint8Array.from({ length: 5 * 3 * 4 }, (_, i) => (i * 37) % 256);
  const mask = await readAlpha(await writePng(5, 3, pixels));
  if (typeof mask === "string") throw new Error(mask);
  expect([mask.width, mask.height]).toEqual([5, 3]);
  expect([...mask.alpha]).toEqual([...pixels].filter((_, i) => i % 4 === 3));
  expect(await readAlpha(new Uint8Array(40))).toBe("unknown");
});
