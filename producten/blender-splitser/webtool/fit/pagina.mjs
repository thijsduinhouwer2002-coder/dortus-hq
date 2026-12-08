import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
// Opent tools/fit/ van repo dortus (tak webtool-fit) in Chromium op 1366 en 390, laadt het zwaard, wacht tot de delen geteld zijn,
// schermafdrukken, en klikt 'Split it' bij A1: de knipper moet openen met het model en printer A1.
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
for (const [w, h, tag] of [[1366, 900, '1366'], [390, 844, '390']]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h } });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.route('http://dortus.test/**', r => {
    let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p);
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' });
  });
  await page.goto('http://dortus.test/tools/fit/');
  await page.click('#example');
  await page.waitForFunction(() => document.querySelectorAll('.ft-row').length === 9 && !document.querySelector('.ft-wait'), null, { timeout: 120000 });
  await page.waitForTimeout(700);
  console.log(tag, await page.textContent('#verdict'));
  console.log(tag, (await page.$$eval('.ft-row', rs => rs.map(r => r.innerText.replace(/\s+/g, ' ')))).join(' | '));
  console.log(tag, 'hscroll', await page.evaluate(() => document.documentElement.scrollWidth > innerWidth));
  // eigen bed 1200 x 1200 x 1200: past
  await page.fill('#cx', '1200'); await page.fill('#cy', '1200'); await page.fill('#cz', '1200'); await page.click('#own');
  await page.waitForTimeout(500);
  console.log(tag, 'eigen:', (await page.locator('.ft-row').last().innerText()).replace(/\s+/g, ' '));
  await page.locator('#tool').screenshot({ path: `shot_${tag}_tool.png` });
  await page.screenshot({ path: `shot_${tag}.png`, fullPage: true });
  if (tag === '1366') {
    await page.locator('.ft-row', { hasText: 'Bambu Lab A1 ' }).first().locator('[data-split]').click();
    await page.waitForURL(/tools\/split/);
    await page.waitForFunction(() => /sword/.test(document.querySelector('#fileinfo')?.textContent || ''), null, { timeout: 30000 });
    console.log('knipper:', page.url().replace('http://dortus.test', ''), '|', await page.textContent('#fileinfo'), '| printer', await page.inputValue('#printer'));
  }
  await ctx.close();
}
await browser.close();
