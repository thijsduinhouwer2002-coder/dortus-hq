import * as THREE from "three";
import { FBXLoader } from "three/addons/loaders/FBXLoader.js";
import type { Bone, Figure, Material, Surface } from "../model";
import { recogniseAll } from "./bones";
import { compact } from "./glb";
import { kindOf } from "./kind";
import { multiply } from "./matrix";

/** Een FBX met erbij waar alles in het bestand zat. Een pakket uit Unity wijst daarnaar. */
export type FbxModel = {
  figure: Figure;
  /** De naam van elk bot zoals hij in het bestand staat. FBXLoader haalt er zelf tekens uit. */
  names: string[];
  /** Per oppervlak het nummer van zijn eigen onderdeel in `figure.bones`, en de hoeveelste stof daarvan het is. */
  places: { node: number; slot: number }[];
};

/** Leest FBX. Dat bestand zegt niet altijd in welke maat het staat, dus de lengte wordt nagekeken. */
export const readFbx = (file: Uint8Array, name: string): Figure => readFbxModel(file, name).figure;

export function readFbxModel(file: Uint8Array, name: string): FbxModel {
  const buffer = file.slice().buffer;
  const root = new FBXLoader().parse(buffer, "");
  root.updateMatrixWorld(true);

  const bones: Bone[] = [];
  const names: string[] = [];
  const places: FbxModel["places"] = [];
  const boneOf = new Map<THREE.Object3D, number>();
  // Botten staan in de bindhouding, want de losse stand in het bestand kan een andere houding zijn.
  const bind = new Map<THREE.Object3D, THREE.Matrix4>();
  root.traverse((node) => {
    if (!(node instanceof THREE.SkinnedMesh)) return;
    node.skeleton.bones.forEach((bone, i) => {
      if (!bone || bind.has(bone)) return;
      bind.set(bone, node.skeleton.boneInverses[i]!.clone().invert());
    });
  });
  const visit = (node: THREE.Object3D, parent: number) => {
    const above = parent >= 0 ? new THREE.Matrix4().fromArray(bones[parent]!.rest) : new THREE.Matrix4();
    const rest = bind.get(node) ?? above.multiply(node.matrix);
    const at = bones.length;
    boneOf.set(node, at);
    names.push(node.userData.originalName ?? node.name);
    bones.push({ name: node.name || `node ${at}`, parent, rest: new Float32Array(rest.elements) });
    for (const child of node.children) visit(child, at);
  };
  visit(root, -1);
  recogniseAll(bones).forEach((human, i) => (bones[i]!.human = human));

  const materials: Material[] = [];
  const materialOf = new Map<THREE.Material, number>();
  const surfaces: Surface[] = [];
  root.traverse((node) => {
    if (!(node instanceof THREE.Mesh)) return;
    const geometry = node.geometry as THREE.BufferGeometry;
    const list = (Array.isArray(node.material) ? node.material : [node.material]) as THREE.Material[];
    const { position, normal, uv, skinIndex, skinWeight } = geometry.attributes;
    if (!position) return;
    const skinned = node instanceof THREE.SkinnedMesh && skinIndex !== undefined;
    const joints = skinned ? node.skeleton.bones.map((bone) => boneOf.get(bone) ?? 0) : [boneOf.get(node)!];
    const matrices = skinned
      ? node.skeleton.boneInverses.map((inverse, i) => multiply(bones[joints[i]!]!.rest, inverse.clone().multiply(node.bindMatrix).elements))
      : [bones[joints[0]!]!.rest];
    const all = geometry.index ? geometry.index.array : Uint32Array.from({ length: position.count }, (_, i) => i);
    const groups = geometry.groups.length > 0 ? geometry.groups : [{ start: 0, count: all.length, materialIndex: 0 }];
    const byMaterial = new Map<number, number[]>();
    for (const { start, count, materialIndex } of groups) {
      const target = byMaterial.get(materialIndex ?? 0) ?? [];
      for (let i = start; i < Math.min(start + count, all.length); i++) target.push(all[i]!);
      byMaterial.set(materialIndex ?? 0, target);
    }
    for (const [slot, indices] of byMaterial) {
      const material = list[slot] ?? list[0]!;
      let number = materialOf.get(material);
      if (number === undefined) {
        number = materials.length;
        materialOf.set(material, number);
        const color = (material as THREE.MeshPhongMaterial).color ?? new THREE.Color(1, 1, 1);
        materials.push({
          name: material.name || "Material", color: [color.r, color.g, color.b, material.opacity],
          alpha: material.transparent ? "blend" : "opaque", doubleSided: true,
        });
      }
      places.push({ node: boneOf.get(node)!, slot });
      surfaces.push({
        name: `${node.name} ${material.name}`.trim(), kind: kindOf(material.name, node.name), material: number,
        ...weld(compact({
          positions: position.array, normals: normal?.array, uvs: uv && Float32Array.from(uv.array, (v, i) => (i % 2 === 1 ? 1 - v : v)), indices,
          joints: skinned ? skinIndex.array : undefined, weights: skinned ? skinWeight?.array : undefined,
        }, matrices, joints)),
      });
    }
  });
  const figure: Figure = { name, format: "fbx", bones, surfaces, materials };
  toMetres(figure);
  faceForward(figure);
  return { figure, names, places };
}

type Points = Omit<Surface, "name" | "kind" | "material">;

/** FBXLoader geeft elke driehoek eigen punten. Precies gelijke punten horen weer één punt te worden. */
function weld(s: Points): Points {
  const place = new Map<string, number>();
  const kept: number[] = [];
  const to = new Uint32Array(s.positions.length / 3);
  for (let i = 0; i < to.length; i++) {
    const key = [...s.positions.subarray(i * 3, i * 3 + 3), ...s.normals.subarray(i * 3, i * 3 + 3), ...s.uvs.subarray(i * 2, i * 2 + 2)].join();
    let at = place.get(key);
    if (at === undefined) {
      at = kept.length;
      place.set(key, at);
      kept.push(i);
    }
    to[i] = at;
  }
  const pick = <T extends Float32Array | Uint16Array>(from: T, width: number, out: T): T => {
    kept.forEach((v, i) => out.set(from.subarray(v * width, v * width + width), i * width));
    return out;
  };
  return {
    positions: pick(s.positions, 3, new Float32Array(kept.length * 3)),
    normals: pick(s.normals, 3, new Float32Array(kept.length * 3)),
    uvs: s.uvs.length > 0 ? pick(s.uvs, 2, new Float32Array(kept.length * 2)) : s.uvs,
    indices: s.indices.map((v) => to[v]!),
    joints: pick(s.joints, 4, new Uint16Array(kept.length * 4)),
    weights: pick(s.weights, 4, new Float32Array(kept.length * 4)),
  };
}

/** Een figuur van 170 lang staat in centimeters. Met botten kijken we naar de hoogte van het hoofd, anders naar de punten. */
function toMetres(figure: Figure): void {
  const head = figure.bones.find((bone) => bone.human === "head");
  const height = head ? head.rest[13]! : Math.max(0, ...figure.surfaces.map((s) => s.positions.reduce((most, v, i) => (i % 3 === 1 ? Math.max(most, Math.abs(v)) : most), 0)));
  const scale = height > 20 ? 0.01 : 1;
  if (scale === 1) return;
  for (const bone of figure.bones) for (const i of [12, 13, 14]) bone.rest[i]! *= scale;
  for (const s of figure.surfaces) for (let i = 0; i < s.positions.length; i++) s.positions[i]! *= scale;
}

/** Zonder schaal in de botten rekent de rest makkelijker. Staat links aan de verkeerde kant, dan kijkt het figuur naar achteren. */
function faceForward(figure: Figure): void {
  const x = (human: string) => figure.bones.find((bone) => bone.human === human)?.rest[12] ?? 0;
  const turned = x("leftUpperArm") < x("rightUpperArm");
  for (const { rest } of figure.bones) {
    for (const c of [0, 4, 8]) {
      const length = Math.hypot(rest[c]!, rest[c + 1]!, rest[c + 2]!) || 1;
      for (let k = 0; k < 3; k++) rest[c + k]! /= length;
    }
    if (turned) for (let i = 0; i < 16; i += 4) flip(rest, i);
  }
  if (!turned) return;
  for (const s of figure.surfaces) for (const list of [s.positions, s.normals]) for (let i = 0; i < list.length; i += 3) flip(list, i);
}

/** Een halve draai om de Y-as. */
function flip(list: Float32Array, at: number): void {
  list[at]! *= -1;
  list[at + 2]! *= -1;
}
