// Is er op een vrije dag niets meer te doen behalve wachten op de avond, dan wijst de pijl vanzelf naar de bank bij het prikbord.
// Zegt het bord dat je op de bank kunt gaan zitten, dan staat de pijl er in het dorp ook al boven. Er staan meer banken, en maar een ervan telt.
(() => {
  const S = D.S, B = D.vrij2.LAND.BANK; let t = 0; { const o = D.doel; D.doel = () => { const q = o(); return q && !q[2] && !S.oord && !S.kamer && /^v\d+vrij$/.test(S.stap) && /the bench/.test(q[1] || '') ? Object.assign([...q], { 2: [B.x, B.y - 18] }) : q; }; }
  const oud = D.stap; D.stap = dt => { const uit = oud(dt); if ((t += dt) < .5) return uit; t = 0; const n = /^v(\d+)vrij$/.exec(S.stap)?.[1], v = n && D['vrij' + n]; if (!v?.regels || !S.vrij || S.fase !== 'spel' || S.vrij.wijs || S.zwart || S.straks || D.praatNu()) return uit;
    const l = v.regels(); if (l.length === 1 && l[0][0] === 'bank') S.vrij.wijs = 'bank'; return uit; };
})();
