// geeft js voor tools/shot.js: vellen met vallen. node tools/shot.js uit.png "$(node test/trapart.js <rust|icon|actie> [types] [schaal])" 1600
const [kind = 'rust', types = '', z = '3'] = process.argv.slice(2)
console.log(`
const types = ${JSON.stringify(types)} ? ${JSON.stringify(types)}.split(',') : H.TRAPS, Z = ${z}, kind = '${kind}'
const c = document.createElement('canvas'); document.body.appendChild(c); c.style.cssText = 'position:fixed;left:0;top:0;z-index:99;image-rendering:pixelated'
const slotPos = H.slotPos; H.t = 20.3
let cells = []
if (kind === 'icon') { c.width = 10 * 28; c.height = 3 * 28; c.style.width = c.width * Z + 'px'; const g = c.getContext('2d'); g.fillStyle = '#241c3a'; g.fillRect(0, 0, 999, 999); H.TRAPS.forEach((t, i) => { for (let l = 1; l < 4; l++) g.drawImage(H.trapart.icon(t, l), i * 28 + 2, (l - 1) * 28 + 2) }); return }
if (kind === 'rust') for (const t of types) for (const l of [1, 2, 3]) cells.push({ type: t, lvl: l, cd: 0, cdMax: 4, fired: -9 })
if (kind === 'herlaad') for (const t of types) for (const l of [1, 3]) for (const k of [.2, .55, .9]) cells.push({ type: t, lvl: l, cd: 5 * (1 - k), cdMax: 5, fired: H.t - 5 * k })
if (kind === 'actie') for (const t of types) for (const l of ${types ? '[1,2,3]' : '[2]'}) for (const f of [.02, .05, .15, .3, .6]) cells.push({ type: t, lvl: l, cd: 4 - f, cdMax: 4, fired: H.t - f })
const per = kind === 'rust' ? (types.length > 4 ? 6 : 3) : kind === 'herlaad' ? 6 : types.length > 4 ? 10 : 5, w = 76, h = 62, rows = Math.ceil(cells.length / per)
c.width = per * w; c.height = rows * h; c.style.width = c.width * Z + 'px'; const g = c.getContext('2d'), e = H.mk(c.width, c.height)
cells.forEach((tr, i) => { const x = i % per * w, y = Math.floor(i / per) * h; g.fillStyle = '#2f2a48'; g.fillRect(x, y, w - 1, h - 1); g.fillStyle = '#373154'; for (let q = 0; q < 6; q++) g.fillRect(x + (q % 2) * 12 + 4, y + 8 + q * 7, 20, 5); g.fillStyle = '#4a4466'; g.fillRect(x, y + 54, w - 1, 8); g.fillStyle = '#1b1730'; g.fillRect(x, y, w - 1, 6)
  H.slotPos = () => ({ x: x + 38, y: y + 54, lane: 0, col: 0 }); tr.slot = i % 15; g.save(); g.beginPath(); g.rect(x, y, w - 1, h - 1); g.clip()
  H.trapart.draw(g, e, tr); if (kind === 'actie') { g.fillStyle = '#7a4a3a'; g.fillRect(x + 34, y + 32, 9, 22); g.fillStyle = '#e8b890'; g.fillRect(x + 34, y + 32, 9, 8) } H.trapart.drawFront(g, e, tr); g.restore() })
g.globalCompositeOperation = 'lighter'; g.globalAlpha = .35; g.drawImage(e.canvas, 0, 0); g.globalAlpha = 1; H.slotPos = slotPos; H.lights.length = 0
const t0 = performance.now(); const S = Array.from({ length: 15 }, (_, i) => ({ slot: i, type: H.TRAPS[i % 10], lvl: 1 + i % 3, cd: 1, cdMax: 3, fired: H.t - .1 })); for (let k = 0; k < 200; k++) for (const tr of S) { H.trapart.draw(H.scene, H.emi, tr); H.trapart.drawFront(H.scene, H.emi, tr) } return { msPerBeeld: (performance.now() - t0) / 200 }`)
