// Scène 7. Het plein, met dezelfde feestlampjes, nu in de regen. Ze gaan een voor een uit. In de bliksem staat iets groots en roze, van achteren.
// Bol roept een naam, en dan sloopt het de kraam, een lantaarn, het dak van de bakker en het raadhuis (wens van Thijs, 25 dec). Je ziet nooit meer dan een rug.
D.SCENES.plein = F => { const { S, w, wie, zet, beeld, zeg, fx } = F, LAMP = F.LAMPEN, /* precies zoals ze het op dag 1 vertellen (D.WAAR1): Bol achter Kaat, Prul achter Sjaan. Truus staat er bewust niet bij: verder niets over zeggen */ MENS = [['sjaan', 774, 570, 'rechts'], ['prul', 752, 580, 'rechts'], ['mina', 850, 596, 'rechts', 1], ['kaat', 867, 590, 'rechts', 1], ['bol', 900, 608, 'rechts', 1]]; let p, titel = 0;
  const HOUT = [['#7a4a34', '#c98f5a'], ['#5a3640', '#a86c48'], ['#3f6d9a', '#8fc0e0'], ['#d8d0e0', '#ffffff']], GLAS = [['#c89a30', '#fff0a8'], ['#4b4560', '#8f8aa8']], ROOD = [['#8a3a34', '#d8604c'], ['#a8482f', '#f08a5c'], ['#5a3640', '#a86c48']], PAARS = [['#4a3a78', '#8a6cc0'], ['#5c4890', '#a88ad8'], ['#5a3640', '#a86c48']];
  let dicht = 0; const flits = d => { p.flits = 1; p.duur = d; }, weg = () => MENS.forEach(q => { wie[q[0]].binnen = true; wie[q[0]].loopt = false; });
  const klap = (x, y, z, n, kl, wijd) => { F.schok(1.25); flits(1.6); F.brokken(x, y, z, n * 2, kl, wijd); for (const d of [-34, -14, 6, 24, 40]) S.fx.push({ stof: 1, x: x + d, y: y + (d & 3), t: 0 }); };
  return { duur: 21.4, hard: 1, op: 2.4,
    begin() { S.tijd = 1410; F.G('omgeving', 'regen'); F.G('muziek', 'intro7', { opnieuw: true }); LAMP.forEach(l => { l.uit = false; }); p = F.plein = { t: 0, vaag: .2, flits: 0, val: null, sling: .99 }; beeld(1.1, 810, 500, 810, 520, 3.4, 1.5); },
    plan: [...LAMP.map((l, i) => [.9 + i * .22, () => { p.uit = [l, 0]; p.sling = 1 - (i + 1) / LAMP.length; fx('lampuit', .7, (l.x - 810) / 400); }]),
      [2.75, () => { p.zwart = 1; p.sling = 0; S.tijd = 720; S.nep = { x: 810, y: 562 }; MENS.forEach(q => zet(...q)); beeld(1.6, 812, 540, 812, 540, 1); }],
      // eerst alleen het beeld, twee tellen lang
      [3.5, () => { p.flits = 1; p.duur = 4.6; F.schok(.5); fx('donder', .5, .4); beeld(1.6, 812, 540, 812, 538, 4, 1.8); }],
      [5.6, () => { p.flits = 1; p.duur = 3.6; zeg({ x: 917, y: 607, id: 'bol', beeld: 1 }, 'stop', 2.8); }],
      // en dan gaat het los. Vier klappen, elke keer in een nieuwe bliksem. Bijna alles wat hier breekt, ligt er op dag 1 nog zo bij
      // 1. de kraam. Iedereen rent weg
      [7.9, () => { S.ballon = []; flits(1.9); fx('donder', 1); p.ren = [858, 557, .62, () => { p.val = 0; F.sloop('plein'); klap(896, 548, 30, 26, HOUT); fx('plankleg', 1, .3); fx('puin', 1, .2); }]; }],
      [8.35, () => { fx('gemompel', .8); [['sjaan', 640, 660], ['prul', 610, 640], ['mina', 960, 700], ['kaat', 985, 690], ['bol', 1010, 650]].forEach(([id, x, y], i) => F.loop(wie[id], x, y, 118 + i * 5)); }],
      // 2. de lantaarn, de andere kant op
      [9.75, () => { flits(1.7); fx('donder', .7, -.4); p.ren = [772, 583, .7, () => { F.stuk(752, 578); klap(752, 566, 30, 14, GLAS); fx('glas', 1, -.3); fx('kraak', .9, -.3); }]; }],
      // 3. het dak van de bakker
      [11.3, () => { weg(); S.nep = { x: 640, y: 356 }; beeld(1.5, 506, 304, 506, 310, 2.4, 1.6); flits(2.1); fx('donder', .8, .3); p.ren = [566, 346, .95, () => { F.dakstuk(0); F.sloop('bakker'); klap(510, 334, 74, 34, ROOD, 44); fx('kraak', 1); fx('puin', 1); }]; }],
      // 4. het raadhuis
      [13.3, () => { S.nep = { x: 690, y: 322 }; beeld(1.5, 806, 256, 810, 262, 2.4, 1.7); flits(2.1); fx('donder', 1, -.3); p.ren = [752, 314, .8, () => { F.dakstuk(1); F.stuk(866, 350); F.sloop('raadhuis'); klap(810, 304, 80, 38, PAARS, 50); fx('glas', 1); fx('puin', 1); fx('kraak', 1, .2); }]; }],
      // stil en donker
      [15.3, () => { S.nep = null; dicht = 1; }],
      [16, () => { dicht = 0; F.donker = 0; delete S.sloop; F.dorp(true); p.brok = null; p.leeg = 1; flits(3.6); F.schok(.4); fx('donder', .9, -.2); beeld(1.5, 812, 510, 690, 336, 2.3, 1); }],
      [18.4, () => { F.donker = 0; F.doof(0); F.plein = null; beeld(1, 810, 512); S.cam = [810, 512]; F.G('omgeving', null); titel = .001; }]],
    stap(dt) { if (dicht) F.donker = 1; if (titel) titel += dt; },
    over(g) { if (!titel) return; g.fillStyle = '#0d0814'; g.fillRect(0, 0, D.W, D.H); const c = this.logo ||= D.logo(), u = Math.min(1, titel / .5), z = 1.6; g.globalAlpha = Math.min(1, u, Math.max(0, (3.1 - titel) / .5)); g.drawImage(c, Math.round((D.W - c.width * z) / 2), Math.round((D.H - c.height * z) / 2 - 6), c.width * z, c.height * z); g.globalAlpha = 1; } }; };
