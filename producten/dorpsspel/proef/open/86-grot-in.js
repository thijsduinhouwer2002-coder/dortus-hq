// Versie D: op dag 2 en 3 kun je de grot in (Thijs, 31 december: "zou leuk zijn als ik daar in kon gaan"). Op dag 7 regelt 58-v7-dag.js het.
// Er ligt niets nieuws over de kaars: wat daar te vinden is hoort bij dag 7.
(() => {
  if (!D.boekje || !D.DAG23_EN?.grot) return;
  const M = D.motor, { S, ik, P, klank, praat, roep } = M, Z = D.DAG23_EN.grot, PLEK = [['lig', { x: 342, y: 218, kamer: 'grot', hoog: 18 }], ['vet', { x: 306, y: 206, kamer: 'grot', hoog: 18 }]];
  for (const st of ['v2vrij', 'v3vrij']) { const T = D.dagen[st], oud = T.kansen; T.kansen = k => { oud(k); if (!S.vrij || S.zwart) return;
    if (!S.kamer && !S.oord && !S.drempel) k(P.grot, 34, 'naar binnen', () => { klank.slok(); M.overgang(() => M.kamerIn('grot')); }, 6, 'naar binnen');
    if (S.kamer === 'grot') for (const [id, o] of PLEK) k(o, 30, 'bekijken', () => { const n = S.vrij.v.grot ||= {}; if (!n[id]) { n[id] = 1; return praat(Z[id]); } roep(ik, Z[id].at(-1)[1], 3.5); }, 0, Z.knop[id]); }; }
})();
