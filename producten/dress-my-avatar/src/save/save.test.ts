import { existsSync, readFileSync } from "node:fs";
import { describe, expect, test } from "vitest";
import { readFigure } from "../load/index";
import type { Figure, Fitted, Surface, Toon } from "../model";
import { detach } from "./detach";
import { readGlb, writeGlb } from "./glb";
import { permissionWarnings, save } from "./index";

const folder = new URL("../../modellen/bestanden/", import.meta.url).pathname;
const read = (file: string) => new Uint8Array(readFileSync(folder + file));

/** Kleding zonder passen: zelfde plek, aan het bot met dezelfde menselijke naam, of anders het dichtstbijzijnde bot erboven. */
function putOn(avatar: Figure, garment: Figure): Fitted {
  const to = garment.bones.map((bone) => {
    for (let b = bone; ; b = garment.bones[b.parent]!) {
      const at = b.human ? avatar.bones.findIndex((x) => x.human === b.human) : -1;
      if (at >= 0) return at;
      if (b.parent < 0) return avatar.bones.findIndex((x) => x.human === "hips");
    }
  });
  const surfaces = garment.surfaces
    .filter((s) => s.kind === "clothes")
    .map((s) => ({ ...s, joints: s.joints.map((j) => to[j]!) }));
  return { surfaces, milliseconds: 0, warnings: [] };
}

const far = (a: ArrayLike<number>, b: ArrayLike<number>) => {
  let most = a.length === b.length ? 0 : Infinity;
  for (let i = 0; i < a.length; i++) most = Math.max(most, Math.abs(a[i]! - b[i]!));
  return most;
};

/** Grootste verschil in hoe hard een bot aan een punt trekt. In `b` mag elk bot maar een keer per punt voorkomen. */
function pull(a: Figure, s: Surface, b: Figure, t: Surface): number {
  let most = 0;
  for (let i = 0; i < s.weights.length; i += 4) {
    const left = new Map<number, number>();
    const seen = new Set<number>();
    for (let k = i; k < i + 4; k++) {
      const from = a.bones[s.joints[k]!]!.node!;
      if (s.weights[k]! > 0) left.set(from, (left.get(from) ?? 0) + s.weights[k]!);
    }
    for (let k = i; k < i + 4; k++) {
      if (!(t.weights[k]! > 0)) continue;
      const to = b.bones[t.joints[k]!]!.node!;
      if (seen.has(to)) return Infinity;
      seen.add(to);
      left.set(to, (left.get(to) ?? 0) - t.weights[k]!);
    }
    for (const rest of left.values()) most = Math.max(most, Math.abs(rest));
  }
  return most;
}

/** Draait alleen als `node modellen/haal.mjs` gedaan is. */
describe.skipIf(!existsSync(folder))("opslaan met echte figuren", () => {
  // Seed-san is de enige VRM 1 in de set, dus die is hier ook een keer de drager.
  const avatars = ["fem_vroid", "masc_vroid", "HairSample_Female", "Seed-san"];
  const outfits = ["Sendagaya_Shibu", "Sakurada_Fumiriya", "Victoria_Rubin", "HairSample_Male", "Seed-san"];

  test.each(avatars.flatMap((a) => outfits.map((o) => [a, o] as const)))("%s met kleding van %s", (a, o) => {
    const file = read(`${a}.vrm`);
    const avatar = readFigure(file, a);
    const garment = readFigure(read(`${o}.vrm`), o);
    const fitted = putOn(avatar, garment);
    const saved = save(file, avatar, garment, fitted);

    // Alles wat er was staat er nog, op dezelfde plek: gezicht, haar, stoffen, licentie en de gegevens zelf.
    const before = readGlb(file);
    const after = readGlb(saved);
    const length = before.json.buffers[0].byteLength;
    expect(Buffer.compare(after.bin.subarray(0, length), before.bin.subarray(0, length))).toBe(0);
    const cut = structuredClone(after.json);
    for (const key of ["accessors", "bufferViews", "images", "materials", "meshes", "nodes", "samplers", "skins", "textures"]) {
      cut[key].length = before.json[key].length;
    }
    cut.scenes[cut.scene ?? 0].nodes.pop();
    cut.buffers[0].byteLength = length;
    if (cut.extensions.VRM) cut.extensions.VRM.materialProperties.length = before.json.materials.length;
    for (const json of [cut, before.json]) json.extensionsUsed = json.extensionsUsed.filter((e: string) => !/unlit|mtoon/.test(e));
    expect(cut).toEqual(before.json);
    if (after.json.extensions.VRM) expect(after.json.extensions.VRM.materialProperties.length).toBe(after.json.materials.length);

    // De kleding komt er weer uit zoals ze erin ging, op dezelfde plek en aan dezelfde botten.
    const again = readFigure(saved, a);
    expect(again.surfaces.length).toBe(avatar.surfaces.length + fitted.surfaces.length);
    fitted.surfaces.forEach((s, i) => {
      const t = again.surfaces[avatar.surfaces.length + i]!;
      expect(far(t.positions, s.positions)).toBeLessThan(1e-5);
      expect(far(t.normals, s.normals)).toBeLessThan(1e-4);
      expect(far(t.uvs, s.uvs)).toBe(0);
      expect(far(t.indices, s.indices)).toBe(0);
      expect(pull(avatar, s, again, t)).toBeLessThan(1e-6);
      const cloth = garment.materials[s.material]!;
      const back = again.materials[t.material]!;
      expect({ ...back, image: undefined, toon: undefined }).toEqual({ ...cloth, image: undefined, toon: undefined });
      // Stof zonder tekenfilmschaduw krijgt onze eigen, met een schaduwkant van 60 procent.
      const plain = { shade: cloth.color.slice(0, 3).map((c) => c * 0.6), shadeImage: cloth.image, shift: -0.05, toony: 0.9 } as Toon;
      const [was, is] = [cloth.toon ?? plain, back.toon!];
      const flat = (toon: typeof was) => [...toon.shade, toon.shift, toon.toony, ...(toon.outline ? [toon.outline.width, ...toon.outline.color] : [])];
      expect(far(flat(is), flat(was))).toBeLessThan(1e-5);
      expect(Buffer.compare(is.shadeImage?.data ?? new Uint8Array(), was.shadeImage?.data ?? new Uint8Array())).toBe(0);
      expect(Buffer.compare(back.image?.data ?? new Uint8Array(), cloth.image?.data ?? new Uint8Array())).toBe(0);
    });
  });

  test.each(["HairSample_Female", "Seed-san"])("%s zonder de eigen kleding", (a) => {
    const file = read(`${a}.vrm`);
    const avatar = readFigure(file, a);
    const own = avatar.surfaces.flatMap((s, i) => (s.kind === "clothes" ? [i] : []));
    expect(own.length).toBeGreaterThan(0);
    const fitted = putOn(avatar, readFigure(read("Sakurada_Fumiriya.vrm"), "o"));
    const saved = save(file, avatar, avatar, { ...fitted, surfaces: fitted.surfaces.map((s) => ({ ...s, material: 0 })) }, own);
    const kept = avatar.surfaces.filter((_, i) => !own.includes(i));
    const again = readFigure(saved, a);
    expect(again.surfaces.length).toBe(kept.length + fitted.surfaces.length);
    kept.forEach((s, i) => expect({ ...again.surfaces[i]!, name: "" }).toEqual({ ...s, name: "" }));
    // Niets wijst nog naar een vorm die niet meer getoond wordt, en elke vorm heeft minstens een deel.
    const { json } = readGlb(saved);
    const shown = new Set(json.nodes.map((n: { mesh?: number }) => n.mesh));
    for (const g of json.extensions.VRM?.blendShapeMaster.blendShapeGroups ?? []) for (const b of g.binds ?? []) expect(shown).toContain(b.mesh);
    expect(json.meshes.every((m: { primitives: unknown[] }) => m.primitives.length > 0)).toBe(true);
    expect(() => save(file, avatar, avatar, fitted, [999])).toThrow();
  });

  test("weigert een bestand dat niet bij het figuur hoort", () => {
    const avatar = readFigure(read("fem_vroid.vrm"), "fem");
    expect(() => save(read("masc_vroid.vrm"), avatar, avatar, putOn(avatar, readFigure(read("Seed-san.vrm"), "s")))).toThrow();
  });

  test("zegt wat de maker heeft vastgelegd", () => {
    expect(permissionWarnings(read("HairSample_Male.vrm"), "it")).toEqual([]);
    expect(permissionWarnings(read("Seed-san.vrm"), "it")).toEqual(["Please credit the maker of it: VirtualCast, Inc."]);
  });
});

describe("loskoppelen", () => {
  const bind = { node: 1, index: 0, weight: 1 };
  const json = () => ({
    nodes: [{ mesh: 0 }, { mesh: 1, skin: 0, children: [2] }, {}],
    meshes: [{ primitives: [{ attributes: { POSITION: 0 }, material: 0 }] }, { primitives: [{ attributes: { POSITION: 0 }, material: 0 }] }],
    extensions: {
      VRMC_vrm: {
        expressions: { preset: { happy: { morphTargetBinds: [{ ...bind, node: 0 }, bind] } } },
        firstPerson: { meshAnnotations: [{ node: 1, type: "both" }] },
      },
      VRMC_springBone: { springs: [{ joints: [{ node: 2 }] }] },
    },
  });
  const figure = { bones: [0, 1, 2].map((node) => ({ node })), surfaces: [{ material: 0 }, { material: 0 }] } as unknown as Figure;
  test("uitdrukkingen verliezen alleen de verwijzing naar het weggelaten deel, zwaaiende botten blijven", () => {
    const file = json();
    detach(file, figure, new Set([1]));
    expect(file.nodes).toEqual([{ mesh: 0 }, { children: [2] }, {}]);
    expect(file.extensions.VRMC_vrm.expressions.preset.happy.morphTargetBinds).toEqual([{ ...bind, node: 0 }]);
    expect(file.extensions.VRMC_vrm.firstPerson.meshAnnotations).toEqual([]);
    expect(file.extensions.VRMC_springBone).toEqual(json().extensions.VRMC_springBone);
  });
});

describe("toestemming", () => {
  const vrm = (extensions: object) => writeGlb({ json: { asset: { version: "2.0" }, extensions }, bin: new Uint8Array(), rest: [] });
  test("VRM 1 waarin aanpassen verboden is, of waarin niets staat", () => {
    const meta = { avatarPermission: "everyone", creditNotation: "unnecessary" };
    expect(permissionWarnings(vrm({ VRMC_vrm: { meta: { ...meta, modification: "prohibited" } } }), "it")).toHaveLength(1);
    expect(permissionWarnings(vrm({ VRMC_vrm: { meta } }), "it")).toHaveLength(1);
  });
  test("VRM 0 met een licentie zonder aanpassen", () => {
    expect(permissionWarnings(vrm({ VRM: { meta: { licenseName: "CC_BY_ND" } } }), "it")[0]).toMatch(/changed version/);
  });
});
