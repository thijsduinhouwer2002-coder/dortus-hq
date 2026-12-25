// De bewoners praten onder elkaar, in ballonnen, terwijl jij gewoon doorloopt. Tekst: D.RUZIE in 39-werkdagen.js.
// D.hoor('iemand', klaar): speelt de regels één voor één. Wie praat, kijkt naar wie er het laatst iets zei. Begint er een echt gesprek, dan wacht het.
(() => {
  const { S, wie, kijk, roep } = D.motor, duur = t => Math.max(2.1, 1.6 + t.length * .05);
  let nu = null;
  D.hoor = (id, klaar) => { nu = { regels: D.RUZIE[id], i: 0, t: .4, klaar, vorige: null, wie: [...new Set(D.RUZIE[id].map(r => r[0]))] }; };
  D.hoortNu = () => nu;
  const oud = D.stap;
  D.stap = dt => { oud(dt); if (!nu || S.fase !== 'spel' || D.praatNu()) return;
    for (const k of nu.wie) { wie[k].wacht = 1; wie[k].route = null; wie[k].loopt = false; }
    if ((nu.t -= dt) > 0) return;
    const r = nu.regels[nu.i++];
    if (!r) { const k = nu.klaar; nu = null; return k?.(); }
    const m = wie[r[0]], naar = nu.vorige && nu.vorige !== m ? nu.vorige : wie[nu.wie.find(k => wie[k] !== m)];
    if (naar) kijk(m, naar.x - m.x, naar.y - m.y);
    S.ballon = S.ballon.filter(b => !nu.wie.some(k => wie[k] === b.o));
    roep(m, r[1], duur(r[1])); D.spel.klank.praat(r[0]); nu.vorige = m; nu.t = duur(r[1]) + .1; };
})();
