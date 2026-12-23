import font from "./letters.json";

/** Iets extra ruimte tussen de letters, zodat ze op een kleine print los van elkaar blijven. */
const SPACING = 60;

type Glyph = [number, ...number[][]];
const glyphs = font.glyphs as unknown as Record<string, Glyph>;

/** Haalt weg wat niet in het lettertype zit, zoals emoji. */
export function readable(text: string): { text: string; skipped: string[] } {
  const all = [...text.normalize("NFC").replace(/\s+/g, " ").trim()];
  const good = all.filter((c) => glyphs[c]);
  return { text: good.join("").replace(/ +/g, " ").trim(), skipped: [...new Set(all.filter((c) => !glyphs[c]))] };
}

/** Omtrekken van een tekst met hoofdletters van 1 hoog, beginnend op x = 0 en de voet op y = 0. */
export function outlines(text: string): [number, number][][] {
  const scale = 1 / font.capHeight;
  const result: [number, number][][] = [];
  let x = 0;
  for (const c of text) {
    const [advance, ...contours] = glyphs[c]!;
    for (const flat of contours) {
      const points: [number, number][] = [];
      for (let i = 0; i < flat.length; i += 2) points.push([(x + flat[i]!) * scale, flat[i + 1]! * scale]);
      result.push(points);
    }
    x += advance + SPACING;
  }
  return result;
}
