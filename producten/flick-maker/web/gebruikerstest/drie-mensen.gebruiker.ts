import { readFile } from "node:fs/promises";
import { afterAll, beforeAll, expect, test } from "vitest";
import { checkModel } from "./check";
import { download, open, start, TELEFOON } from "./scherm";
import { fouten, leesStl, stukken, uitpakken } from "./stl";
import { klemmen } from "./uitschuiven";

let wereld: Awaited<ReturnType<typeof start>>;
beforeAll(async () => { wereld = await start(); });
afterAll(async () => { await wereld?.stop(); });

test("ouder: haalt het passtuk op, vult in wat er uitsteekt en krijgt een kling met die ruimte", async () => {
  const { page, context, klachten } = await open(wereld.browser, wereld.url);
  const passtuk = page.waitForEvent("download");
  await page.getByRole("button", { name: /print this first/i }).click();
  const buisjes = leesStl({ naam: "passtuk.stl", inhoud: await readFile(await (await passtuk).path()) });
  expect(fouten([buisjes])).toEqual([]);
  // Zoveel moet er op papier uitsteken als de printer precies print: 15, 20 en 25 mm.
  const slag = klemmen(stukken(buisjes)).map((k) => k.slag!).sort((a, b) => a - b);
  [15, 20, 25].forEach((mm, i) => expect(Math.abs(slag[i]! - mm)).toBeLessThanOrEqual(0.5));

  await page.getByText(/tubes are printed/i).click();
  for (const [buis, mm] of [["0.3", "11"], ["0.4", "16"], ["0.5", "21"]]) await page.getByLabel(`Tube ${buis}`, { exact: true }).fill(mm!);
  await page.waitForTimeout(2000);
  const kling = (await download(page)).flatMap(uitpakken).map(leesStl).find((deel) => stukken(deel).length > 1)!;
  expect(checkModel({ parts: [kling] }).clearance).toBeCloseTo(0.48, 2);
  expect(klachten).toEqual({ fouten: [], buiten: [] });
  await context.close();
});

test("verkoper: plakt een rommelige lijst op de telefoon en krijgt een bestand per goede naam", async () => {
  const { page, context, klachten } = await open(wereld.browser, wereld.url, TELEFOON);
  await page.getByText(/many names/i).first().click();
  await page.getByLabel("Names").fill("1. Emma\n\n2. Noah, Mila\nEmma\nChristopher-James\n🦄 Bo\n");
  const klaar = page.waitForEvent("download", { timeout: 60_000 });
  await page.getByRole("button", { name: /make all/i }).click();
  const zip = await klaar;
  const bestanden = uitpakken({ naam: zip.suggestedFilename(), inhoud: await readFile(await zip.path()) });
  const namen = bestanden.map((b) => b.naam).filter((naam) => /^\d/.test(naam));
  expect(namen).toEqual(["01-emma.stl", "02-noah.stl", "03-mila.stl", "04-emma.stl"]);
  for (const bestand of bestanden.filter((b) => b.naam.endsWith(".stl"))) expect(fouten([leesStl(bestand)])).toEqual([]);
  const tekst = await page.locator("body").innerText();
  expect(tekst).toContain("Christopher-James");
  expect(tekst).toContain("🦄");
  expect(klachten).toEqual({ fouten: [], buiten: [] });
  await context.close();
});
