import { flavor } from "#flavor";
import { naamStreken } from "../../../kern/letters.js";
import { MAX_LETTERS } from "../kern/types";

/** Meer namen dan dit in één keer maakt de download te groot. */
export const MAX_NAMES = 200;

export type NameLine = {
  name: string;
  /** Waarom deze naam niet kan, als zin voor op het scherm. Leeg als hij goed is. */
  problem: string;
};

/**
 * Leest een geplakte lijst: namen onder elkaar of met komma's ertussen, ook uit een rekenblad of genummerd.
 * Een komma kan niet in een naam, dus die scheidt altijd twee namen. Dubbele namen blijven dubbel staan.
 */
export function readNames(pasted: string): NameLine[] {
  const lines = pasted.split(/[\r\n]+/).filter((line) => line.trim() !== "");
  const names = lines.flatMap((line) => {
    // In een rekenblad staat de naam vooraan en daarachter vaak een aantal of adres.
    const cells = lines.length > 1 && line.includes("\t") ? [line.split("\t").find((cell) => cell.trim() !== "")!] : line.split("\t");
    return cells.flatMap((cell) => cell.split(/[,;]/));
  });
  return names.map(tidyName).filter((name) => name !== "").map((name) => ({ name, problem: problemWith(name) }));
}

function tidyName(text: string): string {
  return text
    .replace(/[\u200b-\u200d\u2060\ufeff]/g, "")
    .replace(/["“”„]/g, "")
    // Tekstverwerkers maken van een ' en een - een ander teken, en dat kent de kern niet.
    .replace(/[‘’]/g, "'")
    .replace(/[‐-–]/g, "-")
    .replace(/\s+/g, " ")
    .trim()
    // Een nummer of streepje van een lijst hoort niet bij de naam.
    .replace(/^(?:\d{1,3}[.)]|[-*•·]) +/, "")
    .normalize("NFC");
}

/** Een letter stil weglaten mag hier niet: de verkoper ziet de twintig namen niet één voor één op het scherm. */
function problemWith(name: string): string {
  return cannotPrint(name) || (name.length > MAX_LETTERS ? `Longer than ${MAX_LETTERS} letters` : "");
}

/** Welke tekens niet kunnen, als zin voor op het scherm. Leeg als alles kan. */
export function cannotPrint(name: string): string {
  const signs = name.match(/\P{M}\p{M}*/gu) ?? [];
  const wrong = [...new Set(signs.filter((sign) => !printable(sign)))];
  return wrong.length > 0 ? `${wrong.join(" ")} can't go on the ${flavor.nameOn}` : "";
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
