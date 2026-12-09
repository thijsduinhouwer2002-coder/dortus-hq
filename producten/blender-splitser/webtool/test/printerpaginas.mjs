// Nieuwe printerpagina's: juiste printer gekozen, zwaard knippen geeft het juiste bed, geen fouten, knop op 360x740 boven de vouw.
import { chromium } from 'playwright'; import fs from 'fs';
const b = await chromium.launch({ args: ['--enable-unsafe-swiftshader'] });
const want = { 'bambu-lab-a1': '256 x 256 x 256', 'bambu-lab-p1s': '256 x 256 x 250', 'prusa-core-one': '250 x 220 x 270', 'creality-k1': '220 x 220 x 250' };
const route = async (ctx) => { await ctx.route('**/analytics.amami.dev/**', r => r.abort()); await ctx.route('**/*gumroad.com/**', r => r.abort());
  await ctx.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = 'site' + p; if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); const ext = f.split('.').pop(); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: ({html:'text/html',js:'text/javascript',css:'text/css',png:'image/png',stl:'model/stl',svg:'image/svg+xml'})[ext] || 'application/octet-stream' }); }); };
let ok = true;
for (const [slug, bed] of Object.entries(want)) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 800 } }); await route(ctx);
  const page = await ctx.newPage(); const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto(`http://dortus.test/tools/split/${slug}/`, { waitUntil: 'networkidle' });
  const sel = await page.$eval('#printer', s => s.options[s.selectedIndex].text);
  const h1 = await page.textContent('h1'); const canon = await page.getAttribute('link[rel=canonical]', 'href');
  await page.click('#example'); await page.waitForFunction(() => !document.querySelector('#go').disabled, null, { timeout: 60000 });
  await page.click('#go'); await page.waitForFunction(() => !document.querySelector('#result').hidden, null, { timeout: 180000 });
  const sub = await page.textContent('#sub'); const sum = await page.textContent('#sum');
  const buy = await page.getAttribute('#probuy', 'data-utm-source');
  const good = sub.includes(bed) && canon.endsWith(`/${slug}/`) && !errs.length;
  if (!good) ok = false;
  console.log(good ? 'OK  ' : 'FOUT', slug, '|', h1, '|', sel, '|', sum, '|', sub.slice(0, 60), '| utm', buy, '| fouten', errs.length);
  await page.screenshot({ path: `pp_${slug}.png` });
  await ctx.close();
  const c2 = await b.newContext({ viewport: { width: 360, height: 740 } }); await route(c2); const p2 = await c2.newPage();
  await p2.goto(`http://dortus.test/tools/split/${slug}/`, { waitUntil: 'networkidle' });
  const go = await p2.$eval('#go', e => Math.round(e.getBoundingClientRect().bottom + scrollY)); const hs = await p2.evaluate(() => document.documentElement.scrollWidth > innerWidth);
  console.log('     360x740 knop onderkant', go, 'hscroll', hs); if (go > 740 || hs) ok = false;
  await c2.close();
}
await b.close(); console.log(ok ? 'ALLES OK' : 'NIET OK');
