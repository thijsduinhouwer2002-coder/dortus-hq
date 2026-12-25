// Een leeg bord leek stuk: is er buiten drie tellen niets op het bord, dan staat er "Kijk gerust rond". Geen pijl, geen tweede regel.
// Alleen buiten en alleen als je zelf kunt lopen. Binnen loopt er dan altijd iets, daar zou het niet kloppen.
(() => {
  const M = D.motor, { S } = M, LEEG = 3; let leeg = 0; const doel = D.doel;
  const vrij = () => S.fase === 'spel' && !S.kamer && !S.zwart && !S.cam && !S.zit && !D.praatNu() && !D.hoortNu?.() && !M.SCHERMEN.some(n => D[n]?.aan);
  const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase === 'spel' && !doel()[0] && vrij()) leeg += dt; else leeg = 0; return uit; };
  D.doel = () => { const d = doel(); return !d[0] && leeg > LEEG && vrij() ? ['Kijk gerust rond', '', null, undefined, 'kijkrond'] : d; };
})();
