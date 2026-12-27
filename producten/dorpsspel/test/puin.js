// "Can I help clean up?" Daarna moet E bij de rommel op het plein altijd iets doen. Mensen en echte klusjes gaan voor. node test/puin.js spel.html
const { chromium } = require('playwright'), path = require('path');
(async () => { const b = await chromium.launch(), HULP = require('./dagboekhulp.js'), p = await b.newPage({ viewport: { width: 1280, height: 720 } }); let fout = 0; const ok = (q, t) => { if (!q) fout++; console.log((q ? 'ja: ' : 'NEE: ') + t); };
  p.on('pageerror', e => ok(false, e.message)); await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.D && D.S && D.film && D.hol); await p.addScriptTag({ path: path.join(__dirname, 'hulp.js') }); await p.evaluate(HULP);
  const u = await p.evaluate(() => { begin1(); const S = D.S, ik = S.ik, W = D.w1rond, zeg = () => S.ballon.map(b => b.t || b.tekst).join(), uit = {};
    const bij = (x, y) => { S.ballon = []; for (const m of S.mensen) if (Math.hypot(m.x - x, m.y - y) < 70) { m.x += 0; m.y -= 300; } ik.x = x; ik.y = y; st(); if (D.praatNu()) return 'gesprek'; tik('e'); st(); const t = zeg(); los(); return t; };
    uit.kraam = bij(898, 566); uit.kraamlinks = bij(872, 562); uit.lantaarn = bij(924, 480); uit.pompoen = bij(640, 434); uit.poot = bij(846, 566); W.r().kaat = 1; uit.klus = (ik.x = 640, ik.y = 434, st(), D.kansen()); for (const id of W.WIE) W.r()[id] = 3; uit.af = bij(898, 566);
    return uit; }); console.log(u);
  ok(/ask around/.test(u.kraam), 'bij de kapotte kraam'); ok(/ask around/.test(u.kraamlinks), 'ook aan de linkerkant'); ok(/ask around/.test(u.lantaarn), 'bij de lantaarn'); ok(/pumpkin/.test(u.pompoen), 'pompoen voordat Kate erom vroeg'); ok(/stool/.test(u.poot), 'stoelpoot voordat Sal erom vroeg'); ok(u.klus === 'oppakken', 'na Kates vraag slik je de pompoen gewoon in'); ok(/can wait/.test(u.af), 'alles gedaan: andere zin');
  console.log(fout ? fout + ' fout' : 'alles goed'); await b.close(); process.exit(fout ? 1 : 0); })();
