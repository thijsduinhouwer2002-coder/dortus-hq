// Gereedschap voor dokter-goed.js en dokter-fout.js: opent het spel, zet nacht 9 los open (D.dokter) en geeft korte toetsfuncties. ZONDERKAST=1: zoals op dag 18.
module.exports = async (html, map) => {
  const { chromium } = require('playwright'), path = require('path'), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1280, height: 720 } }), fouten = [];
  p.on('pageerror', e => { fouten.push(e.message); console.log('     ' + e.stack.slice(0, 300)); });
  await p.goto('file://' + path.resolve(html)); await p.waitForFunction(() => window.D && D.S && D.dokter);
  await p.evaluate(zonder => { window.requestAnimationFrame = () => 0; document.getElementById('begin').hidden = true; for (const n of ['hud', 'tip']) document.getElementById(n)?.setAttribute('hidden', ''); D.S.fase = 'spel';
    const O = D.dokter; window.geheugen = {}; window.uitslagen = []; window.st = () => O.staat() || {};
    window.T = s => { for (let i = 0; i < Math.round(s * 30); i++) O.stap(1 / 30); }; window.tot = (f, max = 60) => { for (let i = 0; i < max * 30; i++) { const s = O.staat(); if (!s) return false; if (f({ ...s, v: s.v || {} })) return true; O.stap(1 / 30); } return false; };
    window.druktoets = (k, duur = .07) => { O.toets(k); T(duur); O.los(k); T(.04); }; window.klik = (x, y) => { O.muis(x, y, 'beweeg'); O.muis(x, y, 'neer'); T(.05); O.muis(x, y, 'op'); }; window.lei = i => druktoets(String(i + 1));
    window.praat = (kies = 1) => { for (let i = 0; i < 400; i++) { const s = O.staat(); if (!s || !s.bezig) return; if (s.keus) { T(.4); const n = typeof kies === 'function' ? kies(s) : kies; druktoets(String(Math.min(s.keus.length, Math.max(1, n)))); T(.2); } else if (s.zin || s.kaartje) { druktoets('e'); T(.15); } else T(.1); } }; window.mpraat = kies => praat(kies);
    window.naar = window.mnaar = (x, max = 20) => { const d0 = x - st().x; for (let i = 0; i < max * 30; i++) { const s = O.staat(); if (!s || s.bezig) break; const d = x - s.x; if (Math.abs(d) < 1 || i > 5 && Math.sign(d) !== Math.sign(d0)) break; O.los(d > 0 ? 'a' : 'd'); O.toets(d > 0 ? 'd' : 'a'); O.stap(1 / 30); } O.los('a'); O.los('d'); T(.05); };
    const doek = document.createElement('canvas'); doek.width = 640; doek.height = 360; doek.style.cssText = 'position:fixed;inset:0;width:1280px;height:720px;z-index:9999;image-rendering:pixelated'; document.body.append(doek); /* eigen doek: het dorp eronder tekent gewoon door */
    window.teken = () => O.teken(doek.getContext('2d')); window.begin = o => { O.open({ onthoud: geheugen, zonderkast: zonder, klaar: u => uitslagen.push(u), ...o }); T(.1); }; }, process.env.ZONDERKAST ? 1 : 0);
  return { b, p, fouten, ev: (f, a) => p.evaluate(`(${String(f).replace(/\bK\(/g, 'druktoets(')})(${a === undefined ? '' : JSON.stringify(a)})`) /* het spel heeft zelf al een K */, foto: async n => { await p.evaluate(() => { if (D.dokter.staat()) teken(); }); await p.waitForTimeout(40); await p.screenshot({ path: `${map}/${n}.png` }); } };
};
