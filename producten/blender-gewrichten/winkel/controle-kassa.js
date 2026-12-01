// Controle of de Pro-link met option= nog op Personal landt (#752, opmerking 2 van Daan in #762).
// De code 1mHrvgaPRTHFGYM4QWZSCA hoort bij de variant Personal op Gumroad. Hernoemt of vervangt
// iemand die variant, dan valt de link stil terug op "Choose an option" en kost hij weer een tik.
// Draaien: node producten/blender-gewrichten/winkel/controle-kassa.js
// Uitvoer: één regel GOED of FOUT, exitcode 0 of 1.
const { chromium } = require('playwright');
const LINK = process.argv[2] || 'https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=controle';

(async () => {
  const b = await chromium.launch();
  let regel, ok = false;
  try {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true,
      userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148 Safari/604.1' });
    const p = await ctx.newPage();
    await p.goto(LINK, { waitUntil: 'load', timeout: 30000 });
    await p.locator('text=/I want this|Choose an option/i').first().waitFor({ timeout: 40000 }).catch(() => {});
    await p.waitForTimeout(1500);
    const knop = p.locator('a:visible, button:visible');
    const wil = await knop.filter({ hasText: /^\s*I want this!?\s*$/i }).count();
    const kies = await knop.filter({ hasText: /^\s*Choose an option\s*$/i }).count();
    const tekst = await p.evaluate(() => document.body.innerText);
    const prijs = (tekst.match(/(US)?\$\s?\d+(\.\d\d)?/) || ['?'])[0];
    ok = wil > 0 && kies === 0;
    regel = ok
      ? `GOED   Kassa Pro-link (option=Personal): meteen "I want this!", eerste prijs ${prijs}`
      : `FOUT   Kassa Pro-link (option=Personal): "I want this!" ${wil}x, "Choose an option" ${kies}x; klopt de variant Personal nog?`;
  } catch (e) {
    regel = 'FOUT   Kassa Pro-link: niet geladen (' + String(e.message).slice(0, 80) + ')';
  }
  console.log(regel);
  await b.close();
  process.exit(ok ? 0 : 1);
})();
