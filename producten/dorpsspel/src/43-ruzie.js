// De bewoners praten onder elkaar, in ballonnen, terwijl jij gewoon doorloopt. Tekst: D.RUZIE in 39-werkdagen.js.
// D.hoor('iemand', klaar): speelt de regels één voor één. Wie praat, kijkt naar wie er het laatst iets zei. Begint er een echt gesprek, dan wacht het.
(() => {
  const { S, wie, kijk, roep } = D.motor, duur = t => Math.max(2.1, 1.6 + t.length * .05);
  let nu = null;
  D.hoor = (id, klaar) => { nu = { regels: D.RUZIE[id], i: 0, t: .4, klaar, vorige: null, wie: [...new Set(D.RUZIE[id].map(r => r[0]))] }; };
  D.hoortNu = () => nu; D.hoorstil = () => { nu = null; };
  const oud = D.stap;
  D.stap = dt => { oud(dt); if (!nu || S.fase !== 'spel' || D.praatNu()) return;
    for (const k of nu.wie) { wie[k].wacht = 1; wie[k].route = null; wie[k].loopt = false; }
    // zegt iemand iets tegen jou, dan houden de anderen hun mond. Was er een zin afgekapt, dan komt die daarna opnieuw
    if (S.ballon.some(b => b.o.beeld && !b.hoor && /[a-z]/i.test(b.tekst) && Math.hypot(b.o.x - S.ik.x, b.o.y - S.ik.y) < 260)) { if (nu.i > 0 && nu.t > .5 && !S.ballon.some(b => b.hoor)) nu.i--; nu.t = .4; return; }
    if ((nu.t -= dt) > 0) return;
    // staat de spreker buiten beeld, dan zegt niemand meer iets: een ballon zonder gezicht eronder snapt niemand
    { const m = nu.regels[nu.i] && wie[nu.regels[nu.i][0]]; if (S.nieuwbegin && /^w1/.test(S.stap) && m && (Math.abs(m.x - S.ik.x) > D.W / 2 - 24 || Math.abs(m.y - S.ik.y) > D.H / 2 - 30)) { const k = nu.klaar; nu = null; return k?.(); } }
    const r = nu.regels[nu.i++];
    if (!r) { const k = nu.klaar; nu = null; return k?.(); }
    const m = wie[r[0]], naar = nu.vorige && nu.vorige !== m ? nu.vorige : wie[nu.wie.find(k => wie[k] !== m)];
    if (naar) kijk(m, naar.x - m.x, naar.y - m.y);
    S.ballon = S.ballon.filter(b => !nu.wie.some(k => wie[k] === b.o));
    roep(m, r[1], duur(r[1])); { const b = S.ballon.at(-1); if (b?.o === m) b.hoor = 1; } D.spel.klank.praat(r[0]); nu.vorige = m; nu.t = duur(r[1]) + .1; };
})();
