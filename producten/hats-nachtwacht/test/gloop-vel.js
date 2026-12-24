// vel met Gloop in elke stemming: node tools/shot.js /tmp/hoed/g.png "$(cat test/gloop-vel.js)" 1536   (window.GL = lijst van [mood, moodT, level, hoeden])
return (() => {
  document.querySelectorAll('body > *').forEach(e => { if (e.tagName !== 'SCRIPT') e.style.display = 'none' })
  const HT = H.HATS, L = window.GL || [['idle', 1, 1, 0], ['idle', 1, 5, 2], ['idle', 1, 10, 4], ['bite', .16, 5, 3], ['bite', .33, 5, 3], ['bite', .7, 5, 3], ['spit', .1, 5, 1], ['spit', .2, 5, 1], ['slam', .2, 5, 3], ['slam', .4, 5, 3], ['happy', 1, 5, 4], ['happy', 1.3, 10, 6], ['sad', 1, 5, 1], ['sleep', 1, 5, 2], ['shock', .2, 5, 3], ['yawn', 1, 10, 0]]
  const cw = window.CW || 128, chh = window.CH || 144, n = Math.floor(512 / cw), g = H.mk(512, 288), sc = H.mk(640, 360), em = H.mk(640, 360); g.fillStyle = '#3a3558'; g.fillRect(0, 0, 512, 360)
  let ms = 0, k = 0
  L.forEach(([mood, t, level, hats], i) => {
    H.gloopart.init(); H.t = 5 + i * .37
    const yawn = mood === 'yawn'; if (yawn) mood = 'idle'
    H.S = { heroes: yawn ? [] : [{ x: 300, y: 296, state: 'hall' }], gloop: { x: 566, y: 296, level, mood: 'idle', moodT: 0, hats: Array.from({ length: hats }, (_, j) => HT[(i * 5 + j * 3) % HT.length]) } }
    for (let j = 0; j < 90; j++) { H.t += 1 / 60; H.gloopart.update(1 / 60) }
    H.S.gloop.mood = mood; for (let u = 0; u < t; u += 1 / 60) { H.S.gloop.moodT = u; H.t += 1 / 60; H.gloopart.update(1 / 60) }
    sc.clearRect(0, 0, 640, 360); em.clearRect(0, 0, 640, 360)
    H.gloopart.draw(sc, em, H.S.gloop)
    g.drawImage(sc.canvas, 566 - cw * .7, 304 - chh, cw, chh, i % n * cw, Math.floor(i / n) * chh, cw, chh)
  })
  const a = performance.now(); for (k = 0; k < 400; k++) { H.t += 1 / 60; H.gloopart.update(1 / 60); H.lights.length = 0; H.gloopart.draw(sc, em, H.S.gloop) } ms = (performance.now() - a) / k
  const c = g.canvas; c.style.cssText = 'position:fixed;left:0;top:0;width:100vw;image-rendering:pixelated;z-index:99'; document.body.append(c); H.S = null
  return 'ms per beeld ' + ms.toFixed(3)
})()
