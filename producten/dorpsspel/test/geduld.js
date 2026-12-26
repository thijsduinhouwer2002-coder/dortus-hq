// Versie C: pijlen komen pas als het even duurt, of als je erom vraagt. node test/geduld.js uit.html
const { chromium } = require('playwright'), path = require('path'); let mis = 0;
(async () => { const b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 960, height: 540 } })).newPage(), fout = []; p.setDefaultTimeout(110000); p.on('pageerror', e => fout.push(e.stack.slice(0, 300))); const E = (f, a) => p.evaluate(f, a), eis = (n, ok, x = '') => { if (!ok) mis++; console.log(ok ? 'goed ' : 'FOUT ', n, JSON.stringify(x)); };
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.D && D.S && D.film && D.hol); await p.addScriptTag({ path: path.join(__dirname, 'hulp.js') });
  await E(() => { // hoeveel tellen duurt het tot er een pijl staat, terwijl Gloop niets doet (max tellen). -1: nooit
    window.tot = max => { for (let i = 0; i <= max * 4; i++) { if (D.praatNu()) praatuit(); if (D.doel()[2] && !D.S.zwart) return i / 4; st(15); } return -1; };
    D.film.start(() => D.begin()); D.film.klaar(); st(2); });
  let q = await E(() => [D.S.stap, tot(40), D.doel()[0]]); eis('uit de grot: niet meteen, wel na een tel of twintig', q[1] >= 15 && q[1] < 40, q);
  await E(() => { speel({ tot: () => D.S.stap === 'w1vrij', max: 500 }); st(100); if (D.praatNu()) praatuit(); }); eis('de robot komt in het vrije dorp', await E(() => D.S.stap) === 'w1vrij');
  // de bel: de vergadering staat op het bord, de pijl komt later
  q = await E(() => { const v = D.S.vrij.v; v.luidt = 1; v.nu = null; v.bord = 'spoor'; D.S.ik.x = 1180; D.S.ik.y = 800; st(2); const eerst = [D.doel()[4], !!D.doel()[2], D.vrijer.rijen().map(r => r[0]).includes('wijs')]; D.vrijer.kies('wijs'); st(1); const na = !!D.doel()[2]; D.geduld.st.t = 0; D.geduld.st.doel = ''; return [eerst, na, tot(90)]; }); eis('na de bel: geen pijl, wel als je het vraagt, anders na een minuut', q[0][0] === 'c-kring' && !q[0][1] && q[0][2] && q[1] && q[2] > 50 && q[2] < 75, q);
  q = await E(() => { const v = D.S.vrij.v; v.luidt = 0; v.kring = 1; v.bank = 0; v.nu = 'plein'; st(2); D.vrijer.kies('bank'); st(1); return [D.doel()[4], !!D.doel()[2]]; }); eis('bankje gekozen in het boekje: meteen een pijl', q[0] === 'c-laat' && q[1], q);
  // de avond
  q = await E(() => { D.vrij.avond(); licht(); st(60); if (D.praatNu()) praatuit(); st(2); return [D.S.stap, D.doel()[0], !!D.doel()[2]]; }); eis("'s avonds: wel het bord, geen pijl", q[0] === 'w1vavond' && q[1] === 'Go to sleep' && !q[2], q);
  await E(() => D.teken()); if (process.argv[3]) await p.screenshot({ path: process.argv[3] });
  await p.keyboard.press('b'); await p.keyboard.press('e'); q = await E(() => { st(2); return [D.S.vrij.wijs, !!D.doel()[2], document.getElementById('boek').hidden]; }); eis("'s avonds de weg gevraagd in het boekje: meteen een pijl", q[0] === 'hol' && q[1], q);
  q = await E(() => { D.S.vrij.wijs = null; D.geduld.st.t = 0; st(2); return [!!D.doel()[2], tot(90)]; }); eis('niet gevraagd: na een minuut komt hij vanzelf', !q[0] && q[1] > 50 && q[1] < 70, q);
  q = await E(() => { const u = speel({ tot: () => D.S.kamer === 'hol', max: 200 }); return [u.ok, D.S.stap, D.S.kamer]; }); eis('de robot haalt zijn hol', q[0], q);
  eis('geen fouten', !fout.length, fout); console.log(mis ? mis + ' fout' : 'alles goed'); await b.close(); process.exit(mis ? 1 : 0); })();
