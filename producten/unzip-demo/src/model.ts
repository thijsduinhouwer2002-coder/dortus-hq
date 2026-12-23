/** Maakt van een geladen model of ingebouwd voorbeeld een pak driehoeken: 2 hoog of breed, midden op 0, voorkant naar +z. */
import * as THREE from "three";
import type { Soup } from "./cut";

export interface Part {
  soup: Soup;
  material: THREE.MeshStandardMaterial;
}

export const SIZE = 2;

/** Extra waarden per hoek: kleur (3) en plek op de textuur (2). */
const EXTRA = 5;

function plain(source: THREE.Material | undefined, hasColor: boolean): THREE.MeshStandardMaterial {
  const old = source as Partial<THREE.MeshStandardMaterial> | undefined;
  const material = new THREE.MeshStandardMaterial({ roughness: old?.roughness ?? 0.5, metalness: old?.metalness ?? 0 });
  if (old?.color) material.color.copy(old.color);
  if (old?.emissive) {
    material.emissive.copy(old.emissive);
    material.emissiveIntensity = old.emissiveIntensity ?? 1;
  }
  for (const key of ["map", "roughnessMap", "metalnessMap", "emissiveMap"] as const) if (old?.[key]) material[key] = old[key];
  material.vertexColors = hasColor;
  if (old?.alphaTest || old?.transparent) material.alphaTest = old.alphaTest || 0.4;
  return material;
}

/** Leest alles wat zichtbaar is, ook modellen met een skelet: die staan daarna in hun houding stil. */
export function readParts(root: THREE.Object3D): Part[] {
  root.updateMatrixWorld(true);
  const parts: Part[] = [];
  root.traverseVisible((object) => {
    const mesh = object as THREE.Mesh;
    if (!mesh.isMesh) return;
    const { geometry } = mesh;
    const position = geometry.getAttribute("position");
    if (!position) return;
    if (!geometry.getAttribute("normal")) geometry.computeVertexNormals();
    const normal = geometry.getAttribute("normal"), color = geometry.getAttribute("color"), uv = geometry.getAttribute("uv");
    const materials = Array.isArray(mesh.material) ? mesh.material : [mesh.material];
    const total = geometry.index?.count ?? position.count;
    const groups = Array.isArray(mesh.material) && geometry.groups.length ? geometry.groups : [{ start: 0, count: total, materialIndex: 0 }];
    const skinned = (mesh as THREE.SkinnedMesh).isSkinnedMesh || !!mesh.morphTargetInfluences?.length;
    const toNormal = new THREE.Matrix3().getNormalMatrix(mesh.matrixWorld), flip = mesh.matrixWorld.determinant() < 0;
    const p = new THREE.Vector3(), n = new THREE.Vector3();
    for (const group of groups) {
      const count = Math.floor(Math.min(group.count, total - group.start) / 3) * 3;
      if (count <= 0) continue;
      const soup: Soup = { position: new Float32Array(count * 3), normal: new Float32Array(count * 3), extra: new Float32Array(count * EXTRA), extraSize: EXTRA };
      for (let i = 0; i < count; i++) {
        const corner = flip ? i - (i % 3) + [0, 2, 1][i % 3]! : i;
        const v = geometry.index ? geometry.index.getX(group.start + corner) : group.start + corner;
        if (skinned) mesh.getVertexPosition(v, p);
        else p.fromBufferAttribute(position, v);
        p.applyMatrix4(mesh.matrixWorld).toArray(soup.position, i * 3);
        n.fromBufferAttribute(normal!, v).applyMatrix3(toNormal).normalize().toArray(soup.normal, i * 3);
        soup.extra.set([color ? color.getX(v) : 1, color ? color.getY(v) : 1, color ? color.getZ(v) : 1, uv ? uv.getX(v) : 0, uv ? uv.getY(v) : 0], i * EXTRA);
      }
      if (skinned) flatNormals(soup);
      parts.push({ soup, material: plain(materials[group.materialIndex ?? 0], !!color) });
    }
  });
  return parts;
}

/** Bij een skelet kloppen de oude richtingen niet meer. */
function flatNormals(soup: Soup): void {
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute("position", new THREE.BufferAttribute(soup.position, 3));
  geometry.computeVertexNormals();
  soup.normal = geometry.getAttribute("normal").array as Float32Array;
}

export const triangles = (parts: Part[]): number => parts.reduce((sum, { soup }) => sum + soup.position.length / 9, 0);

/** Zet het model rechtop en gedraaid op zijn plek. Geeft kopieën terug, zodat draaien later weer kan. */
export function pose(parts: Part[], upIsZ: boolean, turns: number): Part[] {
  const matrix = new THREE.Matrix4().makeRotationY((turns * Math.PI) / 4);
  if (upIsZ) matrix.multiply(new THREE.Matrix4().makeRotationX(-Math.PI / 2));
  const turned = parts.map(({ soup, material }) => {
    const position = new THREE.BufferAttribute(soup.position.slice(), 3).applyMatrix4(matrix);
    const normal = new THREE.BufferAttribute(soup.normal.slice(), 3).transformDirection(matrix);
    return { material, soup: { ...soup, position: position.array as Float32Array, normal: normal.array as Float32Array } };
  });
  const box = new THREE.Box3();
  for (const { soup } of turned) box.union(new THREE.Box3().setFromArray(soup.position));
  const size = box.getSize(new THREE.Vector3()), middle = box.getCenter(new THREE.Vector3());
  const scale = SIZE / Math.max(size.x, size.y, size.z);
  for (const { soup } of turned) {
    for (let i = 0; i < soup.position.length; i += 3) {
      soup.position[i] = (soup.position[i]! - middle.x) * scale;
      soup.position[i + 1] = (soup.position[i + 1]! - middle.y) * scale;
      soup.position[i + 2] = (soup.position[i + 2]! - middle.z) * scale;
    }
  }
  return turned;
}
