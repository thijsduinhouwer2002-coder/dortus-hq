// Versie D: Esc stopt waar je mee bezig bent. In een keuze kiest Esc de weg terug ("Never mind", "Not yet", "Maybe later"), dat kost geen vraag. Op een bankje sta je op.
// Is een klus af en staat diegene ernaast, dan begint die er zelf over. Anders bleef er een uitroepteken staan bij iemand met wie je net klaar was (Thijs, 27 december)
(() => {
  if (!D.boekje) return;
  const M = D.motor, { S, ik } = M, $ = id => document.getElementById(id);
  addEventListener('keydown', e => { if (e.key !== 'Escape' || S.fase !== 'spel' || !$('begin').hidden || !$('boek').hidden || D.pet?.bezig() || D.plattegrond?.aan()) return;
    const g = D.praatNu(), stop = () => { e.preventDefault(); e.stopImmediatePropagation(); };
    if (g?.keus) { stop(); if (e.repeat) return; const l = g.keus.map(q => D.v?.(q[0]) || q[0]), n = l.findLastIndex(t => /^(never mind|not yet|not now|maybe later)/i.test(t)); if (n >= 0) for (const s of ['keydown', 'keyup']) dispatchEvent(new KeyboardEvent(s, { key: String(n + 1) })); return; }
    /* uit het bakken stappen: je staat weer buiten en kunt opnieuw beginnen. Het deeg dat al klaar was, blijft klaar */ if (S.deegterug && S.kamer === 'bol' && D.werk?.nu() && !S.zwart && !g) { stop(); if (e.repeat) return; D.werk.stop(); M.naarBuiten(...S.deegterug.ik); return; }
    if (S.zit && !S.zwart && !S.straks?.length && !g) { stop(); S.zit = 0; ik.r = 'onder'; } }, true);
  let t = 0; const oud = D.stap; D.stap = dt => { const uit = oud(dt); if ((t += dt) < .4) return uit; t = 0;
    if (S.stap !== 'w1vrij' || !S.vrij?.v || S.fase !== 'spel' || D.praatNu() || S.zwart || S.kamer || S.oord || S.straks?.length || D.toont || D.pet?.bezig() || D.w1rond.bezig() || !$('boek').hidden) return uit;
    const r = D.w1rond.r(), id = ['bol', 'kaat', 'sjaan', 'mina', 'truus', 'prul'].find(i => r[i] === 2 && M.wie[i] && !M.wie[i].binnen && !M.wie[i].kamer && M.afst(M.wie[i], ik) < 130), af = S.vrij.v.zelfaf ||= {};
    if (id && !af[id]) { af[id] = 1; D.dagen.w1vrij.spreek(M.wie[id]); } return uit; };
})();
