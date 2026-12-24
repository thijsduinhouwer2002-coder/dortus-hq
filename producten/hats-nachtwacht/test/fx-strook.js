// node test/fx-strook.js <uit.png> <naam,naam,...> [calm] : elk effect in 6 opeenvolgende beelden naast elkaar, om naar te kijken
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), path = require('path'), fs = require('fs')
;(async () => {
  const [out, namen, calm] = process.argv.slice(2), html = path.resolve(out) + '.html'; execFileSync('python3', [path.join(__dirname, '../build.py'), html])
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1280, height: 720 } }); p.on('pageerror', e => console.log('PAGEERROR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log(m.text()) })
  await p.goto('file://' + html + '?manual=1'); await p.waitForFunction(() => window.H?.ready)
  const url = await p.evaluate(async ([L, calm]) => {
    H.opts.calm = !!calm; const E = H.emit, S = () => H.S, held = (x, lane, o = {}) => { const h = { uid: 900 + S().heroes.length, type: 'knight', boss: false, name: 'Test', x, y: H.LANES[lane], lane, seg: 'lane', state: 'lane', dir: 1, face: 1, hp: 50, maxHp: 50, walk: 0, st: { slow: 0, burn: 0, freeze: 0, stun: 0, fly: 0, glue: 0, sticky: 0 }, hat: 'h_knight', visits: 0, memory: [], memT: {}, seen: {}, shield: 0, wind: 0, windMax: .8, ...o }; S().heroes.push(h); return h }
    const G = (x, lane, dir = -1) => Object.assign(S().gloop, { x, y: H.LANES[lane], lane, dir, home: false, hats: ['h_peasant', 'h_thief', 'h_knight', 'h_bard'] }), val = (slot, type, cd = 0) => { const t = { slot, type, lvl: 1, cd, cdMax: 4, fired: -9, spin: 0, paid: 0 }; S().traps[slot] = t; return t }
    // naam: [midden x, midden y, stap in sec, opzet(), per beeld(i)]. De sim staat stil, alleen effecten en figuren lopen.
    const D = {
      hap: [200, 205, .045, () => { G(230, 1); const h = held(200, 1); S().gloop.mood = 'bite'; S().gloop.moodT = 0; E('heroHit', { h, dmg: 34, by: 'bite', crit: true }); E('bite', { hit: true }) }],
      mis: [200, 205, .05, () => { G(230, 1); E('bite', { hit: false }) }],
      haal: [250, 205, .16, () => { G(275, 1); const h = held(245, 1, { wind: .8 }); E('heroWind', { h }) }, i => { const h = S().heroes[0]; h.wind = Math.max(0, .8 - i * .16) }],
      zwaai: [250, 205, .045, () => { G(300, 1); E('heroSwing', { h: held(245, 1), hit: false }) }],
      geraakt: [285, 205, .05, () => { const g = G(275, 1); g.stun = .8; const h = held(245, 1); E('heroSwing', { h, hit: true }); E('gloopHit', { h, n: 2, x: 275, y: 228 }) }],
      druip: [274, 230, .07, () => { const g = G(274, 1); g.ooze = { t: 0, x0: 274, x1: 274, y0: 228, y1: 296, lane: 2 }; E('ooze', { x: 274, y: 228, d: 1 }) }, i => { const g = S().gloop; if (g.ooze) { g.ooze.t = i * .07; if (i > 2) { g.y = 296; g.lane = 2 } if (i === 5) { g.ooze = null; E('oozed', { x: 274, y: 296 }) } } }],
      geland: [274, 270, .06, () => { G(274, 2); E('oozed', { x: 274, y: 296 }) }],
      loop: [250, 205, .1, () => { G(200, 1, 1) }, i => { const g = S().gloop; g.x += 14; g.walk += 14; g.vx = 130 }],
      boost: [202, 205, .3, () => { G(228, 1); val(6, 'axe', 1.4); S().gloop.boost = 6; S().phase = 'night' }, i => { const t = S().traps[6]; t.cd = Math.max(0, 1.4 - i * .35) }],
      boostop: [202, 205, .15, () => { G(202, 1); val(6, 'fire', 3); S().gloop.boost = 6; S().phase = 'night' }, i => { S().traps[6].cd = 3 - i * .2 }],
      hoed: [274, 205, .05, () => { G(274, 1); E('hatGrab', { x: 262, y: 228 }) }], terug: [274, 205, .05, () => { G(274, 1); E('hatBack', { x: 274, y: 215 }) }],
      dreun: [274, 205, .05, () => { G(274, 1); held(230, 1); held(330, 1); E('slam', {}) }],
      spuug: [250, 205, .06, () => { G(300, 1); held(210, 1); E('spit', { x: 210, y: 220 }) }, i => { if (i === 4) E('spitHit', { x: 210, y: 220, n: 1 }) }],
      schot: [260, 205, .1, () => { S().shots = ['arrow', 'fireball', 'ice', 'cannonball', 'magic', 'tomato'].map((kind, i) => ({ x: 180 + (i * 37) % 60, y: 180 + i * 9, vx: 160, lane: 1, kind })); E('heroShot', { s: S().shots[0] }); E('heroShot', { s: S().shots[1] }) }, i => { for (const s of S().shots) s.x += 13; if (i === 4) S().shots = S().shots.slice(3) }],
      baas: [260, 190, .12, () => { const h = held(240, 1, { type: 'kingpip', boss: true, hat: 'h_kingpip' }); E('bossMove', { h, kind: 'stomp', phase: 'warn', x: 270, y: 228 }) }, i => { if (i === 3) E('bossMove', { h: S().heroes[0], kind: 'stomp', phase: 'go', x: 270, y: 228 }) }],
      baasijs: [260, 190, .07, () => { const h = held(240, 1, { type: 'frostqueen', boss: true, hat: 'h_frostqueen' }); E('bossMove', { h, kind: 'ice', phase: 'go', x: 270, y: 228 }) }], baasvuur: [260, 190, .07, () => { const h = held(240, 1, { type: 'baronember', boss: true, hat: 'h_baronember' }); E('bossMove', { h, kind: 'slam', phase: 'go', x: 270, y: 228 }) }],
      ren: [270, 190, .08, () => { const h = held(230, 1, { type: 'kingpip', boss: true, hat: 'h_kingpip' }); E('bossMove', { h, kind: 'charge', phase: 'go' }) }],
      open: [260, 190, .12, () => { const h = held(240, 1, { type: 'kingpip', boss: true, hat: 'h_kingpip' }); E('bossOpen', { h }) }],
      combo: [274, 145, .12, () => { G(330, 0); held(274, 0); E('combo', { n: 3, x: 274, y: 160, name: 'Tosti van held' }) }], combogroot: [274, 215, .12, () => { held(274, 1); E('combo', { n: 6, x: 274, y: 228, name: 'Grote schoonmaak' }) }],
      dorp: [250, 250, .07, () => { H.fx.burst('taart', 180, 260); H.fx.burst('tomaat', 225, 260, { dir: 1 }); H.fx.burst('kool', 280, 270); H.fx.burst('hout', 330, 290) }], dorp2: [250, 250, .07, () => { H.fx.burst('gil', 180, 262); H.fx.burst('schrik', 220, 250); H.fx.burst('plof', 260, 280); H.fx.burst('brul', 300, 270, { dir: 1 }) }],
      weer: [250, 205, .07, () => { G(200, 1); E('guard', { x: 200, y: 228 }); E('heartBack', { x: 240, y: 208 }); E('heroLured', { h: held(270, 1) }); E('heroCharge', { h: held(320, 1) }); S().trail = [0, 1, 2, 3, 4].map(i => ({ x: 215 + i * 14, y: 228, lane: 1, t: 2 })) }],
      munten: [250, 205, .09, () => { E('gold', { x: 250, y: 228, n: 8 }) }], dood: [250, 205, .08, () => { E('heroDeath', { h: held(250, 1), by: 'axe', gold: 0 }) }]
    }
    const W = 210, HH = 118, Z = 2, sheet = document.createElement('canvas'); sheet.width = W * Z * 6; sheet.height = (HH * Z + 4) * L.length; const c = sheet.getContext('2d'); c.imageSmoothingEnabled = false; c.fillStyle = '#fff'
    const sim = H.sim.update; H.sim.update = () => {}; H.ui.drawWorld = null
    for (let r = 0; r < L.length; r++) {
      const [mx, my, dt, go, per] = D[L[r]]; H.sim.newGame(); S().traps.fill(null); S().tut = null; S().lanesOpen = 3; S().phase = 'night'; S().heroes.length = 0; S().shots = []; H.fx.clear(); H.camera.slow = 1; H.camera.shake = 0; for (let i = 0; i < 20; i++) H.update(1 / 30); H.camera.shake = 0; go()
      for (let i = 0; i < 6; i++) { per?.(i); for (let k = 0; k < 3; k++) H.update(dt / 3); H.draw(); const s = H.view.width / 640, x = Math.max(0, Math.min(640 - W, mx - W / 2)), y = Math.max(0, Math.min(360 - HH, my - HH / 2)); c.drawImage(H.view, x * s, y * s, W * s, HH * s, i * W * Z, r * (HH * Z + 4), W * Z - 3, HH * Z) }
      c.font = '16px sans-serif'; c.fillText(L[r], 6, r * (HH * Z + 4) + 18)
    }
    H.sim.update = sim; return sheet.toDataURL('image/png')
  }, [namen.split(','), calm])
  fs.writeFileSync(out, Buffer.from(url.split(',')[1], 'base64')); await b.close(); fs.unlinkSync(html)
})().catch(e => { console.log('FOUT', e.message); process.exit(1) })
