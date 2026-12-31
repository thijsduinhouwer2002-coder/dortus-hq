// Gloop is nooit onzichtbaar terwijl jij hem bestuurt (Thijs, 31 december: hij was weg op het plein). Een grapje in de Fields (stilstaan bij de varkens: dan zakt hij uit, en de Fields tekenen een plat plaatje) bleef soms aan
// als je daarna in het dorp was. Dat platte plaatje hoort alleen daar. Voor al het andere geldt: wie echt loopt, is te zien. In een filmpje of een spelletje bepaalt dat stuk het zelf.
(() => {
  const M = D.motor, { S, ik } = M; let vx = 0, vy = 0, t = 0;
  const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase !== 'spel' || !ik.weg || S.cam || S.zwart || D.praatNu() || D.volg?.aan || M.SCHERMEN.some(n => D[n]?.aan)) { t = 0; vx = ik.x; vy = ik.y; return uit; }
    const veld = S.oord === 'akkers' || S.kamer === 'akkers'; if (/^(plat|wiek)$/.test(ik.weg) && !veld) { ik.weg = false; return uit; }
    if ((typeof ik.weg === 'string' || (S.vdag || 1) < 5) && ik.loopt && Math.hypot(ik.x - vx, ik.y - vy) > .2) { t += dt; if (t > .15) { ik.weg = false; t = 0; } } else t = 0;
    vx = ik.x; vy = ik.y; return uit; };
})();
