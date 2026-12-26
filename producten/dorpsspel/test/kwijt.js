// Dag 1: raak je een ding dat je voor een klus nodig hebt ooit kwijt? Op veel plekken Q drukken, en bij de ladder van Bol ook kijken wat E zegt.
// node test/kwijt.js uit.html
const { chromium } = require('playwright'), path = require('path'); let mis = 0; const eis = (n, ok, extra = '') => { if (!ok) mis++; console.log(ok ? 'goed ' : 'FOUT ', n, extra); };
(async () => { const b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 640, height: 360 } })).newPage(), fout = []; p.setDefaultTimeout(200000); p.on('pageerror', e => fout.push(e.message));
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.D && D.S && D.film && D.hol); await p.addScriptTag({ path: path.join(__dirname, 'hulp.js') });
  await p.evaluate(() => { D.S.pauze = true; localStorage.clear(); document.getElementById('begin').hidden = true; D.film.start(() => D.begin()); D.film.klaar(); st(2); speel({ tot: () => D.S.stap === 'w1rond', max: 300 }); });
  const uit = await p.evaluate(() => { const S = D.S, M = D.motor, l = []; st(60); for (const id of ['pompoen', 'lampion', 'poot']) { M.erin(id); const n = M.tel(id), voet = M.P.voet, plekken = [[voet.x, voet.y], [voet.x - 20, voet.y + 14]]; for (let x = 100; x < 1500; x += 90) for (let y = 260; y < 900; y += 80) plekken.push([x, y]);
      let kwijt = 0, gooi = 0; for (const [x, y] of plekken) { if (D.praatNu() || S.zwart || S.kamer || S.stap !== 'w1rond') break; Object.assign(S.ik, { x, y }); st(2); if (/gooien|throw/i.test(tip())) gooi++; tik('q'); st(3); if (M.tel(id) < n) { kwijt++; M.erin(id); } } l.push([id, plekken.length, kwijt, gooi, S.stap]); while (M.tel(id)) M.eruit(id); } return l; });
  for (const [id, n, kwijt, gooi, stap] of uit) eis(`${id}: nergens kwijt met Q`, !kwijt && !gooi && stap === 'w1rond', `plekken ${n}, kwijt ${kwijt}, gooien ${gooi}, ${stap}`);
  eis('geen fouten', !fout.length, fout[0] || ''); await b.close(); process.exit(mis ? 1 : 0); })();
