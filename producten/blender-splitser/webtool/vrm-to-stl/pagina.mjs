// Echte pagina /tools/vrm-to-stl/ in Chromium: VRM erin, armen omlaag, dicht maken, download bewaren, schermafdrukken 1366 en 390.
// Draai: ROOT=/pad/naar/dortus VRM=/pad/naar/avatar.vrm node pagina.mjs <uitmap>
import { chromium } from "playwright";
import fs from "fs"; import path from "path";
const ROOT = process.env.ROOT || "/home/claude/dortus", VRM = process.env.VRM, out = process.argv[2] || "uit";
fs.mkdirSync(out, { recursive: true });
const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".png": "image/png" };
const serve = (page) => page.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith("/")) p += "index.html"; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: "" }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || "application/octet-stream" }); });
const b = await chromium.launch({ args: ["--use-gl=swiftshader", "--enable-unsafe-swiftshader"] });
let fout = 0;
for (const w of [1366, 390]) {
  const page = await b.newPage({ viewport: { width: w, height: w > 500 ? 900 : 844 }, acceptDownloads: true });
  const errs = []; page.on("console", m => { if (m.type() === "error") errs.push(m.text()); }); page.on("pageerror", e => errs.push(String(e)));
  await serve(page);
  await page.goto("http://dortus.test/tools/vrm-to-stl/", { waitUntil: "networkidle" });
  await page.screenshot({ path: `${out}/shot_${w}_leeg.png`, fullPage: false });
  await page.setInputFiles("#file", VRM);
  await page.waitForFunction(() => !document.getElementById("go").disabled, null, { timeout: 30000 });
  await page.click("#go");
  await page.waitForFunction(() => /Done|error|must/i.test(document.getElementById("status").textContent) && !document.getElementById("results").hidden, null, { timeout: 120000 });
  await page.waitForTimeout(800);
  const [dl] = await Promise.all([page.waitForEvent("download"), page.click("#download")]);
  const f = `${out}/pagina_${w}.stl`; await dl.saveAs(f);
  const info = await page.evaluate(() => ({ size: document.getElementById("size").textContent, closed: document.getElementById("closed").textContent, note: document.getElementById("note").textContent, status: document.getElementById("status").textContent, scroll: document.documentElement.scrollWidth }));
  await page.locator("#tool").screenshot({ path: `${out}/shot_${w}_klaar.png` });
  const ok = !errs.length && info.scroll <= w && /Yes/.test(info.closed);
  if (!ok) fout++;
  console.log(w, JSON.stringify(info), "fouten", errs.length, errs.slice(0, 3).join(" | "), ok ? "GOED" : "FOUT");
  await page.close();
}
await b.close();
console.log(fout ? "FOUTEN " + fout : "ALLES GOED");
