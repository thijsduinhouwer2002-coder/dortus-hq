import maakKern, { type Manifold } from "manifold-3d";
import type { V3, Vorm } from "./vorm";
import { checkModel } from "./check";
import type { Part } from "./model";

const kern = await maakKern();
kern.setup();
export const Lijf = kern.Manifold;
export type Lijf = Manifold;

/** Fijnheid van zachte vormen in mm. Geeft de ene een splinter bij het snijden, dan probeert `opschonen` de volgende. */
const FIJN = [0.55, 0.545, 0.54, 0.535, 0.53, 0.525, 0.52, 0.515, 0.51, 0.505];
let fijn = FIJN[0]!;

/** Onder deze hoogte loopt de vorm recht naar het bed, zodat de eerste lagen nergens uitsteken. */
const RECHT = 0.8;

/** Maakt van een afstandsfunctie een dichte vorm, plat afgesneden op het bed. */
export function giet(vorm: Vorm, laag: V3, hoog: V3): Lijf {
  const grof = Lijf.levelSet((p) => -vorm(p[0], p[1], Math.max(p[2], RECHT)), { min: [laag[0], laag[1], -1.5], max: hoog }, fijn);
  const plaat = grof.trimByPlane([0, 0, 1], 0);
  const klaar = plaat.simplify(0.015);
  grof.delete();
  plaat.delete();
  return klaar;
}

/** Zet de onderkant weer precies op het bed: opruimen kan punten daar een paar duizendsten optillen. */
const plat = (lijf: Lijf): Lijf => lijf.warp((p) => { if (p[2] < 0.006) p[2] = 0; });

const verschil = (a: Lijf, b: Lijf) => a.subtract(b).volume() + b.subtract(a).volume();

/**
 * Maakt een stuk zonder splinters. Opruimen kan ongemerkt de kom vervormen,
 * dus het resultaat mag gemiddeld hooguit 0,0003 mm van de ruwe vorm afwijken. Lukt het met geen enkele fijnheid, dan keurt de toets het stuk alsnog af.
 */
export function opschonen(maak: () => Lijf): Lijf {
  let laatste: Lijf | undefined;
  try {
    for (fijn of FIJN) {
      const ruw = maak();
      for (const poging of [() => ruw.withPrecision(0.0001).removeDegenerates(), () => ruw.withPrecision(0.0002).removeDegenerates(), () => ruw.simplify(0.01)]) {
        laatste = plat(poging());
        if (verschil(ruw, laatste) < 0.0003 * ruw.surfaceArea() && checkModel({ parts: [naarDeel("poging", laatste)] }).issues.length === 0) return laatste;
      }
    }
  } finally {
    fijn = FIJN[0]!;
  }
  return laatste!;
}

export function naarDeel(name: string, lijf: Lijf): Part {
  if (lijf.status() !== "NoError" || lijf.isEmpty()) throw new Error(`${name}: geen geldige vorm`);
  const mesh = lijf.getMesh();
  const positions = new Float32Array(mesh.numVert * 3);
  for (let i = 0; i < mesh.numVert; i++)
    for (let as = 0; as < 3; as++) positions[i * 3 + as] = mesh.vertProperties[i * mesh.numProp + as]!;
  return { name, color: "#e9dfc7", positions, indices: new Uint32Array(mesh.triVerts) };
}
