import type { Figure } from "../model";
import { readFbx } from "./fbx";
import { readGlb } from "./glb";

/** Leest een bestand in. Kijkt naar de inhoud, niet naar de naam. */
export function readFigure(file: Uint8Array, name: string): Figure {
  const start = String.fromCharCode(...file.subarray(0, 18));
  if (start.startsWith("glTF")) return readGlb(file, name);
  if (start.startsWith("Kaydara FBX Binary") || start.startsWith("; FBX")) return readFbx(file, name);
  throw new Error("Please use a VRM, GLB or FBX file.");
}

/** Zonder deze botten weten we niet hoe het figuur staat. */
const NEEDED = ["hips", "spine", "head", "leftUpperArm", "leftLowerArm", "rightUpperArm", "rightLowerArm", "leftUpperLeg", "leftLowerLeg", "rightUpperLeg", "rightLowerLeg"];

export function missingBones(figure: Figure): string[] {
  const found = new Set(figure.bones.map((bone) => bone.human));
  return NEEDED.filter((bone) => !found.has(bone));
}
