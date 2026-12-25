// Adempauze op dag 5 tot en met 14: is een stuk klaar, dan is het bord vijf tellen leeg voordat het volgende erop komt.
// Alleen het bord en de pijl wachten. Lopen, praten en alles aanraken kan gewoon. Er wordt niets van bewaard: na het laden staat het bord er meteen.
(() => {
  const M = D.motor, { S } = M, DAG = /^d([5-9]|1[0-4])(?!\d)/, ADEM = 3, VAKER = 30; /* nooit twee pauzes binnen dertig tellen */
  let was = '', adem = 0, sinds = 99; const dag = s => (DAG.exec(s) || [])[1], bezig = () => D.praatNu() || S.zwart || M.SCHERMEN.some(n => D[n]?.aan);
  const oud = D.stap; D.stap = dt => { const uit = oud(dt), nu = S.stap; if (nu !== was) { const zelfde = S.fase === 'spel' && dag(nu) && dag(nu) === dag(was); if (!zelfde) adem = 0; else if (sinds > VAKER && !/bed$/.test(nu)) { adem = ADEM; sinds = 0; } was = nu; }
    if (S.fase === 'spel' && !bezig()) { sinds += dt; if (adem > 0) adem -= dt; } return uit; };
  D.adem = () => adem > 0 && S.fase === 'spel'; const doel = D.doel; D.doel = () => D.adem() ? D.LEEG : doel();
})();
