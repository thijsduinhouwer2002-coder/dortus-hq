'use strict'
// Kleinste losse voorbeeld: Gloop loopt door het dorp, zonder kelder, regels of menu. Pijltjes of A/D lopen, H wisselt van hoed.
;(() => {
  const view = document.getElementById('view'), sc = H.scene = H.mk(H.W, H.H), em = H.emi = H.mk(H.W, H.H); H.view = view
  const men = [
    { x: 420, vill: 'harm', type: 'peasant', hat: 'h_peasant', act: 'wave' }, { x: 640, vill: 'ben', type: 'knight', hat: 'h_knight', act: 'talk' },
    { x: 860, vill: 'truus', type: 'peasant', hat: 'h_peasant', act: 'dance' }, { x: 1180, vill: 'bas', type: 'priest', hat: 'h_priest', act: 'cheer' }
  ].map((m, i) => ({ id: 900 + i, y: H.village.FLOOR, dir: -1, state: 'lane', walk: 0, actT: 0, ...m }))
  const hats = ['h_peasant', 'h_knight', 'h_priest', 'h_kingpip'], down = {}, gl = { x: 120, y: H.village.FLOOR, lane: 0, dir: 1, vx: 0, mx: 0, walk: 0, stun: 0, inv: 0, boost: -1, home: false, level: 1, hats: [hats[0]] }
  H.S = { phase: 'intro', night: 1, gloop: gl, heroes: [], traps: [], drops: [], shots: [], story: { village: {}, seen: {}, choices: {}, flags: {} } }
  for (const m of ['heroart', 'hatart', 'gloopart', 'fx', 'audio', 'gl', 'village']) H[m].init(m === 'gl' ? view : undefined)
  let wx = 120, cam = 0, k = 0
  addEventListener('keydown', e => { down[e.code] = 1; if (e.code === 'KeyH') gl.hats = [hats[++k % hats.length]] }); addEventListener('keyup', e => { down[e.code] = 0 })
  H.update = dt => {
    H.t += dt; const m = (down.KeyD || down.ArrowRight ? 1 : 0) - (down.KeyA || down.ArrowLeft ? 1 : 0)
    gl.vx += (m * 120 - gl.vx) * Math.min(1, dt * 9); if (m) gl.dir = m
    wx = H.clamp(wx + gl.vx * dt, 20, H.village.W - 20); gl.walk += Math.abs(gl.vx) * dt; cam += (H.clamp(wx - 300, 0, H.village.W - H.W) - cam) * Math.min(1, dt * 4)
    gl.x = wx - Math.round(cam); gl.cam = Math.round(cam); for (const q of men) q.actT += dt
    H.gloopart.update?.(dt); H.fx.update(dt)
  }
  H.draw = () => {
    H.lights.length = 0; em.clearRect(0, 0, H.W, H.H); const c = Math.round(cam), st = { alarm: 0, broken: {} }
    H.village.draw(sc, em, c, H.t, st); for (const q of men) H.heroart.draw(sc, em, { ...q, x: q.x - c }); H.gloopart.draw(sc, em, gl); H.village.drawFront(sc, em, c, H.t, st); H.fx.draw(sc, em)
    H.gl.present(sc.canvas, em.canvas)
  }
  H.step = (s, d = 1 / 30) => { for (let i = 0; i < s / d; i++) H.update(d); H.draw() }
  if (!H.q.has('manual')) { let l = performance.now(); const f = n => { H.update(Math.min(.05, (n - l) / 1000)); l = n; H.draw(); requestAnimationFrame(f) }; requestAnimationFrame(f) }
  H.ready = true
})()
