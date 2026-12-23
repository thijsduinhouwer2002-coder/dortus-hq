import type { Figure } from "../model";
import type { Json } from "./glb";

/**
 * Koppelt onderdelen los van het figuur, zodat geen programma ze nog toont. Alle nummers in het bestand blijven gelijk,
 * dus botten, zwaaiend haar en stoffen merken er niets van. De losse gegevens blijven wel in het bestand zitten.
 */
export function detach(json: Json, avatar: Figure, surfaces: Set<number>): void {
  const parts = partsInFile(json, avatar);
  const drop = new Map<number, Set<Json>>();
  for (const index of surfaces) {
    const part = parts[index];
    if (!part) throw new Error(`Part ${index} of the avatar does not exist.`);
    drop.set(part.node, (drop.get(part.node) ?? new Set()).add(part.primitive));
  }

  const gone = new Set<number>();
  for (const [index, primitives] of drop) {
    const node = json.nodes[index];
    const mesh = json.meshes[node.mesh];
    const keep = mesh.primitives.filter((primitive: Json) => !primitives.has(primitive));
    if (!keep.length) {
      // Een vorm zonder delen mag niet in het bestand staan, dus dan toont dit punt gewoon geen vorm meer.
      delete node.mesh;
      delete node.skin;
      delete node.weights;
      gone.add(index);
    } else if (json.nodes.some((other: Json, i: number) => i !== index && other.mesh === node.mesh)) {
      node.mesh = json.meshes.push({ ...mesh, primitives: keep }) - 1;
    } else {
      mesh.primitives = keep;
    }
  }
  if (gone.size) forget(json, gone);
}

/** Zelfde volgorde als het inlezen: per punt in het bestand, en daarbinnen per deel van de vorm. */
function partsInFile(json: Json, avatar: Figure): { node: number; primitive: Json }[] {
  const shown = new Set(avatar.bones.map((bone) => bone.node));
  const parts = (json.nodes as Json[]).flatMap((node, index) =>
    node.mesh === undefined || !shown.has(index)
      ? []
      : (json.meshes[node.mesh].primitives as Json[])
          .filter((p) => (p.mode ?? 4) === 4 && p.attributes.POSITION !== undefined)
          .map((primitive) => ({ node: index, primitive })),
  );
  const plain = json.materials?.length ?? 0;
  const same = parts.length === avatar.surfaces.length && parts.every(({ primitive }, i) => (primitive.material ?? plain) === avatar.surfaces[i].material);
  if (!same) throw new Error("This file does not belong to this avatar.");
  return parts;
}

/** Haalt verwijzingen weg naar vormen die niemand meer toont. Sommige programma's lopen daar anders op vast. */
function forget(json: Json, gone: Set<number>): void {
  const shown = new Set((json.nodes as Json[]).map((node) => node.mesh));

  const v1 = json.extensions?.VRMC_vrm;
  for (const group of [v1?.expressions?.preset, v1?.expressions?.custom]) {
    for (const expression of Object.values<Json>(group ?? {})) {
      if (expression.morphTargetBinds) expression.morphTargetBinds = expression.morphTargetBinds.filter((bind: Json) => !gone.has(bind.node));
    }
  }
  if (v1?.firstPerson?.meshAnnotations) {
    v1.firstPerson.meshAnnotations = v1.firstPerson.meshAnnotations.filter((note: Json) => !gone.has(note.node));
  }

  const v0 = json.extensions?.VRM;
  for (const group of v0?.blendShapeMaster?.blendShapeGroups ?? []) {
    if (group.binds) group.binds = group.binds.filter((bind: Json) => shown.has(bind.mesh));
  }
  if (v0?.firstPerson?.meshAnnotations) {
    v0.firstPerson.meshAnnotations = v0.firstPerson.meshAnnotations.filter((note: Json) => shown.has(note.mesh));
  }
}
