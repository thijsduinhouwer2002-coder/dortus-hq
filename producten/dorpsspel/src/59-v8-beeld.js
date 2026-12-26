// Dag 8, vrij: de tekeningen. Wat er wanneer staat, regelt 59-v8-dag.js.
(() => {
  if (!D.GESPREK.vrij8) return;
  const B = {};
  // de kar van Cora: een platte wagen met twee wielen en een zeil van niks
  B.kar = doe(66, 40, p => { p.rect(4, 14, 54, 5, '#c98f5a').rect(4, 14, 54, 1, '#f3cc92').rect(4, 18, 54, 2, '#8f5a42').rect(4, 8, 3, 8, '#a86f4a').rect(55, 8, 3, 8, '#a86f4a').rect(4, 8, 54, 2, '#e0aa70').rect(58, 16, 7, 2, '#8f5a42'); for (const x of [16, 45]) { p.schaduwbol(x, 28, 9, 9, ['#54313a', '#6b4038', '#8f5a42'].map(D.kleur), x, .1).schaduwbol(x, 28, 5, 5, ['#e0aa70', '#c98f5a'].map(D.kleur), x + 1, .1).rect(x - 1, 20, 2, 16, '#6b4038').rect(x - 8, 27, 16, 2, '#6b4038').rect(x - 1, 27, 2, 2, '#f4c752'); } });
  B.geit = [D.T.geit(), 0]; { const c = B.geit[0], d = D.mk(c.width, c.height), g = d.getContext('2d'); g.translate(c.width, 0); g.scale(-1, 1); g.drawImage(c, 0, 0); B.geit[1] = d; }
  // Vera's windzak, zonder paal: drie standen, hij wappert ook als hij vastzit
  B.sok = [0, 1, 2].map(i => { const c = D.T.heuvelwindzak(i), d = D.mk(40, 30), g = d.getContext('2d'); g.drawImage(c, 8, 4, 40, 26, 0, 0, 40, 26); return d; });
  // het blad van Bun: leeg, en later op de dag vol
  const blad = vol => doe(34, 16, p => { p.rect(2, 10, 30, 3, '#8d8ea0').rect(2, 10, 30, 1, '#d6d8e0').rect(2, 12, 30, 1, '#5d5875'); if (vol) for (const x of [8, 17, 26]) p.schaduwbol(x, 8, 4, 3, ['#a8642e', '#d08a42', '#eab062', '#fbd88e'].map(D.kleur), x, .1); });
  B.blad = [blad(0), blad(1)];
  B.munt = doe(6, 6, p => p.rect(1, 1, 4, 4, '#f4c752').rect(1, 1, 3, 1, '#fff2b0').rect(2, 4, 3, 1, '#b8842c'));
  B.lap = doe(11, 8, p => p.rect(2, 2, 7, 4, '#e8f0f4').rect(2, 2, 7, 1, '#ffffff').rect(3, 5, 6, 1, '#a8bcd0').rect(4, 3, 1, 2, '#e58a9a').rect(7, 3, 1, 2, '#e58a9a'));
  // de naald van Rita, op een lap meelzak
  B.lapje = doe(66, 30, p => { p.rect(2, 12, 62, 15, '#cdb79a').rect(2, 12, 62, 2, '#ead9bd').rect(2, 25, 62, 2, '#9a8470'); for (let i = 0; i < 90; i++) p.set(3 + D.hash(i, 1, 71) * 60 | 0, 14 + D.hash(i, 2, 71) * 11 | 0, i & 1 ? '#bfa684' : '#dcc8a6'); });
  B.naald = doe(5, 20, p => p.rect(2, 1, 1, 16, '#f4f6fa').rect(1, 1, 3, 4, '#c8ccd8').rect(2, 2, 1, 2, '#5d5875'));
  D.v8beeld = B;
})();
