import type { Shell } from "./check/mesh";
import { Tree } from "./check/tree";
import { maat } from "./stl";

export type Klem = {
  /** Hoe ver het binnenste stuk omhoog kan voor het vastklemt, in mm. Leeg: het schiet er helemaal uit. */
  slag?: number;
  /** Hoeveel er dan nog in het buitenste stuk zit, in mm. */
  overlap?: number;
};

/**
 * Schuift elk stuk omhoog uit het stuk eromheen tot ze klemmen. Een printer maakt wanden vaak iets
 * dikker: met `krapper` 0.1 klemt het al als er op de tekening nog 0,1 mm ruimte is.
 */
export function klemmen(stukken: Shell[], krapper = 0): Klem[] {
  const rij = stukken
    .map((s) => ({ boom: new Tree(s.triangles), maat: maat(s.triangles) }))
    .sort((a, b) => b.maat.size[0]! * b.maat.size[1]! - a.maat.size[0]! * a.maat.size[1]!);
  const uit: Klem[] = [];
  for (const [i, binnen] of rij.entries()) {
    // Het krapste stuk dat er echt omheen zit. Een losse dop of passtuk ernaast telt zo niet mee.
    const buiten = rij.slice(0, i).reverse().find((b) =>
      [0, 1].every((k) => binnen.maat.min[k]! >= b.maat.min[k]! && binnen.maat.max[k]! <= b.maat.max[k]!));
    if (!buiten) continue;
    const top = buiten.maat.max[2]! - binnen.maat.min[2]!;
    const kopie = binnen.boom.clone();
    const klemt = (z: number) => {
      kopie.moveFrom(binnen.boom, [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, z]);
      return buiten.boom.distance(kopie, 1).distance <= krapper;
    };
    let slag: number | undefined;
    for (let z = 0.5; z < top; z += 0.5) if (klemt(z)) { slag = z; break; }
    uit.push(slag === undefined ? {} : { slag, overlap: top - slag });
  }
  return uit;
}
