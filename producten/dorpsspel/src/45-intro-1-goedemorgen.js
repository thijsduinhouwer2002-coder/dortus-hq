// Scène 1. Acht jaar geleden. Een kleine roze blob hupt het plein op en zegt goedemorgen. Drie deuren gaan dicht.
D.SCENES.morgen = F => { const { S, wie, zet, loop, beeld, bij, zeg, fx, kijk } = F, B = D.INTROBEELD, gl = { x: 810, y: 640, b: 6, h: 10, oog: 0 }; let ding, hup = null, deur = null, rij = 0;
  const spring = (x, y, n, duur) => { hup = { x0: gl.x, y0: gl.y, x, y, n, t: 0, duur, i: -1 }; };
  // een shot van een deur: iemand rent naar binnen, de deur gaat dicht, het slot klikt
  const dicht = (id, van) => { const [x, y] = B.DEUREN[id]; ding.weg = true; ['bol', 'kaat', 'prul'].forEach(q => { wie[q].binnen = q !== id; }); beeld(1.9, x, y + 4, x, y - 2, 1.4, 2); deur = { d: B.maakdeur(F, id), u: 1, toe: 0 }; deur.d.zet(1); zet(id, x + van, y + 16, 'rechts', van > 0); loop(wie[id], x, y + 3, 105, () => { wie[id].binnen = true; deur.toe = 1; fx('deurdicht', .9); }); };
  return { duur: 12.8,
    begin() { S.tijd = 415; F.G('muziek', 'intro1', { opnieuw: true }); F.G('omgeving', 'dag'); ding = F.ding({ voet: 640 }); zet('bol', 764, 552, 'rechts'); zet('kaat', 846, 566, 'rechts', 1); zet('prul', 862, 544, 'rechts', 1); beeld(1.6, 810, 556, 810, 562, 4, 1.8); spring(810, 604, 4, 2.2); },
    plan: [[.4, () => bij('monster')],
      [2.6, () => { gl.oog = 3; }], [3, () => { gl.oog = 0; }],
      [3.6, () => { bij(); F.vraag('goedemorgen zeggen', { klaar() { zeg({ x: gl.x, y: gl.y + 22 }, 'groet', 1.7); gl.oog = 5; spring(gl.x, gl.y, 1, .4); fx('gemompel', .5); } }); }],
      // even kijkt iedereen alleen maar
      [4.2, () => { ['bol', 'kaat', 'prul'].forEach(id => { kijk(wie[id], gl.x - wie[id].x, gl.y - wie[id].y); wie[id].schrik = .3; }); fx('kipschrik', .35); }],
      [5, () => { F.G('muziek', 'intro1b', { opnieuw: true }); loop(wie.bol, 700, 500, 120); loop(wie.kaat, 706, 566, 120); loop(wie.prul, 812, 440, 120); }],
      [5.8, () => { S.ballon = []; dicht('bol', 26); }], [6.55, () => fx('hek', .6)],
      [6.95, () => dicht('kaat', 24)], [7.7, () => fx('hek', .6)],
      [8.1, () => dicht('prul', -22)], [8.85, () => fx('hek', .6)],
      [9.3, () => { deur = null; ['bol', 'kaat', 'prul'].forEach(q => { wie[q].binnen = true; }); ding.weg = false; gl.oog = 0; beeld(1.9, 810, 570, 810, 556, 4.4, 1.5); bij('deuren'); }],
      [10.4, () => { gl.oog = 2; }], [11.2, () => { gl.oog = 3; }], [12, () => { gl.oog = 0; }], [12.4, () => { gl.oog = 1; }], [12.55, () => { gl.oog = 0; }]],
    stap(dt) { if (hup) { hup.t += dt; const u = Math.min(1, hup.t / hup.duur), k = u * hup.n, i = Math.floor(k); gl.x = hup.x0 + (hup.x - hup.x0) * u; gl.y = hup.y0 + (hup.y - hup.y0) * u; gl.z = Math.sin((k - i) * Math.PI) * 7; if (i !== hup.i && u < 1) { hup.i = i; fx('plonsklein', .35); } if (u >= 1) { hup = null; gl.z = 0; } }
      for (const id of ['bol', 'kaat', 'prul']) { const m = wie[id]; if (m.schrik > 0) { m.schrik = Math.max(0, m.schrik - dt); m.hop = Math.sin(m.schrik / .3 * Math.PI) * 5; } }
      if (deur?.toe) deur.d.zet(deur.u = Math.max(0, deur.u - dt * 6)); F.op(ding, gl.y); B.opding(ding, { b: gl.b, h: gl.h, f: S.t * 3, oog: gl.oog }, gl.x, gl.y, gl.z || 0); },
    onder(g, cx, cy) { if (!ding.weg) B.schim(g, gl.x - cx, gl.y - cy, 7); },
    weg() { ['bol', 'kaat', 'prul'].forEach(id => { wie[id].schrik = 0; }); } }; };
