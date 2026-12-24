// controle met getallen: niets mag springen, en alles werkt in de fase intro, in rust en met een los plaatje
// node tools/shot.js /tmp/gloop/t.png "$(cat test/gloop-sprong.js)"
return await (async () => {
  const uit = [], ok = (n, v, x) => uit.push((v ? 'goed  ' : 'FOUT  ') + n + (x !== undefined ? ': ' + x : ''))
  let pos = {}, maxJ = 0, waar = '', log = 0; const od = H.hatart.draw // hoeveel springt een hoed per beeld?
  H.hatart.draw = (c, id, x, y, o) => { if (log) { const p = pos[id]; if (p && p.f === log - 1) { const d = Math.hypot(x - p.x, y - p.y); if (d > maxJ) { maxJ = d; waar = id + ' ' + log } } pos[id] = { x, y, f: log } } od(c, id, x, y, o) }
  const nacht = n => { H.sim.newGame(); H.sim.skipTut(); for (let i = 1; i < n; i++) { H.S.phase = 'reward'; H.sim.nextNight() } H.S.unlocked = H.TRAPS.slice(); H.S.gloop.hats = H.HATS.slice(3, 15); H.sim.place(5, 'spikes'); H.sim.startNight(); H.sim._test.clearQueue(); H.S.heroes.length = 0; H.sim._test.spawn('peasant', { x: 90, lane: 0 }); H.S.heroes[0].hp = 1e6; H.S.tut = null; H.S.hazard = null }
  const loop = (n, f) => { for (let i = 0; i < n; i++) { f?.(i); H.update(1 / 60); log++; H.scene.clearRect(0, 0, 640, 360); H.gloopart.draw(H.scene, H.emi, H.S.gloop) } }
  nacht(5); loop(40); ok('nacht en thuis', H.S.phase === 'night' && H.S.gloop.home)
  for (const [naam, f, n] of [['naar de gang', i => i === 1 && H.sim.ooze(-1), 100], ['lopen en keren', i => H.sim.steer(i % 50 < 25 ? -1 : 1), 200], ['stil', () => H.sim.steer(0), 40], ['gang omhoog', i => i === 1 && H.sim.ooze(-1), 60], ['over de rand', () => H.sim.steer(1), 150], ['terug op de troon', () => H.sim.steer(0), 60]]) {
    maxJ = 0; pos = {}; loop(n, f); ok(naam + ', grootste sprong van een hoed in px per beeld (1/60 s), op ' + Math.round(H.S.gloop.x) + ',' + H.S.gloop.y, maxJ < 45, maxJ.toFixed(1) + ' (' + waar + ')') }
  // pauze: geen fout en geen beweging van de vloer
  H.paused = true; const w = H.S.gloop.walk; loop(30); H.paused = false; ok('pauze', H.S.gloop.walk === w)
  // intro: hele toren, normale grootte
  H.S.phase = 'intro'; H.S.heroes.length = 0; const g = H.S.gloop; Object.assign(g, { x: 320, y: 300, vx: 0, dir: 1, home: false, walk: 0, mood: 'idle', moodT: 0, hats: H.HATS.slice(0, 9) }); let n = 0; const o2 = H.hatart.draw
  const alleen = (k, f) => { for (let i = 0; i < k; i++) { f(i); H.t += 1 / 60; H.gloopart.update(1 / 60); H.gloopart.draw(H.scene, H.emi, g) } }
  alleen(60, () => {}); H.hatart.draw = (...a) => { n++; o2(...a) }; H.gloopart.draw(H.scene, H.emi, g); H.hatart.draw = o2; ok('intro: hele toren op zijn hoofd', n === 9, n); const y0 = H.gloopart.hatTop(); ok('intro: toren boven hem', y0.y < 260 && Math.abs(y0.x - 320) < 25, Math.round(y0.x) + ',' + Math.round(y0.y))
  alleen(60, () => { g.vx = 120; g.walk += 2; g.cam = (g.cam || 0) + 2 }); const y1 = H.gloopart.hatTop(); ok('intro met camera (g.cam): toren blijft op zijn hoofd', Math.abs(y1.x - 320) < 45, Math.round(y1.x)); g.vx = 0
  // los plaatje stoort de speler niet
  const a = JSON.stringify(H.gloopart.hatTop()); const los = { x: 32, y: 50, mood: 'sad', moodT: .3, level: 1, hats: ['h_mage'] }; H.gloopart.draw(H.mk(64, 64), H.mk(64, 64), los); ok('los plaatje laat de speler met rust', a === JSON.stringify(H.gloopart.hatTop()))
  H.S.phase = 'prep'; H.gloopart.draw(H.scene, H.emi, g); H.sim.newGame()
  return uit
})()
