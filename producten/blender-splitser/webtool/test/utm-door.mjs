// Test utm-door.js: één Chromium, lokale clone op http://dortus.test, Gumroad en analytics geblokkeerd.
import { chromium } from 'playwright'; import fs from 'fs';
const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-unsafe-swiftshader'] });
let ok = true; const check = (naam, v) => { console.log(v ? 'OK  ' : 'FOUT', naam); if (!v) ok = false; };
const ctx = await b.newContext({ viewport: { width: 1366, height: 800 } });
const gum = [];
await ctx.route('**/analytics.amami.dev/**', r => r.abort());
await ctx.route('**/*gumroad.com/**', r => { gum.push(r.request().url()); r.fulfill({ status: 200, contentType: 'text/html', body: 'gumroad' }); });
await ctx.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = 'site' + p; if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); const ext = f.split('.').pop(); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: ({html:'text/html',js:'text/javascript',css:'text/css',png:'image/png',stl:'model/stl',svg:'image/svg+xml'})[ext] || 'application/octet-stream' }); });
const page = await ctx.newPage();
const errs = []; page.on('pageerror', e => errs.push(e.message));
const q = (h) => Object.fromEntries(new URL(h).searchParams);
// 1 knipper met inkomende bron
await page.goto('http://dortus.test/tools/split/?utm_source=reddit-test&utm_medium=post&utm_campaign=c1', { waitUntil: 'networkidle' });
await page.waitForTimeout(500); await page.dispatchEvent('#probuy', 'mousedown');
let h = q(await page.getAttribute('#probuy', 'href'));
check('1 probuy krijgt bron ' + JSON.stringify(h), h.utm_source === 'reddit-test' && h.utm_medium === 'post' && h.utm_campaign === 'c1' && h.utm_content === 'splittool-pro-koop-tools-split');
// Pro-kaart na knippen: href bij klik
await page.click('#example'); await page.waitForFunction(() => !document.querySelector('#go').disabled, null, { timeout: 60000 });
await page.click('#go'); await page.waitForFunction(() => !document.querySelector('#result').hidden, null, { timeout: 180000 });
const kaart = page.locator('#result a[href*="gumroad.com"]').first();
gum.length = 0; await kaart.click(); await page.waitForTimeout(800);
h = gum.length ? q(gum[0]) : {};
check('1 Pro-kaart klik gaat naar Gumroad met bron ' + JSON.stringify(h), h.utm_source === 'reddit-test' && h.utm_content.startsWith('splittool-na-knippen'));
// 2 volgende pagina binnen de site (via interne link met eigen utm) houdt de bron
await page.goto('http://dortus.test/tools/split/', { waitUntil: 'networkidle' });
await page.evaluate(() => { const a = document.createElement('a'); a.href = '/click-cuts/?utm_source=tool-intern'; a.id = 'x'; a.textContent = 'x'; document.body.append(a); });
await Promise.all([page.waitForURL(/click-cuts/), page.click('#x')]); await page.waitForLoadState('networkidle');
const links = await page.$$eval('a[href*="gumroad.com"]', as => as.map(a => a.href));
check(`2 click-cuts: alle ${links.length} Gumroad-links met reddit-test`, links.length > 0 && links.every(l => new URL(l).searchParams.get('utm_source') === 'reddit-test'));
await page.close();
// 3 nieuwe tab zonder utm: links ongewijzigd
const p3 = await ctx.newPage(); p3.on('pageerror', e => errs.push(e.message));
await p3.goto('http://dortus.test/click-joints/', { waitUntil: 'networkidle' });
const raw = fs.readFileSync('site/click-joints/index.html', 'utf8');
const l3 = await p3.$$eval('a[href*="gumroad.com"]', as => as.map(a => a.getAttribute('href')));
check(`3 zonder utm: ${l3.length} links ongewijzigd`, l3.length > 0 && l3.every(l => raw.includes(l.replace(/&/g, '&amp;')) || raw.includes(l)));
// 4 blender-landing: kopknop die landing.js zet krijgt bron blender en houdt utm_content
await p3.goto('http://dortus.test/click-joints/?utm_source=blender', { waitUntil: 'networkidle' });
const kop = await p3.$$eval('a[href*="gumroad.com"]', as => as.map(a => Object.fromEntries(new URL(a.href).searchParams)));
check('4 blender: alle links utm_source=blender', kop.every(x => x.utm_source === 'blender'));
check('4 kopknop houdt utm_content blender-landing-kop', kop.some(x => x.utm_content === 'blender-landing-kop'));
// 5 alle pagina's met Gumroad-links laden het script zonder fouten
const pages = fs.readFileSync('utm-door-paginas.txt', 'utf8').trim().split('\n');
let mis = [];
for (const pg of pages) {
  await p3.goto('http://dortus.test/' + pg.replace(/^\.\//, '').replace(/index\.html$/, '') + '?utm_source=t5', { waitUntil: 'load' });
  await p3.waitForTimeout(150);
  const ls = await p3.$$eval('a[href*="gumroad.com"]', as => as.map(a => new URL(a.href).searchParams.get('utm_source')));
  if (!ls.length || !ls.every(s => s === 't5')) mis.push(pg + ' ' + ls.join(','));
}
check(`5 ${pages.length} pagina's: elke Gumroad-link krijgt de bron` + (mis.length ? ' MIST: ' + mis.join(' | ') : ''), mis.length === 0);
check('geen paginafouten ' + errs.join(' | '), errs.length === 0);
await b.close();
console.log(ok ? 'ALLES OK' : 'NIET OK');
// 6 home: hero en kaart blijven te onderscheiden met een inkomende bron
{ const b2 = await chromium.launch(); const c2 = await b2.newContext(); await c2.route('**/analytics.amami.dev/**', r => r.abort());
  await c2.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = 'site' + p; if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); const ext = f.split('.').pop(); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: ({html:'text/html',js:'text/javascript',css:'text/css',png:'image/png',svg:'image/svg+xml'})[ext] || 'application/octet-stream' }); });
  const p6 = await c2.newPage(); await p6.goto('http://dortus.test/?utm_source=reddit', { waitUntil: 'load' }); await p6.waitForTimeout(300);
  const hs = await p6.$$eval('a[href*="gumroad.com"]', as => as.map(a => a.href));
  console.log((new Set(hs).size === hs.length ? 'OK  ' : 'FOUT') + ' 6 home: ' + hs.length + ' Gumroad-links, allemaal verschillend'); await b2.close(); }
