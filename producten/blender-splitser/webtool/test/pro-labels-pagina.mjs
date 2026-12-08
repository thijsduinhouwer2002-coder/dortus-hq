// Split Pro labels in de echte pagina (Chromium): vinkje dicht zonder Pro, open met testcode, knippen, README en zip.
// Gebruik: ROOT=<pad naar repo dortus> NODE_PATH=<map met playwright> node pro-labels-pagina.mjs
import { chromium } from 'playwright';
import fs from 'fs'; import path from 'path';
const ROOT = process.env.ROOT || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
let fail = 0; const ok = (c, m) => { console.log((c ? 'OK   ' : 'FOUT ') + m); if (!c) fail++; };
for (const [w, h, page0] of [[1366, 900, 'tools/split/'], [390, 844, 'tools/split/prusa-mk4/']]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, acceptDownloads: true });
  const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.route('http://localhost:8765/**', r => {
    let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p);
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' });
  });
  await page.goto('http://localhost:8765/' + page0); await page.waitForTimeout(800);
  ok(await page.isDisabled('#plabel'), `${w} ${page0}: labels-vinkje dicht zonder Pro`);
  ok(!(await page.locator('[data-umami-event-plek="pro-nummers"]').count()), `${w}: kaart "In Click Cuts" voor nummers weg nu Pro het doet`);
  await page.click('#prokeybox summary'); await page.fill('#prokey', 'TEST-SPLIT-PRO'); await page.click('#prounlock'); await page.waitForTimeout(400);
  ok(!(await page.isDisabled('#plabel')), `${w}: labels-vinkje open met testcode`);
  await page.check('#plabel');
  await page.locator('#proopts').screenshot({ path: `labels_vak_${w}.png` });
  await page.click('#example'); await page.waitForFunction(() => !document.querySelector('#go').disabled, null, { timeout: 60000 });
  await page.click('#go'); await page.waitForFunction(() => /Done/.test(document.querySelector('#status').textContent), null, { timeout: 180000 });
  const sub = await page.textContent('#sub');
  console.log('     ', await page.textContent('#sum'), '|', sub);
  ok(/(\d+) of \1 joints? labelled/.test(sub), `${w}: pagina meldt alle verbindingen gelabeld`);
  await page.waitForTimeout(800);
  await page.screenshot({ path: `labels_pagina_${w}.png`, fullPage: false });
  if (w === 1366) {
    const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#zip')]); await dl.saveAs('labels.zip');
    ok(fs.statSync('labels.zip').size > 10000, 'zip gedownload');
  }
  ok(!errs.length, `${w}: geen fouten in de console ${errs.join(' | ')}`);
  await ctx.close();
}
await browser.close();
console.log(fail ? `${fail} FOUT` : 'alles OK'); process.exit(fail ? 1 : 0);
