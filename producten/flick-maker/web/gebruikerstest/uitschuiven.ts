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
  for (let i = 0; i + 1 < rij.length; i++) {
    const buiten = rij[i]!, binnen = rij[i + 1]!;
    // Alleen stukken die echt in elkaar zitten; een los passtuk ernaast telt niet mee.
    const erin = [0, 1].every((k) => binnen.maat.min[k]! >= buiten.maat.min[k]! && binnen.maat.max[k]! <= buiten.maat.max[k]!);
    if (!erin) continue;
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
