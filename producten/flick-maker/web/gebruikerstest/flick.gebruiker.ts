import { join } from "node:path";
import { pathToFileURL } from "node:url";
import { afterAll, beforeAll, describe, expect, test } from "vitest";
import {
  beeld, COMPUTER, DIST, download, downloadDelen, downloadKnop, flickKnop, foto, kiesVorm, naamveld, open, start,
  TELEFOON, typNaam, verschil, vingerafdruk, vulling, VORMEN, type Vorm,
} from "./scherm";
import { fouten, maat, stukken } from "./stl";
import { klemmen } from "./uitschuiven";

let wereld: Awaited<ReturnType<typeof start>>;
beforeAll(async () => { wereld = await start(); });
afterAll(async () => { await wereld?.stop(); });

const vormen = Object.keys(VORMEN) as Vorm[];
const zichtbareTekst = (page: import("playwright").Page) => page.locator("body").innerText();

describe("eerste vijf seconden", () => {
  for (const [toestel, opties] of [["computer", COMPUTER], ["telefoon", TELEFOON]] as const) {
    test(`${toestel}: groot voorbeeld en de Flick-knop staan meteen in beeld`, async () => {
      const { page, context, klachten } = await open(wereld.browser, wereld.url, opties);
      const scherm = opties.viewport!;
      const vak = (await beeld(page).boundingBox())!;
      const zicht = (Math.min(vak.y + vak.height, scherm.height) - Math.max(vak.y, 0)) * Math.min(vak.width, scherm.width);
      expect(zicht / (scherm.width * scherm.height), "deel van het scherm voor het 3D-beeld").toBeGreaterThan(0.35);
      const knop = (await flickKnop(page).boundingBox())!;
      expect(knop.y + knop.height, "onderkant Flick-knop").toBeLessThanOrEqual(scherm.height);
      if (toestel === "computer") {
        for (const deel of [naamveld(page), downloadKnop(page)]) {
          const plek = (await deel.boundingBox())!;
          expect(plek.y + plek.height, "zichtbaar zonder scrollen").toBeLessThanOrEqual(scherm.height);
        }
      }
      expect(klachten).toEqual({ fouten: [], buiten: [] });
      await context.close();
    });
  }

  test("er staat iets in het 3D-beeld", async () => {
    const { page, context } = await open(wereld.browser, wereld.url);
    expect(await vulling(page, await foto(page)), "deel van het beeld dat geen achtergrond is").toBeGreaterThan(0.03);
    await context.close();
  });
});

describe("bedienen", () => {
  test("elke vorm geeft een ander beeld en een ander bestand", async () => {
    const { page, context } = await open(wereld.browser, wereld.url);
    const afdrukken = new Set<string>();
    for (const vorm of vormen) {
      await kiesVorm(page, vorm);
      afdrukken.add(vingerafdruk(await downloadDelen(page)));
    }
    expect(afdrukken.size).toBe(vormen.length);
    await context.close();
  });

  test("een andere naam komt echt in het bestand", async () => {
    const { page, context } = await open(wereld.browser, wereld.url);
    await typNaam(page, "EMMA");
    const emma = vingerafdruk(await downloadDelen(page));
    await typNaam(page, "NOAH");
    expect(vingerafdruk(await downloadDelen(page))).not.toBe(emma);
    await context.close();
  });

  test("meteen na het typen downloaden geeft de nieuwe naam, niet de oude", async () => {
    const { page, context } = await open(wereld.browser, wereld.url);
    await typNaam(page, "EMMA");
    await naamveld(page).fill("NOAH");
    const snel = vingerafdruk(await downloadDelen(page));
    await page.waitForTimeout(2000);
    expect(snel).toBe(vingerafdruk(await downloadDelen(page)));
    await context.close();
  });

  test("slepen draait het model", async () => {
    const { page, context } = await open(wereld.browser, wereld.url);
    const vak = (await beeld(page).boundingBox())!;
    const x = vak.x + vak.width / 2, y = vak.y + vak.height / 2;
    const rust1 = await foto(page);
    await page.waitForTimeout(500);
    const voor = await foto(page);
    const vanzelf = await verschil(page, rust1, voor);
    await page.mouse.move(x, y);
    await page.mouse.down();
    await page.mouse.move(x + 200, y + 60, { steps: 10 });
    await page.mouse.up();
    await page.waitForTimeout(500);
    expect(await verschil(page, voor, await foto(page))).toBeGreaterThan(Math.max(0.01, vanzelf * 1.5));
    await context.close();
  });

  for (const vorm of vormen) {
    test(`${vorm}: Flick laat de beweging zien, ook na tien keer drukken`, async () => {
      const { page, context, klachten } = await open(wereld.browser, wereld.url);
      await kiesVorm(page, vorm);
      await page.waitForTimeout(1500);
      const voor = await foto(page);
      await page.waitForTimeout(400);
      const vanzelf = await verschil(page, voor, await foto(page));
      await flickKnop(page).click();
      let meest = 0;
      for (let i = 0; i < 8; i++) {
        meest = Math.max(meest, await verschil(page, voor, await foto(page)));
        await page.waitForTimeout(150);
      }
      expect(meest).toBeGreaterThan(Math.max(0.01, vanzelf * 1.5));
      for (let i = 0; i < 10; i++) await flickKnop(page).click();
      await page.waitForTimeout(500);
      expect(klachten.fouten).toEqual([]);
      await context.close();
    });
  }

  test("Enter in het naamveld herlaadt de pagina niet", async () => {
    const { page, context } = await open(wereld.browser, wereld.url);
    await typNaam(page, "EMMA");
    let herladen = false;
    page.on("load", () => { herladen = true; });
    await naamveld(page).press("Enter");
    await page.waitForTimeout(500);
    expect(herladen).toBe(false);
    expect(await naamveld(page).inputValue()).toMatch(/emma/i);
    await context.close();
  });
});

describe("printbestand", () => {
  for (const vorm of vormen) {
    for (const naam of ["EMMA", "", "Bo", "MAXIMILIAAN"]) {
      test(`${vorm} met naam "${naam}": dicht, los van elkaar en past op het bed`, async () => {
        const { page, context } = await open(wereld.browser, wereld.url);
        await kiesVorm(page, vorm);
        await typNaam(page, naam);
        const begin = Date.now();
        const delen = await downloadDelen(page);
        expect(Date.now() - begin, "tijd in ms").toBeLessThan(10_000);
        expect(delen.length).toBeGreaterThan(0);
        expect(fouten(delen).map((f) => f.message)).toEqual([]);
        expect(delen.flatMap(stukken).length, "minstens een greep en een uitschuivend stuk").toBeGreaterThan(1);
        for (const deel of delen) {
          const { min, size } = maat(deel.positions);
          expect(Math.abs(min[2]!), `${deel.name} ligt op het bed`).toBeLessThan(0.01);
          for (const s of size) expect(s, `${deel.name} past in 180 mm`).toBeLessThanOrEqual(180);
        }
        await context.close();
      });
    }
  }
});

describe("uitschuiven in het echt", () => {
  for (const vorm of vormen) {
    test(`${vorm}: elk stuk komt eruit, klemt vast en valt niet los`, async () => {
      const { page, context } = await open(wereld.browser, wereld.url);
      await kiesVorm(page, vorm);
      await typNaam(page, "EMMA");
      const delen = await downloadDelen(page);
      const klem = klemmen(delen.flatMap(stukken));
      expect(klem.length, "stukken die in elkaar zitten").toBeGreaterThan(0);
      for (const [i, { slag, overlap }] of klem.entries()) {
        expect(slag, `stuk ${i + 1} schiet er helemaal uit`).toBeDefined();
        expect(slag, `stuk ${i + 1} komt er amper uit`).toBeGreaterThan(20);
        expect(overlap, `stuk ${i + 1} houdt te weinig vast`).toBeGreaterThanOrEqual(8);
      }
      await context.close();
    });
  }
});

describe("rare namen", () => {
  const namen = {
    "alleen spaties": "     ",
    "heel lang": "Wolfeschlegelsteinhausenbergerdorff de Derde van Nergenshuizen",
    accenten: "Zoë Çelik Ñandú",
    emoji: "Emma 🦄",
    "alleen emoji": "🦄🦄",
    Chinees: "李小龙",
    Arabisch: "محمد",
    code: "<img src=x onerror=alert(1)>",
    leestekens: "O'Brien & Co. #1!",
  };
  for (const [soort, naam] of Object.entries(namen)) {
    test(`${soort}: goed bestand, of een duidelijke uitleg`, async () => {
      const { page, context, klachten } = await open(wereld.browser, wereld.url);
      await typNaam(page, "");
      const leeg = vingerafdruk(await downloadDelen(page));
      const uitlegLeeg = await zichtbareTekst(page);
      await typNaam(page, naam);
      const uitleg = await zichtbareTekst(page);
      const gewijzigd = (await naamveld(page).inputValue()) !== naam;
      if (await downloadKnop(page).isEnabled()) {
        const delen = await downloadDelen(page);
        expect(fouten(delen).map((f) => f.message)).toEqual([]);
        // Verdwijnt de naam helemaal, dan moet de pagina dat zeggen.
        if (naam.trim() && vingerafdruk(delen) === leeg)
          expect(gewijzigd || uitleg !== uitlegLeeg, "naam valt weg zonder uitleg").toBe(true);
      } else {
        expect(uitleg, "knop uit zonder uitleg").not.toBe(uitlegLeeg);
      }
      expect(klachten.fouten).toEqual([]);
      await context.close();
    });
  }
});

describe("telefoon", () => {
  for (const breedte of [320, 390]) {
    test(`${breedte} breed: niets valt buiten beeld, knoppen zijn groot genoeg`, async () => {
      const { page, context } = await open(wereld.browser, wereld.url, { ...TELEFOON, viewport: { width: breedte, height: 700 } });
      expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth), "zijwaarts scrollen").toBeLessThanOrEqual(0);
      for (const knop of [flickKnop(page), downloadKnop(page), naamveld(page)]) {
        const vak = (await knop.boundingBox())!;
        expect(vak.height, "hoogte in beeldpunten").toBeGreaterThanOrEqual(40);
        expect(vak.x).toBeGreaterThanOrEqual(0);
        expect(vak.x + vak.width).toBeLessThanOrEqual(breedte);
      }
      const letters = await naamveld(page).evaluate((veld) => parseFloat(getComputedStyle(veld).fontSize));
      expect(letters, "onder 16 zoomt een iPhone vanzelf in").toBeGreaterThanOrEqual(16);
      await context.close();
    });
  }

  test("downloaden en Flick werken met een vinger", async () => {
    const { page, context, klachten } = await open(wereld.browser, wereld.url, TELEFOON);
    await flickKnop(page).tap();
    await downloadKnop(page).scrollIntoViewIfNeeded();
    expect((await download(page)).length).toBeGreaterThan(0);
    expect(klachten.fouten).toEqual([]);
    await context.close();
  });

  test("telefoon kantelen houdt het beeld passend", async () => {
    const { page, context } = await open(wereld.browser, wereld.url, TELEFOON);
    await page.setViewportSize({ width: 844, height: 390 });
    await page.waitForTimeout(600);
    const vak = (await beeld(page).boundingBox())!;
    expect(vak.width).toBeLessThanOrEqual(844);
    const { verhouding } = await beeld(page).evaluate((c) => {
      const vlak = c as HTMLCanvasElement;
      return { verhouding: vlak.width / vlak.height / (vlak.clientWidth / vlak.clientHeight) };
    });
    expect(Math.abs(verhouding - 1), "uitgerekt beeld").toBeLessThan(0.03);
    await context.close();
  });
});

describe("zonder internet", () => {
  test("na het laden werkt alles offline", async () => {
    const { page, context, klachten } = await open(wereld.browser, wereld.url);
    await context.setOffline(true);
    for (const vorm of vormen) {
      await kiesVorm(page, vorm);
      await typNaam(page, `Li ${vorm}`);
      await flickKnop(page).click();
      expect(fouten(await downloadDelen(page))).toEqual([]);
    }
    expect(klachten).toEqual({ fouten: [], buiten: [] });
    await context.close();
  });

  test("het bestand werkt ook als je het los opent, zonder server", async () => {
    const { page, context } = await open(wereld.browser, pathToFileURL(join(DIST, "index.html")).href);
    expect((await downloadDelen(page)).length).toBeGreaterThan(0);
    await context.close();
  });
});
