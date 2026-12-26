// Versie C, dag 1: er komt nooit vanzelf een pijl. Wie erom vraagt in het boekje krijgt er een, ook 's avonds en in de smidse. node test/geduld.js uit.html [map voor beelden]
const { chromium } = require('playwright'), path = require('path'), map = process.argv[3]; let mis = 0;
(async () => { const b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 960, height: 540 } })).newPage(), fout = []; p.setDefaultTimeout(200000); p.on('pageerror', e => fout.push(e.stack.slice(0, 300))); const E = (f, a) => p.evaluate(f, a), eis = (n, ok, x = '') => { if (!ok) mis++; console.log(ok ? 'goed ' : 'FOUT ', n, ok ? '' : JSON.stringify(x)); };
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.D && D.S && D.film && D.hol); await p.addScriptTag({ path: path.join(__dirname, 'hulp.js') });
  await E(() => { window.pijl = () => !!D.doel()[2];
    // zoveel tellen rondhangen: komt er een pijl? Loopt heen en weer als er plekken zijn
    window.hang = (tellen, plekken = []) => { const l = []; for (let i = 0; i < tellen * 2; i++) { if (plekken.length && i % 40 === 0) { [D.S.ik.x, D.S.ik.y] = D.motor.zoekVrij(...plekken[i / 40 % plekken.length]); } if (D.praatNu()) praatuit(); st(30); if (pijl()) { l.push([i / 2, D.S.stap, D.doel()[0]]); break; } } return l; };
    D.film.start(() => D.begin()); D.film.klaar(); st(2); });
  const foto = async n => { if (!map) return; await E(() => { if (D.praatNu()) praatuit(); st(2); D.teken(); }); await p.screenshot({ path: `${map}/${n}.png` }); }, vraag = async () => { await p.keyboard.press('b'); const open = await E(() => !document.getElementById('boek').hidden); await p.keyboard.press('e'); return E(o => { st(3); return [o, pijl(), document.getElementById('boek').hidden]; }, open); };
  const R = [[1180, 800], [420, 640], [560, 420], [1000, 660]];
  let q = await E(() => hang(200)); eis('in de grot: drie minuten geen pijl', !q.length, q);
  await E(() => { speel({ tot: () => D.S.stap === 'w1dorp', max: 200 }); st(700); D.geduld.st.gevraagd = 0; }); q = await E(() => hang(150)); eis('op weg naar het plein: geen pijl', !q.length, q);
  await E(() => { speel({ tot: () => D.S.stap === 'w1vrij', max: 500 }); st(100); if (D.praatNu()) praatuit(); D.geduld.st.gevraagd = 0; });
  // rondlopen met een klus op het bord
  q = await E(R => { D.w1rond.r().kaat = 1; const v = D.S.vrij.v; st(60); v.bord = 'klus'; v.welke = 'kaat'; v.klus = 0; st(30); const n = D.doel()[0], l = hang(240, R); return [n, l]; }, R); eis('vier minuten rondlopen met een klus: geen pijl', !q[1].length && /pumpkin|Pumpkin|Kate|pompoen/i.test(q[0]), q);
  q = await E(() => { D.S.vrij.v.bord = 'klus'; D.S.vrij.v.welke = 'kaat'; st(2); D.vrijer.kies('wijs'); st(2); return pijl(); }); eis('gevraagd bij een klus: wel', q); await E(() => { D.w1rond.r().kaat = 3; const v = D.S.vrij.v; v.bord = 'spoor'; v.nu = null; st(60); });
  // de bel
  q = await E(R => { const v = D.S.vrij.v, k = D.motor.klank, f = k.bel; let n = 0; k.bel = (...a) => { n++; return f(...a); }; v.luidt = 1; st(3); const l = hang(210, R); const d = D.doel()[4]; k.bel = f; return [l, n, d]; }, R); eis('na de bel: geen pijl, wel gaat de bel nog eens', !q[0].length && q[1] >= 2 && q[2] === 'c-kring', q);
  q = await E(() => { const r = D.vrijer.rijen().map(r => r[0]).includes('wijs'); D.vrijer.kies('wijs'); st(1); return [r, pijl()]; }); eis('na de bel gevraagd: wel een pijl', q[0] && q[1], q);
  // de smidse
  q = await E(() => { const v = D.S.vrij.v; v.luidt = 0; v.kring = 1; v.nu = 'plein'; D.S.ik.x = 1120; D.S.ik.y = 368; D.vrij.weg?.(); D.dagen.w1vrij.binnen('truus'); licht(); for (let i = 0; i < 40; i++) { if (D.praatNu()) praatuit(); st(30); } return [D.S.kamer, D.S.stap, D.doel()[0], hang(90)]; }); eis('in de smidse: geen pijl', q[0] === 'smidse' && !q[3].length, q);
  await p.keyboard.press('b'); await foto('smidse'); await p.keyboard.press('b'); q = await vraag(); eis('in de smidse gevraagd: wel', q.every(Boolean), q); await E(() => { D.vrij.uitsmidse(); licht(); D.S.kamer = null; D.motor.naarBuiten(1120, 372); st(60); if (D.praatNu()) praatuit(); D.S.vrij.k.truus = 2; });
  q = await E(R => { const v = D.S.vrij.v; v.bank = 0; v.tijd = 780; v.nu = null; const l = hang(150, R); return [l, D.S.stap]; }, R); eis('laat op de dag: geen pijl', !q[0].length, q); q = await E(() => { D.vrijer.kies('bank'); st(1); return pijl(); }); eis('bankje gekozen: wel', q);
  // de avond
  q = await E(R => { D.vrij.avond(); licht(); st(60); if (D.praatNu()) praatuit(); const l = hang(240, R); return [D.S.stap, D.doel()[0], l]; }, R); eis("'s avonds vier minuten rondlopen: geen pijl", q[0] === 'w1vavond' && q[1] === 'Go to sleep' && !q[2].length, q);
  await E(() => { D.S.ik.x = 860; D.S.ik.y = 940; st(60); }); await foto('avond'); q = await vraag(); eis("'s avonds gevraagd: wel", q.every(Boolean), q);
  q = await E(() => { const u = speel({ tot: () => D.S.kamer === 'hol', max: 200 }); return [u.ok, D.S.stap, D.S.kamer]; }); eis('en dan kom je in je hol', q[0], q);
  eis('geen fouten', !fout.length, fout); console.log(mis ? mis + ' fout' : 'alles goed'); await b.close(); process.exit(mis ? 1 : 0); })();
