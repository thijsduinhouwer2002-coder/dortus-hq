import { Matrix3, Matrix4, Quaternion, Vector3 } from "three";
import type { Bone, Save, Surface } from "../model";
import { detach, trim } from "./detach";
import { Appender, readGlb, type Json } from "./glb";
import { addMaterial } from "./material";

/** Hoeveel meter een bot mag afwijken voordat we zeggen dat figuur en bestand niet bij elkaar horen. */
const TOLERANCE = 0.001;

const VERTICES = 34962;
const INDICES = 34963;

/**
 * Zet de aangetrokken kleding als extra onderdeel achter in het oorspronkelijke VRM-bestand.
 * Er wordt achteraan toegevoegd en nooit iets verschoven. Wat weg moet wordt losgekoppeld, niet uitgeknipt. Daardoor blijven gezicht, haar, stoffen
 * en licentie precies zoals ze waren.
 */
export const save: Save = (avatarFile, avatar, garment, fitted, leaveOut = [], hidden) => {
  const glb = readGlb(avatarFile);
  const { json } = glb;
  const version = json.extensions?.VRMC_vrm ? 1 : json.extensions?.VRM ? 0 : undefined;
  if (version === undefined) throw new Error("This avatar is not a VRM file, so it can't be saved as one.");

  const surfaces = fitted.surfaces.filter((surface) => surface.indices.length > 0);
  // Zonder nieuwe kleding kan ook: dan gaat er alleen iets weg.
  if (!surfaces.length && !leaveOut.length && !hidden?.triangles.size) throw new Error("There are no clothes to save.");

  const nodes = nodeOfEachBone(avatar.bones, json);
  const world = worldMatrices(json);
  const toFile = placement(avatar.bones, nodes, world).invert();
  const turn = new Matrix3().getNormalMatrix(toFile);

  const out = new Appender(glb);
  const write = (list: Uint32Array) => out.accessor(shortest(list), "SCALAR", INDICES);
  const empty = hidden ? trim(json, avatar, hidden.triangles, (index) => out.integers(index), write) : [];
  if (leaveOut.length || empty.length) detach(json, avatar, new Set([...leaveOut, ...empty]));
  if (!surfaces.length) return out.finish();

  // Alleen de botten die de kleding echt gebruikt, in vaste volgorde.
  const used = new Set<number>();
  for (const { joints, weights } of surfaces) joints.forEach((joint, i) => weights[i] > 0 && used.add(joint));
  const bones = [...used].sort((a, b) => a - b);
  const slot = new Map(bones.map((bone, i) => [bone, i]));
  const inverse = new Float32Array(bones.length * 16);
  bones.forEach((bone, i) => {
    if (nodes[bone] === undefined) throw new Error(`The clothes use a bone that is not in the avatar file: ${avatar.bones[bone]?.name ?? bone}.`);
    inverse.set(world[nodes[bone]].clone().invert().elements, i * 16);
  });

  const materials = new Map<number, number>();
  const materialOf = (index: number) => {
    let found = materials.get(index);
    if (found === undefined) {
      const material = garment.materials[index];
      if (!material) throw new Error(`Material ${index} of the clothes is missing.`);
      found = addMaterial(json, out, material, material.name, version);
      materials.set(index, found);
    }
    return found;
  };

  const primitives = surfaces.map((surface) => {
    check(surface);
    const { joints, weights } = skinning(surface, slot);
    const attributes: Json = {
      POSITION: out.accessor(move(surface.positions, (v) => v.applyMatrix4(toFile)), "VEC3", VERTICES, true),
      NORMAL: out.accessor(move(surface.normals, (v) => v.applyMatrix3(turn).normalize(), true), "VEC3", VERTICES),
      ...(surface.uvs.length && { TEXCOORD_0: out.accessor(new Float32Array(surface.uvs), "VEC2", VERTICES) }),
      JOINTS_0: out.accessor(joints, "VEC4", VERTICES),
      WEIGHTS_0: out.accessor(weights, "VEC4", VERTICES),
    };
    return { attributes, indices: write(surface.indices), material: materialOf(surface.material), mode: 4 };
  });

  const name = garment.name || "Clothes";
  const mesh = out.push("meshes", { name, primitives });
  const skin = out.push("skins", {
    name,
    joints: bones.map((bone) => nodes[bone]),
    inverseBindMatrices: out.accessor(inverse, "MAT4"),
  });
  const node = out.push("nodes", { name, mesh, skin });
  const scene = json.scenes?.[json.scene ?? 0];
  if (!scene) throw new Error("There is no avatar in this file.");
  (scene.nodes ??= []).push(node);

  return out.finish();
};

function nodeOfEachBone(bones: Bone[], json: Json): (number | undefined)[] {
  const byName = new Map<string, number | null>();
  (json.nodes as Json[]).forEach(({ name }, i) => name !== undefined && byName.set(name, byName.has(name) ? null : i));
  // Een naam die twee keer voorkomt telt niet: liever stoppen dan kleding aan het verkeerde bot hangen.
  return bones.map((bone) => bone.node ?? byName.get(bone.name) ?? undefined);
}

function worldMatrices(json: Json): Matrix4[] {
  const list: Json[] = json.nodes ?? [];
  const parent = new Map<number, number>();
  list.forEach((node, i) => node.children?.forEach((child: number) => parent.set(child, i)));
  const done: Matrix4[] = [];
  const get = (i: number): Matrix4 => {
    if (done[i]) return done[i];
    const { matrix, translation = [0, 0, 0], rotation = [0, 0, 0, 1], scale = [1, 1, 1] } = list[i];
    const own = matrix
      ? new Matrix4().fromArray(matrix)
      : new Matrix4().compose(new Vector3(...translation), new Quaternion(...rotation), new Vector3(...scale));
    const above = parent.get(i);
    return (done[i] = above === undefined ? own : own.premultiply(get(above)));
  };
  list.forEach((_, i) => get(i));
  return done;
}

/** Hoe het inlezen het figuur heeft neergezet: van de plek in het bestand naar de plek in `Figure`. */
function placement(bones: Bone[], nodes: (number | undefined)[], world: Matrix4[]): Matrix4 {
  const known = bones.flatMap((bone, i) => (nodes[i] === undefined ? [] : [{ bone, file: world[nodes[i]] }]));
  const first = known.find(({ bone }) => bone.human === "hips") ?? known[0];
  if (!first) throw new Error("This file does not belong to this avatar.");
  const found = new Matrix4().fromArray(first.bone.rest).multiply(first.file.clone().invert());
  const here = new Vector3();
  const there = new Vector3();
  for (const { bone, file } of known) {
    here.setFromMatrixPosition(new Matrix4().fromArray(bone.rest));
    there.setFromMatrixPosition(file).applyMatrix4(found);
    if (!(here.distanceTo(there) < TOLERANCE)) throw new Error(`This file does not belong to this avatar: bone "${bone.name}" is in another place.`);
  }
  return found;
}

/** Korte getallen als het kan. 65535 zelf mag niet voorkomen in korte lijsten. */
const shortest = (list: Uint32Array) => (list.every((i) => i < 65535) ? new Uint16Array(list) : new Uint32Array(list));

function check({ name, positions, normals, uvs, indices, joints, weights }: Surface) {
  const count = positions.length / 3;
  const fits =
    normals.length === count * 3 &&
    (uvs.length === 0 || uvs.length === count * 2) &&
    joints.length === count * 4 &&
    weights.length === count * 4 &&
    indices.length % 3 === 0 &&
    indices.every((i) => i < count) &&
    positions.every(Number.isFinite);
  if (!fits) throw new Error(`Clothing part "${name}" is damaged.`);
}

function move(list: Float32Array, change: (v: Vector3) => Vector3, direction = false): Float32Array {
  const out = new Float32Array(list.length);
  const v = new Vector3();
  for (let i = 0; i < list.length; i += 3) {
    change(v.fromArray(list, i));
    // Een richting zonder lengte is niet toegestaan in het bestand.
    if (direction && !(v.lengthSq() > 0.5)) v.set(0, 1, 0);
    v.toArray(out, i);
  }
  return out;
}

/** Nummers omzetten naar de korte bottenlijst. Elk bot hooguit een keer per punt, en de gewichten samen 1: dat eist glTF. */
function skinning({ name, joints, weights }: Surface, slot: Map<number, number>) {
  const outJoints = new Uint16Array(joints.length);
  const outWeights = new Float32Array(weights.length);
  for (let i = 0; i < weights.length; i += 4) {
    let sum = 0;
    let filled = i;
    for (let k = i; k < i + 4; k++) {
      if (!(weights[k] > 0)) continue;
      const joint = slot.get(joints[k])!;
      let at = i;
      while (at < filled && outJoints[at] !== joint) at++;
      if (at === filled) outJoints[filled++] = joint;
      outWeights[at] += weights[k];
      sum += weights[k];
    }
    if (!(sum > 0) || !Number.isFinite(sum)) throw new Error(`A point of "${name}" is not attached to any bone.`);
    for (let k = i; k < filled; k++) outWeights[k] /= sum;
  }
  return { joints: outJoints, weights: outWeights };
}

export { permissionWarnings } from "./permission";
