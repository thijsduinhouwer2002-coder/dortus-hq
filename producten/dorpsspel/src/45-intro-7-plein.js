// Scène 7. Het plein, met dezelfde feestlampjes, nu in de regen. Ze gaan een voor een uit. In de bliksem staat iets groots en roze, van achteren.
// Het loopt niet, en zegt niets. Bol roept een naam, en de donder gaat overal overheen.
D.SCENES.plein = F => { const { S, w, wie, zet, beeld, zeg, fx } = F, LAMP = F.LAMPEN, /* precies zoals ze het op dag 1 vertellen (D.WAAR1): Bol achter Kaat, Prul achter Sjaan. Truus staat er bewust niet bij: verder niets over zeggen */ MENS = [['sjaan', 774, 570, 'rechts'], ['prul', 752, 580, 'rechts'], ['mina', 850, 596, 'rechts', 1], ['kaat', 867, 590, 'rechts', 1], ['bol', 900, 608, 'rechts', 1]]; let p, titel = 0;
  return { duur: 15, hard: 1, op: 2.4,
    begin() { S.tijd = 1410; F.G('omgeving', 'regen'); F.G('muziek', 'intro7', { opnieuw: true }); LAMP.forEach(l => { l.uit = false; }); p = F.plein = { t: 0, vaag: .2, flits: 0, val: null, sling: .99 }; beeld(1.1, 810, 500, 810, 520, 3.4, 1.5); },
    plan: [...LAMP.map((l, i) => [.9 + i * .22, () => { p.uit = [l, 0]; p.sling = 1 - (i + 1) / LAMP.length; fx('lampuit', .7, (l.x - 810) / 400); }]),
      [2.75, () => { p.zwart = 1; p.sling = 0; S.tijd = 720; S.nep = { x: 810, y: 562 }; MENS.forEach(q => zet(...q)); beeld(1.6, 812, 540, 812, 540, 1); }],
      // eerst alleen het beeld, twee tellen lang
      [3.5, () => { p.flits = 1; p.duur = 4.6; F.schok(.5); fx('donder', .5, .4); beeld(1.6, 812, 540, 812, 538, 4, 1.8); }],
      [5.6, () => { p.flits = 1; p.duur = 3.6; zeg({ x: 917, y: 607, id: 'bol', beeld: 1 }, 'stop', 2.8); }],
      [8, () => { fx('donder', 1); fx('donder', .8, -.4); F.schok(1); }], [8.8, () => { S.ballon = []; }],
      // donker. Je hoort het alleen
      [9.2, () => { fx('kraak', 1, -.2); }], [9.6, () => { fx('glas', 1, .3); fx('plankleg', 1); }], [10, () => { fx('puin', 1); F.schok(.6); }],
      [10.6, () => { S.nep = null; MENS.forEach(q => { wie[q[0]].binnen = true; }); F.dorp(true); p.leeg = 1; p.flits = 1; p.duur = 2.4; F.schok(.4); fx('donder', .9, -.2); beeld(1.3, 810, 520, 810, 512, 1.6, 1.2); }],
      [12, () => { F.donker = 0; F.doof(0); F.plein = null; beeld(1, 810, 512); S.cam = [810, 512]; F.G('omgeving', null); titel = .001; }]],
    stap(dt) { if (titel) titel += dt; },
    over(g) { if (!titel) return; g.fillStyle = '#0d0814'; g.fillRect(0, 0, D.W, D.H); const c = this.logo ||= D.logo(), u = Math.min(1, titel / .5), z = 1.6; g.globalAlpha = Math.min(1, u, Math.max(0, (3.1 - titel) / .5)); g.drawImage(c, Math.round((D.W - c.width * z) / 2), Math.round((D.H - c.height * z) / 2 - 6), c.width * z, c.height * z); g.globalAlpha = 1; } }; };
