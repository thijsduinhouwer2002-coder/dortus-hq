// vel met alle hoeden, uitvergroot: node tools/shot.js /tmp/hoed/h.png "$(cat test/gloop-hoeden.js)" 1280
(() => {
  document.querySelectorAll('body > *').forEach(e => { if (e.tagName !== 'SCRIPT') e.style.display = 'none' })
  const g = H.mk(256, 144), e = H.mk(256, 144); g.fillStyle = '#4a4668'; g.fillRect(0, 0, 256, 144)
  H.t = window.HT || 1.3
  H.HATS.slice(...(window.HA || [0, 40])).forEach((id, i) => H.hatart.draw(g, id, 16 + i % 8 * 32, 27 + Math.floor(i / 8) * 28, { emi: e, rot: window.HR || 0 }))
  const c = g.canvas; c.style.cssText = 'position:fixed;left:0;top:0;width:100vw;image-rendering:pixelated;z-index:99'; document.body.append(c)
})()
