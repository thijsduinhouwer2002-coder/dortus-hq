import maakKern, { type Manifold } from "manifold-3d";
import type { V3, Vorm } from "./vorm";
import type { Part } from "./model";

const kern = await maakKern();
kern.setup();
export const Lijf = kern.Manifold;
export type Lijf = Manifold;

/** Fijnheid van zachte vormen in mm. */
const FIJN = 0.55;

/** Maakt van een afstandsfunctie een dichte vorm, plat afgesneden op het bed. */
export function giet(vorm: Vorm, laag: V3, hoog: V3): Lijf {
  return Lijf.levelSet((p) => -vorm(p[0], p[1], p[2]), { min: [laag[0], laag[1], -1.5], max: hoog }, FIJN)
    .trimByPlane([0, 0, 1], 0)
    .simplify(0.015);
}

/** Haalt splinters weg die bij het snijden ontstaan. De maat verandert hooguit 0,01 mm. */
export const opschonen = (lijf: Lijf): Lijf => lijf.simplify(0.01);

export function naarDeel(name: string, lijf: Lijf): Part {
  if (lijf.status() !== "NoError" || lijf.isEmpty()) throw new Error(`${name}: geen geldige vorm`);
  const mesh = lijf.getMesh();
  const positions = new Float32Array(mesh.numVert * 3);
  for (let i = 0; i < mesh.numVert; i++)
    for (let as = 0; as < 3; as++) positions[i * 3 + as] = mesh.vertProperties[i * mesh.numProp + as]!;
  return { name, color: "#e9dfc7", positions, indices: new Uint32Array(mesh.triVerts) };
}
