import type { Bone, Figure, Material, Picture, Surface, Toon } from "../model";
import { recogniseAll } from "./bones";
import { kindOf } from "./kind";
import { compose, identity, movePoint, multiply, turnPoint, type Matrix } from "./matrix";

/* eslint-disable @typescript-eslint/no-explicit-any */
type Json = any;

const SIZE: Record<string, number> = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4, MAT4: 16 };
const READ: Record<number, [bytes: number, read: (v: DataView, at: number) => number, whole: number]> = {
  5120: [1, (v, at) => v.getInt8(at), 127],
  5121: [1, (v, at) => v.getUint8(at), 255],
  5122: [2, (v, at) => v.getInt16(at, true), 32767],
  5123: [2, (v, at) => v.getUint16(at, true), 65535],
  5125: [4, (v, at) => v.getUint32(at, true), 1],
  5126: [4, (v, at) => v.getFloat32(at, true), 1],
};

export function splitGlb(file: Uint8Array): { json: Json; bin: Uint8Array } {
  const view = new DataView(file.buffer, file.byteOffset, file.byteLength);
  if (file.byteLength < 20 || view.getUint32(0, true) !== 0x46546c67) throw new Error("This is not a GLB or VRM file.");
  let json: Json, bin = new Uint8Array();
  for (let at = 12; at + 8 <= file.byteLength; ) {
    const length = view.getUint32(at, true), type = view.getUint32(at + 4, true);
    const data = file.subarray(at + 8, at + 8 + length);
    if (type === 0x4e4f534a) json = JSON.parse(new TextDecoder().decode(data));
    else if (type === 0x004e4942) bin = new Uint8Array(data);
    at += 8 + length;
  }
  if (!json) throw new Error("This file is damaged.");
  return { json, bin };
}

/** Leest VRM 0, VRM 1 en gewone GLB. Alles komt in meters te staan, kijkend naar +Z. */
export function readGlb(file: Uint8Array, name: string): Figure {
  const { json, bin } = splitGlb(file);
  if (json.extensionsRequired?.some((e: string) => /draco|meshopt/i.test(e))) {
    throw new Error("This file is compressed in a way this page can't read yet.");
  }
  const view = new DataView(bin.buffer, bin.byteOffset, bin.byteLength);

  const accessor = (index: number): Float32Array | Uint32Array => {
    const a = json.accessors[index];
    const width = SIZE[a.type]!, [bytes, read, whole] = READ[a.componentType]!;
    const out = a.componentType === 5126 || a.normalized ? new Float32Array(a.count * width) : new Uint32Array(a.count * width);
    const scale = a.normalized ? 1 / whole : 1;
    if (a.bufferView !== undefined) {
      const b = json.bufferViews[a.bufferView];
      const start = (b.byteOffset ?? 0) + (a.byteOffset ?? 0), stride = b.byteStride ?? bytes * width;
      for (let i = 0; i < a.count; i++) for (let k = 0; k < width; k++) out[i * width + k] = read(view, start + i * stride + k * bytes) * scale;
    }
    if (a.sparse) {
      const { indices, values, count } = a.sparse;
      const at = json.bufferViews[indices.bufferView], from = json.bufferViews[values.bufferView];
      const [ib, ir] = READ[indices.componentType]!;
      for (let i = 0; i < count; i++) {
        const target = ir(view, (at.byteOffset ?? 0) + (indices.byteOffset ?? 0) + i * ib);
        for (let k = 0; k < width; k++) out[target * width + k] = read(view, (from.byteOffset ?? 0) + (values.byteOffset ?? 0) + (i * width + k) * bytes) * scale;
      }
    }
    return out;
  };

  const vrm0 = json.extensions?.VRM, vrm1 = json.extensions?.VRMC_vrm;
  const nodes: Json[] = json.nodes ?? [];
  // VRM 0 kijkt naar -Z, de rest naar +Z.
  const world: Matrix = vrm0 ? new Float32Array([-1, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1]) : identity();

  const bones: Bone[] = [];
  const boneOf = new Map<number, number>();
  const visit = (node: number, parent: number, above: Matrix) => {
    const n = nodes[node];
    const local = n.matrix ? new Float32Array(n.matrix) : compose(n.translation ?? [0, 0, 0], n.rotation ?? [0, 0, 0, 1], n.scale ?? [1, 1, 1]);
    const rest = multiply(above, local);
    boneOf.set(node, bones.length);
    const at = bones.length;
    bones.push({ name: n.name ?? `node ${node}`, parent, rest, node });
    for (const child of n.children ?? []) visit(child, at, rest);
  };
  const children = new Set(nodes.flatMap((n) => n.children ?? []));
  const roots: number[] = json.scenes?.[json.scene ?? 0]?.nodes ?? nodes.map((_, i) => i).filter((i) => !children.has(i));
  for (const root of roots) visit(root, -1, world);

  if (vrm0 || vrm1) {
    const pairs: [string, number][] = vrm0
      ? (vrm0.humanoid?.humanBones ?? []).map((b: Json) => [b.bone, b.node])
      : Object.entries(vrm1.humanoid?.humanBones ?? {}).map(([bone, b]) => [bone, (b as Json).node]);
    for (const [bone, node] of pairs) {
      const at = boneOf.get(node);
      if (at !== undefined) bones[at]!.human = vrm0 ? newThumb(bone) : bone;
    }
  } else {
    recogniseAll(bones).forEach((human, i) => (bones[i]!.human = human));
  }

  const materials = (json.materials ?? []).map((m: Json, i: number) => readMaterial(json, bin, m, vrm0?.materialProperties?.[i])) as Material[];
  const plain = materials.length;

  const surfaces: Surface[] = [];
  nodes.forEach((node, index) => {
    if (node.mesh === undefined || !boneOf.has(index)) return;
    const mesh = json.meshes[node.mesh];
    const own = boneOf.get(index)!;
    const skin = node.skin === undefined ? undefined : json.skins[node.skin];
    const joints: number[] = skin ? skin.joints.map((j: number) => boneOf.get(j) ?? own) : [own];
    const inverse = skin?.inverseBindMatrices === undefined ? undefined : accessor(skin.inverseBindMatrices);
    const matrices = joints.map((joint, i) =>
      skin && inverse ? multiply(bones[joint]!.rest, inverse.subarray(i * 16, i * 16 + 16)) : bones[joint]!.rest,
    );
    for (const primitive of mesh.primitives) {
      if ((primitive.mode ?? 4) !== 4 || primitive.attributes.POSITION === undefined) continue;
      const { POSITION, NORMAL, TEXCOORD_0, JOINTS_0, WEIGHTS_0 } = primitive.attributes;
      const p = accessor(POSITION);
      const surface = compact({
        positions: p,
        normals: NORMAL === undefined ? undefined : accessor(NORMAL),
        uvs: TEXCOORD_0 === undefined ? undefined : accessor(TEXCOORD_0),
        indices: primitive.indices === undefined ? Uint32Array.from({ length: p.length / 3 }, (_, i) => i) : accessor(primitive.indices),
        joints: skin && JOINTS_0 !== undefined ? accessor(JOINTS_0) : undefined,
        weights: skin && WEIGHTS_0 !== undefined ? accessor(WEIGHTS_0) : undefined,
      }, matrices, joints);
      const material = primitive.material ?? plain;
      if (material === plain && materials.length === plain) {
        materials.push({ name: "Plain", color: [0.8, 0.8, 0.8, 1], alpha: "opaque", doubleSided: true });
      }
      const label = mesh.name ?? node.name ?? "";
      surfaces.push({ name: `${label} ${materials[material]!.name}`.trim(), kind: kindOf(materials[material]!.name, label), material, ...surface });
    }
  });
  return { name, format: vrm1 ? "vrm1" : vrm0 ? "vrm0" : "glb", bones, surfaces, materials };
}

/** In VRM 1 schoven de namen van de duim een plek op. */
function newThumb(bone: string): string {
  return bone.replace(/ThumbProximal$/, "ThumbMetacarpal").replace(/ThumbIntermediate$/, "ThumbProximal");
}

type Raw = {
  positions: ArrayLike<number>; normals?: ArrayLike<number>; uvs?: ArrayLike<number>;
  indices: ArrayLike<number>; joints?: ArrayLike<number>; weights?: ArrayLike<number>;
};

/** Zet punten in de wereld en houdt alleen de punten over die in een driehoek zitten. */
export function compact(raw: Raw, matrices: ArrayLike<number>[], bones: number[]): Omit<Surface, "name" | "kind" | "material"> {
  const { positions: p, normals: n, uvs, indices, joints, weights } = raw;
  const place = new Map<number, number>();
  const kept: number[] = [];
  const triangles: number[] = [];
  for (let i = 0; i + 2 < indices.length; i += 3) {
    const [a, b, c] = [indices[i]!, indices[i + 1]!, indices[i + 2]!];
    if (a === b || b === c || a === c) continue;
    for (const v of [a, b, c]) {
      let at = place.get(v);
      if (at === undefined) {
        at = kept.length;
        place.set(v, at);
        kept.push(v);
      }
      triangles.push(at);
    }
  }
  const out = {
    positions: new Float32Array(kept.length * 3), normals: new Float32Array(kept.length * 3),
    uvs: new Float32Array(uvs ? kept.length * 2 : 0), indices: new Uint32Array(triangles),
    joints: new Uint16Array(kept.length * 4), weights: new Float32Array(kept.length * 4),
  };
  kept.forEach((v, i) => {
    let total = 0;
    if (joints && weights) for (let k = 0; k < 4; k++) total += weights[v * 4 + k]!;
    for (let k = 0; k < 4; k++) {
      const weight = total > 0 ? weights![v * 4 + k]! / total : k === 0 ? 1 : 0;
      if (weight === 0) continue;
      const joint = total > 0 ? joints![v * 4 + k]! : 0;
      out.joints[i * 4 + k] = bones[joint]!;
      out.weights[i * 4 + k] = weight;
      const m = matrices[joint]!;
      const at = movePoint(m, p[v * 3]!, p[v * 3 + 1]!, p[v * 3 + 2]!);
      const up = n ? turnPoint(m, n[v * 3]!, n[v * 3 + 1]!, n[v * 3 + 2]!) : [0, 0, 0];
      for (let a = 0; a < 3; a++) {
        out.positions[i * 3 + a]! += at[a]! * weight;
        out.normals[i * 3 + a]! += up[a]! * weight;
      }
    }
    if (uvs) out.uvs.set([uvs[v * 2]!, uvs[v * 2 + 1]!], i * 2);
  });
  finishNormals(out.positions, out.normals, out.indices, !n);
  return out;
}

function finishNormals(p: Float32Array, n: Float32Array, indices: Uint32Array, missing: boolean): void {
  if (missing) {
    for (let i = 0; i < indices.length; i += 3) {
      const [a, b, c] = [indices[i]! * 3, indices[i + 1]! * 3, indices[i + 2]! * 3] as [number, number, number];
      const ux = p[b]! - p[a]!, uy = p[b + 1]! - p[a + 1]!, uz = p[b + 2]! - p[a + 2]!;
      const vx = p[c]! - p[a]!, vy = p[c + 1]! - p[a + 1]!, vz = p[c + 2]! - p[a + 2]!;
      for (const at of [a, b, c]) {
        n[at]! += uy * vz - uz * vy;
        n[at + 1]! += uz * vx - ux * vz;
        n[at + 2]! += ux * vy - uy * vx;
      }
    }
  }
  for (let i = 0; i < n.length; i += 3) {
    const length = Math.hypot(n[i]!, n[i + 1]!, n[i + 2]!) || 1;
    for (let k = 0; k < 3; k++) n[i + k]! /= length;
  }
}

function readMaterial(json: Json, bin: Uint8Array, m: Json, old?: Json): Material {
  const pbr = m.pbrMetallicRoughness ?? {};
  return {
    name: m.name ?? "Material",
    color: pbr.baseColorFactor ?? [1, 1, 1, 1],
    image: readPicture(json, bin, pbr.baseColorTexture?.index),
    alpha: m.alphaMode === "BLEND" ? "blend" : m.alphaMode === "MASK" ? "mask" : "opaque",
    doubleSided: m.doubleSided ?? false,
    toon: readToon(json, bin, m, old),
  };
}

function readPicture(json: Json, bin: Uint8Array, texture: number | undefined): Picture | undefined {
  const picture = json.images?.[json.textures?.[texture ?? -1]?.source];
  const b = json.bufferViews?.[picture?.bufferView];
  if (!b) return undefined;
  const start = b.byteOffset ?? 0;
  return { mime: picture.mimeType ?? "image/png", data: bin.slice(start, start + b.byteLength) };
}

function readToon(json: Json, bin: Uint8Array, m: Json, old?: Json): Toon | undefined {
  const mtoon = m.extensions?.VRMC_materials_mtoon;
  if (mtoon) {
    return {
      shade: mtoon.shadeColorFactor ?? [0, 0, 0],
      shadeImage: readPicture(json, bin, mtoon.shadeMultiplyTexture?.index),
      shift: mtoon.shadingShiftFactor ?? 0,
      toony: mtoon.shadingToonyFactor ?? 0.9,
      outline: mtoon.outlineWidthMode === "worldCoordinates" && mtoon.outlineWidthFactor > 0
        ? { width: mtoon.outlineWidthFactor, color: mtoon.outlineColorFactor ?? [0, 0, 0] } : undefined,
    };
  }
  if (old?.shader !== "VRM/MToon") return undefined;
  // VRM 0 bewaart dezelfde stof met andere getallen: kleuren in sRGB en breedte in centimeters.
  const { floatProperties: f = {}, vectorProperties: v = {}, textureProperties: t = {} } = old;
  const linear = (color: number[] = [0, 0, 0]) =>
    color.slice(0, 3).map((c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4)) as [number, number, number];
  const shift = f._ShadeShift ?? 0, sharp = f._ShadeToony ?? 0.9;
  const toony = sharp + (1 - sharp) * (0.5 + 0.5 * shift);
  return {
    shade: linear(v._ShadeColor),
    shadeImage: readPicture(json, bin, t._ShadeTexture),
    shift: -shift - (1 - toony),
    toony,
    outline: f._OutlineWidthMode === 1 && f._OutlineWidth > 0 ? { width: f._OutlineWidth * 0.01, color: linear(v._OutlineColor) } : undefined,
  };
}
