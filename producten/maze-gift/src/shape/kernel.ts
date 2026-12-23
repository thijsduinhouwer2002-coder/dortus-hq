import createKernel, { type Manifold, type Vec2, type Vec3 } from "manifold-3d";
import wasmData from "manifold-3d/manifold.wasm?url&inline";
import type { Part } from "../model";
import { removeSlivers } from "./slivers";

// Het rekenprogramma zit als tekst in de pagina zelf, zodat index.html ook werkt als je het dubbelklikt.
const ingredients = { wasmBinary: decode(wasmData), locateFile: () => "manifold.wasm" };
let kernel: Awaited<ReturnType<typeof createKernel>>;

/** Klaar met laden. Daarvoor werkt niets uit dit bestand. */
export const ready: Promise<void> = createKernel(ingredients).then((loaded) => {
  loaded.setup();
  kernel = loaded;
});

export type Solid = Manifold;
export type { Vec2, Vec3 };

function decode(dataUrl: string): Uint8Array {
  return Uint8Array.from(atob(dataUrl.slice(dataUrl.indexOf(",") + 1)), (c) => c.charCodeAt(0));
}

/** Zet een vorm om naar een onderdeel voor de pagina en de export. */
export function toPart(name: string, color: string, solid: Solid): Part {
  if (solid.status() !== "NoError" || solid.isEmpty()) throw new Error(`${name}: no valid shape`);
  // Hier geen `simplify`: die laat de huid heel soms door zichzelf heen lopen.
  const mesh = solid.getMesh();
  const positions = new Float32Array(mesh.numVert * 3);
  for (let i = 0; i < mesh.numVert; i++) {
    for (let axis = 0; axis < 3; axis++) {
      positions[i * 3 + axis] = mesh.vertProperties[i * mesh.numProp + axis]!;
    }
  }
  const indices = removeSlivers(positions, new Uint32Array(mesh.triVerts));
  return { name, color, positions, indices };
}

/** Gereedschap om vormen te maken. Alles wat je ermee maakt, ruimt `withWorkshop` weer op. */
export class Workshop {
  private made: { delete(): void }[] = [];

  keep<T extends { delete(): void }>(thing: T): T {
    this.made.push(thing);
    return thing;
  }

  /** Een vorm uit losse punten en driehoeken. */
  mesh(positions: number[], triangles: number[]): Solid {
    const vertProperties = new Float32Array(positions);
    const triVerts = new Uint32Array(triangles);
    return this.keep(new kernel.Manifold(new kernel.Mesh({ numProp: 3, vertProperties, triVerts })));
  }

  /** Vlakke vorm (tegen de klok in), rechtop gezet van z = `bottom` tot z = `top`. */
  prism(outline: Vec2[], bottom: number, top: number, growth = 1): Solid {
    const solid = this.keep(kernel.Manifold.extrude([outline], top - bottom, 0, 0, [growth, growth]));
    return this.move(solid, [0, 0, bottom]);
  }

  box(low: Vec3, high: Vec3): Solid {
    return this.prism([[low[0], low[1]], [high[0], low[1]], [high[0], high[1]], [low[0], high[1]]], low[2], high[2]);
  }

  /** Halve doorsnede als [straal, hoogte], tegen de klok in, rondgedraaid om de z-as. */
  lathe(outline: Vec2[], segments: number): Solid {
    return this.keep(kernel.Manifold.revolve([outline], segments));
  }

  /**
   * Letters van `thickness` dik op z = 0. Buitenranden lopen tegen de klok in, gaten met de klok mee. Omtrekken die over elkaar heen vallen, smelten samen.
   * `edge` is de langste rand in mm, voor als de letters daarna gebogen worden.
   */
  letters(outlines: Vec2[][], thickness: number, edge?: number): Solid {
    const flat = this.keep(new kernel.CrossSection(outlines));
    // Even dikker en weer terug: spleten smaller dan een tiende mm groeien dicht. Die print je toch niet,
    // en waar twee randen elkaar op één punt raken, zou de vorm niet meer kloppen.
    const wide = this.keep(flat.offset(0.05, "Miter"));
    const back = this.keep(wide.offset(-0.05, "Miter"));
    const clean = this.keep(back.simplify(0.01));
    const solid = this.keep(clean.extrude(thickness));
    return edge ? this.keep(solid.refineToLength(edge)) : solid;
  }

  bend(solid: Solid, move: (point: Vec3) => void): Solid {
    return this.keep(solid.warp(move));
  }

  move(solid: Solid, by: Vec3): Solid {
    return this.keep(solid.translate(by));
  }

  /** Draait in graden: eerst om x, dan om y, dan om z. */
  turn(solid: Solid, degrees: Vec3): Solid {
    return this.keep(solid.rotate(degrees));
  }

  add(...solids: Solid[]): Solid {
    return this.keep(kernel.Manifold.union(solids));
  }

  overlap(a: Solid, b: Solid): Solid {
    return this.keep(kernel.Manifold.intersection(a, b));
  }

  cut(solid: Solid, ...tools: Solid[]): Solid {
    return this.keep(kernel.Manifold.difference([solid, ...tools]));
  }

  cleanUp(): void {
    for (const thing of this.made) thing.delete();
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
