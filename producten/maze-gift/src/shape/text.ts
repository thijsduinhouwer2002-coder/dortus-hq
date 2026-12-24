import { glyphs } from "./font";
import type { Vec2 } from "./kernel";
import { thinnestStroke } from "./stroke";

export type GiftText = { name: string; message: string };

/** Langste naam en boodschap, in tekens. */
export const maxName = 20;
export const maxMessage = 40;

/** Hoogte van een hoofdletter bij lettergrootte 1. */
const CAPITAL = 0.705;
/** Kleinere hoofdletters dan dit (in mm) worden te dun om te printen. */
const SMALLEST = 4.5;
const LINE = 1.15;

/** Twee lijnen van een spuitmond van 0,4 mm, dezelfde grens als bij Name Dragon. */
const MIN_STROKE = 0.8;
/**
 * Gewone letters hebben lijnen vanaf 0,084 bij lettergrootte 1; daarvoor geldt SMALLEST. Tekens met dunnere
 * lijnen dan dit, zoals het rondje van de Å en het staartje van de ç, moeten zelf MIN_STROKE halen.
 */
const FINE = 0.08;

/** Zonder de onderste punt, die wordt te dun om te printen. */
const heart: Vec2[] = Array.from({ length: 48 }, (_, i) => (-i / 48) * 2 * Math.PI).filter((t) => Math.abs(t + Math.PI) > 0.4).map((t): Vec2 => {
  const x = 16 * Math.sin(t) ** 3;
  const y = 13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t);
  return [0.42 + x * 0.0225, 0.375 + y * 0.0225];
});

/** Haalt weg wat je niet ziet en maakt er één regel van. */
function tidy(text: string): string {
  return text
    .normalize("NFC")
    .replace(/[\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufe00-\ufe0f\ufeff\u00ad]/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

export function readText(text: GiftText): GiftText {
  const name = tidy(text.name), message = tidy(text.message);
  if ([...name].length > maxName) throw new Error(`Please keep the name to ${maxName} characters.`);
  if ([...message].length > maxMessage) throw new Error(`Please keep the message to ${maxMessage} characters.`);
  const [letter] = unsupported(name + message);
  if (letter !== undefined) throw new Error(`Sorry, "${letter}" can't be printed. Please leave it out.`);
  return { name, message };
}

/** De tekens uit deze tekst die niet geprint kunnen worden, elk één keer. Leeg als alles kan. */
export function unsupported(text: string): string[] {
  return [...new Set(tidy(text))].filter((letter) => !glyphOf(letter));
}

type Glyph = { width: number; outlines: Vec2[][] };

function glyphOf(letter: string): Glyph | undefined {
  if (letter === "♥" || letter === "❤") return { width: 0.84, outlines: [heart] };
  if (!Object.hasOwn(glyphs, letter)) return undefined;
  const [width, text] = glyphs[letter]!;
  const outlines = text === "" ? [] : text.split("|").map((outline) => {
    const numbers = outline.split(" ").map(Number);
    const points = Array.from({ length: numbers.length / 2 }, (_, i): Vec2 => [numbers[i * 2]! / 1000, numbers[i * 2 + 1]! / 1000]);
    // In lettertypen lopen buitenranden met de klok mee, hier andersom.
    return points.reverse();
  });
  return { width: width / 1000, outlines };
}

const strokes = new Map<string, number>();

/** Het teken met de dunste lijnen, en de lettergrootte die het nodig heeft. Niets als er alleen gewone letters in staan. */
export function finest(text: string): { letter: string; scale: number } | undefined {
  let found: { letter: string; scale: number } | undefined;
  for (const letter of new Set(text)) {
    let stroke = strokes.get(letter);
    if (stroke === undefined) strokes.set(letter, (stroke = thinnestStroke(glyphOf(letter)!.outlines)));
    const scale = MIN_STROKE / stroke;
    if (stroke < FINE && (!found || scale > found.scale)) found = { letter, scale };
  }
  return found;
}

function tooThin(letter: string, where: "name" | "message"): Error {
  const plain = letter.normalize("NFD").replace(/\p{M}/gu, "");
  const instead = plain !== letter && plain !== "" ? `, or type "${plain}" instead` : ", or leave it out";
  return new Error(`"${letter}" has lines that get too thin to print at this size. Make the box wider or the ${where} shorter${instead}.`);
}

type Line = { left: number; right: number; outlines: Vec2[][] };

/** Eén regel bij lettergrootte 1. `left` en `right` zijn de randen van wat je echt ziet. */
function setLine(text: string): Line {
  let at = 0;
  const outlines: Vec2[][] = [];
  for (const letter of text) {
    const glyph = glyphOf(letter)!;
    for (const outline of glyph.outlines) outlines.push(outline.map(([x, y]): Vec2 => [x + at, y]));
    at += glyph.width;
  }
  let left = Infinity, right = -Infinity;
  for (const outline of outlines) {
    for (const [x] of outline) {
      left = Math.min(left, x);
      right = Math.max(right, x);
    }
  }
  return { left, right, outlines };
}

/** Zet de regel met het midden op x = 0 en de hoofdletters rond hoogte `y`. */
function place(line: Line, scale: number, y: number): Vec2[][] {
  const middle = (line.left + line.right) / 2;
  return line.outlines.map((outline) =>
    outline.map(([px, py]): Vec2 => [(px - middle) * scale, (py - CAPITAL / 2) * scale + y]),
  );
}

/** Deel van de omtrek dat je van voren goed ziet, en het deel dat een lange naam hooguit krijgt. */
const IN_VIEW = 0.29;
const AT_MOST = 0.88;
/** Een naam wordt kleiner om in beeld te blijven, maar hoofdletters niet kleiner dan dit (in mm). */
const READABLE = 7;

/** De naam op één regel rond een deksel, zo groot als past en liefst van voren in één keer te lezen. */
export function layOutName(name: string, around: number, capital: number): Vec2[][] {
  if (name === "") return [];
  const line = setLine(name);
  const width = line.right - line.left;
  const fine = finest(name);
  // Met een fijn accent mag de naam verder om de deksel lopen, zodat het accent dik genoeg blijft.
  const inView = Math.max(READABLE / CAPITAL, (around * IN_VIEW) / width, fine ? fine.scale * 1.001 : 0);
  const scale = Math.min(capital / CAPITAL, inView, (around * AT_MOST) / width);
  if (scale * CAPITAL < SMALLEST) {
    throw new Error("This name is too long for this box. Make the box wider or the name shorter.");
  }
  if (fine && scale < fine.scale) throw tooThin(fine.letter, "name");
  return place(line, scale, 0);
}

/** De boodschap over één of meer regels, zo groot als past in een cirkel. */
export function layOutMessage(message: string, radius: number, capital: number): Vec2[][] {
  if (message === "") return [];
  let best: { scale: number; lines: Line[] } | undefined;
  for (const texts of waysToBreak(message.split(" "), 5)) {
    const lines = texts.map(setLine);
    const scale = Math.min(capital / CAPITAL, fitCircle(lines, radius));
    if (!best || scale > best.scale * 1.001) best = { scale, lines };
  }
  if (!best || best.scale * CAPITAL < SMALLEST) {
    throw new Error("This message is too long for this lid. Make the box wider or the message shorter.");
  }
  const fine = finest(message);
  if (fine && best.scale < fine.scale) throw tooThin(fine.letter, "message");
  const { scale, lines } = best;
  return lines.flatMap((line, i) => place(line, scale, heightOf(i, lines.length) * scale));
}

/** Hoe hoog het midden van regel `i` staat, bij lettergrootte 1. */
function heightOf(i: number, count: number): number {
  return ((count - 1) / 2 - i) * LINE;
}

/** Grootste lettergrootte waarbij alle punten binnen de cirkel vallen. */
function fitCircle(lines: Line[], radius: number): number {
  let farthest = 0;
  lines.forEach((line, i) => {
    for (const outline of place(line, 1, heightOf(i, lines.length))) {
      for (const [x, y] of outline) farthest = Math.max(farthest, Math.hypot(x, y));
    }
  });
  return radius / farthest;
}

/** Alle manieren om woorden over hooguit `most` regels te verdelen, zonder overduidelijk scheve. */
function waysToBreak(words: string[], most: number): string[][] {
  const ways: string[][] = [];
  for (let count = 1; count <= Math.min(most, words.length); count++) {
    // Vul regels tot een vaste breedte. De smalste breedte die in `count` regels past, is het best verdeeld.
    const lengths = words.map((word) => setLine(word).right);
    let low = Math.max(...lengths), high = lengths.reduce((sum, length) => sum + length + 0.3, 0);
    let lines = fill(words, high);
    for (let i = 0; i < 20; i++) {
      const middle = (low + high) / 2;
      const attempt = fill(words, middle);
      if (attempt.length <= count) {
        high = middle;
        lines = attempt;
      } else {
        low = middle;
      }
    }
    ways.push(lines);
  }
  return ways;
}

function fill(words: string[], width: number): string[] {
  const lines: string[] = [];
  for (const word of words) {
    const longer = lines.length > 0 ? `${lines[lines.length - 1]} ${word}` : word;
    if (lines.length > 0 && setLine(longer).right <= width) lines[lines.length - 1] = longer;
    else lines.push(word);
  }
  return lines;
}
