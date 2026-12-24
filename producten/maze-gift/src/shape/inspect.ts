import { checkModel } from "../check";
import { cleanModel } from "../export/mesh";
import type { Model, Part, Values } from "../model";
import { BOX, COVER, type Assembly } from "./index";
import { place } from "./probe";
import { measure } from "./size";
import { travel } from "./travel";

/** Afronding van ronde wanden die geen fout is, gelijk aan de grens in opening.test.ts. */
const ROUNDING = 0.03;

/**
 * Keurt precies de driehoeken die in het bestand komen: allebei de delen dicht en heel, en de deksel
 * houdt de hele weg naar buiten zijn ruimte. Geeft een lijst met wat er mis is, leeg als alles klopt.
 */
export function faults(model: Model, moves: Assembly, values: Values): { shape: string[]; lid: string[] } {
  const parts = cleanModel(model).map((part): Part => ({ ...part, positions: new Float32Array(part.positions) }));
  const shape = checkModel({ parts }).issues.map((issue) => issue.message);
  const find = (name: string) => {
    const part = parts.find((p) => p.name === name);
    return part && place(part, moves.closed[name]!);
  };
  const box = find(BOX), cover = find(COVER);
  if (!box || !cover) return { shape: [...shape, "A part is missing."], lid: [] };
  const size = measure(values);
  const lid = Object.entries(travel(box, cover, moves.path, size))
    .filter(([, room]) => !(room >= size.gap - ROUNDING))
    .map(([where, room]) => `The ${where} has ${room.toFixed(2)} mm of room, ${size.gap} mm is needed.`);
  return { shape, lid };
}

/** Een zin voor op de pagina als dit doosje niet gedownload mag worden, of niets als alles klopt. */
export function inspect(model: Model, moves: Assembly, values: Values): string | undefined {
  const { shape, lid } = faults(model, moves, values);
  if (shape.length + lid.length === 0) return undefined;
  console.error("Maze Gift check:", [...shape, ...lid].join(" "));
  return shape.length > 0
    ? "Our computer check found that the shape has a fault, so you can't download it. Press New maze or change the name or size a little."
    : "Our computer check found that the lid would get stuck on the way out, so you can't download it. Press New maze or change the size a little.";
}
