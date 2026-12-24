/** Leest een bestand van de bezoeker. Alles blijft in de browser. */
import * as THREE from "three";
import { toCreasedNormals } from "three/addons/utils/BufferGeometryUtils.js";

export class FileProblem extends Error {}

export const MAX_BYTES = 80_000_000;

export async function openFile(file: File): Promise<{ root: THREE.Object3D; upIsZ: boolean }> {
  const kind = file.name.toLowerCase().split(".").pop() ?? "";
  if (!["glb", "stl", "obj", "fbx", "ply"].includes(kind)) {
    throw new FileProblem(kind === "blend" ? "Blender files can't be read here. In Blender, choose File > Export > glTF (.glb) and use that file." : "This page reads GLB, STL, OBJ, FBX and PLY files.");
  }
  if (file.size === 0) throw new FileProblem("This file is empty.");
  if (file.size > MAX_BYTES) throw new FileProblem("This file is over 80 MB. Try a smaller version of the model.");
  const data = await file.arrayBuffer();
  let root: THREE.Object3D;
  try {
    root = await parse(kind, data);
  } catch {
    throw new FileProblem("This file couldn't be read. It may be damaged. Try exporting it again as GLB.");
  }
  return { root, upIsZ: kind === "stl" || kind === "ply" };
}

async function parse(kind: string, data: ArrayBuffer): Promise<THREE.Object3D> {
  if (kind === "glb") return (await new (await import("three/addons/loaders/GLTFLoader.js")).GLTFLoader().parseAsync(data, "")).scene;
  if (kind === "obj") {
    const text = new TextDecoder().decode(data), root = new (await import("three/addons/loaders/OBJLoader.js")).OBJLoader().parse(text);
    if (!/^vn /m.test(text)) soften(root);
    return root;
  }
  if (kind === "fbx") return new (await import("three/addons/loaders/FBXLoader.js")).FBXLoader().parse(data, "");
  const geometry = kind === "stl"
    ? new (await import("three/addons/loaders/STLLoader.js")).STLLoader().parse(data)
    : new (await import("three/addons/loaders/PLYLoader.js")).PLYLoader().parse(data);
  return soften(new THREE.Mesh(geometry, new THREE.MeshStandardMaterial({ color: 0x9fc3d6, roughness: 0.5 })));
}

/** Bestanden zonder richtingen zien er hoekig uit. Vloeiende stukken worden glad, scherpe randen blijven scherp. */
export function soften(root: THREE.Object3D): THREE.Object3D {
  root.traverse((object) => {
    const mesh = object as THREE.Mesh;
    if (mesh.isMesh) mesh.geometry = toCreasedNormals(mesh.geometry, 0.7);
  });
  return root;
}
