// Scène 2. Nacht en regen. Er zit een gat in het dak van de bakker. Gloop gaat erop zitten en blijft daar tot de zon schijnt.
D.SCENES.dak = F => { const { S, wie, zet, loop, beeld, bij, zeg, fx, kijk } = F, B = D.INTROBEELD, GAT = [F.dakgat.x + 17, F.dakgat.y + 20], gl = { b: 8, h: 14, oog: 0, x: 588, y: 352, z: 0, plat: 0, zz: 0 }, PAD = [[588, 352, 0], [566, 338, 30], [541, 322, 60], [GAT[0] + 2, GAT[1], 0]]; let ding, gat, emmer, brood, sprong = null, lek = 1, deur, lamp, maan;
  const naar = i => { const [x, y, z] = PAD[i]; sprong = { x0: gl.x, y0: gl.y, z0: gl.z, x, y, z, t: 0 }; fx('plonsklein', .4); };
  return { duur: 11,
    begin() { S.tijd = 1290; F.G('muziek', null, { over: 1 }); F.G('omgeving', 'regen'); F.regen = 1; gat = F.ding({ ...F.dakgat, voet: 335 }); ding = F.ding({ voet: 352 }); { const c = D.mk(12, 11); c.getContext('2d').drawImage(D.T.emmer(), 3, 19, 12, 11, 0, 0, 12, 11); emmer = F.ding({ c, x: 0, y: 0, voet: 351 }); } emmer.x = 477 - (emmer.c.width >> 1); emmer.y = 352 - emmer.c.height; deur = B.maakdeur(F, 'bol'); deur.zet(1); lamp = F.lamp({ x: 497, y: 318, r: 34, koel: F.WARM }); maan = F.lamp({ x: GAT[0], y: GAT[1] - 18, r: 30, koel: [150, 130, 170], uit: true }); zet('bol', 497, 347, 'boven'); beeld(1.7, 512, 316, 496, 308, 5, 2.1); },
    plan: [[.4, () => bij('dak')], [1, () => naar(1)], [1.55, () => naar(2)], [2.2, () => naar(3)],
      [2.75, () => { gl.plat = 1; lek = 0; maan.uit = false; fx('slok', .5); }], [3.3, () => { gl.oog = 5; kijk(wie.bol, 0, -1); }], [4.2, () => { kijk(wie.bol, 0, 1); }], [4.6, () => { gl.oog = 1; }],
      [5.2, () => F.doof(2.4)],
      // de zon schijnt, en hij zit er nog
      [5.8, () => { F.doof(-2); S.tijd = 560; F.regen = 0; F.G('omgeving', 'dag'); F.G('muziek', 'dagrustig'); bij(); lamp.uit = maan.uit = true; gl.zz = 1; emmer.weg = true; beeld(2.1, 492, 314, 486, 310, 5, 2.3); zet('bol', 497, 342, 'onder'); fx('vogel', .7); }],
      [6.3, () => loop(wie.bol, 474, 346, 52, () => { kijk(wie.bol, 0, -1); })],
      [7.1, () => { brood = F.ding({ c: D.SPUL.brood.c, voet: 345 }); brood.x = 473 - (brood.c.width >> 1); brood.y = 323 - brood.c.height; fx('voetstaphout', .5); }], [7.4, () => loop(wie.bol, 490, 351, 40, () => { kijk(wie.bol, 0, -1); })],
      [7.9, () => { zeg(wie.bol, 'dakbol', 2.6); }], [8.8, () => { gl.oog = 0; gl.zz = 0; }], [9.3, () => { gl.oog = 5; }]],
    stap(dt, u) { if (sprong) { const q = sprong; q.t += dt / .42; const k = Math.min(1, q.t); gl.x = q.x0 + (q.x - q.x0) * k; gl.y = q.y0 + (q.y - q.y0) * k; gl.z = q.z0 + (q.z - q.z0) * k + Math.sin(k * Math.PI) * 14; if (k >= 1) { sprong = null; gl.t = 0; } } gl.plat = Math.max(0, gl.plat - dt * 2.4);
      const op = gl.x < 545, plat = Math.sin(gl.plat * Math.PI) * .35, zit = op && !sprong && lek === 0; F.op(ding, op || gl.z > 12 ? 336 : gl.y); B.opding(ding, { b: Math.round((zit ? 12 : 8) * (1 + plat * .5)), h: Math.round((zit ? 13 : 14) * (1 - plat)), f: S.t * (gl.oog === 1 ? 1.2 : 3), oog: gl.oog }, gl.x, gl.y - (zit ? 5 : 0), gl.z); },
    onder(g, cx, cy) { if (gl.x > 545) B.schim(g, gl.x - cx, gl.y - cy, 9); },
    teken(g, cx, cy) { // het water valt in de emmer, tot hij erop zit
      if (lek) { g.fillStyle = '#8fb4e0'; for (let i = 0; i < 3; i++) { const v = (S.t * 1.7 + i / 3) % 1; g.fillRect(477 - cx, Math.round(302 + v * v * 40) - cy, 1, 4); } }
      if (gl.zz) for (let i = 0; i < 2; i++) { const v = (S.t * .5 + i * .5) % 1, n = 3 + Math.round(v * 2), x = Math.round(gl.x + 11 + v * 12 - cx), y = Math.round(gl.y - 18 - v * 20 - cy); g.globalAlpha = Math.min(1, v * 5, (1 - v) * 2.5) * .9; g.fillStyle = '#fff0f4'; g.fillRect(x, y, n, 1); g.fillRect(x, y + n - 1, n, 1); for (let j = 1; j < n - 1; j++) g.fillRect(x + n - 1 - j, y + j, 1, 1); g.globalAlpha = 1; } } }; };
