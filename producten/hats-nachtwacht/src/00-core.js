'use strict'
// Hats of the Fallen: kern. Afspraken voor alle onderdelen staan in ../AFSPRAKEN.md
const H = window.H = {
  W: 640, H: 360, GROUND: 92,
  LANES: [160, 228, 296], COLS: [130, 202, 274, 346, 418], CEIL: 48,
  SHAFT_X: 52, HALL_X: 486, GLOOP: { x: 566, y: 296 }, HOARD: { x: 612, y: 296 },
  t: 0, lang: (navigator.language || 'en').startsWith('nl') ? 'nl' : 'en',
  TRAPS: ['spikes', 'spring', 'glue', 'fire', 'frost', 'axe', 'mimic', 'tesla', 'portal', 'magnet'],
  HEROES: ['peasant', 'thief', 'knight', 'mage', 'bard', 'priest', 'dwarf', 'ranger', 'barbarian', 'ghost', 'pirate', 'alchemist', 'ninja', 'tourist'],
  BOSSES: ['kingpip', 'frostqueen', 'baronember', 'archmage', 'hatmaker'],
  BIOMES: ['crypt', 'fungal', 'frost', 'forge', 'moon'],
  SECRET_HATS: ['party', 'sombrero', 'chef', 'propeller', 'cone', 'halo', 'moonhat'],
  q: new URLSearchParams(location.search)
}
H.HATS = [...H.HEROES.map(h => 'h_' + h), ...H.HEROES.map(h => 'h_' + h + '2'), ...H.BOSSES.map(b => 'h_' + b), ...H.SECRET_HATS]
H.T = (nl, en) => H.lang === 'nl' ? nl : en
H.clamp = (v, a, b) => v < a ? a : v > b ? b : v
H.lerp = (a, b, k) => a + (b - a) * k
H.ease = k => k * k * (3 - 2 * k)
// vast toeval: H.rng(zaad) geeft een functie 0..1
H.rng = s => { s = (s | 0) || 1; return () => { s = Math.imul(s ^ s >>> 15, 1 | s); s = s + Math.imul(s ^ s >>> 7, 61 | s) ^ s; return ((s ^ s >>> 14) >>> 0) / 4294967296 } }
H.hash = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x) }
H.mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.imageSmoothingEnabled = false; return g } // geeft de context, canvas = g.canvas
H.slotPos = s => ({ x: H.COLS[s % 5], y: H.LANES[Math.floor(s / 5)], lane: Math.floor(s / 5), col: s % 5 })
// gebeurtenissen
const L = {}
H.on = (n, f) => { (L[n] ||= []).push(f) }
H.emit = (n, d = {}) => { for (const f of L[n] || []) try { f(d) } catch (e) { console.error('event ' + n, e) } }
// licht: elk beeld opnieuw aanmelden tijdens tekenen. kleur = [r,g,b] 0..1
H.lights = []
H.light = (x, y, r, col, power = 1) => { if (H.lights.length < 48) H.lights.push({ x, y, r, col, power }) }
H.env = { ambient: [.30, .27, .42], sky: [1, 1, 1], fog: [.3, .2, .5], fogAmt: .15, grade: [1, 1, 1] } // dungeon.setBiome mag dit zetten
H.camera = { shake: 0, flash: 0, flashCol: [1, 1, 1], wave: null, slow: 1 } // wave = {x,y,t}
H.shake = p => { H.camera.shake = Math.min(8, Math.max(H.camera.shake, H.opts.shake ? p : 0)) }
H.opts = { shake: true, music: .5, sfx: .7, speed: 1, quality: 'high' }
H.paused = false
H.biome = () => H.BIOMES[Math.min(4, Math.floor(((H.S?.night || 1) - 1) / 6))]
