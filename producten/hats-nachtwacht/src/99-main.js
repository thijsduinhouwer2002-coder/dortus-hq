'use strict'
;(() => {
  const view = document.getElementById('view'), sc = H.mk(H.W, H.H), em = H.mk(H.W, H.H)
  H.scene = sc; H.emi = em; H.view = view
  const mods = ['sky', 'dungeon', 'trapart', 'heroart', 'hatart', 'gloopart', 'fx', 'audio', 'gl', 'meta', 'village', 'intro', 'bossai', 'sim', 'story', 'ui']
  const guard = (n, f) => { try { f() } catch (e) { if (!guard[n]) { guard[n] = 1; console.error(n, e) } } }
  for (const m of mods) if (H[m]?.init) guard(m + '.init', () => H[m].init(m === 'gl' ? view : undefined))
  let biome = ''
  H.update = dt => { // dt in echte seconden
    const c = H.camera; c.shake = Math.max(0, c.shake - dt * 14); c.flash = Math.max(0, c.flash - dt * 3); if (c.wave && (c.wave.t += dt) > 1) c.wave = null
    c.slow = Math.min(1, c.slow + dt * 1.5)
    H.t += dt
    if (!H.paused) { let left = Math.min(.25, dt * H.opts.speed * c.slow); while (left > 0) { const d = Math.min(1 / 30, left); if (H.S?.phase === 'intro') guard('intro.update', () => H.intro.update(d)); else if (H.sim) guard('sim.update', () => H.sim.update(d)); left -= d } }
    if (H.fx) guard('fx.update', () => H.fx.update(H.paused ? 0 : dt * H.opts.speed * c.slow))
    if (H.gloopart?.update) guard('gloop.update', () => H.gloopart.update(dt))
    if (H.story) guard('story.update', () => H.story.update(dt))
    if (H.ui) guard('ui.update', () => H.ui.update(dt))
  }
  H.draw = () => {
    const S = H.S; H.lights.length = 0; em.clearRect(0, 0, H.W, H.H)
    if (S?.phase === 'intro') { guard('intro.draw', () => H.intro.draw(sc, em)); if (H.fx) guard('fx', () => H.fx.draw(sc, em)); biome = ''; return present() }
    const b = H.biome(); if (b !== biome) { biome = b; for (const m of ['sky', 'dungeon', 'audio']) if (H[m]?.setBiome) guard(m + '.biome', () => H[m].setBiome(b)) }
    if (H.sky) guard('sky', () => H.sky.draw(sc, em)); else { sc.fillStyle = '#223'; sc.fillRect(0, 0, 640, 360) }
    if (H.dungeon) guard('dungeon', () => H.dungeon.drawBack(sc, em))
    if (H.sky?.drawFront) guard('skyF', () => H.sky.drawFront(sc))
    if (S) {
      if (H.trapart) guard('traps', () => { for (const tr of S.traps) if (tr) H.trapart.draw(sc, em, tr) })
      if (H.gloopart) guard('gloop', () => H.gloopart.draw(sc, em, S.gloop))
      if (H.hatart && S.drops) guard('drops', () => { for (const d of S.drops) { const bob = d.y >= d.fy ? Math.sin(H.t * 4 + d.x) * 1.5 - 2 : 0; H.hatart.draw(sc, d.id, Math.round(d.x), Math.round(d.y + bob), { emi: em, rot: d.y < d.fy ? d.t * 6 : 0 }); em.globalAlpha = .35 + .25 * Math.sin(H.t * 6); em.fillStyle = d.lost ? '#ff8f7a' : '#ffe277'; em.fillRect(Math.round(d.x) - 8, d.fy + 1, 16, 1); em.globalAlpha = 1 } })
      if (H.heroart) guard('heroes', () => { for (const h of S.heroes) H.heroart.draw(sc, em, h) })
      if (H.trapart?.drawFront) guard('trapsF', () => { for (const tr of S.traps) if (tr) H.trapart.drawFront(sc, em, tr) })
    }
    if (S && S.phase === 'night') guard('wind', () => { for (const h of S.heroes) if (h.wind > 0) { const k = 1 - h.wind / h.windMax, x = Math.round(h.x), y = Math.round(h.y) - (h.boss ? 52 : 36); em.fillStyle = '#5a0d1c'; em.fillRect(x - 9, y, 18, 4); em.fillStyle = k > .7 ? '#ffffff' : '#ff4a3c'; em.fillRect(x - 8, y + 1, Math.round(16 * k), 2); em.fillStyle = '#ff4a3c'; em.globalAlpha = .25 + .5 * k; em.fillRect(h.face > 0 ? x + 6 : x - 42, Math.round(h.y) - 1, 36, 2); em.globalAlpha = 1 } })
    if (H.bossai?.draw) guard('boss', () => H.bossai.draw(sc, em))
    if (H.dungeon?.drawFront) guard('dungeonF', () => H.dungeon.drawFront(sc, em))
    if (H.fx) guard('fx', () => H.fx.draw(sc, em))
    if (H.story?.drawWorld) guard('storyW', () => H.story.drawWorld(sc, em))
    if (H.ui?.drawWorld) guard('uiW', () => H.ui.drawWorld(sc, em)) // vakken, selectie, route
    present()
  }
  const present = () => { if (H.gl) guard('gl', () => H.gl.present(sc.canvas, em.canvas)); else { const v = view.getContext('2d'); view.width = 640; view.height = 360; v.drawImage(sc.canvas, 0, 0); v.globalCompositeOperation = 'lighter'; v.drawImage(em.canvas, 0, 0) } }
  H.step = (sec, dt = 1 / 30) => { for (let i = 0; i < sec / dt; i++) H.update(dt); H.draw() } // voor tests, met ?manual
  if (!H.q.has('manual')) { let last = performance.now(); const loop = n => { const dt = Math.min(.1, (n - last) / 1000); last = n; H.update(dt); H.draw(); requestAnimationFrame(loop) }; requestAnimationFrame(loop) }
  H.ready = true
})()
