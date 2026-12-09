// Chromium test of the lamp shape on /tools/lithophane/ (1366 and 390): example picture, Lamp, download for trimesh, wrong diameter, flat and curved still work.
const { chromium } = require("playwright");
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
    await p.check('input[name="shape"][value="lamp"]');
    await p.waitForTimeout(1500);
    const hint = await p.textContent("#sizehint"), verdict = await p.textContent("#verdict");
    const widthHidden = await p.isHidden("#widthbox"), diamShown = await p.isVisible("#diam");
    await p.locator("#tool").screenshot({ path: `${S}/lamp-${w}-tool.png` });
    await p.screenshot({ path: `${S}/lamp-${w}-top.png` });
    const [d1] = await Promise.all([p.waitForEvent("download"), p.click("#dl")]);
    await d1.saveAs(`${S}/dl-${w}-lamp60.stl`);
    await p.fill("#diam", "45"); await p.waitForTimeout(1500);
    const [d2] = await Promise.all([p.waitForEvent("download"), p.click("#dl")]);
    await d2.saveAs(`${S}/dl-${w}-lamp45.stl`);
    await p.fill("#diam", "10"); await p.waitForTimeout(700);
    const bad = await p.textContent("#status"), dis = await p.isDisabled("#dl");
    await p.fill("#diam", "60"); await p.waitForTimeout(1200);
    // staande telefoonfoto (9:16): de lamp blijft op de gekozen hoogte (keurder 9 dec, Moet 1)
    await p.setInputFiles("#file", `${S}/staand.png`); await p.waitForTimeout(2000);
    const staand = await p.textContent("#verdict");
    const [d3] = await Promise.all([p.waitForEvent("download"), p.click("#dl")]);
    await d3.saveAs(`${S}/dl-${w}-lamp-staand.stl`);
    const mirrorHidden = await p.isHidden("#mirrorbox");
    console.log(w, "| staande foto:", staand.trim().slice(0, 60), "| spiegel weg bij lamp:", mirrorHidden);
    if (!/x 100 mm|x 99\.\d mm/.test(staand) || !mirrorHidden) fouten++;
    await p.check('input[name="shape"][value="flat"]'); await p.waitForTimeout(1200);
    const flatOk = (await p.isVisible("#widthbox")) && !(await p.isDisabled("#dl"));
    const scroll = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    console.log(w, "| hint:", hint.trim(), "| verdict:", verdict.trim().slice(0, 140), "| breedte weg:", widthHidden, "diameter zichtbaar:", diamShown, "| fout-invoer:", bad, dis ? "(knop uit)" : "(KNOP AAN)", "| vlak weer goed:", flatOk, "| zijwaarts:", scroll, "| console-fouten:", errs.length, errs.slice(0, 3).join(" ; "));
    if (!widthHidden || !diamShown || !dis || !flatOk || scroll > 0 || errs.length || !/LED/.test(verdict)) fouten++;
    await p.close();
  }
  await b.close();
  console.log(fouten ? "FOUT" : "ALLES GOED");
})();
