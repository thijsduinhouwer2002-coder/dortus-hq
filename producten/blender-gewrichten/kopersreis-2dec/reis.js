// Kopersreis: vier ingangen tot het Gumroad-afrekenscherm, zonder te kopen.
// Draaien: cd naar een map met de samengevoegde site op poort 8765 (of laat de -na ingangen weg), dan
// node reis.js <uitmap> [filter op ingang-id]. Iris, di 1 dec 2026, issue #725.
const { chromium } = require('playwright');
const fs = require('fs');
const OUT = process.argv[2];
fs.mkdirSync(OUT, { recursive: true });
const SALE = /CYBER25|25% off|Cyber Week|14\.25/gi;

const alleen = process.argv[3] ? new RegExp(process.argv[3]) : null;
const ingangen0 = [
  { id: '1-yt-live', start: 'https://dortus.com/yt/', klik: [/gumroad\.com\/l\/click-joints-pro/] },
  { id: '1-yt-na', start: 'http://localhost:8765/yt/', klik: [/gumroad\.com\/l\/click-joints-pro/] },
  { id: '2-cj-live', start: 'https://dortus.com/click-joints/', klik: [/gumroad\.com\/l\/click-joints-pro/] },
  { id: '2-cj-na', start: 'http://localhost:8765/click-joints/', klik: [/gumroad\.com\/l\/click-joints-pro/] },
  { id: '3-blender', start: 'https://extensions.blender.org/add-ons/click-joints/', klik: [/gumroad\.com\/l\/click-joints-pro/] },
  { id: '4-gumroad-gratis', start: 'https://duinhouwer8.gumroad.com/l/click-joints-free', klik: [/gumroad\.com\/l\/click-joints-pro(\?|$)/] },
];
const ingangen = ingangen0.filter(i => !alleen || alleen.test(i.id));
const maten = [
  { naam: 'tel', ctx: { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 1, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148 Safari/604.1' } },
  { naam: 'lap', ctx: { viewport: { width: 1366, height: 768 }, deviceScaleFactor: 1 } },
];

async function saleIn(page) {
  const t = await page.evaluate(() => document.body.innerText);
  return (t.match(/CYBER25|25% off|Cyber Week|14\.25/gi) || []);
}
async function prijzen(page) {
  const t = await page.evaluate(() => document.body.innerText);
  return [...new Set(t.match(/(US)?\$\s?\d+(\.\d\d)?/g) || [])];
}
async function scrollTot(page, loc) {
  const box1 = await page.evaluate(() => window.scrollY);
  await loc.scrollIntoViewIfNeeded();
  const box2 = await page.evaluate(() => window.scrollY);
  return Math.round((box2 - box1) / (page.viewportSize().height));
}

(async () => {
  const b = await chromium.launch();
  const uitslag = [];
  for (const m of maten) for (const ing of ingangen) {
    const ctx = await b.newContext(m.ctx);
    await ctx.route(u => /(^|\.)(youtube\.com|youtube-nocookie\.com|iframely\.net|ytimg\.com|googlevideo\.com)$/.test(u.hostname), r => r.abort()); const page = await ctx.newPage();
    const r = { ingang: ing.id, maat: m.naam, tikken: 0, schermen: 0, stappen: [] };
    try {
      await page.goto(ing.start, { waitUntil: 'load', timeout: 30000 });
      await page.screenshot({ path: `${OUT}/${m.naam}-${ing.id}-0.png` });
      await page.waitForTimeout(ing.id.startsWith('4') ? 8000 : 1500);
      r.stappen.push({ url: page.url(), sale: await saleIn(page), prijs: await prijzen(page) });
      // knop naar Pro
      const links = page.locator('a[href*="gumroad.com/l/click-joints-pro"]');
      const n = await links.count();
      let gekozen = null;
      for (let i = 0; i < n; i++) {
        const l = links.nth(i);
        const href = await l.getAttribute('href');
        if (ing.klik[0].test(href) && await l.isVisible()) { gekozen = l; r.knop = (await l.innerText()).trim().slice(0, 60) + ' -> ' + href; break; }
      }
      if (!gekozen) throw new Error('geen zichtbare Pro-knop (' + n + ' links)');
      r.schermen += await scrollTot(page, gekozen);
      await page.screenshot({ path: `${OUT}/${m.naam}-${ing.id}-1-knop.png` });
      const [nieuw] = await Promise.all([
        ctx.waitForEvent('page', { timeout: 8000 }).catch(() => null),
        gekozen.click(),
      ]);
      r.tikken++;
      const p2 = nieuw || page;
      await p2.waitForLoadState('load', { timeout: 20000 }).catch(() => {});
      await p2.locator('text=/I want this|Add to cart|Choose an option/i').first().waitFor({ timeout: 40000 }).catch(() => {});
      await p2.waitForTimeout(1500);
      await p2.screenshot({ path: `${OUT}/${m.naam}-${ing.id}-2-gumroad.png` });
      r.stappen.push({ url: p2.url(), sale: await saleIn(p2), prijs: await prijzen(p2) });
      // koopknop op Gumroad
      const kies = p2.locator('a:visible, button:visible').filter({ hasText: /^\s*Choose an option\s*$/i }).first();
      if (await kies.count()) {
        r.kiesEerst = true;
        const pers = p2.locator('[role=radio]:visible, label:visible').filter({ hasText: /Personal/ }).first();
        await pers.scrollIntoViewIfNeeded(); await pers.click(); r.tikken++;
        await p2.waitForTimeout(800);
      }
      const koop = p2.locator('a:visible, button:visible').filter({ hasText: /I want this|Add to cart|Buy this|Purchase/i }).last(); r.koopY = Math.round((await koop.boundingBox() || {}).y || 0);
      await koop.waitFor({ state: 'visible', timeout: 15000 });
      r.koopknop = (await koop.innerText()).trim();
      r.schermen += await scrollTot(p2, koop);
      await koop.click({ timeout: 10000 });
      await p2.waitForURL(/checkout/, { timeout: 20000 }).catch(() => {});
      r.tikken++;
      await p2.waitForLoadState('load', { timeout: 20000 }).catch(() => {});
      await p2.waitForTimeout(2500);
      await p2.screenshot({ path: `${OUT}/${m.naam}-${ing.id}-3-afrekenen.png`, fullPage: false });
      r.stappen.push({ url: p2.url(), sale: await saleIn(p2), prijs: await prijzen(p2) });
      r.eind = p2.url();
    } catch (e) { r.fout = String(e.message).slice(0, 200); await page.screenshot({ path: `${OUT}/${m.naam}-${ing.id}-fout.png` }).catch(() => {}); }
    uitslag.push(r);
    console.log(JSON.stringify(r));
    await ctx.close();
  }
  fs.writeFileSync(`${OUT}/uitslag.json`, JSON.stringify(uitslag, null, 1));
  await b.close();
})();
