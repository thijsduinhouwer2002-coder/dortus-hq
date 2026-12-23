import { readFbxModel, type FbxModel } from "../load/fbx";
import { kindOf } from "../load/kind";
import type { Bone, Figure, Material } from "../model";
import { openPackage, text, type Asset } from "./archive";
import { meshId, nestedId, objectId, partId } from "./ids";
import { readMaterial } from "./material";
import { toPicture } from "./picture";
import { listOf, readDocuments, readTree, reference, type Document } from "./unity-yaml";

/** Eén ding dat je uit een pakket kunt aantrekken: een prefab, of een FBX zonder prefab. */
export type Outfit = {
  /** Naam voor het scherm. */
  label: string;
  path: string;
  /** Leest de vormen en stoffen. Bij `on: false` heeft de maker dat deel uit staan. */
  load(): Promise<{ figure: Figure; on: boolean[]; notes: string[] }>;
};

/** Een object in een prefab. `ids` zijn alle namen waaronder een prefab eromheen ernaar kan wijzen. */
type Thing = { ids: Set<string>; name: string; active: boolean; parent?: Thing; skin?: Skin };
type Skin = { ids: Set<string>; model: string; node: number; materials: (string | undefined)[]; enabled: boolean };

const key = (guid: string, id: string) => `${guid}:${id}`;

/** Meer pakketten tegelijk mag: de plaatjes zitten soms apart van de vormen. */
export async function readPackage(...files: Uint8Array[]): Promise<Outfit[]> {
  const assets = new Map((await Promise.all(files.map(openPackage))).flatMap((map) => [...map]));
  const reader = new Reader(assets);
  const ending = (asset: Asset) => asset.path.split(".").pop()!.toLowerCase();
  const bare = (path: string) => path.replace(/\.[^.]+$/, "");
  const all = [...assets.values()].sort((a, b) => bare(a.path).localeCompare(bare(b.path)));
  const models = all.filter((a) => ending(a) === "fbx"), prefabs = all.filter((a) => ending(a) === "prefab");
  const uses = new Map(prefabs.map((p) => [p, reader.modelsIn(p.guid)]));
  const inPrefab = new Set([...uses.values()].flatMap((set) => [...set]));
  const chosen = [...prefabs.filter((p) => uses.get(p)!.size > 0), ...models.filter((m) => !inPrefab.has(m.guid))];
  if (chosen.length === 0) {
    throw new Error(prefabs.length > 0
      ? "The 3D models are not in this Unity package. It may need another package from the same shop."
      : "We found no FBX models in this Unity package.");
  }
  const name = (path: string) => bare(path.split("/").pop()!);
  return chosen.map(({ guid, path }) => ({
    label: chosen.filter((other) => name(other.path) === name(path)).length > 1 ? bare(path.split("/").slice(-2).join("/")) : name(path),
    path, load: () => reader.build(guid, name(path)),
  }));
}

class Reader {
  private readonly models = new Map<string, FbxModel>();
  private readonly materials = new Map<string, Promise<Material>>();

  constructor(private readonly assets: Map<string, Asset>) {}

  /** Welke FBX-bestanden in een prefab zitten, ook via een andere prefab. */
  modelsIn(guid: string, seen = new Set<string>()): Set<string> {
    const asset = this.assets.get(guid);
    if (!asset || seen.has(guid)) return new Set();
    seen.add(guid);
    if (/\.fbx$/i.test(asset.path)) return new Set([guid]);
    if (!/\.prefab$/i.test(asset.path)) return new Set();
    const named = new Set([...text(asset.data).matchAll(/(?:m_Mesh|m_SourcePrefab|m_ParentPrefab): \{fileID: -?\d+,\s*guid: (\w+)/g)].map((m) => m[1]!));
    return new Set([...named].flatMap((other) => [...this.modelsIn(other, seen)]));
  }

  async build(guid: string, name: string): Promise<{ figure: Figure; on: boolean[]; notes: string[] }> {
    const notes = new Set<string>();
    const things = this.things(guid, notes, []);
    const figure: Figure = { name, format: "fbx", bones: [], surfaces: [], materials: [] };
    const on: boolean[] = [];
    const place = new Map<string, number>();
    const boneMaps = new Map<string, number[]>();
    for (const thing of things) {
      const { skin } = thing;
      if (!skin) continue;
      const { figure: source, places } = this.model(skin.model);
      let to = boneMaps.get(skin.model);
      if (!to) boneMaps.set(skin.model, (to = join(figure.bones, source.bones)));
      let visible = skin.enabled;
      for (let up: Thing | undefined = thing; up; up = up.parent) visible &&= up.active;
      for (const [i, { node, slot }] of places.entries()) {
        if (node !== skin.node) continue;
        const from = source.surfaces[i]!;
        const own = source.materials[from.material]!;
        const wanted = skin.materials[slot] ?? this.materialFor(skin.model, own.name);
        const tag = wanted ?? `${skin.model} ${own.name}`;
        let number = place.get(tag);
        if (number === undefined) {
          number = figure.materials.length;
          place.set(tag, number);
          const found = wanted ? await this.material(wanted, notes) : undefined;
          if (!found) notes.add(`We found no colors for "${own.name}".`);
          figure.materials.push(found ?? own);
        }
        const material = figure.materials[number]!;
        // De kleding heet in zo'n pakket vaak naar niets. Wat geen lijf, gezicht of haar is, telt als kleding.
        const guess = [kindOf(own.name, thing.name), kindOf(material.name, thing.name)].find((kind) => kind !== "other");
        figure.surfaces.push({
          ...from, name: places.filter((p) => p.node === node).length > 1 ? `${thing.name} (${material.name})` : thing.name,
          kind: guess ?? "clothes", material: number, joints: from.joints.map((joint) => to[joint]!),
        });
        on.push(visible);
      }
    }
    if (figure.surfaces.length === 0) throw new Error("We found no shapes in this outfit.");
    return { figure, on, notes: [...notes] };
  }

  private model(guid: string): FbxModel {
    let model = this.models.get(guid);
    if (!model) {
      const { data, path } = this.assets.get(guid)!;
      this.models.set(guid, (model = readFbxModel(data, path.split("/").pop()!)));
    }
    return model;
  }

  /** Eerst wat bij de FBX is ingesteld, dan een materiaal met dezelfde naam, zoals Unity zelf zoekt. */
  private materialFor(model: string, name: string): string | undefined {
    const importer = readTree(this.assets.get(model)!.meta).ModelImporter ?? {};
    const set = listOf(importer.externalObjects).find((e) => e.first?.name === name && /Material/.test(e.first?.type ?? ""));
    const guid = reference(set?.second)?.guid;
    if (guid && this.assets.has(guid)) return guid;
    const folder = this.assets.get(model)!.path.split("/");
    const shared = (path: string) => path.split("/").findIndex((part, i) => part !== folder[i]);
    return [...this.assets.values()].filter((a) => a.path.split("/").pop()!.toLowerCase() === `${name}.mat`.toLowerCase())
      .sort((a, b) => shared(b.path) - shared(a.path))[0]?.guid;
  }

  private async material(guid: string, notes: Set<string>): Promise<Material | undefined> {
    const asset = this.assets.get(guid);
    if (!asset) return undefined;
    let made = this.materials.get(guid);
    if (!made) {
      made = readMaterial(text(asset.data), async (picture) => {
        const file = this.assets.get(picture);
        const found = file && (await toPicture(file.data));
        if (!found) notes.add(file ? `We could not read the picture "${file.path.split("/").pop()}".` : "A picture is missing from this Unity package.");
        return found;
      });
      this.materials.set(guid, made);
    }
    return made;
  }

  private things(guid: string, notes: Set<string>, above: string[]): Thing[] {
    const asset = this.assets.get(guid);
    if (!asset) {
      notes.add("Part of this outfit is in another Unity package.");
      return [];
    }
    if (above.includes(guid)) return [];
    return /\.fbx$/i.test(asset.path) ? this.fromModel(guid, asset) : this.fromPrefab(guid, asset, notes, [...above, guid]);
  }

  private fromModel(guid: string, { meta }: Asset): Thing[] {
    const { figure: { bones }, names, places } = this.model(guid);
    const importer = readTree(meta).ModelImporter ?? {};
    // Oudere FBX-bestanden hebben een lijst met namen in plaats van een berekend getal.
    const listed = new Map<string, string[]>();
    const list = (id: string, name: string) => listed.set(name, [...(listed.get(name) ?? []), id]);
    for (const { first, second } of listOf(importer.internalIDToNameTable)) list(String(Object.values(first ?? {})[0]), second);
    for (const [id, name] of Object.entries(importer.fileIDToRecycleName ?? {})) list(id, String(name));

    // Heeft het bestand maar één hoofdonderdeel, dan is dat in Unity zelf het begin.
    const tops = names[0] ? [0] : bones.flatMap((bone, i) => (bone.parent === 0 ? [i] : []));
    const start = tops.length === 1 && importer.meshes?.preserveHierarchy !== "1" ? tops[0]! : 0;
    const paths: string[] = [];
    const things: Thing[] = [];
    bones.forEach((bone, i) => {
      const name = names[i] || bone.name;
      paths[i] = i === start || bone.parent < 0 ? "" : `${paths[bone.parent]}/${name}`;
      const short = paths[i] === "" ? "//RootNode" : name;
      const slots = places.filter((p) => p.node === i);
      const ids = (type: string, own: string) => new Set([own, ...(listed.get(short) ?? []).filter((id) => id.startsWith(type) && id.length === type.length + 5)].map((id) => key(guid, id)));
      const thing: Thing = { ids: new Set([...ids("1", objectId(paths[i]!)), ...ids("4", partId("Transform", paths[i]!))]), name, active: true, parent: things[bone.parent] };
      if (slots.length > 0) {
        const skins = [...ids("137", partId("SkinnedMeshRenderer", paths[i]!)), ...ids("23", partId("MeshRenderer", paths[i]!))];
        thing.skin = { ids: new Set(skins), model: guid, node: i, enabled: true, materials: [] };
      }
      things.push(thing);
    });
    return things;
  }

  private fromPrefab(guid: string, asset: Asset, notes: Set<string>, above: string[]): Thing[] {
    // 1 object, 4 plek, 23 en 137 zichtbare vorm, 33 vorm, 1001 een ander bestand dat erin hangt.
    const documents = readDocuments(text(asset.data), ["1", "4", "23", "33", "137", "1001"]);
    const things: Thing[] = [];
    const byId = new Map<string, Thing>();
    const register = (thing: Thing) => {
      things.push(thing);
      for (const id of [...thing.ids, ...(thing.skin?.ids ?? [])]) byId.set(id, thing);
    };
    const parents: [Thing, string][] = [];

    for (const { type, id, body } of documents) {
      if (type !== "1" || !body.m_Component) continue;
      register({ ids: new Set([key(guid, id)]), name: body.m_Name ?? "", active: body.m_IsActive !== "0" });
    }
    const owner = (body: Document["body"]) => byId.get(key(guid, reference(body.m_GameObject)?.id ?? ""));
    const meshes = new Map<Thing, Document["body"]>();
    for (const { type, id, body } of documents) {
      const thing = owner(body);
      if (!thing) continue;
      if (type === "4") {
        thing.ids.add(key(guid, id));
        byId.set(key(guid, id), thing);
        const father = reference(body.m_Father)?.id;
        if (father) parents.push([thing, key(guid, father)]);
      }
      if (type === "33") meshes.set(thing, body.m_Mesh);
    }
    for (const { type, id, body } of documents) {
      const thing = type === "137" || type === "23" ? owner(body) : undefined;
      const mesh = thing && reference(type === "137" ? body.m_Mesh : meshes.get(thing));
      if (!thing || !mesh?.guid) continue;
      const node = this.nodeOfMesh(mesh.guid, mesh.id, thing.name);
      if (node === undefined) {
        notes.add(`The shape of "${thing.name}" is not in this Unity package.`);
        continue;
      }
      thing.skin = {
        ids: new Set([key(guid, id)]), model: mesh.guid, node, enabled: body.m_Enabled !== "0",
        materials: listOf(body.m_Materials).map((m) => this.known(reference(m)?.guid)),
      };
      byId.set(key(guid, id), thing);
    }

    for (const { type, id, body } of documents) {
      if (type !== "1001") continue;
      const source = reference(body.m_SourcePrefab ?? body.m_ParentPrefab)?.guid;
      if (!source) continue;
      const change = body.m_Modification ?? {};
      const inner = this.things(source, notes, above);
      const inside = new Map(inner.flatMap((thing) => [...thing.ids, ...(thing.skin?.ids ?? [])].map((i) => [i, thing] as const)));
      const target = (value: unknown) => {
        const to = reference(value);
        return to && inside.get(key(to.guid ?? source, to.id));
      };
      for (const m of listOf(change.m_Modifications)) {
        const thing = target(m.target);
        if (!thing) continue;
        const slot = /^m_Materials\.Array\.data\[(\d+)\]$/.exec(m.propertyPath ?? "")?.[1];
        if (slot && thing.skin) thing.skin.materials[Number(slot)] = this.known(reference(m.objectReference)?.guid);
        if (m.propertyPath === "m_IsActive") thing.active = m.value !== "0";
        if (m.propertyPath === "m_Enabled" && thing.skin?.ids.has(key(reference(m.target)!.guid ?? source, reference(m.target)!.id))) thing.skin.enabled = m.value !== "0";
        if (m.propertyPath === "m_Name" && m.value && thing.parent) thing.name = m.value;
      }
      const removed = new Set(listOf(change.m_RemovedGameObjects).map(target));
      for (const gone of listOf(change.m_RemovedComponents ?? body.m_RemovedComponents)) {
        const to = reference(gone);
        const thing = target(gone);
        if (to && thing?.skin?.ids.has(key(to.guid ?? source, to.id))) thing.skin = undefined;
      }
      const under = reference(change.m_TransformParent)?.id;
      for (const thing of inner) {
        let out = false;
        for (let up: Thing | undefined = thing; up; up = up.parent) out ||= removed.has(up);
        if (out) continue;
        // Van buitenaf heeft alles hierin een nieuw nummer, gemaakt van het oude en dat van de prefab eromheen.
        for (const ids of [thing.ids, thing.skin?.ids]) {
          for (const old of [...(ids ?? [])]) if (old.startsWith(`${source}:`)) ids!.add(key(guid, nestedId(id, old.slice(source.length + 1))));
        }
        if (!thing.parent && under) parents.push([thing, key(guid, under)]);
        register(thing);
      }
    }
    for (const [thing, id] of parents) {
      const parent = byId.get(id);
      if (parent !== thing) thing.parent = parent;
    }
    return things;
  }

  private known = (guid?: string) => (guid && this.assets.has(guid) ? guid : undefined);

  private nodeOfMesh(guid: string, id: string, name: string): number | undefined {
    const asset = this.assets.get(guid);
    if (!asset || !/\.fbx$/i.test(asset.path)) return undefined;
    const { names, places } = this.model(guid);
    const nodes = [...new Set(places.map((p) => p.node))];
    const importer = readTree(asset.meta).ModelImporter ?? {};
    const listed = importer.fileIDToRecycleName?.[id] ?? listOf(importer.internalIDToNameTable).find((e) => e.first?.["43"] === id)?.second;
    return nodes.find((n) => meshId(names[n]!) === id) ?? nodes.find((n) => names[n] === listed)
      ?? nodes.find((n) => names[n] === name) ?? (nodes.length === 1 ? nodes[0] : undefined);
  }
}

/** Zet de botten van een tweede bestand bij het eerste. Wat hetzelfde heet, is hetzelfde bot. */
function join(bones: Bone[], more: Bone[]): number[] {
  const known = new Map(bones.map((bone, i) => [bone.name, i]));
  const to: number[] = [];
  for (const bone of more) {
    const same = bones.length > 0 ? known.get(bone.name) : undefined;
    to.push(same ?? bones.push({ ...bone, parent: bone.parent < 0 ? -1 : to[bone.parent]! }) - 1);
  }
  return to;
}
