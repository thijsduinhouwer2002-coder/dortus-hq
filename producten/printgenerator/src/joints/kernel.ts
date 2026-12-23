import createKernel, { type Manifold, type Vec2, type Vec3 } from "manifold-3d";
import wasmData from "manifold-3d/manifold.wasm?url&inline";
import type { Part } from "../model";

// Het rekenprogramma zit als tekst in de pagina zelf, zodat index.html ook werkt als je het dubbelklikt.
const ingredients = { wasmBinary: decode(wasmData), locateFile: () => "manifold.wasm" };
const kernel = await createKernel(ingredients);
kernel.setup();

export const Solid = kernel.Manifold;
export type Solid = Manifold;
export type { Vec2, Vec3 };

function decode(dataUrl: string): Uint8Array {
  return Uint8Array.from(atob(dataUrl.slice(dataUrl.indexOf(",") + 1)), (c) => c.charCodeAt(0));
}

/** Zet een vorm om naar een onderdeel voor de pagina en de export. */
export function toPart(name: string, color: string, solid: Solid): Part {
  if (solid.status() !== "NoError" || solid.isEmpty()) throw new Error(`${name}: no valid shape`);
  const mesh = solid.getMesh();
  const positions = new Float32Array(mesh.numVert * 3);
  for (let i = 0; i < mesh.numVert; i++) {
    for (let axis = 0; axis < 3; axis++) {
      positions[i * 3 + axis] = mesh.vertProperties[i * mesh.numProp + axis]!;
    }
  }
  return { name, color, positions, indices: new Uint32Array(mesh.triVerts) };
}

/** Leest een onderdeel terug als vorm, zodat je eraan kunt meten. */
export function toSolid(part: Part): Solid {
  return new Solid(
    new kernel.Mesh({ numProp: 3, vertProperties: part.positions, triVerts: part.indices }),
  );
}

/** Gereedschap om vormen te maken. Alles wat je ermee maakt, ruimt `withWorkshop` weer op. */
export class Workshop {
  private made: Solid[] = [];

  keep(solid: Solid): Solid {
    this.made.push(solid);
    return solid;
  }

  /** Vlakke vorm (tegen de klok in), rechtop gezet van z = `bottom` tot z = `top`. */
  prism(outline: Vec2[], bottom: number, top: number): Solid {
    return this.move(this.keep(Solid.extrude([outline], top - bottom)), [0, 0, bottom]);
  }

  /** Halve doorsnede als [straal, hoogte], tegen de klok in, rondgedraaid om de z-as. */
  lathe(outline: Vec2[], segments: number): Solid {
    return this.keep(Solid.revolve([outline], segments));
  }

  box(low: Vec3, high: Vec3): Solid {
    const size: Vec3 = [high[0] - low[0], high[1] - low[1], high[2] - low[2]];
    return this.move(this.keep(Solid.cube(size)), low);
  }

  move(solid: Solid, by: Vec3): Solid {
    return this.keep(solid.translate(by));
  }

  /** Draait in graden: eerst om x, dan om y, dan om z. */
  turn(solid: Solid, degrees: Vec3): Solid {
    return this.keep(solid.rotate(degrees));
  }

  add(...solids: Solid[]): Solid {
    return this.keep(Solid.union(solids));
  }

  cut(solid: Solid, ...tools: Solid[]): Solid {
    return this.keep(Solid.difference([solid, ...tools]));
  }

  cleanUp(): void {
    for (const solid of this.made) solid.delete();
    this.made = [];
  }
}

/** Zonder opruimen loopt het geheugen vol als iemand lang aan een schuif trekt. */
export function withWorkshop<T>(work: (shop: Workshop) => T): T {
  const shop = new Workshop();
  try {
    return work(shop);
  } finally {
    shop.cleanUp();
  }
}
