import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { afterAll, beforeAll, describe, expect, test } from "vitest";
import { DIST, download, naamveld, open, start, TELEFOON, typNaam, vingerafdruk } from "./scherm";
import { fouten, leesStl, stukken, uitpakken } from "./stl";
import { klemmen } from "./uitschuiven";

const html = await readFile(join(DIST, "index.html"), "utf8");

// Alleen voor het speelgoed: FLICK_DIST=../dist-toys npm test
describe.skipIf(!/<title>[^<]*toys/i.test(html))("speelgoed", () => {
  let wereld: Awaited<ReturnType<typeof start>>;
  beforeAll(async () => { wereld = await start(); });
  afterAll(async () => { await wereld?.stop(); });

  // "kling" komt nog wel voor, als naam in de code van de rekenkern. Dat ziet een bezoeker niet.
  test("in de hele pagina staat geen Engels woord over wapens", () => {
    expect(html.match(/sword|blade|knight|katana|dagger|weapon/gi) ?? []).toEqual([]);
  });

  test("cadeauzoeker: zet een naam op de vaas en krijgt dichte, losse delen die in elkaar passen", async () => {
    const { page, context, klachten } = await open(wereld.browser, wereld.url, TELEFOON);
    const delen = async (naam: string) => {
      await typNaam(page, naam);
      return new Map((await download(page, 60_000)).flatMap(uitpakken).map((b) => [b.naam.split(/[-.]/)[0], leesStl(b)] as const));
    };
    const emma = await delen("Emma"), hartje = await delen("I ♥ you");
    expect([...emma.keys()].sort()).toEqual(["rose", "stem", "vase"]);
    for (const deel of [...emma.values(), ...hartje.values()]) expect(fouten([deel])).toEqual([]);
    expect(vingerafdruk([emma.get("vase")!])).not.toBe(vingerafdruk([hartje.get("vase")!]));
    // Ook als de printer de wanden iets dikker maakt, klemt elke buis en blijft er genoeg in zitten.
    const klem = klemmen(stukken(emma.get("stem")!), 0.1);
    expect(klem).toHaveLength(3);
    for (const { overlap } of klem) expect(overlap).toBeGreaterThan(20);
    expect(klachten).toEqual({ fouten: [], buiten: [] });
    await context.close();
  });

  for (const speelgoed of [/rose/i, /wand/i]) {
    test(`verkoper: elke naam uit de lijst krijgt een eigen bestand (${speelgoed.source})`, async () => {
      const { page, context } = await open(wereld.browser, wereld.url, TELEFOON);
      await page.locator("label").filter({ hasText: speelgoed }).first().click();
      await page.getByText(/many names/i).first().click();
      await page.getByLabel("Names").fill("Emma\nZoë\nMaximiliaan");
      const klaar = page.waitForEvent("download", { timeout: 60_000 });
      await page.getByRole("button", { name: /make all/i }).click();
      const zip = await klaar;
      const delen = uitpakken({ naam: zip.suggestedFilename(), inhoud: await readFile(await zip.path()) });
      const eigen = delen.filter((b) => /^\d.*\.stl$/.test(b.naam)).map(leesStl);
      expect(eigen).toHaveLength(3);
      expect(new Set(eigen.map((deel) => vingerafdruk([deel]))).size).toBe(3);
      await context.close();
    });
  }

  test("een aanzoek past helemaal op de vaas en wordt niet stil afgekapt", async () => {
    const { page, context } = await open(wereld.browser, wereld.url, TELEFOON);
    await typNaam(page, "Will you marry me");
    expect(await naamveld(page).inputValue()).toBe("Will you marry me");
    const [bestand] = (await download(page, 60_000)).flatMap(uitpakken).filter((b) => b.naam.startsWith("vase"));
    expect(bestand!.naam).toBe("vase-willyoumarryme.stl");
    expect(fouten([leesStl(bestand!)])).toEqual([]);
    await context.close();
  });

  test("een te lange tekst geeft uitleg, en daarna werkt een korte weer", async () => {
    const { page, context } = await open(wereld.browser, wereld.url, TELEFOON);
    await typNaam(page, "Will you marry me tomorrow");
    await page.getByText(/too long/i).first().waitFor({ state: "visible", timeout: 15_000 });
    await naamveld(page).fill("Mia");
    expect((await download(page, 60_000)).length).toBe(1);
    await context.close();
  });
});
