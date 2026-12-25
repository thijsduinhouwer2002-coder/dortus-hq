// Scène 4. Hetzelfde beeld als scène 1, acht jaar later. De deuren staan open, en nu zegt iedereen iets terug.
D.SCENES.later = F => { const { S, ik, wie, zet, loop, beeld, bij, zeg, fx, kijk, hond } = F, B = D.INTROBEELD; let deuren = {};
  const open = id => { const [x, y] = B.DEUREN[id]; beeld(1.9, x, y - 2, x, y + 4, 1.2, 1.8); deuren[id] = { d: B.maakdeur(F, id), u: 0 }; fx('deuropen', .8); };
  return { duur: 10.4,
    begin() { S.tijd = 480; F.G('muziek', 'intro4', { opnieuw: true }); F.G('omgeving', 'dag'); open('bol'); bij('later'); },
    plan: [[.35, () => { zet('bol', 497, 337); loop(wie.bol, 512, 356, 40); }], [1.1, () => { wie.bol.binnen = true; open('kaat'); }], [1.45, () => { zet('kaat', 200, 543); loop(wie.kaat, 214, 562, 40); }],
      [2.2, () => { wie.kaat.binnen = true; open('prul'); }], [2.55, () => { zet('prul', 810, 303); loop(wie.prul, 810, 322, 36); }],
      [3.3, () => { deuren = {}; zet('bol', 744, 546, 'rechts'); zet('truus', 868, 542, 'rechts', 1); zet('kaat', 846, 572, 'rechts', 1); zet('mina', 742, 580, 'rechts'); zet('prul', 812, 446); zet('sjaan', 904, 566, 'rechts', 1); Object.assign(hond, { weg: false, x: 726, y: 590, links: false, r: 'rechts' }); Object.assign(ik, { weg: false, x: 810, y: 640, r: 'boven' }); beeld(1.6, 810, 556, 810, 562, 4, 1.8); loop(ik, 810, 604, 40, () => { ik.r = 'onder'; }); }],
      [4.6, () => { bij(); F.vraag('goedemorgen zeggen', { klaar() { zeg(ik, 'groet', 1.5); ik.bol = 1; fx('gemompel', .5); ['bol', 'truus', 'kaat', 'mina', 'sjaan'].forEach(id => kijk(wie[id], ik.x - wie[id].x, ik.y - wie[id].y)); } }); }],
      [6, () => { zeg(wie.bol, 'laterbol', 1.5); fx('gemompel', .5); }], [7.4, () => { zeg(wie.truus, 'latertruus', 1.4); fx('gemompel', .4); }],
      [8.5, () => { loop(wie.mina, 794, 592, 110, () => { kijk(wie.mina, 1, 0); zeg(wie.mina, 'latermina', 1.6); }); loop(hond, 770, 604, 80); ik.oog = 5; }], [9.6, () => { S.fx.push({ hart: 1, x: ik.x, y: ik.y - 24, t: 0 }); }]],
    stap(dt) { for (const id in deuren) { const q = deuren[id]; q.u = Math.min(1, q.u + dt * 4); q.d.zet(q.u); } } }; };
