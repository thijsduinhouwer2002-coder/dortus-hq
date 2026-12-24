// strips van opeenvolgende beelden (1/30 s) uit het echte spel:
// node tools/shot.js /tmp/gloop/s.png "window.SC=['walkR','walkL'];$(cat test/gloop-strip.js)" 1600     (namen staan in ACT)
return await (async () => {
  const S0 = window.SC || ['walkR'], N = window.N || 16, CW = window.CW || 100, CH = window.CH || 72, Z = window.Z || 1, NIGHT = window.NIGHT || 5, EVERY = window.EVERY || 1, NC = window.COLS || N, ROWS = Math.ceil(N / NC), fxd = H.fx?.draw; if (window.NOFX && H.fx) H.fx.draw = () => {}
  const hero = (type, x, lane, o = {}) => { H.sim._test.spawn(type, { x, lane, ...o }); const h = H.S.heroes[H.S.heroes.length - 1]; h.x = x; return h }
  const setup = (x, lane, hats = 7) => {
    H.sim.newGame(); H.sim.skipTut(); for (let i = 1; i < NIGHT; i++) { H.S.phase = 'reward'; H.sim.nextNight() } H.S.gold = 9999; H.S.hearts = 3; H.S.unlocked = H.TRAPS.slice()
    H.S.gloop.hats = window.HL || H.HATS.filter((_, i) => i % 3 === (window.HO || 0)).slice(0, hats); H.S.gloop.level = 3; if (window.TRAP) H.sim.place(5 + 2, window.TRAP); H.sim.startNight(); H.sim._test.clearQueue(); H.S.heroes.length = 0; hero('peasant', 90, lane === 0 ? 1 : 0).hp = 1e6
    H.S.tut = null; H.fx?.clear?.(); const g = H.S.gloop; H.gloopart.init(); if (lane !== undefined) { g.x = x; g.y = H.LANES[lane]; g.lane = lane; g.dir = 1; g.home = false } return g
  }
  // [begin x, vloer, voorloop s, per beeld, midden van het venster (x,y)]
  const st = d => () => H.sim.steer(d), ooz = d => i => i === 1 && H.sim.ooze(d)
  const ACT = {
    walkR: [220, 1, .3, st(1), 'g'], walkL: [330, 1, .3, st(-1), 'g'], start: [250, 1, .6, i => H.sim.steer(i > 1 ? 1 : 0)], brake: [200, 1, .45, i => H.sim.steer(i < 2 ? 1 : 0)], turn: [200, 1, .5, i => H.sim.steer(i < 2 ? 1 : -1)],
    down: [260, 0, .5, ooz(1)], up: [260, 1, .5, ooz(-1)], downHall: [420, 1, .5, ooz(1), [520, 250]], upHall: [540, 2, .5, ooz(-1), [500, 250]], edge: [470, 1, .1, st(1), [510, 250]], deep: [200, 0, .5, ooz(1), 'g'],
    biteR: [250, 1, .5, i => { if (i === 1) { hero('peasant', 300, 1).hp = 999; H.S.gloop.dir = 1; H.sim.bite() } }], biteL: [330, 1, .5, i => { if (i === 1) { hero('peasant', 280, 1).hp = 999; H.S.gloop.dir = -1; H.sim.bite() } }], miss: [330, 1, .5, i => { if (i === 1) H.sim.bite() }],
    slam: [260, 1, .5, i => { if (i === 1) { hero('peasant', 290, 1).hp = 999; H.sim.slam() } }], slamHome: [560, 2, .5, i => { if (i === 1) H.sim.slam() }], spitR: [220, 1, .5, i => { if (i === 1) H.sim.spit(300, 210) }], spitL: [330, 1, .5, i => { if (i === 1) H.sim.spit(230, 210) }],
    hit: [300, 1, .5, i => { if (i === 0) { const h = hero('knight', 325, 1); h.hp = 999; h.wind = .1; h.windMax = .85; h.face = -1 } }], warn: [300, 1, .5, i => { if (i === 0) { const h = hero('knight', 322, 1); h.hp = 999; h.wind = h.windMax = .85; h.face = -1 } }],
    grab: [240, 1, .3, i => { if (i === 0) H.S.drops.push({ id: 'h_mage', x: 275, y: 228, fy: 228, lane: 1, vy: 0, t: 1, lost: false }); H.sim.steer(i < 6 ? 1 : 0) }],
    lickR: [255, 1, .5, i => { H.S.traps[7].cd = 5 }], lickL: [292, 1, .5, i => { H.S.traps[7].cd = 5 }], lickOn: [272, 1, .5, i => { H.S.traps[7].cd = 5 }],
    leave: [560, 2, .8, ooz(-1), [540, 225]], back: [440, 1, .8, ooz(1), [540, 225]], idle: [250, 1, 1, () => {}], throne: [250, 1, 1, () => {}, [566, 240]]
  }
  const sheet = H.mk(NC * CW * Z, S0.length * ROWS * CH * Z); sheet.imageSmoothingEnabled = false; const v = H.view; let ms = 0, mn = 0, mx = 0
  for (let r = 0; r < S0.length; r++) {
    const [x, l, pre, act, at] = ACT[S0[r]], g = setup(x, l, window.HN), a = S0[r]; if (a === 'deep') H.S.lanesOpen = 1
    for (let t = 0; t < pre; t += 1 / 30) { act(-1); H.update(1 / 30) } const x1 = H.S.gloop.x
    for (let i = 0; i < N * EVERY; i++) {
      act(i); H.update(1 / 30); H.draw(); if (i % EVERY) continue; const c = at === 'g' ? [H.S.gloop.x, H.S.gloop.y - CH / 2 + 10] : at || [x1 + (/^(start|brake|grab)/.test(a) ? 14 : /R$/.test(a) ? 24 : /L$/.test(a) && a !== 'lickL' ? -24 : 0), H.LANES[l] - CH / 2 + (/down/.test(a) ? 66 : /up/.test(a) ? 6 : 10)], k = v.width / 640
      sheet.drawImage(v, (c[0] - CW / 2) * k, (c[1] - CH / 2) * k, CW * k, CH * k, i / EVERY % NC * CW * Z, (r * ROWS + Math.floor(i / EVERY / NC)) * CH * Z, CW * Z - 1, CH * Z - 1)
    }
const tm = []; for (let i = 0; i < 90; i++) { const q = performance.now(); for (let j = 0; j < 4; j++) { H.t += 1 / 60; H.gloopart.update(1 / 60); H.lights.length = 0; H.gloopart.draw(H.scene, H.emi, H.S.gloop) } tm.push((performance.now() - q) / 4) } const e = tm.sort((a, b) => a - b)[45]; // middelste: de machine is druk
    ms += e; mn++; mx = Math.max(mx, e)
  }
  document.querySelectorAll('body > *').forEach(e => { if (e.tagName !== 'SCRIPT') e.style.display = 'none' })
  const c = sheet.canvas; c.style.cssText = 'position:fixed;left:0;top:0;width:100vw;image-rendering:pixelated;z-index:99'; document.body.append(c)
  return 'ms per beeld gemiddeld ' + (ms / mn).toFixed(2) + ' hoogste ' + mx.toFixed(2)
})()
