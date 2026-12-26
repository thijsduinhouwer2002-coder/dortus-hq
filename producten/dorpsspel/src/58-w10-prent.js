// De letters op de losse schermen van dag 9 en 10 (59-dakhok.js, 59-kist.js, 49-nacht-5.js): zelfde tekenaar als D.prent, maar met de Engelse zinnen uit D.PRENT5 (39-werkdagen9i-en.js).
(() => {
  const P = D.prent, e = t => D.TAAL === 'nl' || !D.PRENT5 ? t : D.PRENT5[t] || String(t).replace(/^(\S+)( \d+)$/, (q, a, b) => (D.PRENT5[a] || a) + b);
  D.prent5 = { ...P, e, breed: t => P.breed(e(t)), schrijf: (g, t, ...r) => P.schrijf(g, e(t), ...r), ballon: (g, t, ...r) => P.ballon(g, e(t), ...r), toets: (g, naam, t, ...r) => P.toets(g, e(naam), e(t), ...r) };
})();
