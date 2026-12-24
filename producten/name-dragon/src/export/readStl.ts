import type { Part } from "../model";

/** Leest een binaire STL terug, precies zoals een slicer hem krijgt: losse driehoeken zonder namen. */
export function readStl(bytes: ArrayBuffer): Part {
  if (bytes.byteLength < 84) throw new Error("The file is too short.");
  const view = new DataView(bytes);
  const triangles = view.getUint32(80, true);
  if (bytes.byteLength !== 84 + triangles * 50) throw new Error("The file length does not match its number of triangles.");
  const positions = new Float32Array(triangles * 9);
  for (let t = 0; t < triangles; t++) {
    for (let k = 0; k < 9; k++) positions[t * 9 + k] = view.getFloat32(84 + t * 50 + 12 + k * 4, true);
  }
  return { name: "File", color: "#000000", positions, indices: Uint32Array.from({ length: triangles * 3 }, (_, i) => i) };
}
