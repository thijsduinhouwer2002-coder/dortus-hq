import { maxName, unsupported } from "../shape/text";

/** Meer namen dan dit in één keer maakt de download te groot voor een telefoon. */
export const maxNames = 200;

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
  return (quoted ? quoted[1]!.replaceAll('""', '"') : cell).normalize("NFC").trim();
}

function problemWith(name: string): string {
  const wrong = unsupported(name);
  if (wrong.length > 0) return `${wrong.join(" ")} can't be printed`;
  if ([...name].length > maxName) return `Longer than ${maxName} characters`;
  return "";
}

/** Een bestandsnaam met een volgnummer ervoor. Zo krijgen twee keer Emma ook twee bestanden. */
export function numberedFileName(index: number, total: number, name: string): string {
  const number = String(index + 1).padStart(Math.max(2, String(total).length), "0");
  const safe = name.replace(/[^\p{L}\p{M}\p{N}]+/gu, "-").replace(/^-|-$/g, "").toLowerCase();
  return safe ? `${number}-${safe}` : number;
}
