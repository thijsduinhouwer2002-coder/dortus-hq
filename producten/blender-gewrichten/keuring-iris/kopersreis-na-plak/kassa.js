const { chromium, devices } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [dev, opt] of [['tel', devices['iPhone 13']], ['lap', { viewport: { width: 1366, height: 768 } }]]) {
    const ctx = await b.newContext({ ...opt, locale: 'en-US' });
    let p = await ctx.newPage();
    await p.goto('https://duinhouwer8.gumroad.com/l/click-joints-pro/CYBER25?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=youtube&utm_medium=short', { waitUntil: 'domcontentloaded' });
    await p.waitForTimeout(4000);
    const btns = p.getByText('I want this!', { exact: true });
    const n = await btns.count(); let ok = false;
    for (let i = n - 1; i >= 0 && !ok; i--) { try { await btns.nth(i).click({ timeout: 4000 }); ok = true; } catch (e) {} }
    await p.waitForTimeout(6000);
    await p.screenshot({ path: `${dev}-gum-kassa.jpg`, quality: 70 });
    const t = await p.evaluate(() => document.body.innerText);
    console.log(dev, 'gum', ok, p.url().slice(0, 80), (t.match(/(Pay|Total|US\$|\$)[^\n]{0,30}/g) || []).slice(0, 8).join(' | '));
    p = await ctx.newPage();
    await p.goto('https://superhivemarket.com/products/click-joints-pro', { waitUntil: 'domcontentloaded' });
    await p.waitForTimeout(4000);
    try { await p.getByText('Add to cart').first().click({ timeout: 5000 }); } catch (e) { console.log('sh click err'); }
    await p.waitForTimeout(6000);
    await p.screenshot({ path: `${dev}-sh-kassa.jpg`, quality: 70 });
    const t2 = await p.evaluate(() => document.body.innerText);
    console.log(dev, 'sh', p.url().slice(0, 80), (t2.match(/(Subtotal|Total|Checkout)[^\n]{0,40}/gi) || []).slice(0, 6).join(' | '));
    await ctx.close();
  }
  await b.close();
})();
