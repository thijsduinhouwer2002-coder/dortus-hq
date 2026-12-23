import type { Model, Part } from "../model";

/** Een onderdeel zoals het in het bestand komt: punten samengevoegd, ingeklapte driehoeken eruit. */
export type CleanPart = {
  name: string;
  /** Kleur als "#RRGGBB". */
  color: string;
  positions: Float64Array;
  indices: Uint32Array;
};

/** Afronding in het bestand: 0,00001 mm. Fijner dan elke printer, en het houdt de bestanden klein. */
const STEPS_PER_MM = 1e5;

/**
 * Rondt eerst af, voegt daarna gelijke punten samen en gooit dan pas driehoeken weg waarvan twee
 * hoeken op hetzelfde punt vallen. In deze volgorde blijft een dicht onderdeel dicht: de buren van
 * een ingeklapte driehoek delen daarna dezelfde rand.
 */
function cleanPart(part: Part): CleanPart {
  const { name, positions, indices } = part;
  if (!/^#[0-9a-f]{6}$/i.test(part.color)) {
    throw new Error(`Part "${name}" has an invalid color: ${part.color}`);
  }
  if (positions.length % 3 !== 0 || indices.length % 3 !== 0) {
    throw new Error(`Part "${name}" has incomplete points or triangles.`);
  }

  const points: number[] = [];
  const pointIds = new Map<string, number>();
  const newIndex = new Uint32Array(positions.length / 3);
  for (let i = 0; i < newIndex.length; i++) {
    // "+ 0" maakt van -0 gewoon 0, anders tellen die als twee verschillende punten.
    const x = Math.round(positions[i * 3]! * STEPS_PER_MM) / STEPS_PER_MM + 0;
    const y = Math.round(positions[i * 3 + 1]! * STEPS_PER_MM) / STEPS_PER_MM + 0;
    const z = Math.round(positions[i * 3 + 2]! * STEPS_PER_MM) / STEPS_PER_MM + 0;
    if (!Number.isFinite(x + y + z)) throw new Error(`Part "${name}" has a point without a valid position.`);
    const key = `${x},${y},${z}`;
    let id = pointIds.get(key);
    if (id === undefined) {
      id = pointIds.size;
      pointIds.set(key, id);
      points.push(x, y, z);
    }
    newIndex[i] = id;
  }

  const kept: number[] = [];
  for (let t = 0; t < indices.length; t += 3) {
    const a = newIndex[indices[t]!];
    const b = newIndex[indices[t + 1]!];
    const c = newIndex[indices[t + 2]!];
    if (a === undefined || b === undefined || c === undefined) {
      throw new Error(`Part "${name}" has a triangle that points to a missing point.`);
    }
    if (a !== b && b !== c && c !== a) kept.push(a, b, c);
  }

  return {
    name,
    color: part.color.toUpperCase(),
    positions: new Float64Array(points),
    indices: new Uint32Array(kept),
  };
}

/** Maakt alle onderdelen klaar voor het bestand. Lege onderdelen vallen weg. */
export function cleanModel(model: Model): CleanPart[] {
  const parts = model.parts.map(cleanPart).filter((part) => part.indices.length > 0);
  if (parts.length === 0) throw new Error("There is nothing to export.");
  return parts;
}
