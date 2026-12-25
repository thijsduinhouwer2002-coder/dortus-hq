// Scène 5. Het dorpsfeest. Gloop krijgt zijn eigen kruk en drie glazen cider. In het derde glas zit iets wits, en daar zeggen we niets over.
D.SCENES.feest = F => { const { S, ik, wie, zet, loop, beeld, bij, zeg, fx, kijk, hond } = F; let kruk, kip, dronken = 0, op = 0;
  return { duur: 13.6,
    begin() { S.tijd = 1236; F.G('muziek', 'intro5', { opnieuw: true }); F.G('omgeving', null); F.feest(); F.tafel(0); zet('bol', 726, 548, 'rechts'); zet('truus', 782, 530, 'rechts'); zet('kaat', 786, 600, 'rechts'); zet('prul', 940, 566, 'rechts', 1); zet('mina', 822, 602, 'rechts', 1); Object.assign(hond, { weg: false, x: 882, y: 600, links: true }); Object.assign(ik, { weg: false, x: 812, y: 574, r: 'rechts', links: false });
      zet('sjaan', 906, 552, 'rechts', 1); kruk = F.ding({ c: D.M.kruk(), weg: true, voet: 555 }); kip = { x: 728, d: F.ding({ c: D.SPUL.kip.c, voet: 551, x: 0, y: 0 }) }; beeld(1.4, 808, 530, 814, 544, 3, 1.8); },
    plan: [[.5, () => loop(wie.sjaan, 868, 550, 50, () => { kijk(wie.sjaan, -1, -1); kruk.weg = false; kruk.x = 834 - (kruk.c.width >> 1); kruk.y = 557 - kruk.c.height; fx('stoel', .8); zeg(wie.sjaan, 'kruk', 2.3); fx('gemompel', .5); })],
      [2, () => { op = .001; fx('plonsklein', .4); }],
      // later op de avond staan er drie glazen voor zijn neus
      [4, () => { bij('cider'); F.tafel(3); S.tijd = 1330; loop(wie.sjaan, 900, 548, 50, () => { wie.sjaan.links = true; }); beeld(2, 812, 540, 812, 540, 3.4, 2.7); }],
      ...[4.9, 5.9, 6.9].map((z, i) => [z, () => { F.tafel(4 + i); fx('slok', .8, .08 * i); ik.r = 'onder'; ik.links = false; ik.bol = 1; ik.oog = i === 2 ? 1 : null; dronken = i + 1; }]),
      [8, () => { bij(); ik.oog = 3; ik.x = 834; beeld(2.7, 812, 540, 836, 542, .9, 2.2); }],
      // heel ver weg, een klein licht bij de grot
      [8.8, () => { F.ZWAM.forEach(l => { l.uit = true; }); F.w.lampen.push(F.KAARSLICHT); beeld(1.35, 1392, 300, 1462, 272, 2.6, 1.7); }], [9.2, () => bij('licht')],
      [11.4, () => { ik.oog = null; ik.r = 'rechts'; beeld(1.5, 846, 540, 900, 536, 3, 1.35); loop(ik, 878, 576, 90, () => loop(ik, 1090, 520, 88)); }], [12.6, () => { bij(); hond.links = false; }]],
    stap(dt, u) { if (dronken) { ik.x += Math.cos(S.t * 2.6) * dronken * dt * 1.6; } // hij springt op zijn kruk, en die blijft onder hem staan
      if (op && op < 1) { op = Math.min(1, op + dt / .4); ik.x = 812 + 22 * op; ik.y = 574 - 17 * op; }
      if (op && u < 11.4 && !ik.loopt) ik.hop = 13 * op + Math.sin(op * Math.PI) * 10; else if (u >= 11.4) ik.hop = 0;
      kip.x += dt * (kip.om ? -17 : 17); if (kip.x > 824) kip.om = 1; const c = kip.d.c; kip.d.x = Math.round(kip.x) - (c.width >> 1); kip.d.y = 553 - c.height - (Math.floor(S.t * 7) & 1); if (c && kip.om) kip.d.weg = kip.x < 800; } }; };
