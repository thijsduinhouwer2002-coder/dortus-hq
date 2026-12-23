import { inflateRawSync } from "node:zlib";
import type { Part } from "./model";
import { checkModel, type Issue } from "./check";
import { readSurface, type Shell } from "./check/mesh";

export type Bestand = { naam: string; inhoud: Buffer };

/** Pakt een zip uit. Een los STL-bestand komt ongewijzigd terug. */
export function uitpakken(bestand: Bestand): Bestand[] {
  const b = bestand.inhoud;
  if (b.length < 4 || b.readUInt32LE(0) !== 0x04034b50) return [bestand];
  let eind = b.length - 22;
  while (eind >= 0 && b.readUInt32LE(eind) !== 0x06054b50) eind--;
  if (eind < 0) throw new Error(`${bestand.naam} is een kapotte zip.`);
  const uit: Bestand[] = [];
  let plek = b.readUInt32LE(eind + 16);
  for (let n = b.readUInt16LE(eind + 10); n > 0; n--) {
    const soort = b.readUInt16LE(plek + 10), lengte = b.readUInt32LE(plek + 20);
    const naamlengte = b.readUInt16LE(plek + 28);
    const naam = b.toString("utf8", plek + 46, plek + 46 + naamlengte);
    const kop = b.readUInt32LE(plek + 42);
    const begin = kop + 30 + b.readUInt16LE(kop + 26) + b.readUInt16LE(kop + 28);
    const rauw = b.subarray(begin, begin + lengte);
    if (!naam.endsWith("/")) uit.push({ naam, inhoud: soort === 8 ? inflateRawSync(rauw) : rauw });
    plek += 46 + naamlengte + b.readUInt16LE(plek + 30) + b.readUInt16LE(plek + 32);
  }
  return uit;
}

/** Leest een STL, als tekst of binair. */
export function leesStl({ naam, inhoud }: Bestand): Part {
  let positions: Float32Array;
  const aantal = inhoud.length >= 84 ? inhoud.readUInt32LE(80) : -1;
  if (inhoud.length === 84 + aantal * 50) {
    positions = new Float32Array(aantal * 9);
    for (let t = 0; t < aantal; t++)
      for (let k = 0; k < 9; k++) positions[t * 9 + k] = inhoud.readFloatLE(84 + t * 50 + 12 + k * 4);
  } else {
    const tekst = inhoud.toString("utf8");
    if (!tekst.trimStart().startsWith("solid")) throw new Error(`${naam} is geen geldige STL (${inhoud.length} bytes).`);
    positions = Float32Array.from([...tekst.matchAll(/vertex\s+(\S+)\s+(\S+)\s+(\S+)/g)].flatMap((m) => [+m[1]!, +m[2]!, +m[3]!]));
  }
  return { name: naam, color: "#888888", positions, indices: Uint32Array.from({ length: positions.length / 3 }, (_, i) => i) };
}

/** Losse buitenhuiden, dus de stukken die je straks in je hand hebt. */
export function stukken(part: Part): Shell[] {
  return readSurface(part, { flatHeight: 1e-4, crackWidth: 0.001 }).shells.filter((s) => s.volume > 0);
}

export function maat(getallen: ArrayLike<number>) {
  const min = [Infinity, Infinity, Infinity], max = [-Infinity, -Infinity, -Infinity];
  for (let i = 0; i < getallen.length; i++) {
    min[i % 3] = Math.min(min[i % 3]!, getallen[i]!);
    max[i % 3] = Math.max(max[i % 3]!, getallen[i]!);
  }
  return { min, max, size: max.map((v, i) => v - min[i]!) };
}

/**
 * Alles wat er mis is aan het printbestand. Een STL kent geen losse onderdelen, dus de controle ziet
 * alles als één deel en noemt rakende stukken daar een waarschuwing. Volgens de eis is dat gewoon fout.
 */
export function fouten(parts: Part[], minClearance = 0.25): Issue[] {
  const streng = ["touching", "enclosed"];
  return parts.flatMap((part) => checkModel({ parts: [part] }, { minClearance }).issues)
    .filter((issue) => issue.severity === "error" || streng.includes(issue.problem));
}
