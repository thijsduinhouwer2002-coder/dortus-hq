import type { Exporter, Model } from "../model";
import { cleanModel } from "./mesh";

/** Binaire STL met alle onderdelen in één bestand. STL kent geen kleuren en geen namen. */
export function modelToStl(model: Model): Blob {
  const parts = cleanModel(model);
  const triangles = parts.reduce((sum, part) => sum + part.indices.length / 3, 0);

  // 80 bytes kop (leeg), aantal driehoeken, daarna 50 bytes per driehoek.
  const view = new DataView(new ArrayBuffer(84 + triangles * 50));
  view.setUint32(80, triangles, true);

  let offset = 84;
  for (const { positions: p, indices } of parts) {
    for (let t = 0; t < indices.length; t += 3) {
      const a = indices[t]! * 3;
      const b = indices[t + 1]! * 3;
      const c = indices[t + 2]! * 3;
      const ux = p[b]! - p[a]!, uy = p[b + 1]! - p[a + 1]!, uz = p[b + 2]! - p[a + 2]!;
      const vx = p[c]! - p[a]!, vy = p[c + 1]! - p[a + 1]!, vz = p[c + 2]! - p[a + 2]!;
      const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
      const length = Math.hypot(nx, ny, nz) || 1;
      const numbers = [nx / length, ny / length, nz / length];
      for (const corner of [a, b, c]) numbers.push(p[corner]!, p[corner + 1]!, p[corner + 2]!);
      for (const number of numbers) {
        view.setFloat32(offset, number, true);
        offset += 4;
      }
      offset += 2;
    }
  }
  return new Blob([view.buffer as ArrayBuffer], { type: "model/stl" });
}

export const stlExporter: Exporter = { label: "Download STL", extension: "stl", export: modelToStl };
