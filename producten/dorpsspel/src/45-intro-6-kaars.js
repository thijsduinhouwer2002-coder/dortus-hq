// Scène 6. De grot. Er staat alleen een kaars, voor driekwart op. Hij wacht, en valt in slaap.
D.SCENES.kaars = F => { const { S, ik, loop, beeld, bij, fx } = F; let g;
  return { duur: 6.6,
    begin() { F.G('muziek', 'intro6', { opnieuw: true }); F.G('omgeving', 'hol'); S.tijd = 1400; g = F.grot = { x: 320, y: 326, r: 'boven', links: false, loopt: true, zak: 0, kaars: .75 }; beeld(1.6, 326, 246, 326, 208, 2.4); loop(g, 342, 218, 82, () => { g.r = 'rechts'; g.links = true; }); },
    plan: [[.6, () => bij('kaars')], [1.6, () => { g.r = 'onder'; g.links = false; ik.oog = 3; g.zit = 1; beeld(1.6, 326, 208, 330, 214, 3.6, 2); }], [2.3, () => { ik.oog = 2; }], [2.9, () => { ik.oog = 0; }],
      [3.3, () => { ik.oog = 1; g.geeuw = .001; }], [3.9, () => { ik.oog = 4; beeld(2, 330, 214, 333, 206, 3.4, 2.6); bij(); }], [4.2, () => { F.G('omgeving', 'regen'); fx('donder', .35, .3); }], [4.4, () => { ik.oog = 1; }], [4.55, () => { ik.oog = 4; }], [5, () => { ik.oog = 1; g.slaapt = 0; }], [5.4, () => fx('filmsnurk')]] }; };
