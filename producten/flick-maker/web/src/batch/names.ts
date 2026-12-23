import { naamStreken } from "../../../kern/letters.js";
import { MAX_LETTERS } from "../kern/types";

/** Meer namen dan dit in één keer maakt de download te groot. */
export const MAX_NAMES = 200;

export type NameLine = {
  name: string;
  /** Waarom deze naam niet kan, als zin voor op het scherm. Leeg als hij goed is. */
  problem: string;
};

/** Leest een geplakte lijst: één naam per regel, of alles op één regel met komma's ertussen. */
export function readNames(pasted: string): NameLine[] {
  let lines = pasted.split(/[\r\n]+/).filter((line) => line.trim() !== "");
  if (lines.length === 1) lines = lines[0]!.split(/[,;\t]/);
  return lines.map(tidyName).filter((name) => name !== "").map((name) => ({ name, problem: problemWith(name) }));
}

function tidyName(line: string): string {
  // Wie uit een rekenblad plakt, krijgt soms aanhalingstekens om de naam en lege kolommen erachter.
  const cell = line.replace(/\s+/g, " ").trim().replace(/[,;\s]+$/, "");
  const quoted = /^"(.*)"$/.exec(cell);
  // Tekstverwerkers maken van een ' een kromme, en die kent de kern niet.
  return (quoted ? quoted[1]!.replaceAll('""', '"') : cell).replace(/[‘’]/g, "'").normalize("NFC").trim();
}

/** Een letter stil weglaten mag hier niet: de verkoper ziet de twintig namen niet één voor één op het scherm. */
function problemWith(name: string): string {
  const signs = name.match(/\P{M}\p{M}*/gu) ?? [];
  const wrong = [...new Set(signs.filter((sign) => !printable(sign)))];
  if (wrong.length > 0) return `${wrong.join(" ")} can't go on the handle`;
  if (name.length > MAX_LETTERS) return `Longer than ${MAX_LETTERS} letters`;
  return "";
}

function printable(sign: string): boolean {
  if (sign === " ") return true;
  try {
    naamStreken(sign);
    return true;
  } catch {
    return false;
  }
}

/** Een bestandsnaam met een volgnummer ervoor. Zo krijgen twee keer Emma ook twee bestanden. */
export function numberedFileName(index: number, total: number, name: string): string {
  const number = String(index + 1).padStart(Math.max(2, String(total).length), "0");
  const safe = name.replace(/[^\p{L}\p{M}\p{N}]+/gu, "-").replace(/^-|-$/g, "").toLowerCase();
  return `${safe ? `${number}-${safe}` : number}.stl`;
}
