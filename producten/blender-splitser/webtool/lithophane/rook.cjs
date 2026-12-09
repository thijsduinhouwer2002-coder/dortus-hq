// Chromium test of /tools/lithophane/ on 1366 and 390: example picture, flat and curved, download saved for trimesh.
const { chromium } = require("playwright");
const fs = require("fs");
const S = process.argv[2] || "/tmp", URL = process.argv[3] || "http://localhost:8765/tools/lithophane/";
(async () => {
  const b = await chromium.launch({ args: ["--use-gl=swiftshader", "--enable-unsafe-swiftshader"] });
  let fouten = 0;
  for (const w of [1366, 390]) {
    const p = await b.newPage({ viewport: { width: w, height: w > 800 ? 900 : 844 }, acceptDownloads: true });
    const errs = [];
    p.on("console", (m) => { if (m.type() === "error") errs.push(m.text()); });
    p.on("pageerror", (e) => errs.push(String(e)));
    await p.goto(URL, { waitUntil: "networkidle" });
    await p.click("#example");
    await p.waitForFunction(() => !document.getElementById("dl").disabled, null, { timeout: 30000 });
    await p.waitForTimeout(800);
    const verdict = await p.textContent("#verdict");
    const scroll = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    await p.screenshot({ path: `${S}/litho-${w}-flat.png`, fullPage: false });
    await p.locator("#tool").screenshot({ path: `${S}/litho-${w}-tool.png` });
    const [d1] = await Promise.all([p.waitForEvent("download"), p.click("#dl")]);
    await d1.saveAs(`${S}/dl-${w}-flat.stl`);
    await p.check('input[name="shape"][value="curved"]');
    await p.waitForTimeout(1200);
    await p.locator("#tool").screenshot({ path: `${S}/litho-${w}-curved.png` });
    const [d2] = await Promise.all([p.waitForEvent("download"), p.click("#dl")]);
    await d2.saveAs(`${S}/dl-${w}-curved.stl`);
    // brightness slider changes the result (keurder 9 dec, Moet 1)
    const v0 = await p.textContent("#verdict");
    const lit0 = await p.evaluate(() => document.getElementById("lit").toDataURL());
    await p.evaluate(() => { const r = document.getElementById("contrast"); r.value = 2; r.dispatchEvent(new Event("input")); });
    await p.waitForTimeout(900);
    const lit1 = await p.evaluate(() => document.getElementById("lit").toDataURL());
    const contrastWerkt = lit0 !== lit1;
    // a tall photo at 400 mm wide: small file, warning and link to the splitter
    await p.setInputFiles("#file", `${S}/tall.png`);
    await p.waitForTimeout(1500);
    await p.fill("#width", "400"); await p.waitForTimeout(1500);
    const tall = await p.textContent("#verdict"); const split = await p.isVisible("#tosplit");
    await p.locator("#tool").screenshot({ path: `${S}/litho-${w}-tall.png` });
    const [d3] = await Promise.all([p.waitForEvent("download"), p.click("#dl")]);
    await d3.saveAs(`${S}/dl-${w}-tall.stl`);
    console.log(w, "| contrast verandert lichtvoorbeeld:", contrastWerkt, "| hoge foto:", tall.trim().slice(0, 120), "| knipper-knop:", split);
    if (!contrastWerkt || !split || !/big/.test(tall)) fouten++;
    await p.fill("#width", "100"); await p.waitForTimeout(1200);
    // wrong input
    await p.fill("#thick", "0.5"); await p.waitForTimeout(600);
    const bad = await p.textContent("#status"); const dis = await p.isDisabled("#dl");
    console.log(w, "| verdict:", verdict.trim(), "| zijwaarts:", scroll, "| fout-invoer:", bad, dis ? "(knop uit)" : "(KNOP AAN)", "| console-fouten:", errs.length, errs.slice(0, 3).join(" ; "));
    if (scroll > 0 || errs.length || !dis) fouten++;
    await p.close();
  }
  await b.close();
  console.log(fouten ? "FOUT" : "ALLES GOED");
})();
