import { GLYPHS } from "./glyphs";

export const MAX_NAME_LENGTH = 24;

export type Name = {
  /** Eén teken per schakel, van kop naar staart. Een spatie is een schakel zonder letter. */
  links: string[];
  /** Tekens die niet als letter gemaakt kunnen worden. */
  unsupported: string[];
  /** Uitleg voor op de pagina als de naam niet kan. */
  problem?: string;
};

const LOOKALIKES: Record<string, string> = {
  "’": "'", "‘": "'", "`": "'", "´": "'", "“": "'", "”": "'", '"': "'",
  "–": "-", "—": "-", "‐": "-", "‑": "-", "_": "-",
  "❤": "♥", "♡": "♥", "⭐": "★", "☆": "★",
};
/** Onzichtbare tekens die mee kunnen komen als je tekst plakt. */
const INVISIBLE = /[\u00ad\u200b-\u200f\u2028-\u202e\u2060-\u2069\ufe00-\ufe0f\ufeff]/gu;
const HEBREW = /[\u0590-\u05ff]/u;

export function readName(text: string): Name {
  const upper = text.normalize("NFC").replace(INVISIBLE, "").toUpperCase().normalize("NFC");
  const wanted = Array.from(new Intl.Segmenter().segment(upper.replace(/\s+/gu, " ").trim()), (s) => LOOKALIKES[s.segment] ?? s.segment);
  const unsupported = [...new Set(wanted.filter((sign) => sign !== " " && !(sign in GLYPHS)))];
  // Hebreeuws lees je van rechts naar links. Met de kop links begint de naam dan bij de staart.
  const links = wanted.some((sign) => HEBREW.test(sign)) ? wanted.reverse() : wanted;
  let problem: string | undefined;
  if (links.length === 0) problem = "Type a name first.";
  else if (unsupported.length > 0) problem = `These characters can't be made yet: ${unsupported.join(" ")}`;
  else if (links.length > MAX_NAME_LENGTH) problem = `Use at most ${MAX_NAME_LENGTH} characters.`;
  return { links, unsupported, problem };
}

/** Haalt weg wat niet kan en kort te lange tekst in. */
export function cleanName(text: string): string {
  const upper = text.normalize("NFC").replace(INVISIBLE, "").toUpperCase().normalize("NFC").replace(/\s+/gu, " ").trimStart();
  return Array.from(new Intl.Segmenter().segment(upper), (s) => LOOKALIKES[s.segment] ?? s.segment)
    .filter((sign) => sign === " " || sign in GLYPHS)
    .slice(0, MAX_NAME_LENGTH)
    .join("");
}

/** De omtrek van een teken als punten. */
export function outline(sign: string): [number, number][][] {
  return GLYPHS[sign]!.split("|").map((line) => {
    const steps = line.split(" ").map(Number);
    const points: [number, number][] = [];
    let x = 0, y = 0;
    for (let i = 0; i < steps.length; i += 2) points.push([(x += steps[i]!), (y += steps[i + 1]!)]);
    return points;
  });
}
