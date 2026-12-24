import type { Part } from "../model";
import { readSurface, type Point } from "./mesh";
import { Tree } from "./tree";

export type Wall = { /** Dikte in mm. */ thickness: number; at: Point };

/** Tegenoverliggende vlakken tellen als wand als ze hooguit zo'n 18 graden scheef staan. */
const PARALLEL = 0.95;
/** Zo ver liggen de meetpunten op een vlak uit elkaar, in mm. */
const GRID = 0.7;
/** Smallere vlakjes zijn afronding van een rand, daar zit geen wand achter. */
const NARROW = 0.05;

/**
 * De dunste wand van een dicht onderdeel. Vanaf veel punten op de huid gaat een straal recht naar binnen tot
 * de overkant. Alleen als die overkant er recht tegenover ligt is het een wand: een stekel die in een punt
 * eindigt heeft geen dikte om te meten. `use` kiest welke driehoeken meedoen.
 */
export function thinnestWall(part: Part, use?: (triangle: number) => boolean): Wall | undefined {
  return wallMeter(part)(use);
}

/** Hetzelfde, maar dan een meter die je vaker op hetzelfde onderdeel kunt gebruiken. */
export function wallMeter(part: Part): (use?: (triangle: number) => boolean) => Wall | undefined {
  const surface = readSurface(part, { flatHeight: 1e-4, crackWidth: 0.001 });
  if (surface.holes + surface.cracks + surface.flipped > 0) throw new Error(`${part.name} is not closed, so its walls cannot be measured.`);
  const soup = new Float64Array(part.indices.length * 3);
  part.indices.forEach((point, i) => soup.set(part.positions.subarray(point * 3, point * 3 + 3), i * 3));
  const tree = new Tree(soup);
  return (use = () => true) => {
    let thinnest: Wall | undefined;
    for (let t = 0; t < soup.length; t += 9) {
      if (!use(t / 9)) continue;
      const n = normal(soup, t);
      if (!n || n.height < NARROW) continue;
      const inward = n.unit.map((v) => -v);
      // Rijen evenwijdig aan de langste zijde. Zo krijgt een lang smal vlakje geen honderden punten.
      const p = t + n.from * 3, q = t + ((n.from + 1) % 3) * 3, top = t + ((n.from + 2) % 3) * 3;
      const rows = Math.ceil(n.height / GRID);
      for (let i = 0; i < rows; i++) {
        const up = (i + 0.5) / rows, columns = Math.ceil((n.longest * (1 - up)) / GRID);
        for (let j = 0; j < columns; j++) {
          const along = ((j + 0.5) / columns) * (1 - up), rest = 1 - up - along;
          const spot = [0, 1, 2].map((k) => rest * soup[p + k]! + along * soup[q + k]! + up * soup[top + k]!) as Point;
          // Alleen een dunnere wand dan de dunste tot nu toe is nog interessant.
          const hit = tree.firstHit(spot, inward, 1e-4, thinnest?.thickness);
          if (!hit) continue;
          const far = normal(tree.triangles, hit.at);
          if (!far || far.height < NARROW) continue;
          const facing = far.unit.reduce((sum, v, k) => sum + v * inward[k]!, 0);
          if (facing >= PARALLEL) thinnest = { thickness: hit.distance, at: spot };
        }
      }
    }
    return thinnest;
  };
}

/** Richting, laagste hoogte, langste zijde en bij welk punt die zijde begint. */
function normal(t: Float64Array, i: number): { unit: number[]; height: number; longest: number; from: number } | undefined {
  const ux = t[i + 3]! - t[i]!, uy = t[i + 4]! - t[i + 1]!, uz = t[i + 5]! - t[i + 2]!;
  const vx = t[i + 6]! - t[i]!, vy = t[i + 7]! - t[i + 1]!, vz = t[i + 8]! - t[i + 2]!;
  const x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx;
  const area = Math.sqrt(x * x + y * y + z * z);
  if (area === 0) return undefined;
  const sides = [Math.hypot(ux, uy, uz), Math.hypot(ux - vx, uy - vy, uz - vz), Math.hypot(vx, vy, vz)];
  const longest = Math.max(...sides);
  return { unit: [x / area, y / area, z / area], height: area / longest, longest, from: sides.indexOf(longest) };
}
