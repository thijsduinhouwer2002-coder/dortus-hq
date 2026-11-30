const { chromium, devices } = require('playwright');
const urls = {
  yt: 'https://dortus.com/yt/',
  gum: 'https://duinhouwer8.gumroad.com/l/click-joints-pro/CYBER25?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=youtube&utm_medium=short',
  sh: 'https://superhivemarket.com/products/click-joints-pro',
  short: 'https://www.youtube.com/shorts/wnbd8g0cFg8',
};
(async () => {
  const b = await chromium.launch();
  for (const [dev, opt] of [['tel', devices['iPhone 13']], ['lap', { viewport: { width: 1366, height: 768 }, deviceScaleFactor: 1 }]]) {
    const ctx = await b.newContext({ ...opt, locale: 'en-US' });
    for (const [k, u] of Object.entries(urls)) {
      const p = await ctx.newPage();
      try {
        await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 });
        await p.waitForTimeout(5000);
        await p.screenshot({ path: `${dev}-${k}-1.jpg`, quality: 70 });
        const info = await p.evaluate(() => {
          const H = innerHeight;
          const fr = [...document.querySelectorAll('iframe')].filter(f => /youtube|vimeo|video/.test(f.src)).map(f => { const r = f.getBoundingClientRect(); return { src: f.src.slice(0, 60), y: Math.round(r.top + scrollY), h: Math.round(r.height) }; });
          const btn = [...document.querySelectorAll('a,button')].filter(e => /I want this|Add to cart|Buy|Get Pro|Gumroad|Superhive/i.test(e.innerText)).slice(0, 6).map(e => { const r = e.getBoundingClientRect(); return { t: e.innerText.trim().slice(0, 40), y: Math.round(r.top + scrollY), vis: r.width > 0 }; });
          const price = [...document.querySelectorAll('*')].filter(e => e.children.length === 0 && /\$\s?\d/.test(e.textContent)).slice(0, 6).map(e => { const r = e.getBoundingClientRect(); return { t: e.textContent.trim().slice(0, 30), y: Math.round(r.top + scrollY) }; });
          return { H, docH: document.body.scrollHeight, fr, btn, price, title: document.title };
        });
        console.log(dev, k, JSON.stringify(info));
        if (info.fr.length) { await p.evaluate(y => scrollTo(0, y - 80), info.fr[0].y); await p.waitForTimeout(2500); await p.screenshot({ path: `${dev}-${k}-film.jpg`, quality: 70 }); }
      } catch (e) { console.log(dev, k, 'ERR', e.message.slice(0, 120)); }
      await p.close();
    }
    await ctx.close();
  }
  await b.close();
})();
