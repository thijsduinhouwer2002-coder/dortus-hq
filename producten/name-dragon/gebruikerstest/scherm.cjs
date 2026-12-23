// Test de pagina als gebruiker, zonder internet.
// node scherm.cjs <pagina.html> <map voor plaatjes en STL's>
const { chromium, devices } = require("playwright");
const fs = require("fs");
const path = require("path");

const page_ = path.resolve(process.argv[2]);
const out = path.resolve(process.argv[3]);
fs.mkdirSync(out, { recursive: true });
let fouten = 0;
const maakMeld = (regels) => (goed, wat, extra = "") => {
  if (!goed) fouten++;
  regels.push(`${goed ? "goed" : "FOUT"}  ${wat}${extra === "" ? "" : `  [${extra}]`}`);
};

// Wat iemand typt en wat er op de draak hoort te staan. Met accent of met de kale letter is allebei goed,
// een letter weglaten niet.
const kaal = (t) => t.normalize("NFD").replace(/\p{M}/gu, "").replace(/Ø/g, "O").replace(/Ł/g, "L").replace(/ẞ|ß/g, "SS");
const NAMEN = [
  ["emma", "EMMA"],
  ["Zoë", "ZOE"],
  ["José", "JOSE"],
  ["Søren", "SOREN"],
  ["Łukasz", "LUKASZ"],
  ["Strauß", "STRAUSS"],
  ["  Bo  ", "BO"],
  ["J", "J"],
  ["Mary Jane", "MARY JANE"],
  ["Maximiliaan", "MAXIMILIAAN"],
];
const VREEMD = ["", "   ", "123", "😀🐉", "李小龙", "Александр", "<img src=x onerror=alert(1)>", "Christopher-Alexander van den Berg", "../../x", "Anne-Sophie", "O'Neil"];

async function open(browser, opties) {
  const context = await browser.newContext({ acceptDownloads: true, ...opties });
  const buiten = [];
  await context.route(/^https?:/, (r) => (buiten.push(r.request().url()), r.abort()));
  await context.setOffline(true);
  const page = await context.newPage();
  const klachten = [];
  page.on("pageerror", (e) => klachten.push(e.message));
  page.on("console", (m) => m.type() === "error" && klachten.push(m.text()));
  const start = Date.now();
  await page.goto("file://" + page_);
  await page.waitForFunction(() => {
    const b = [...document.querySelectorAll("button")].find((x) => /download/i.test(x.textContent));
    return b && !b.disabled;
  }, null, { timeout: 60000 });
  return { context, page, klachten, buiten, klaar: Date.now() - start };
}

async function typ(page, tekst) {
  await page.locator("#name").fill("");
  await page.locator("#name").pressSequentially(tekst, { delay: 15 });
  await page.waitForTimeout(150);
  await page.waitForFunction(() => !document.querySelector("[aria-busy=true]"), null, { timeout: 60000 });
  await page.waitForTimeout(400);
}

const staat = (page) =>
  page.evaluate(() => {
    const b = [...document.querySelectorAll("button")].find((x) => /download/i.test(x.textContent));
    return {
      veld: document.querySelector("#name").value,
      uitleg: [...document.querySelectorAll(".hint,.message")].map((x) => x.textContent).filter(Boolean).join(" | "),
      maat: document.querySelector(".size")?.textContent ?? "",
      uit: b.disabled,
    };
  });

async function bewaar(page, als) {
  const wacht = page.waitForEvent("download", { timeout: 60000 });
  await page.getByRole("button", { name: /download/i }).click();
  const bestand = await wacht;
  await bestand.saveAs(path.join(out, als));
  return bestand.suggestedFilename();
}

(async () => {
  const browser = await chromium.launch({ args: ["--use-gl=swiftshader", "--enable-unsafe-swiftshader"] });

  const computer = async (regels) => {
  const meld = maakMeld(regels);
  const c = await open(browser, { viewport: { width: 1280, height: 760 } });
  meld(c.klaar < 5000, "klaar voor gebruik binnen 5 seconden", `${c.klaar} ms`);
  await c.page.waitForTimeout(1500);
  await c.page.screenshot({ path: path.join(out, "computer.png") });
  for (const [in_, hoort] of NAMEN) {
    await typ(c.page, in_);
    const s = await staat(c.page);
    meld(kaal(s.veld.trim().toUpperCase()) === hoort && s.uitleg === "", `"${in_}" wordt ${hoort}, zonder melding`, `veld: "${s.veld}", uitleg: "${s.uitleg}", ${s.maat}`);
  }
  for (const in_ of VREEMD) {
    await typ(c.page, in_);
    const s = await staat(c.page);
    // Alles blijft staan, of er staat bij wat er niet kan. Nooit stilletjes iets weglaten.
    const heel = in_.trim() !== "" && s.veld.trim() === in_.trim().toUpperCase();
    meld(heel || s.uitleg !== "", `"${in_}" blijft heel of geeft uitleg`, `veld: "${s.veld}", uitleg: "${s.uitleg}", download ${s.uit ? "uit" : "aan"}`);
  }
  await c.page.locator("#name").fill("Christopher-Alexander van den Berg");
  await c.page.waitForTimeout(500);
  const plak = await staat(c.page);
  meld(plak.uitleg !== "", "lange naam plakken geeft uitleg", `veld: "${plak.veld}", uitleg: "${plak.uitleg}"`);

  const maten = [];
  for (const [naam, als] of [["EMMA", "emma"], ["J", "j"], ["ZOË", "zoe"], ["", "leeg"], ["MARY JANE", "maryjane"], ["WWWWWWWWWWWWWWWWWWWW", "lang"]]) {
    await typ(c.page, naam);
    const s = await staat(c.page);
    if (s.uit) { regels.push(`info  "${naam}": download staat uit`); continue; }
    const heet = await bewaar(c.page, als + ".stl");
    maten.push(`${als}: ${s.maat} -> ${heet}`);
  }
  regels.push(maten.join("\n"));
  await c.page.screenshot({ path: path.join(out, "computer-lang.png") });
  // De grootste en kleinste stand van elke schuif.
  await typ(c.page, "EMMA");
  await c.page.evaluate(() => document.querySelectorAll("details").forEach((d) => (d.open = true)));
  const schuiven = c.page.locator("input[type=range]");
  for (let i = 0; i < (await schuiven.count()); i++) {
    for (const kant of ["min", "max"]) {
      await schuiven.nth(i).evaluate((n, k) => { n.dataset.was ??= n.value; n.value = n[k]; n.dispatchEvent(new Event("input", { bubbles: true })); }, kant);
      await c.page.waitForTimeout(1200);
      await bewaar(c.page, `schuif${i}-${kant}.stl`);
      regels.push(`info  schuif ${i} ${kant}: ${(await staat(c.page)).maat}`);
    }
    await schuiven.nth(i).evaluate((n) => { n.value = n.dataset.was; n.dispatchEvent(new Event("input", { bubbles: true })); });
  }
  // Snel wijzigen en meteen downloaden: het bestand moet de laatste naam hebben.
  await c.page.locator("#name").fill("");
  await c.page.locator("#name").pressSequentially("ALEXANDRA", { delay: 5 });
  const snel = await bewaar(c.page, "snel.stl");
  meld(/alexandra/.test(snel), "meteen downloaden geeft de laatste naam", snel);
  await c.page.locator("#name").fill("ABCDEFGHIJKLMNOPQRSTUVWXYZ");
  regels.push(`info  26 letters -> "${(await staat(c.page)).veld}" ${await bewaar(c.page, "alfabet.stl")}`);
  await c.page.waitForTimeout(500);
  await c.page.screenshot({ path: path.join(out, "computer-alfabet.png") });
  await typ(c.page, "EMMA");
  const knop = c.page.getByRole("button", { name: /as printed|print/i }).first();
  if (await knop.count()) {
    await knop.click();
    await c.page.waitForTimeout(2500);
    await c.page.screenshot({ path: path.join(out, "computer-print.png") });
  }
  meld(c.klachten.length === 0, "geen foutmeldingen", c.klachten.slice(0, 3).join(" / "));
  meld(c.buiten.length === 0, "vraagt niets van internet", c.buiten.slice(0, 3).join(" "));
  await c.context.close();
  };

  const TELEFOONS = [
    ["iphone", devices["iPhone 13"]],
    ["klein", { ...devices["iPhone SE"] }],
    ["liggend", devices["iPhone 13 landscape"]],
  ];
  const telefoon = ([naam, opties]) => async (regels) => {
    const meld = maakMeld(regels);
    const { defaultBrowserType, ...rest } = opties;
    const t = await open(browser, rest);
    await t.page.waitForTimeout(1200);
    await t.page.screenshot({ path: path.join(out, `telefoon-${naam}.png`) });
    const m = await t.page.evaluate(() => {
      const w = innerWidth, h = innerHeight;
      // Echt aan te raken: niet buiten beeld en niet onder iets anders.
      const zicht = (n) => {
        const r = n.getBoundingClientRect();
        return [r.top + 4, r.bottom - 4].every((y) => n.contains(document.elementFromPoint(r.left + r.width / 2, y)));
      };
      const b = [...document.querySelectorAll("button")].find((x) => /download/i.test(x.textContent));
      const klein = [...document.querySelectorAll("button,input,label")].map((n) => [n, n.getBoundingClientRect()])
        .filter(([n, r]) => n.tagName === "BUTTON" && r.width > 0 && (r.height < 44 || r.width < 44)).map(([n]) => n.textContent);
      return { breed: document.documentElement.scrollWidth - w, naam: zicht(document.querySelector("#name")), knop: zicht(b),
        letters: parseFloat(getComputedStyle(document.querySelector("#name")).fontSize), klein,
        doek: document.querySelector("canvas").getBoundingClientRect().height / h };
    });
    meld(m.breed <= 0, "niets steekt opzij buiten het scherm", `${m.breed} px`);
    meld(m.naam, "naamveld meteen in beeld");
    meld(m.knop, "downloadknop meteen in beeld");
    meld(m.letters >= 16, "naamveld zoomt niet in op iPhone", `${m.letters} px`);
    meld(m.klein.length === 0, "knoppen groot genoeg voor een duim", m.klein.join(", "));
    meld(m.doek >= 0.3, "voorbeeld is groot genoeg", `${Math.round(m.doek * 100)}% van de hoogte`);
    // Laag venster, zoals in browsers die de pagina inkorten bij een open toetsenbord. Naam en draak moeten samen te zien zijn.
    if (naam !== "liggend") {
      const v = t.page.viewportSize();
      await t.page.locator("#name").tap();
      await t.page.setViewportSize({ width: v.width, height: v.height - 300 });
      await t.page.locator("#name").scrollIntoViewIfNeeded();
      await t.page.waitForTimeout(600);
      await t.page.screenshot({ path: path.join(out, `telefoon-${naam}-toetsenbord.png`) });
      const k = await t.page.evaluate(() => {
        const r = document.querySelector("#name").getBoundingClientRect();
        const boven = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
        return { vrij: boven?.id === "name", top: r.top, bottom: r.bottom, h: innerHeight };
      });
      meld(k.vrij, "naamveld niet bedekt in een laag venster", JSON.stringify(k));
      await t.page.setViewportSize(v);
    }
    await bewaar(t.page, `telefoon-${naam}.stl`);
    meld(t.klachten.length === 0, "geen foutmeldingen", t.klachten.slice(0, 3).join(" / "));
    await t.context.close();
  };
  const taken = [["Computer", computer], ...TELEFOONS.map((t) => [`Telefoon: ${t[0]}`, telefoon(t)])];
  await Promise.all(taken.map(async ([kop, taak]) => {
    const regels = [];
    try { await taak(regels); } catch (e) { fouten++; regels.push(`FOUT  test stopte: ${e.message}`); }
    console.log(`\n== ${kop}\n${regels.join("\n")}`);
  }));
  await browser.close();
  console.log(`\n${fouten} fouten`);
  process.exit(fouten ? 1 : 0);
})();
