import { CAP_HEIGHT, GLYPHS } from "./letters/glyphs";
import type { Point2 } from "./gear";

export const MAX_LETTERS = 12;

const HEART = "♥";
/** Tekens die mensen typen voor iets wat we wel hebben. */
const SAME: Record<string, string> = { "❤": HEART, "♡": HEART, "’": "'", "‘": "'", "–": "-", "—": "-", "ß": "SS", "ẞ": "SS" };
/** Tekens die op hun kop hetzelfde zijn. */
const HALF_TURN = new Set("HINOSXZ0689%:-+=/ИОФХЖ");

function heart(): number[] {
  const points: number[] = [];
  for (let i = 0; i < 72; i++) {
    const t = (i / 72) * 2 * Math.PI;
    const x = 16 * Math.sin(t) ** 3;
    const y = 13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t);
    points.push(x * (CAP_HEIGHT / 29), y * (CAP_HEIGHT / 29));
  }
  return points;
}

const shapes: Record<string, number[][]> = { ...GLYPHS, [HEART]: [heart()] };

function read(text: string): { letters: string; skipped: string[] } {
  let letters = "";
  const skipped: string[] = [];
  for (const typed of text.normalize("NFC").replace(/\s+/g, " ").trim()) {
    if (typed === "\ufe0f") continue; // hoort bij een emoji-hartje
    for (const char of (SAME[typed] ?? typed).toUpperCase()) {
      const plain = char.normalize("NFD")[0]!;
      if (char === " " || shapes[char]) letters += char;
      else if (shapes[plain]) letters += plain;
      else if (!/\p{M}/u.test(char) && !skipped.includes(typed)) skipped.push(typed);
    }
  }
  // Een overgeslagen teken kan een dubbele of losse spatie achterlaten.
  return { letters: letters.replace(/ +/g, " ").trim(), skipped };
}

/** Hoofdletters, alleen tekens die we kunnen maken, hooguit twaalf. */
export function cleanName(text: string): string {
  return [...read(text).letters].slice(0, MAX_LETTERS).join("").trim();
}

/** Tekens uit de tekst die we niet kunnen maken. */
export const skippedCharacters = (text: string): string[] => read(text).skipped;

/** Ziet dit teken er op zijn kop hetzelfde (of als een ander teken) uit? */
export const readsUpsideDown = (letter: string): boolean => HALF_TURN.has(letter.normalize("NFD")[0]!);

/**
 * Lijnen van een teken in millimeter, met het midden op 0, 0. Een gewone hoofdletter wordt `height` hoog,
 * brede letters en letters met een accent krimpen tot ze binnen een cirkel met straal `radius` passen.
 */
export function letterOutline(letter: string, height: number, radius: number): Point2[][] {
  const contours = shapes[letter] ?? [];
  let left = Infinity, right = -Infinity, low = Infinity, high = -Infinity;
  for (const contour of contours) {
    for (let i = 0; i < contour.length; i += 2) {
      left = Math.min(left, contour[i]!);
      right = Math.max(right, contour[i]!);
      low = Math.min(low, contour[i + 1]!);
      high = Math.max(high, contour[i + 1]!);
    }
  }
  const x = (left + right) / 2, y = (low + high) / 2;
  let far = 0;
  for (const contour of contours) {
    for (let i = 0; i < contour.length; i += 2) far = Math.max(far, Math.hypot(contour[i]! - x, contour[i + 1]! - y));
  }
  const scale = Math.min(height / CAP_HEIGHT, radius / far);
  return contours.map((contour) =>
    Array.from({ length: contour.length / 2 }, (_, i): Point2 => [
      (contour[i * 2]! - x) * scale, (contour[i * 2 + 1]! - y) * scale,
    ]));
}
