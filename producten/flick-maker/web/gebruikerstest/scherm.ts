import { createHash } from "node:crypto";
import { existsSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { createServer, type Server } from "node:http";
import { createRequire } from "node:module";
import { extname, join, resolve, sep } from "node:path";
import type { Browser, BrowserContextOptions, Locator, Page } from "playwright";
import { leesStl, uitpakken, type Bestand } from "./stl";

const { chromium } = createRequire(import.meta.url)("playwright") as typeof import("playwright");

/** Map met het gebouwde programma. Andere map testen: FLICK_DIST=/pad npm test */
export const DIST = resolve(process.env.FLICK_DIST ?? join(import.meta.dirname, "../dist"));
export const COMPUTER: BrowserContextOptions = { viewport: { width: 1366, height: 768 } };
export const TELEFOON: BrowserContextOptions = {
  viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2,
};
export const VORMEN = { zwaard: /sword|zwaard|blade/i, staf: /staff|staf|wand/i, hart: /heart|hart/i };
export type Vorm = keyof typeof VORMEN;

const SOORT: Record<string, string> = {
  ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css",
  ".wasm": "application/wasm", ".json": "application/json", ".svg": "image/svg+xml", ".png": "image/png",
};

export async function start(): Promise<{ browser: Browser; url: string; stop(): Promise<void> }> {
  if (!existsSync(join(DIST, "index.html"))) throw new Error(`Geen index.html in ${DIST}. Bouw het programma eerst.`);
  const server: Server = createServer(async (vraag, antwoord) => {
    const pad = decodeURIComponent(new URL(vraag.url!, "http://x").pathname);
    const bestand = join(DIST, pad.endsWith("/") ? `${pad}index.html` : pad);
    try {
      if (!bestand.startsWith(DIST + sep)) throw new Error("buiten de map");
      const inhoud = await readFile(bestand);
      antwoord.writeHead(200, { "content-type": SOORT[extname(bestand)] ?? "application/octet-stream" }).end(inhoud);
    } catch {
      antwoord.writeHead(404).end();
    }
  });
  await new Promise<void>((klaar) => server.listen(0, "127.0.0.1", klaar));
  const browser = await chromium.launch({ args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"] });
  return {
    browser,
    url: `http://127.0.0.1:${(server.address() as { port: number }).port}/`,
    async stop() { await browser.close(); server.closeAllConnections(); server.close(); },
  };
}

export type Klachten = { fouten: string[]; buiten: string[] };

export async function open(browser: Browser, url: string, opties: BrowserContextOptions = COMPUTER) {
  const context = await browser.newContext({ acceptDownloads: true, ...opties });
  const page = await context.newPage();
  const klachten: Klachten = { fouten: [], buiten: [] };
  page.on("pageerror", (fout) => klachten.fouten.push(String(fout)));
  page.on("console", (regel) => {
    if (regel.type() === "error" && !/favicon/.test(regel.location().url)) klachten.fouten.push(regel.text());
  });
  const thuis = new URL(url).origin;
  page.on("request", (vraag) => {
    if (/^https?:/.test(vraag.url()) && new URL(vraag.url()).origin !== thuis) klachten.buiten.push(vraag.url());
  });
  await page.goto(url);
  await beeld(page).waitFor({ state: "visible", timeout: 15_000 });
  await downloadKnop(page).waitFor({ state: "visible", timeout: 15_000 });
  await page.waitForTimeout(1500);
  return { context, page, klachten };
}

// Zoals een gebruiker zoekt: op wat er staat, niet op namen in de code.
export const beeld = (page: Page): Locator => page.locator("canvas").first();
export const naamveld = (page: Page): Locator => page.getByRole("textbox").first();
export const flickKnop = (page: Page): Locator => page.getByRole("button", { name: /flick/i }).first();
export const downloadKnop = (page: Page): Locator =>
  page.getByRole("button", { name: /download|stl/i }).or(page.getByRole("link", { name: /download|stl/i })).first();

export async function kiesVorm(page: Page, vorm: Vorm): Promise<void> {
  const name = VORMEN[vorm];
  for (const rol of ["radio", "button", "tab", "option"] as const) {
    const keuze = page.getByRole(rol, { name }).first();
    if ((await keuze.count()) === 0) continue;
    if (rol === "option") {
      const waarde = await keuze.getAttribute("value");
      await page.locator("select").first().selectOption(waarde ?? (await keuze.innerText()));
    } else if (rol === "radio" && !(await keuze.isVisible())) {
      await page.locator("label").filter({ hasText: name }).first().click();
    } else {
      // Een verstopt keuzerondje zit onder zijn plaatje: klik op de plek zelf, net als een vinger.
      await keuze.scrollIntoViewIfNeeded();
      const vak = (await keuze.boundingBox())!;
      await page.mouse.click(vak.x + vak.width / 2, vak.y + vak.height / 2);
    }
    await page.waitForTimeout(600);
    return;
  }
  throw new Error(`Geen keuze gevonden voor ${vorm}.`);
}

export async function typNaam(page: Page, naam: string): Promise<void> {
  await naamveld(page).fill("");
  await naamveld(page).pressSequentially(naam);
  await page.waitForTimeout(600);
}

/** Klikt op downloaden en geeft alle bestanden terug, ook uit een zip. */
export async function download(page: Page, wacht = 15_000): Promise<Bestand[]> {
  const eerste = page.waitForEvent("download", { timeout: wacht });
  eerste.catch(() => {});
  const gevangen: Promise<Bestand>[] = [];
  const vang = (d: import("playwright").Download) =>
    gevangen.push(d.path().then(async (pad) => ({ naam: d.suggestedFilename(), inhoud: await readFile(pad) })));
  page.on("download", vang);
  try {
    await downloadKnop(page).click();
    await eerste;
    await page.waitForTimeout(700);
  } finally {
    page.off("download", vang);
  }
  return Promise.all(gevangen);
}

export async function downloadDelen(page: Page) {
  const bestanden = await download(page);
  return bestanden.flatMap(uitpakken).filter((b) => /\.stl$/i.test(b.naam)).map(leesStl);
}

export const vingerafdruk = (delen: { positions: Float32Array }[]): string => {
  const som = createHash("sha256");
  for (const { positions } of delen) som.update(new Uint8Array(positions.buffer, positions.byteOffset, positions.byteLength));
  return som.digest("hex");
};

/** Deel van de beeldpunten dat zichtbaar anders is, van 0 tot 1. */
export const verschil = (page: Page, a: Buffer, b: Buffer): Promise<number> => vergelijk(page, a, b);

/** Deel van het beeld dat afwijkt van de linkerrand op dezelfde hoogte, dus geen achtergrond is. */
export const vulling = (page: Page, a: Buffer): Promise<number> => vergelijk(page, a);

async function vergelijk(page: Page, ...fotos: Buffer[]): Promise<number> {
  const hulp = await page.context().newPage();
  try {
    return await hulp.evaluate(async (platen) => {
      const [x, y] = await Promise.all(platen.map(async (plaat) => {
        const img = new Image();
        img.src = `data:image/png;base64,${plaat}`;
        await img.decode();
        const vlak = document.createElement("canvas");
        vlak.width = img.width;
        vlak.height = img.height;
        const pen = vlak.getContext("2d")!;
        pen.drawImage(img, 0, 0);
        return pen.getImageData(0, 0, img.width, img.height);
      })) as [ImageData, ImageData?];
      if (y && x.data.length !== y.data.length) return 1;
      const rij = x.width * 4;
      let anders = 0;
      for (let i = 0; i < x.data.length; i += 4) {
        const ander = y ? y.data : x.data, j = y ? i : i - (i % rij);
        if ([0, 1, 2].reduce((som, k) => som + Math.abs(x.data[i + k]! - ander[j + k]!), 0) > 24) anders++;
      }
      return anders / (x.data.length / 4);
    }, fotos.map((f) => f.toString("base64")));
  } finally {
    await hulp.close();
  }
}

export const foto = (page: Page): Promise<Buffer> => beeld(page).screenshot();
