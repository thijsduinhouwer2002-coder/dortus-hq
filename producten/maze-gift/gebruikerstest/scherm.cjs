// Test de gebouwde pagina als gebruiker, zonder internet. Eindigt met code 1 als een eis niet klopt.
// Gebruik: node scherm.cjs <pad/naar/dist/index.html> <map voor beelden en STL's>
const { chromium, devices } = require("playwright");
const { pathToFileURL } = require("url");
const path = require("path");
const fs = require("fs");
const page = pathToFileURL(path.resolve(process.argv[2])).href;
const out = path.resolve(process.argv[3]);
fs.mkdirSync(out, { recursive: true });
let wrong = 0;
const eis = (ok, what, seen = "") => { if (!ok) wrong++; console.log(ok ? "goed" : "FOUT", what, ok ? "" : seen); };

async function open(browser, options) {
  const context = await browser.newContext({ acceptDownloads: true, reducedMotion: "reduce", ...options });
  await context.setOffline(true);
  const p = await context.newPage();
  p.problems = [];
  p.on("pageerror", (e) => p.problems.push(String(e)));
  p.on("request", (r) => /^https?:/.test(r.url()) && p.problems.push(r.url()));
  await p.goto(page);
  await p.waitForFunction(() => document.querySelector(".download")?.disabled === false, null, { timeout: 60000 });
  return p;
}
async function settle(p) {
  // Lang genoeg dat een oude melding of een oud bestand niet meetelt.
  await p.waitForTimeout(900);
  await p.waitForFunction(() => !document.querySelector(".download").disabled || document.querySelector(".message").textContent, null, { timeout: 30000 });
}
async function save(p, name) {
  const [file] = await Promise.all([p.waitForEvent("download", { timeout: 15000 }), p.click(".download")]);
  await file.saveAs(path.join(out, name));
  return file.suggestedFilename();
}

(async () => {
  const browser = await chromium.launch({ args: ["--use-gl=swiftshader", "--enable-unsafe-swiftshader"] });
  const p = await open(browser, { viewport: { width: 1000, height: 900 } });
  const [name, message] = [p.locator("input[type=text]").nth(0), p.locator("input[type=text]").nth(1)];
  const texts = [
    ["", "", true], ["   ", "   ", true], ["Emma", "Happy birthday", true], ["Ñoño", "¡Feliz cumpleaños!", true],
    ["Łukasz", "Привет", true], ["<b>x</b>", "O'Neil & \"Zoë\"", true], ["Emma ❤️", "I ♥ you", true], ["constructor", "\\ | ~ ^ `", true],
    ["李小龙", "", false], ["محمد", "", false], ["Emma 🎉", "", false], ["👨‍👩‍👧", "", false], ["WWWWWWWWWWWWWWWWWWWW", "", false],
    ["Maximiliaan Alexander", "", false],
  ];
  for (const [i, [n, m, fits]] of texts.entries()) {
    await name.fill("Emma"); await message.fill(""); await settle(p);
    for (const [field, value] of [[name, n], [message, m]]) { await field.fill(""); await field.focus(); await p.keyboard.insertText(value); }
    await settle(p);
    const said = await p.textContent(".message"), off = await p.$eval(".download", (e) => e.disabled);
    eis(fits ? !off && !said : (off && said), `${JSON.stringify([n, m])} ${fits ? "geeft een bestand" : "geeft een duidelijke melding"}`, JSON.stringify({ veld: await name.inputValue(), melding: said, download: !off }));
    if (fits && !off) {
      const file = await save(p, `tekst-${i}.stl`);
      if (n === "Ñoño") eis(file === "maze-gift-nono.stl", "bestandsnaam met accenten blijft leesbaar", file);
    }
  }
  await name.fill("Emma"); await message.fill(""); await p.click("summary");
  for (const [i, [level, ...sliders]] of [["Easy", 30, 40, 0.3], ["Hard", 30, 120, 0.6], ["Hard", 60, 40, 0.6], ["Medium", 60, 120, 0.3], ["Hard", 36, 80, 0.4]].entries()) {
    await p.getByLabel(level).click();
    for (const [k, v] of sliders.entries())
      await p.locator(".slider input").nth(k).evaluate((e, v) => { e.value = v; e.dispatchEvent(new Event("input", { bubbles: true })); }, String(v));
    await p.getByText("New maze").click(); await settle(p);
    await save(p, `maat-${i}.stl`);
  }
  eis(p.problems.length === 0, "geen fouten en geen verkeer naar buiten", p.problems.join("; "));

  for (const [label, device] of [["staand", "iPhone 13"], ["klein", "iPhone SE"], ["liggend", "iPhone 13 landscape"]]) {
    const { defaultBrowserType, ...options } = devices[device];
    const q = await open(browser, options);
    await q.waitForTimeout(400);
    const shot = await q.screenshot({ path: path.join(out, `telefoon-${label}.png`), scale: "css" });
    const seen = await q.evaluate(() => {
      const box = (s) => document.querySelector(s).getBoundingClientRect();
      const field = box("input[type=text]");
      return { wide: document.documentElement.scrollWidth > innerWidth, stage: box(".stage").right, bar: box(".player").top, field: field.bottom <= box(".downloads").top };
    });
    eis(!seen.wide, `${label}: niets valt buiten beeld`);
    // Meet het rode deksel in het beeld zelf, boven de knoppenbalk. Waar de andere knoppen staan, maakt dan niet uit.
    const tall = await q.evaluate(async ({ url, stage, bar }) => {
      const image = Object.assign(new Image(), { src: url });
      await image.decode();
      const canvas = Object.assign(document.createElement("canvas"), { width: image.width, height: image.height });
      const context = canvas.getContext("2d");
      context.drawImage(image, 0, 0);
      const wide = Math.floor(stage), { data } = context.getImageData(0, 0, wide, Math.floor(bar));
      const rows = new Set();
      for (let i = 0; i < data.length; i += 4) if (data[i] > 120 && data[i + 1] < 95 && data[i + 2] < 120) rows.add(Math.floor(i / 4 / wide));
      return rows.size;
    }, { url: `data:image/png;base64,${shot.toString("base64")}`, ...seen });
    eis(tall >= 100, `${label}: het deksel is minstens 100 px hoog in beeld`, `${tall} px`);
    console.log(`     ${label}: deksel ${tall} px hoog in beeld`);
    if (label !== "liggend") eis(seen.field, `${label}: naamveld is meteen helemaal te zien`);
  }
  await browser.close();
  console.log(wrong ? `${wrong} eisen niet gehaald` : "alles goed");
  process.exit(wrong ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
