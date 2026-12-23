import { build } from "vite";
import { expect, test } from "vitest";

/** Het speelgoed moet overal te plaatsen zijn, ook waar wapens niet mogen. Dan mag er niets van de andere uitvoering in zitten. */
const FORBIDDEN = /sword|blade|knight|katana|dagger|weapon|zwaard|ridder/gi;

async function page(mode: string): Promise<string> {
  const result = await build({ mode, logLevel: "error", build: { write: false } });
  if (Array.isArray(result) || !("output" in result)) throw new Error("Unexpected build result");
  return result.output.map((file) => (file.type === "asset" ? String(file.source) : file.code)).join("\n");
}

test("the toys page has no word or code from the other version", async () => {
  // Plaatjes en lettertypen zijn een brij van letters, daar staat geen tekst in.
  const text = (await page("toys")).replace(/data:(?:image|font)\/[\w+-]+;base64,[A-Za-z0-9+/=]+/g, "");
  expect([...text.matchAll(FORBIDDEN)].map(({ index }) => text.slice(index - 30, index + 30))).toEqual([]);
}, 60_000);

test("the check itself notices those words", async () => {
  expect(await page("production")).toMatch(FORBIDDEN);
}, 60_000);
