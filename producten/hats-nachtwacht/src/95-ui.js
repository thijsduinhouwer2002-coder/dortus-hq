'use strict'
;(() => {
  const T = (a, b) => H.T(a, b), PX = 640
  // ---------- eigen pixelkunst voor iconen ----------
  const PAL = { y: '#f7c948', Y: '#fff0a8', o: '#b9741f', b: '#7a4826', n: '#4f2c22', r: '#e0453f', R: '#ffa08a', d: '#8f1f35', w: '#fff6e0', g: '#b3adc8', G: '#6a6285', p: '#8a5ad0', P: '#d0aaff', s: '#6fd15a', S: '#c8f78e', D: '#2f7d4a', c: '#63d3e8', C: '#d2f9ff', B: '#2f72b8', k: '#1d0f24', f: '#ff8a3c' }
  const ART = {
    coin: ['...oooo...', '..yYYYyo..', '.yYyyyyyo.', 'oYyyooyyyo', 'oYyoyyoyyo', 'oYyoyyoyyo', 'oYyyooyyyo', '.yyyyyyyo.', '..yyyyyo..', '...oooo...'],
    heart: ['..rr...rr..', '.rRRr.rrrr.', 'rRRRrrrrrrd', 'rRRrrrrrrrd', 'rRrrrrrrrrd', '.rrrrrrrrd.', '..rrrrrrd..', '...rrrrd...', '....rrd....', '.....d.....'],
    heart0: ['..GG...GG..', '.GkkG.GkkG.', 'GkkkkGkkkkG', 'GkkkkkkkkkG', 'GkkkkkkkkkG', '.GkkkkkkkG.', '..GkkkkkG..', '...GkkkG...', '....GkG....', '.....G.....'],
    star: ['.....yy.....', '.....Yy.....', '....yYYy....', '....yYyy....', 'yyyyYYyyyyyo', '.yYYYyyyyyo.', '..yYyyyyyo..', '...yyyyyo...', '..yyyyyyyo..', '..yyyooyyo..', '.yyoo..ooyo.', '.oo......oo.'],
    star0: ['.....GG.....', '.....kG.....', '....GkkG....', '....GkkG....', 'GGGGGkkGGGGG', '.GkkkkkkkkG.', '..GkkkkkkG..', '...GkkkkG...', '..GkkkkkkG..', '..GkkGGkkG..', '.GkGG..GGkG.', '.GG......GG.'],
    moon: ['...wwww...', '..wwYg....', '.wwYg.....', 'wwwYg.....', 'wwYYg.....', 'wwwYg.....', 'wwwYYg...g', '.wwwYYgggg', '..wwwwwYg.', '....wwgg..'],
    play: ['ww........', 'wwww......', 'wwwwww....', 'wwwwwwww..', 'wwwwwwwwww', 'gwwwwwwwwg', 'gwwwwwwg..', 'gwwwwg....', 'gwwg......', 'gg........'],
    pause: ['wwg..wwg', 'wwg..wwg', 'wwg..wwg', 'wwg..wwg', 'wwg..wwg', 'wwg..wwg', 'wwg..wwg', 'wwg..wwg', 'ggg..ggg'],
    gear: ['....ww....', '.gw.ww.wg.', '.wwwwwwww.', '..wwGGww..', 'wwwG..Gwww', 'gwwG..Gwwg', '..wwGGww..', '.wwwwwwwg.', '.gg.ww.gg.', '....gg....'],
    book: ['.rrrrrrrrr.', 'rRrrrrrrrrd', 'rRrryyrrrrd', 'rRryYyyrrrd', 'rRryyyyrrrd', 'rRrryyrrrrd', 'rRrrrrrrrrd', 'rRrrrrrrrrd', 'rwwwwwwwwwd', 'rgggggggggd', '.ddddddddd.'],
    map: ['ww..www..ww', 'wwwwgwwwwgw', 'wDwwgwwrwrw', 'wwDwgwwwrww', 'wwwDgwwrwrw', 'wwwwDDDwwgw', 'wBBwgwwDwgw', 'wBBBgwwwwgw', 'wwwwwwwwwww', 'gg..ggg..gg'],
    sound: ['....ww....', '...www..w.', 'wwwwww...w', 'wwwwww.w.w', 'wgggww.w.w', 'ggggww.w.w', 'gggggg...w', '...ggg..w.', '....gg....'],
    music: ['...wwwwww', '...wwwwww', '...w....w', '...w....w', '...w....w', '...w....w', '.www..www', 'wwwg.wwwg', 'wwg..wwg.'],
    lock: ['...gggg...', '..gg..gg..', '..g....g..', '..g....g..', 'yyyyyyyyyy', 'yYyyyyyyyo', 'yYyyookyyo', 'yYyyookyyo', 'yyyyyyyyyo', 'oooooooooo'],
    check: ['.........ss', '........sss', '.......SsD.', 'ss....SsD..', 'Sss..SsD...', '.SssSsD....', '..SssD.....', '...SD......'],
    cross: ['ww....ww', 'wwwwwwww'.replace(/w/g, 'w').slice(0, 3) + '..www', '.wwwwww.', '..wwww..', '..wwww..', '.wwwwww.', 'www..www', 'ww....ww'],
    bite: ['.SSSSSSSSSS.', 'SssssssssssD', 'swwswwswwswD', 'sw.sw.sw.swD', '.w..w..w..w.', '............', '.w..w..w..w.', 'sw.ww.ww.wsD', 'swwwwwwwwwsD', 'sssssssssssD', '.DDDDDDDDDD.'],
    spit: ['.......SSs..', '......SwwssD', '..SS..SwsssD', '.SssD.sssssD', '..DD...sssD.', '.........D..', '...Ss.......', '..SssD...Ss.', '...DD...SssD', '.........DD.', '.Ss.........', '..D.........'],
    slam: ['Y...Y...Y', '.Y..Y..Y.', '..Y.Y.Y..', '...SSS...', '..SssssD.', '.SwkswksD', '.SssssssD', 'yy.DDD.yy', '..y...y..', 'yy.yyy.yy'],
    up: ['....ww....', '...wwww...', '..wwwwww..', '.wwwwwwww.', 'wwwwwwwwww', '...wwww...', '...wwww...', '...wwww...', '...gggg...'],
    move: ['.....ww.....', '....wwww....', '.....ww.....', '.....ww.....', '.w...ww...w.', 'wwwwwwwwwwww', 'wwwwwwwwwwww', '.w...ww...w.', '.....ww.....', '.....ww.....', '....wwww....', '.....ww.....'],
    sell: ['...byyb...', '....bb....', '...bnnb...', '..bbbbbb..', '.bbbyybbn.', 'bbbyybybbn', 'bbbbyybbbn', 'bbbybyybbn', '.bbbyybbn.', '..nnnnnn..'],
    hat: ['....pppp....', '...pPpppp...', '...pPpppp...', '...pPpppp...', '...yyyyyy...', '...pPpppp...', 'ppppppppppp.', '.pPpppppppp.'],
    quest: ['.wwwwwwww.', 'wwggggwwww', '.wwwwwwww.', '.wggggggw.', '.wwwwwwww.', '.wgggwrrw.', '.wwwwrRdw.', '.wwwwwddw.', 'wwwwwwwwww', '.gggggggg.'],
    cup: ['yyyyyyyyyy', 'y.yYyyyo.o', 'y.yYyyyo.o', '.yyYyyyoo.', '...yyyo...', '....yo....', '....yo....', '...yyyo...', '..nnnnnn..'],
    skull: ['..wwwwww..', '.wwwwwwwg.', 'wwwwwwwwwg', 'wkkwwkkwwg', 'wkkwwkkwwg', 'wwwwkwwwwg', '.wwwwwwwg.', '..wkwkwg..', '..wgwgwg..'],
    eye: ['...rrrrrr...', '.rrwwwwwwrr.', 'rwwwwrrwwwwr', 'rwwwrkkrwwwr', 'rwwwrkkrwwwr', 'rwwwwrrwwwwr', '.rrwwwwwwrr.', '...rrrrrr...'],
    lever: ['.......rr.', '......rRrd', '......rrrd', '.....g.dd.', '....gG....', '...gG.....', '..gG......', '.bbbbbbb..', 'bbnnnnnbb.', 'nnnnnnnnn.'],
    gem: ['...PPPP...', '..PwPPpp..', '.PwPPpppp.', 'PPPPpppppB', '.pPPpppBB.', '..pPppBB..', '...ppBB...', '....pB....'],
    shake: ['w..wwww..w', '.w.wggw.w.', '...wggw...', 'ww.wggw.ww', '...wggw...', '.w.wggw.w.', 'w..wwww..w'],
    globe: ['...cccc...', '.cCsscccB.', '.CssssccB.', 'cCssscccsB', 'cccsccssDB', 'ccccccsssB', 'cccscccsDB', '.csssccB..', '..cscBBB..', '...BBB....'],
    paint: ['........nn', '.......nbn', '......bbn.', '.....bbn..', '....ggn...', '...fgg....', '..fff.....', '.rrff.....', 'rrrf......', 'rrr.......'],
    again: ['...wwwww..', '..ww...ww.', '.ww.....ww', '.w.......w', 'wwww......', '.ww.....ww', '.......ww.', '..ww..ww..', '...wwww...'],
    home: ['....rr....', '...rRrr...', '..rRrrrr..', '.rRrrrrrd.', 'rRrrrrrrrd', '.wwwwwwww.', '.wwbbwBBw.', '.wwbnwBBw.', '.wwbnwwww.', '.ggbngggg.'],
    hand: ['...YYYYYY...', '...Yyyyyo...', '...Yyyyyo...', '...Yyyyyo...', '...Yyyyyo...', 'YYYYyyyyoooo', '.Yyyyyyyyyo.', '..Yyyyyyyo..', '...Yyyyyo...', '....Yyyo....', '.....Yo.....'],
    side: ['.....YY.....', '.....YyY....', 'YYYYYYyyY...', 'YyyyyyyyyY..', 'YyyyyyyyyyY.', 'YyyyyyyyyyyY', 'yyyyyyyyyyo.', 'yyyyyyyyyo..', 'oooooooyo...', '.....yyo....', '.....oo.....'],
    crackL: ['..rr.......', '.rRRr......', 'rRRRr......', 'rRRrrr.....', 'rRrrr......', '.rrrrr.....', '..rrr......', '...rrr.....', '....r......', '...........'],
    crackR: ['.......rr..', '......rrrr.', '.....rrrrrd', '......rrrrd', '.....rrrrrd', '......rrrd.', '.....rrrd..', '......rd...', '....rrd....', '.....d.....'],
    clock: ['..wwwwww..', '.wggkkggw.', 'wgwwkwwwgw', 'wgwwkwwwgw', 'wkwwkkkwkw', 'wgwwwwwwgw', 'wgwwwwwwgw', '.wggkkggw.', '..wwwwww..'],
    slot: ['yy.yyyy.yy', 'y........y', '....ss....', 'y...ss...y', 'y.ssssss.y', 'y.ssssss.y', 'y...ss...y', '....ss....', 'y........y', 'yy.yyyy.yy'],
    dice: ['wwwwwwwwwg', 'wkkwwwkkwg', 'wkkwwwkkwg', 'wwwwwwwwwg', 'wwwwkwwwwg', 'wwwwwwwwwg', 'wkkwwwkkwg', 'wkkwwwkkwg', 'wwwwwwwwwg', 'gggggggggg'],
    boot: ['.bbbbb....', '.bybbn....', '.bbbbn....', '.bbbbn....', '.bybbn....', '.bbbbbbb..', '.bbbbbbbbb', 'bbbbbbbbbn', 'nnnnnnnnnn', 'nn.nnnnnn.'],
    combo: ['....yy....', '.r.yYYy.c.', 'rR..yy..Cc', '.rr....cc.', '..rr..cc..', '...rRCc...', '....ww....', '...cwwr...', '..cc..rr..', '.cc....rr.'],
    lava: ['.....f......', '....ff...f..', '.f.ffyf..f..', '.ffyyyff....', 'ffyYYyyffrr.', 'fyYYYYyyfffr', 'yyYYYyyyyyff', 'rfyyyyfffyfr', 'drrffrrrffrd', '.dddrrddrrd.'],
    skill: ['.....YY.....', '....Yyyo....', '....Yyyo....', 'YYYYyyyyoooo', '.YyyywwyyyO.'.replace('O', 'o'), '..YywwwwyO..'.replace('O', 'o'), '..Yywwwwyo..', '.YyyywwyyyO.'.replace('O', 'o'), 'YYyyyyyyyyoo', '....yyyo....', '.....yo.....'],
    gloop: ['.........SSSSSS.........', '......SSSSSSSSssss......', '....SSSSwwSSssssssss....', '...SSSwwwSSsssssssssD...', '..SSSwwSSssssssssssssD..', '..SSwSSsssssssssssssDD..', '.SSSSssssssssssssssssDD.', '.SSSsswwwwsssswwwwsssDD.', '.SSsswwwwwwsswwwwwwssDD.', 'SSssswwwkkwsswwwkkwsssDD', 'SSssswwwkkwsswwwkkwsssDD', 'SSssswwwkkwsswwwkkwsssDD', 'SssssswwwwsssswwwwssssDD', 'SsssrrssssssssssssrrssDD', 'SsssssskkkkkkkkkksssssDD', 'SsssssskwkkkkkkwksssssDD', 'SssssssskkddddkksssssDDD', 'sssssssssddddddsssssssDD', '.ssssssssssssssssssssDD.', '.DsssssssssssssssssDDDD.', '..DDDDDDDDDDDDDDDDDDDD..'],
    phone: ['.gggggggggggggg.', 'gGGGGGGkkGGGGGGg', 'gkkkkkkkkkkkkkkg'].concat(Array(21).fill('gkppppppppppppkg'), ['gkkkkkkkkkkkkkkg', 'gGGGGGGwwGGGGGGg', '.gggggggggggggg.'])
  }
  const OUT = '#1c0d22', cache = {}
  const artCanvas = (rows, out = 1) => { // tekent met omlijning eromheen
    const w = Math.max(...rows.map(r => r.length)), h = rows.length, g = H.mk(w + 2 * out, h + 2 * out), on = (x, y) => rows[y] && rows[y][x] && rows[y][x] !== '.'
    if (out) { g.fillStyle = OUT; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (on(x, y)) { g.fillRect(x, y + 1, 3, 1); g.fillRect(x + 1, y, 1, 3) } }
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (on(x, y)) { g.fillStyle = PAL[rows[y][x]] || '#f0f'; g.fillRect(x + out, y + out, 1, 1) }
    return g.canvas
  }
  const url = c => c.toDataURL()
  const iurl = n => cache['i' + n] ||= url(artCanvas(ART[n] || ART.skill))
  const ic = (n, cls = '') => `<i class="ic ${cls}" style="background-image:url(${iurl(n)})"></i>`
  const safe = (f, d) => { try { const r = f(); return r == null ? d : r } catch (e) { return d } }
  const blank = (txt, col) => { const g = H.mk(24, 24); g.fillStyle = OUT; g.fillRect(2, 2, 20, 20); g.fillStyle = col; g.fillRect(3, 3, 18, 18); g.fillStyle = '#fff6e0'; g.font = 'bold 12px serif'; g.textAlign = 'center'; g.fillText(txt[0].toUpperCase(), 12, 16); return g.canvas }
  const TRAPCOL = { spikes: '#8e8aa8', spring: '#4f9a5c', glue: '#c98a2f', fire: '#d9532f', frost: '#4b9fd0', axe: '#8a5a5a', mimic: '#8c5530', tesla: '#6a5ad0', portal: '#9a4fc0', magnet: '#c23a4c' }
  // plaatjes van anderen, met bewaarde data-url. Alleen bewaren als het echte plaatje er is.
  const pic = (key, get, alt) => { if (cache[key]) return cache[key]; const c = safe(get); return c?.toDataURL ? cache[key] = url(c) : cache['x' + key] ||= url(alt()) }
  const trapU = (t, l = 1) => pic(`t${t}${l}`, () => H.trapart.icon(t, l), () => blank(t, TRAPCOL[t] || '#777'))
  const hatU = id => pic('h' + id, () => H.hatart.icon(id), () => artCanvas(ART.hat))
  const heroU = (t, hat = 'h_' + t) => pic(`p${t}|${hat}`, () => H.heroart.portrait(t, hat), () => blank(t, '#7a5486'))
  // Gloop zelf, met zijn eigen tekenaar; lukt dat niet, dan het eigen plaatje
  const gloopU = (mood = 'idle') => { const k = 'g' + mood; if (cache[k]) return cache[k]; const c = safe(() => { const a = H.mk(64, 56), b = H.mk(64, 56); a.translate(-534, -244); b.translate(-534, -244); const n = H.lights.length; H.gloopart.draw(a, b, { x: 566, y: 296, level: 1, mood, moodT: .35, biteCd: 0, spitCd: 0, slamCd: 0, hats: [] }); H.lights.length = Math.min(n, H.lights.length); a.setTransform(1, 0, 0, 1, 0, 0); a.globalAlpha = .5; a.globalCompositeOperation = 'lighter'; a.drawImage(b.canvas, 0, 0)
    const d = a.getImageData(0, 0, 64, 56).data; let x0 = 64, y0 = 56, x1 = 0, y1 = 0; for (let i = 3; i < d.length; i += 4) if (d[i] > 200) { const x = (i >> 2) % 64, y = (i >> 2) / 64 | 0; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y) } if (x1 - x0 < 12) return null
    const s = Math.max(x1 - x0, y1 - y0) + 1, o = H.mk(s, s); o.drawImage(a.canvas, x0, y0, x1 - x0 + 1, y1 - y0 + 1, s - (x1 - x0 + 1) >> 1, s - (y1 - y0 + 1), x1 - x0 + 1, y1 - y0 + 1); return o.canvas }); return cache[k] = c ? url(c) : iurl('gloop') }
  const img = (u, alt = '') => `<img src="${u}" alt="${alt}">`
  const anyIcon = (v, fb = 'skill') => { // icoon uit meta: canvas, bekend woord of leeg
    if (v?.toDataURL) return img(url(v))
    if (typeof v === 'string') { if (H.TRAPS.includes(v)) return img(trapU(v)); if (H.HATS.includes(v)) return img(hatU(v)); if (H.HEROES.includes(v) || H.BOSSES.includes(v)) return img(heroU(v)); if (ART[v]) return ic(v, 'b') }
    return ic(fb, 'b')
  }
  // lijsten: 9-delige pixelranden
  const frame = (n, s, base, rings, tex, cut = 2) => {
    const g = H.mk(n, n), r = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(x, y, w, h) }
    r(0, 0, n, n, base); if (tex) tex(g, r, n)
    rings.forEach(([a, b], i) => { const m = n - 2 * i; r(i, i, m, 1, a); r(i, i, 1, m, a); r(i, n - 1 - i, m, 1, b); r(n - 1 - i, i, 1, m, b) })
    for (let i = 0; i < cut; i++) { const w = cut - i; for (const [x, y] of [[0, i], [n - w, i], [0, n - 1 - i], [n - w, n - 1 - i]]) g.clearRect(x, y, w, 1); for (const [x, y] of [[w, i], [n - w - 1, i], [w, n - 1 - i], [n - w - 1, n - 1 - i]]) r(x, y, 1, 1, rings[0][0]) }
    return g
  }
  const makeFrames = el => {
    const set = (k, g) => el.style.setProperty('--f-' + k, `url(${url(g.canvas)})`)
    const stud = (r, n) => { for (const [x, y] of [[3, 3], [n - 9, 3], [3, n - 9], [n - 9, n - 9]]) { r(x, y, 6, 6, OUT); r(x + 1, y + 1, 4, 4, '#d9952f'); r(x + 1, y + 1, 3, 1, '#fff0a8'); r(x + 1, y + 2, 1, 2, '#f7c948'); r(x + 4, y + 2, 1, 3, '#8a5320') } }
    const grain = (g, r, n) => { const R = H.rng(7); for (let y = 0; y < n; y += 8) { r(0, y, n, 1, '#241129'); r(0, y + 1, n, 1, '#4a2b55') } for (let i = 0; i < 46; i++) { const w = 3 + R() * 7 | 0; r(R() * n | 0, R() * n | 0, w, 1, R() < .5 ? '#2f1838' : '#432650') } }
    const wood = frame(40, 12, '#3a2146', [[OUT, OUT], ['#ffdf7e', '#b9741f'], ['#c98a34', '#7d4a1c'], [OUT, '#120717']], grain); stud((x, y, w, h, c) => { wood.fillStyle = c; wood.fillRect(x, y, w, h) }, 40); set('wood', wood)
    set('parch', frame(40, 12, '#f0d8a4', [['#5a3020', '#3f1f1a'], ['#fbeabf', '#c08f58'], ['#e9ca90', '#d5ad74']], (g, r, n) => { const R = H.rng(5); for (let i = 0; i < 40; i++) r(R() * n | 0, R() * n | 0, 1 + R() * 3 | 0, 1, R() < .55 ? '#e8cb92' : '#f7e4b8'); for (let i = 3; i < 37; i += 5) { r(i, 3, 3, 1, '#ddb981'); r(i, 36, 3, 1, '#c99e66'); r(3, i, 1, 3, '#ddb981'); r(36, i, 1, 3, '#c99e66') } }, 3))
    set('plate', frame(16, 6, '#2b1634', [[OUT, OUT], ['#8d6a3c', '#5d4128'], ['#1f0f27', '#38203f']]))
    const btn = (k, hi, a, b, lo) => { const mk = (hi, a, b, lo, down) => frame(16, 6, a, [[OUT, OUT], [down ? lo : hi, lo]], (g, r, n) => { r(0, 0, n, 4, hi === lo ? a : a); r(0, 8, n, 8, b); if (!down) r(0, 13, n, 2, lo) }); set(k, mk(hi, a, b, lo)); return mk }
    btn('btn', '#f0b878', '#b0703f', '#96572f', '#5e2f22'); btn('btnh', '#ffdc9c', '#cf8c4e', '#b36d3a', '#6e3826'); btn('btnd', '#6e3826', '#8d5230', '#7d4629', '#5e2f22')
    btn('go', '#d6ff94', '#6fbf4a', '#4f9f42', '#25603c'); btn('goh', '#f2ffc0', '#8ddb5a', '#66ba4b', '#2d7142'); btn('god', '#25603c', '#4f9f42', '#43893c', '#25603c')
    btn('no', '#ff9d84', '#cf4a45', '#ab353f', '#671b34'); btn('noh', '#ffc3a4', '#e8615a', '#c44346', '#7a2038')
    btn('off', '#76647f', '#54435e', '#4a3953', '#33253c'); btn('gold', '#fff6c0', '#ffd257', '#f0b13c', '#a3631f')
    const slot = (k, a, b, c) => set(k, frame(16, 6, c, [[OUT, OUT], [a, b], [OUT, '#4e2f59']], (g, r, n) => r(0, 0, n, 5, '#00000030')))
    slot('slot', '#c48f45', '#7d4a1c', '#41264c'); slot('sloth', '#fff0a8', '#d9952f', '#5c3869'); slot('sloton', '#fffbe0', '#ffd257', '#7a4a86'); slot('lock', '#4b3754', '#35243d', '#251330')
  }

  // ---------- logo ----------
  const GL = {
    H: '#####...#####|.###.....###.|.###.....###.|.###.....###.|.###..#..###.|.###.###.###.|.###########.|.###########.|.###.###.###.|.###..#..###.|.###.....###.|.###.....###.|.###.....###.|.###.....###.|#####...#####|####.....####',
    A: '.....###.....|....####.....|....#####....|....##.##....|...###.##....|...##..###...|...##...##...|..###...###..|..##.....##..|..#########..|.##########..|.##......###.|.##.......##.|###.......###|#####...#####|####.....####',
    T: '#############|#############|###..###..###|##...###...##|#....###....#|.....###.....|.....###.....|....####.....|.....####....|.....###.....|.....###.....|.....###.....|.....###.....|.....###.....|....#####....|...#######...',
    S: '...######.##.|..##########.|.####....###.|.###......##.|.###.......#.|.####........|.#######.....|..########...|....#######..|......######.|........####.|.#.......###.|.##......###.|.###....####.|.##########..|.##.######...',
    F: '###########.|###########.|.###....###.|.###.....##.|.###......#.|.###..#.....|.######.....|.######.....|.###.##.....|.###..#.....|.###........|.###........|.###........|.###........|#####.......|######......',
    L: '#####......|#####......|.###.......|.###.......|.###.......|.###.......|.###.......|.###.......|.###.......|.###.......|.###.....#.|.###.....##|.###....###|.###...####|##########.|##########.',
    E: '###########.|###########.|.###....###.|.###.....##.|.###..#...#.|.###.##.....|.######.....|.######.....|.###.##.....|.###..#...#.|.###......##|.###.....###|.###....###.|.###...####.|###########.|###########.',
    N: '####.....####|####......##.|.####.....##.|.#####....##.|.##.###...##.|.##.####..##.|.##..###..##.|.##..####.##.|.##...###.##.|.##...######.|.##....#####.|.##....#####.|.##.....####.|.##.....####.|####.....###.|#####.....##.'
  }
  const S5 = { O: '.###.|#...#|#...#|#...#|#...#|.###.', F: '####|#...|###.|#...|#...|#...', T: '#####|..#..|..#..|..#..|..#..|..#..', H: '#...#|#...#|#####|#...#|#...#|#...#', E: '####|#...|###.|#...|#...|####' }
  const logo = () => {
    const g = H.mk(210, 122), M = {}
    const x2 = a => { const h = a.length, w = Math.max(...a.map(r => r.length)), at = (x, y) => x >= 0 && y >= 0 && x < w && y < h && a[y][x] === '#', o = []; for (let y = 0; y < h; y++) { const l1 = [], l2 = []; for (let x = 0; x < w; x++) { const p = at(x, y), t = at(x, y - 1), b = at(x, y + 1), l = at(x - 1, y), r = at(x + 1, y), k = t !== b && l !== r; l1.push(k && l === t ? l : p, k && t === r ? r : p); l2.push(k && l === b ? l : p, k && b === r ? r : p) } o.push(l1, l2) } return o }
    for (const k in GL) M[k] = x2(GL[k].split('|'))
    const word = (str, cy, ramp, gap) => { let w = -gap; for (const c of str) w += M[c][0].length + gap; let x = Math.round(105 - w / 2); return [...str].map((c, i) => { const n = str.length - 1, k = (i - n / 2) / (n / 2), r = { c, x, y: cy + Math.round(k * k * 5), ramp }; x += M[c][0].length + gap; return r }) }
    const gold = ['#fffbd8', '#ffe98f', '#ffd257', '#f5b13e', '#dd8a30', '#b9632b'], red = ['#ffe3c4', '#ffb487', '#fb7d5b', '#e0504c', '#b83549', '#862549']
    const all = [...word('HATS', 16, gold, 6), ...word('FALLEN', 78, red, 3)]
    const paint = (l, dx, dy, col) => { const m = M[l.c]; g.fillStyle = col; m.forEach((r, y) => r.forEach((v, x) => v && g.fillRect(l.x + x + dx, l.y + y + dy, 1, 1))) }
    for (const l of all) for (const [dx, dy] of [[-3, 0], [3, 0], [0, -3], [-2, -2], [2, -2], [-3, 6], [3, 6], [0, 8], [-2, 7], [2, 7], [-3, 3], [3, 3]]) paint(l, dx, dy, '#150820')
    for (const l of all) { for (let i = 5; i > 0; i--) paint(l, 0, i, i > 3 ? '#4a1836' : '#6d2440'); for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [-1, 1], [1, 1]]) paint(l, dx, dy, '#2a0f2c') }
    for (const l of all) { const m = M[l.c], h = m.length, on = (x, y) => m[y]?.[x]; m.forEach((r, y) => r.forEach((v, x) => { if (!v) return; const f = y / h * 4.4 + .6 + ((x + y) % 2 ? .22 : -.22); let c = l.ramp[Math.min(5, Math.max(0, f | 0))]; if (!on(x, y - 1) || !on(x - 1, y)) c = l.ramp[Math.max(0, (f | 0) - 2)]; else if (!on(x, y + 1) || !on(x + 1, y)) c = l.ramp[Math.min(5, (f | 0) + 2)]; g.fillStyle = c; g.fillRect(l.x + x, l.y + y, 1, 1) })) }
    // lint met OF THE
    const rb = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(x, y, w, h) }, ry = 55
    for (const s of [0, 1]) { const x = s ? 131 : 61; rb(x, ry + 4, 18, 13, OUT); rb(x + 1, ry + 5, 16, 11, '#6d3f9a'); rb(x + 1, ry + 14, 16, 2, '#4a2870'); g.clearRect(s ? 146 : 61, ry + 8, 3, 5) }
    rb(70, ry, 70, 15, OUT); rb(71, ry + 1, 68, 13, '#9a5fcb'); rb(71, ry + 1, 68, 2, '#d0a0f5'); rb(71, ry + 11, 68, 3, '#6d3f9a')
    let x = 85; for (const ch of 'OF THE') { if (ch === ' ') { x += 5; continue } const r = S5[ch].split('|'); for (const p of [1, 0]) r.forEach((q, y) => [...q].forEach((v, i) => v === '#' && rb(x + i, ry + 4 + y + p, 1, 1, p ? '#3b1c58' : '#fff6e0'))); x += r[0].length + 3 }
    // hoedjes
    const put = (id, l, dx, dy) => { const X = l.x + dx, Y = l.y + dy; if (H.hatart?.draw) safe(() => H.hatart.draw(g, id, X, Y, {})); else g.drawImage(artCanvas(ART.hat), X - 7, Y - 9) }
    put('h_kingpip', all[0], 5, 1); put('h_mage', all[1], 13, 1); put('h_pirate', all[2], 13, 1); put('h_peasant', all[3], 12, 1); put('h_knight', all[9], 20, 1)
    return g.canvas
  }

  // ---------- gegevens ----------
  const S = () => H.S, sim = () => H.sim, meta = () => H.meta
  const phase = () => S()?.phase || 'title'
  const TN = { spikes: ['Prikkers', 'Spikes'], spring: ['Springveer', 'Spring'], glue: ['Lijm', 'Glue'], fire: ['Vuur', 'Fire'], frost: ['IJs', 'Frost'], axe: ['Bijl', 'Axe'], mimic: ['Bijtkist', 'Mimic'], tesla: ['Bliksem', 'Lightning'], portal: ['Portaal', 'Portal'], magnet: ['Magneet', 'Magnet'] }
  const info = t => { const i = safe(() => sim().info(t), {}); return { name: i.name || (TN[t] ? T(...TN[t]) : t), desc: i.desc || '', weak: i.weak || [], strong: i.strong || [] } }
  const CH = () => [T('De Crypte', 'The Crypt'), T('Het Zwammenbos', 'Fungal Hollow'), T('De IJsgrot', 'Frost Cave'), T('De Smidse', 'The Forge'), T('De Maantoren', 'Moon Tower')]
  const lavaOn = () => S().hazCtl?.kind === 'lava'
  const cost = t => safe(() => sim().cost(t), 0), nTraps = () => S().traps.reduce((n, t) => n + (t ? 1 : 0), 0)
  const can = (s, t) => { if (!sim()) return S().traps[s] ? 'vol' : null; return safe(() => sim().canPlace(s, t), null) }
  const sfx = n => { try { H.audio?.sfx(n) } catch (e) {} }
  const slotOpen = s => Math.floor(s / 5) < (S().lanesOpen || 1)
  // bonussen als blokjes: groen is goed, rood is minder
  const LESS = /^(cdAll|biteCd|spitCd|slamCd|heroSpeed|price)$/, ADDS = /^(startGold|hearts|trapSlots|chain|luckHat|rareHero|interest|combo_|hatPow)/
  const chips = m => `<span class="bonus">${Object.keys(m || {}).filter(k => !k.startsWith('flag_')).map(k => { const d = m[k] - (ADDS.test(k) ? 0 : 1); return `<span class="${(LESS.test(k) ? d < 0 : d > 0) ? '' : 'bad'}">${esc(safe(() => meta().describe({ [k]: m[k] }), k))}</span>` }).join('')}</span>`
  const joke = (desc, m) => { const t = safe(() => meta().describe(m), ''); return t && desc.includes(t) ? [desc.replace(' ' + t + '.', '').replace(t + '.', ''), chips(m)] : [desc, ''] }
  const RAR = { common: 1, rare: 2, legendary: 3 }
  const rar = r => typeof r === 'number' ? H.clamp(r + (r < 1 ? 1 : 0), 1, 4) : RAR[r] || 1
  const rarN = r => [T('Gewoon', 'Common'), T('Zeldzaam', 'Rare'), T('Legendarisch', 'Legendary')][rar(r) - 1]

  // ---------- toestand van de UI ----------
  let root, stage, E = {}, sel = null, ring = -1, hover = -1, cursor = -1, tipOn = null, stack = [], step = 0, picked = null, err = null, errT = 0, goldShown = 0, idle = 0, tick = 0, keyUsed = false
  let mouse = { x: -99, y: -99, touch: false }, drag = null, noClick = false, hoverHero = null, hoverSign = -1, lastPhase = '', bookTab = 'hats', pickHat = null, pickSkill = null, pickHero = null, lastBuilt = null
  let night = { gold: 0, hats: [] }, comboK = '', toasts = [], toastT = 0, news = [], okSlots = [], freshTraps = new Set(), seen = new Set()
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c])
  const paint = (el, key, fn) => { // alleen als er iets veranderde
    if (el._k === key) return false
    el._k = key; const a = document.activeElement, back = el.contains(a) && a.dataset.a, scr = [...el.querySelectorAll('.list,.grid,.ach')].map(x => x.scrollTop)
    el.innerHTML = fn(); el.querySelectorAll('.list,.grid,.ach').forEach((x, i) => x.scrollTop = scr[i] || 0)
    if (back) [...el.querySelectorAll('[data-a]')].find(b => b.dataset.a === back)?.focus({ preventScroll: true })
    return true
  }
  const attr = (el, k, v) => { v = String(v); if (el.getAttribute(k) !== v) el.setAttribute(k, v) }, css = (el, k, v) => { const c = '_s' + k; if (el[c] !== v) { el[c] = v; el.style[k] = v } }
  const btn = (a, inner, cls = '', aria = '', more = '') => `<button class="btn ${cls}" data-a="${a}" ${aria ? `aria-label="${esc(aria)}" title="${esc(aria)}"` : ''} ${more}>${inner}</button>`
  const say = (html, icon = gloopU()) => { toasts.push({ html, icon }) }
  const wrong = txt => { err = txt; errT = 1.8; sfx('error') }

  const reason = r => String(r).replace(/\.$/, '')
  const playing = () => phase() === 'prep' || phase() === 'night'
  const canBuyMore = () => { const s = S(); return nTraps() < (s.trapLimit ?? 15) && (s.unlocked || []).some(t => cost(t) <= s.gold) }

  // ---------- handelingen ----------
  const saveOpts = () => { try { localStorage.setItem('hotf_opts', JSON.stringify({ ...H.opts, lang: H.lang })) } catch (e) {} }
  const syncPause = () => { H.paused = stack.length > 0 && phase() === 'night' }
  const open = (id, arg) => { if (stack.at(-1)?.id === id) return; stack.push({ id, arg }); ring = -1; sel = null; sfx('open'); H.emit('ui', { name: id }); syncPause(); tick = 0; refresh(); if (keyUsed) E.modals.querySelector('button')?.focus() }
  const close = () => { stack.pop(); sfx('close'); syncPause(); refresh() }
  const closeAll = () => { stack = []; syncPause() }
  const place = (slot, t) => {
    const r = can(slot, t); if (r) { wrong(reason(r)); return false }
    const ok = sim().place(slot, t); if (ok === false || typeof ok === 'string') { wrong(typeof ok === 'string' ? reason(ok) : T('Dat kan hier niet', 'Not here')); return false }
    err = null; freshTraps.delete(t); if (nTraps() >= S().trapLimit || cost(t) > S().gold) sel = null
    return true
  }
  const actSlot = slot => {
    const tr = S().traps[slot]; idle = 0
    if (sel?.from != null) { if (slot !== sel.from) { const r = sim().move(sel.from, slot); if (r === false || typeof r === 'string') wrong(typeof r === 'string' ? reason(r) : T('Dat kan hier niet', 'Not here')) } sel = null }
    else if (tr && (!sel || sel.type === tr.type)) { sel = null; ring = ring === slot ? -1 : slot; sfx('click') }
    else if (sel) place(slot, sel.type)
    else if (!slotOpen(slot)) wrong(T('Deze gang is nog dicht', 'This lane is closed'))
    else { ring = -1; E.bar._shake = 1; wrong(T('Kies eerst een val', 'Pick a trap first')) }
  }
  const route = l => { const s = S(); if (l < s.lanesOpen && l !== s.route) { sim().setRoute(l); sfx('lever') } idle = 0 }
  const cycle = () => { const s = S(); if (s.lanesOpen > 1) route((s.route + 1) % s.lanesOpen); else wrong(T('Er is nu maar een gang', 'There is only one lane now')) }
  const power = k => {
    const g = S().gloop; if (phase() !== 'night' || H.paused) return
    if (k === 'lava') { if (lavaOn() && !sim().useHazard(S().route)) sfx('error'); return }
    const b = E.pow?.[k]; if (b) { b.classList.remove('zap'); void b.offsetWidth; b.classList.add('zap') }
    if (g[k + 'Cd'] > 0) return sfx('error')
    if (k === 'spit') { let best = null; for (const h of S().heroes) if (!/dying|eaten|enter/.test(h.state) && (!best || prog(h) > prog(best))) best = h; if (best) sim().spit(best.x, best.y - 10); else sfx('error') } else sim()[k]()
  }
  const prog = h => ({ enter: 0, shaft: 1, lane: 2, ladder: 3, hall: 4, steal: 5, flee: 6 })[h.state] * 1000 + (h.state === 'lane' ? h.x : 0)
  const start = () => { if (phase() !== 'prep') return; if (!nTraps() && canBuyMore() || S().tut?.must) return wrong(!nTraps() ? T('Zet eerst een val', 'Place a trap first') : T('Volg eerst de pijl', 'Follow the arrow first')); sel = null; ring = -1; sim().startNight(); refresh() }
  const full = () => { if (mouse.touch && document.fullscreenEnabled && !document.fullscreenElement) document.documentElement.requestFullscreen().then(() => screen.orientation?.lock?.('landscape')).catch(() => {}) }
  const buildRing = () => ring >= 0 && S().traps[ring]
  const A = {
    buy(id) { if (sim().buy(id)) sfx('coin'); refresh() },
    play() { full(); sfx('start'); if (safe(() => sim().hasSave(), false)) sim().load(); else sim().newGame(); refresh() },
    fresh() { if (safe(() => sim().hasSave(), false)) open('ask', { t: T('Opnieuw beginnen?', 'Start over?'), p: T('Je begint weer bij nacht 1. Je hoeden en kunstjes blijven.', 'You go back to night 1. Your hats and skills stay.'), yes: T('Ja, opnieuw', 'Yes, start over'), run() { closeAll(); fresh0(); sim().newGame() } }); else { sim().newGame(); refresh() } },
    wipe() { open('ask', { t: T('Alles wissen?', 'Erase everything?'), p: T('Ook je hoeden, kunstjes en prijzen gaan weg. Dit kan niet terug.', 'Your hats, skills and awards go too. This cannot be undone.'), yes: T('Ja, alles weg', 'Yes, erase it'), run() { closeAll(); fresh0(); safe(() => meta().reset()); sim().newGame() } }) },
    trap(t) { const s = S(); idle = 0; ring = -1; if (!s.unlocked.includes(t)) return wrong(T('Deze val komt later', 'This trap comes later')); if (sel?.type === t) { sel = null; return sfx('click') } if (cost(t) > s.gold) { E.gold.parentNode.classList.remove('nope'); void E.gold.offsetWidth; E.gold.parentNode.classList.add('nope'); return wrong(T('Niet genoeg goud', 'Not enough gold')) } if (nTraps() >= s.trapLimit) return wrong(T(`Je mag ${s.trapLimit} vallen zetten`, `You can place ${s.trapLimit} traps`)); sel = { type: t }; sfx('click') },
    start, book(tab) { if (tab) bookTab = tab; open('book') }, tab(t) { bookTab = t; sfx('page'); refresh() }, map() { open('map') }, set() { open('settings') }, pause() { open('pause') }, close, back: close,
    route: cycle, bite() { power('bite') }, spit() { power('spit') }, slam() { power('slam') }, lava() { power('lava') }, skip() { sim().skipTut(); refresh() },
    speed(n) { H.opts.speed = +n; saveOpts(); sfx('click') },
    up() { const tr = S().traps[ring]; if (!tr) return; const c = upCost(ring); if (tr.lvl >= 3) return wrong(T('Beter kan niet', 'Already the best')); if (c > S().gold) return wrong(T('Niet genoeg goud', 'Not enough gold')); sim().upgrade(ring) },
    mv() { sel = { from: ring, type: S().traps[ring]?.type }; ring = -1; sfx('click') }, sell() { const r = ring; ring = -1; sim().sell(r) },
    next() { step++; sfx('click'); if (step === 1 && !S().offer?.relics?.length && !picked) step = 2; refresh() },
    relic(id) { if (picked) return; picked = id; sfx('relic'); E.screen.querySelector('.cards')?.classList.add('done'); E.screen.querySelector(`[data-a="relic:${id}"]`)?.classList.add('pick'); setTimeout(() => { sim().pickRelic(id); if (phase() === 'reward') { step = 2; refresh() } }, matchMedia('(prefers-reduced-motion:reduce)').matches ? 0 : 650) },
    onward() { sfx('start'); sim().nextNight(); refresh() }, retry() { sfx('start'); sim().retry(); refresh() },
    home() { closeAll(); if (phase() !== 'night') safe(() => sim().save()); if (safe(() => sim().hasSave(), false)) sim().load(); S().phase = 'title'; refresh() },
    lang(l) { H.lang = l; saveOpts(); document.documentElement.lang = l; for (const e of Object.values(E)) if (e?._k) e._k = null; refresh() },
    vol(v) { const [k, n] = v.split(':'); H.opts[k] = n / 5; saveOpts(); safe(() => H.audio.music(H.opts.music > 0)); sfx('click'); refresh() },
    opt(k) { if (k === 'quality') H.opts.quality = H.opts.quality === 'high' ? 'low' : 'high'; else H.opts[k] = !H.opts[k]; saveOpts(); if (k === 'shake') H.shake(3); sfx('click'); refresh() },
    yes() { const m = stack.at(-1); stack.pop(); syncPause(); m.arg.run(); refresh() },
    hat(id) { pickHat = id; sfx('click'); refresh() },
    wear(id) { const e = meta().equipped, at = e.indexOf(id); if (at >= 0) meta().equip(null, at); else { let p = e.findIndex(x => !x); meta().equip(id, p < 0 ? 0 : p) } sfx('hat'); safe(() => sim().save()); refresh() },
    skill(id) { pickSkill = id; sfx('click'); refresh() }, buyskill(id) { const r = meta().buySkill(id); sfx(r === false ? 'error' : 'skill'); refresh() },
    hero(id) { pickHero = id; sfx('click'); refresh() }, news() { news.shift(); sfx('click'); refresh() }, guest() {}
  }
  const upCost = s => safe(() => sim().upCost(s), 0)
  const fresh0 = () => { picked = null; step = 0; news = []; seen.clear() }
  const doA = (str, el) => { const i = str.indexOf(':'), k = i < 0 ? str : str.slice(0, i); idle = 0; err = null; try { A[k]?.(i < 0 ? undefined : str.slice(i + 1), el) } catch (e) { console.error('ui ' + k, e) } tick = 0 }

  // ---------- onderdelen ----------
  const fit = (t, max = 3) => { const i = info(t), u = S().unlocked || [], f = l => { const a = l.filter(x => u.includes(x)); return (a.length ? a : l).slice(0, max) }, hot = sel?.type
    return `<div class="fit">${f(i.weak).map(x => `<span class="${hot === x ? 'hot' : ''}" title="${esc(T('Werkt goed: ', 'Works well: ') + info(x).name)}">${img(trapU(x), esc(T('goed: ', 'good: ') + info(x).name))}</span>`).join('')}${i.weak.length && i.strong.length ? '&nbsp;' : ''}${f(i.strong).map(x => `<span class="bad ${hot === x ? 'hot' : ''}" title="${esc(T('Werkt slecht: ', 'Works badly: ') + info(x).name)}">${img(trapU(x), esc(T('slecht: ', 'bad: ') + info(x).name))}</span>`).join('')}</div>` }
  const groups = () => { const m = new Map(), out = []; for (const p of S().preview || []) { if (p.visits > 0 || p.boss) out.push({ ...p, n: 1 }); else { const g = m.get(p.type); if (g) g.n++; else { const q = { ...p, n: 1 }; m.set(p.type, q); out.push(q) } } } return out.sort((a, b) => (b.boss ? 2 : b.visits > 0 ? 1 : 0) - (a.boss ? 2 : a.visits > 0 ? 1 : 0)) }
  const mini = mem => { let s = ''; const n = S().lanesOpen || 1; for (let i = 0; i < n * 5; i++) s += `<b class="${mem.includes(i) ? 'on' : ''}"></b>`; return `<span class="mini" role="img" aria-label="${T('onthouden vakken', 'remembered tiles')}">${s}</span>` }
  const tile = p => { const i = info(p.type), u = S().unlocked, hot = sel?.type, f = (l, c) => { const a = l.filter(x => u.includes(x)); return `<div class="fit">${(a.length ? a : l).slice(0, 3).map(x => `<span class="${c} ${hot === x ? 'hot' : ''}">${img(trapU(x), esc((c ? T('slecht: ', 'bad: ') : T('goed: ', 'good: ')) + info(x).name))}</span>`).join('')}</div>` }
    return `<button class="guest tile" data-a="guest:${p.type}" data-tip="hero:${p.type}" aria-label="${p.n}x ${esc(i.name)}">${img(heroU(p.type, p.hat))}<b class="n">${p.n}x</b><div>${f(i.weak, '')}${f(i.strong, 'bad')}</div></button>` }
  const who = () => groups().length > 4 ? `<div class="f-parch box"><h3>${T('Wie komt er vannacht?', 'Who comes tonight?')}</h3>${twist()}<div class="list two">${groups().map(p => p.boss || p.visits > 0 ? row(p) : tile(p)).join('')}</div></div>` : `<div class="f-parch box"><h3>${T('Wie komt er vannacht?', 'Who comes tonight?')}</h3>${twist()}<div class="list">${groups().map(row).join('')}</div></div>`
  const twist = () => S().info?.twist ? `<div class="twist">${ic('eye', 't')} ${esc(S().info.twist.text)}</div>` : ''
  const row = p => `<button class="guest ${p.boss ? 'boss' : p.visits > 0 ? 'nem' : ''}" data-a="guest:${p.type}" data-tip="hero:${p.type}">${img(heroU(p.type, p.hat))}${p.n > 1 ? `<b class="n">${p.n}x</b>` : ''}<div><span class="nm">${esc(p.name && (p.boss || p.visits) ? p.name : info(p.type).name)}${p.title ? ' ' + esc(p.title) : ''}</span>${fit(p.type)}</div>${p.visits > 0 && p.memory?.length ? `<div style="flex:none;text-align:center">${ic('eye')}<br>${mini(p.memory)}</div>` : ''}</button>`
  const tip = () => {
    if (!tipOn) return ''
    const [k, id] = tipOn.split(':'), i = info(id), s = S()
    if (k === 'hero') return `<h3>${esc(i.name)}</h3><p>${esc(i.desc)}</p>`
    const all = groups(), good = all.filter(p => info(p.type).weak.includes(id)), bad = all.filter(p => info(p.type).strong.includes(id)), row = (l, a, c) => l.length ? `<div class="wk">${ic(c, 't')}<b>${a}</b>${l.slice(0, 5).map(p => img(heroU(p.type, p.hat), esc(info(p.type).name))).join('')}</div>` : ''
    return `<h3>${esc(i.name)}</h3><p>${esc(s.unlocked.includes(id) ? i.desc : T('Krijg je later.', 'You get this later.'))}</p>${s.unlocked.includes(id) ? row(good, T('Goed tegen', 'Good against'), 'check') + row(bad, T('Slecht tegen', 'Bad against'), 'skull') : ''}`
  }
  const trapRow = all => { const u = S().unlocked
    return `<div class="traps" role="toolbar" aria-label="${T('Vallen', 'Traps')}">${H.TRAPS.map((t, i) => u.includes(t) ? `<button class="trap" data-trap="${t}" data-a="trap:${t}" data-tip="trap:${t}" aria-label="${esc(info(t).name)}, ${cost(t)} ${T('goud', 'gold')}, ${T('toets', 'key')} ${(i + 1) % 10}"><kbd>${(i + 1) % 10}</kbd>${img(trapU(t))}<span class="pr">${ic('coin')}${cost(t)}</span></button>` : all ? `<button class="trap lock" data-a="trap:${t}" data-tip="trap:${t}" aria-label="${T('Nog op slot', 'Still locked')}">${ic('lock')}</button>` : '').join('')}</div>` }
  const barPrep = () => `<div class="count f-plate" id="cnt"></div><div class="shelf f-wood">${trapRow(true)}${btn('start', `<span>${T('Start de nacht', 'Start the night')}</span><small><kbd>${T('spatie', 'space')}</kbd></small>`, 'go start')}</div>`
  const barNight = () => { const P = (k, n, key) => `<div><button class="pow ${k}" data-a="${k}" aria-label="${n}, ${T('toets', 'key')} ${key}"><span>${ic(k, 'x')}</span><b class="sec ol"></b><em class="f-plate">${n}</em><kbd>${key}</kbd></button></div>`
    return `<div class="count f-plate" id="cnt"></div><div class="shelf f-wood slim">${trapRow(false)}</div><div class="powers">${lavaOn() ? P('lava', 'Lava', 'F') : ''}${P('spit', T('Spuug', 'Spit'), 'Q')}${P('bite', T('Hap', 'Bite'), T('spatie', 'space'))}${P('slam', T('Dreun', 'Slam'), 'E')}</div>` }

  // de ene volgende stap
  const nextStep = () => { const s = S()
    if (err) return { t: err, e: 1 }
    if (phase() === 'prep') {
      if (sel?.from != null) return { t: T('Kies een nieuw vak', 'Pick a new tile'), at: 'free' }
      if (sel) return { t: T(`Zet je ${info(sel.type).name.toLowerCase()} op een groen vak`, `Put your ${info(sel.type).name.toLowerCase()} on a green tile`), at: 'free' }
      if (canBuyMore()) return nTraps() ? { t: T('Nog een val erbij?', 'One more trap?'), at: 'trap' } : { t: T('Kies een val', 'Pick a trap'), at: 'trap' }
      return { t: T('Klaar! Start de nacht', 'Ready! Start the night'), at: 'start' }
    }
    if (phase() === 'night') {
      const hz = s.hazard, g = s.gloop
      if (hz && hazardClick(hz)) return { t: T('Klik op de paddenstoel!', 'Click the mushroom!'), at: 'hazard' }
      const near = s.heroes.some(h => !/dying|eaten/.test(h.state) && Math.abs(h.x - g.x) < 58 && Math.abs(h.y - g.y) < 20)
      let hall = 0, lane = 0; for (const h of s.heroes) { if (/hall|steal|ladder/.test(h.state) || h.state === 'flee' && h.x > H.HALL_X) hall++; else if (h.state === 'lane') lane++ }
      if (g.stun > 0) return null
      if (s.night < 4 && !g.home && hall && s.heroes.some(h => /hall|steal/.test(h.state))) return { t: T('Er staat er een bij je goud!', 'Someone is at your gold!') }
      if (hall > 2 && g.home && !(g.slamCd > 0)) return { t: T('Dreun ze plat!', 'Slam them!'), at: 'slam' }
      if (near && !(g.biteCd > 0) && s.night < 4) return { t: T('Hap!', 'Bite!'), at: 'bite' }
      if (lane && !(g.spitCd > 0) && s.night <= 3) return { t: T('Klik op een held: spuug!', 'Click a hero: spit!'), at: 'spit' }
    }
    return null }
  const hazardClick = hz => hz?.kind === 'spore' && !!S().hazCtl?.ready

  // ---------- schermen ----------
  const starRow = (n, got, lab) => `<div class="stars" role="img" aria-label="${n} ${T('van 3 sterren', 'of 3 stars')}">${[0, 1, 2].map(i => { const on = got ? got[i] : i < n; return `<div class="${on ? 'on' : ''}"><i class="ic" style="background-image:url(${iurl(on ? 'star' : 'star0')});animation-delay:${.25 + i * .28}s"></i>${lab ? `<span>${lab[i]}</span>` : ''}</div>` }).join('')}</div>`
  const hatInfo = id => safe(() => meta().hat(id), null) || { name: id.replace('h_', ''), desc: '', rarity: 'common', bonus: {} }
  const shopHtml = ids => `<div class="shop">${(safe(() => sim().shop(), []) || []).filter(i => ids.includes(i.id)).map(i => `<button class="f-parch" data-a="buy:${i.id}" ${i.ok ? '' : 'disabled'}><span class="c">${ic('coin', 'b')}${i.cost}</span><b>${esc(i.name)}${i.used && i.id === 'whet' ? ' x' + i.used : i.used && i.id === 'heart' ? ' ✓' : ''}</b><span>${esc(i.desc)}</span></button>`).join('')}</div>`
  const SCREENS = {
    title() { const sv = safe(() => sim().hasSave(), false)
      return `<img class="logo" src="${cache.logo ||= url(logo())}" alt="Hats of the Fallen"><div class="play">${btn('play', ic('play', 'b') + (sv ? T('Verder', 'Continue') : T('Speel', 'Play')), 'go big')}${sv ? btn('fresh', T('Nieuw spel', 'New game')) : ''}</div>
<div class="foot"><div>${langSeg()}</div><div>${sv ? btn('book:hats', ic('book'), 'sq', T('Boek', 'Book')) + btn('map', ic('map'), 'sq', T('Kaart', 'Map')) : ''}${btn('set', ic('gear'), 'sq', T('Instellingen', 'Settings'))}</div></div>` },
    reward() { const s = S(), st = s.result?.stars ?? s.stars?.[s.night - 1] ?? 0, rs = s.result, gg = rs ? rs.gold + (rs.bonus || 0) + (rs.interest || 0) : night.gold
      if (step === 0) { const c = {}; for (const h of night.hats) (c[h.id] ||= { ...h, n: 0 }).n++; const l = Object.values(c).sort((a, b) => b.fresh - a.fresh)
        return `<div class="res f-wood"><h1 class="ol">${T(`Nacht ${s.night} gehaald!`, `Night ${s.night} survived!`)}</h1>${starRow(st, rs ? [1, rs.noHeart, rs.goal] : null, [T('Gehaald', 'Survived'), T('Geen hart kwijt', 'No heart lost'), esc(s.goal?.text || T('Extra doel', 'Bonus goal'))])}<div class="stats"><div class="f-plate" style="color:var(--gold)">${ic('coin', 'b')}+${gg}</div><div class="f-plate">${ic('heart', 'b')}${s.hearts}</div><div class="f-plate">${ic('hat', 'b')}${night.hats.length}</div></div><div class="newhats">${l.slice(0, 5).map((h, i) => `<div class="hatc f-parch ${h.fresh ? 'fresh' : ''}" data-new="${T('Nieuw!', 'New!')}" style="animation-delay:${1 + i * .16}s">${img(hatU(h.id))}<b>${esc(hatInfo(h.id).name)}${h.n > 1 ? ' x' + h.n : ''}</b></div>`).join('')}</div>${btn('next', T('Verder', 'Next') + ic('side'), 'go big')}</div>` }
      if (step === 1) return `<h1 class="ol" style="font-size:var(--xxl);color:var(--gold)">${T('Kies een cadeau', 'Pick a gift')}</h1><div class="cards">${(s.offer?.relics || []).map((id, i) => { const r = safe(() => meta().relic(id), {}) || {}; return `<button class="card r${rar(r.rarity)}" data-a="relic:${id}" style="animation-delay:${i * .12}s"><span class="art">${relicIcon(id, r)}</span><h3>${esc(r.name || id)}</h3><p>${esc(joke(r.desc || '', r.mods)[0])}</p>${joke(r.desc || '', r.mods)[1]}<span class="rar">${rarN(r.rarity)}</span></button>` }).join('')}</div>${shopHtml(['reroll'])}`
      return mapHtml(s.night + 1, btn('onward', T(`Naar nacht ${s.night + 1}`, `To night ${s.night + 1}`) + ic('side'), 'go big'), '', shopHtml(['whet', 'heart', 'amnesia'])) },
    over() { const s = S(), bad = s.nemeses?.at?.(-1), w = bad && info(bad.type).weak.filter(t => s.unlocked.includes(t))[0]
      return `<div class="res f-wood"><img class="face" src="${gloopU('sad')}" alt="" style="margin-top:-5cqw"><h1 class="ol">${T('Oeps, de schat is weg', 'Oops, the hoard is gone')}</h1><p style="font-size:var(--l)">${T(`Je kwam tot nacht ${s.night}. Gloop heeft er nog zin in.`, `You reached night ${s.night}. Gloop is up for more.`)}</p>${s.result?.comfort ? `<p class="comfort">${ic('coin', 'b')}+${s.result.comfort} ${T('troostgoud', 'comfort gold')}</p>` : ''}${w ? `<div class="lesson f-parch">${img(heroU(bad.type, bad.hat))}<div>${T(`${esc(bad.name || info(bad.type).name)} ontkwam. Probeer dit:`, `${esc(bad.name || info(bad.type).name)} got away. Try this:`)}</div>${img(trapU(w), esc(info(w).name))}</div>` : ''}<div class="btns">${btn('retry', ic('again', 'b') + T('Nog eens', 'Try again'), 'go big')}${btn('home', ic('home') + T('Naar titel', 'To title'))}</div></div>` },
    win() { const s = S(), n = Object.keys(s.owned || {}).filter(k => s.owned[k] > 0).length
      return `${Array.from({ length: 26 }, (_, i) => `<i class="conf" style="left:${H.hash(i) * 100}%;background:${['#ffd257', '#ff7a66', '#8fe06a', '#63d3e8', '#d0aaff'][i % 5]};animation-delay:${-H.hash(i + 50) * 4}s"></i>`).join('')}<div class="res f-wood"><img class="face" src="${gloopU('happy')}" alt="" style="margin-top:-5cqw"><h1 class="ol">${T('De kerker is van jou!', 'The dungeon is yours!')}</h1><p style="font-size:var(--l)">${T('30 nachten. Gloop is de baas en moet even gaan liggen.', '30 nights. Gloop is the boss and needs a lie down.')}</p><div class="stats"><div class="f-plate" style="color:var(--gold)">${ic('star', 'b')}${(s.stars || []).reduce((a, b) => a + (b || 0), 0)}</div><div class="f-plate">${ic('hat', 'b')}${n}/${H.HATS.length}</div></div><div class="btns">${btn('onward', T('Eindeloos verder', 'Go on forever'), 'go big')}${btn('home', ic('home') + T('Naar titel', 'To title'))}</div></div>` }
  }
  const relicIcon = (id, r) => r.icon ? anyIcon(r.icon, 'gem') : ic('gem', 'b')
  const langSeg = () => `<div class="seg" role="group" aria-label="Taal / Language">${['nl', 'en'].map(l => btn('lang:' + l, l.toUpperCase(), H.lang === l ? 'on' : '', l === 'nl' ? 'Nederlands' : 'English', `aria-pressed="${H.lang === l}"`)).join('')}</div>`
  const mapHtml = (now, foot, x = '', mid = '') => { const s = S(), names = CH(), cur = Math.min(4, Math.floor((now - 1) / 6))
    return `<div class="win map f-wood">${x}<h2 class="ol">${now > 30 ? T(`Eindeloos: nacht ${now}`, `Endless: night ${now}`) : T(`Nacht ${now} van 30`, `Night ${now} of 30`)}</h2>${names.map((n, c) => `<div class="chap b${c} ${c > cur ? 'shut' : ''}"><span class="hd">${c > cur ? '???' : n}</span><div class="path">${[0, 1, 2, 3, 4, 5].map(i => { const k = c * 6 + i + 1, st = s.stars?.[k - 1], done = k < now; return `<div class="nd ${i === 5 ? 'big' : ''} ${done || k === now ? '' : 'shut'} ${k === now ? 'now' : ''}" aria-label="${T('nacht', 'night')} ${k}${done ? `, ${st || 0} ${T('sterren', 'stars')}` : ''}">${i === 5 ? ic('skull', 'b') : k}${done ? `<span class="st">${[0, 1, 2].map(q => ic(q < (st || 0) ? 'star' : 'star0')).join('')}</span>` : ''}${k === now ? `<img class="me" src="${gloopU()}" alt="Gloop">` : ''}</div>` }).join('')}</div></div>`).join('')}${mid}${foot ? `<div class="btns">${foot}</div>` : ''}</div>` }
  const X = () => btn('close', ic('cross'), 'sq no xx', T('Dicht', 'Close'))
  const volRow = (k, icn, n) => { const v = Math.round((H.opts[k] || 0) * 5); return `<div class="setrow">${ic(icn, 'b')}<span>${n}</span><div class="vol" role="group" aria-label="${n}"><button class="z" data-a="vol:${k}:0" aria-label="${n} ${T('uit', 'off')}">${v ? '' : ic('cross')}${v ? T('uit', 'off') : ''}</button>${[1, 2, 3, 4, 5].map(i => `<button class="${i <= v ? 'on' : ''}" data-a="vol:${k}:${i}" aria-label="${n} ${i}"></button>`).join('')}</div></div>` }
  const setHtml = () => `${volRow('sfx', 'sound', T('Geluid', 'Sound'))}${volRow('music', 'music', T('Muziek', 'Music'))}<div class="setrow">${ic('shake', 'b')}<span>${T('Scherm schudt', 'Screen shake')}</span>${btn('opt:shake', H.opts.shake ? T('Aan', 'On') : T('Uit', 'Off'), H.opts.shake ? 'go' : '', '', `aria-pressed="${H.opts.shake}"`)}</div><div class="setrow">${ic('paint', 'b')}<span>${T('Beeld', 'Graphics')}</span>${btn('opt:quality', H.opts.quality === 'high' ? T('Mooi', 'Pretty') : T('Snel', 'Fast'), H.opts.quality === 'high' ? 'go' : '')}</div><div class="setrow">${ic('globe', 'b')}<span>${T('Taal', 'Language')}</span>${langSeg()}</div>`
  const MOD = {
    settings: () => `<div class="win f-wood">${X()}<h2 class="ol">${T('Instellingen', 'Settings')}</h2>${setHtml()}<div class="btns">${btn('fresh', ic('again') + T('Opnieuw beginnen', 'Start over'))}${btn('wipe', ic('cross') + T('Alles wissen', 'Erase all'), 'no')}</div></div>`,
    pause: () => `<div class="win f-wood">${X()}<h2 class="ol">${T('Pauze', 'Paused')}</h2>${S()?.goal && phase() === 'night' ? `<div class="goal">${ic('star')} ${esc(S().goal.text)}</div>` : ''}<div class="menu">${btn('close', ic('play') + T('Verder spelen', 'Keep playing'), 'go big')}${btn('book', ic('book') + T('Boek', 'Book'))}${btn('map', ic('map') + T('Kaart', 'Map'))}${btn('set', ic('gear') + T('Instellingen', 'Settings'))}${btn('home', ic('home') + T('Naar titel', 'To title'))}</div></div>`,
    ask: a => `<div class="win f-parch ask"><h2 style="color:#6a2b3c">${a.t}</h2><p>${a.p}</p><div class="btns">${btn('back', T('Nee, terug', 'No, go back'), 'go')}${btn('yes', a.yes, 'no')}</div></div>`,
    map: () => mapHtml(S()?.night || 1, '', X()),
    book: () => { const tabs = [['hats', 'hat', T('Hoeden', 'Hats')], ['skills', 'skill', T('Kunstjes', 'Skills')], ['quests', 'quest', T('Opdrachten', 'Quests')], ['cups', 'cup', T('Prijzen', 'Awards')], ['heroes', 'skull', T('Helden', 'Heroes')]]
      return `<div class="book"><div class="tabs" role="tablist">${tabs.map(([k, i, n]) => `<button class="tab ${bookTab === k ? 'on' : ''}" role="tab" aria-selected="${bookTab === k}" data-a="tab:${k}">${ic(i)}${n}</button>`).join('')}</div>${btn('close', ic('cross'), 'sq no xx', T('Dicht', 'Close'), 'style="right:-.8cqw;top:0"')}${BOOK[bookTab]()}</div>` }
  }
  const owned = () => S()?.owned || {}
  const setRow = id => { const b = id.replace(/2$/, ''), st = (meta()?.sets || []).filter(s => s.worn && (s.hats.includes(id) || s.hats.includes(b)))[0]; if (!st) return ''
    return `<div class="set ${st.active ? 'on' : ''}"><b>${esc(st.name)}</b><div>${st.hats.map(h => `<img src="${hatU(h)}" alt="${esc(hatInfo(h).name)}" class="${owned()[h] || owned()[h + '2'] ? '' : 'no'}">`).join('')}</div>${chips(st.bonus)}</div>` }
  const BOOK = {
    hats() { const o = owned(), eq = meta()?.equipped || [], got = H.HATS.filter(h => o[h] > 0); if (!pickHat || !H.HATS.includes(pickHat)) pickHat = eq.find(Boolean) || got[0] || H.HATS[0]
      const id = pickHat, has = o[id] > 0, i = hatInfo(id), lv = safe(() => meta().hatLevel(id), 1), on = eq.includes(id)
      return `<div class="pages"><div class="pg"><h2>${T('Verzameling', 'Collection')}<small>${got.length}/${H.HATS.length}</small></h2><div class="grid">${H.HATS.map(h => `<button class="cell ${o[h] > 0 ? '' : 'no'} ${h === id ? 'sel' : ''}" data-a="hat:${h}" aria-label="${o[h] > 0 ? esc(hatInfo(h).name) : T('Nog niet gevonden', 'Not found yet')}">${img(hatU(h))}${o[h] > 1 ? `<b class="q">${o[h]}</b>` : ''}${eq.includes(h) ? `<span class="e">${ic('check', 't')}</span>` : ''}</button>`).join('')}</div></div>
<div class="pg"><h2>${T('Gloop draagt', 'Gloop wears')}<small>${eq.filter(Boolean).length}/3</small></h2><div class="eq">${[0, 1, 2].map(k => `<button ${eq[k] ? `data-a="hat:${eq[k]}" aria-label="${esc(hatInfo(eq[k]).name)}"` : `aria-label="${T('Lege plek', 'Empty spot')}"`}>${eq[k] ? img(hatU(eq[k])) : ''}</button>`).join('')}</div>
<div class="detail r${rar(i.rarity)}"><img class="big" src="${hatU(id)}" alt="" ${has ? '' : 'style="filter:brightness(0);opacity:.3"'}><h3>${has ? esc(i.name) : '???'}</h3><span class="rarl">${rarN(i.rarity)}${has && lv > 1 ? ' · ' + T('niveau ', 'level ') + lv : ''}</span>${has ? `<p>${esc(i.joke || '')}</p>${chips(i.bonus)}${btn('wear:' + id, on ? T('Afzetten', 'Take off') : T('Opzetten', 'Wear'), on ? '' : 'go')}` : `<p>${id.startsWith('h_') ? T('Vang wie deze hoed draagt.', 'Catch whoever wears this hat.') : T('Een geheime hoed. Hoe je hem krijgt? Tja.', 'A secret hat. How to get it? Well.')}</p>`}${setRow(id)}</div></div></div>` },
    skills() { const L = meta()?.skills || [], lvl = i => safe(() => meta().skillLvl(i), 0), es = meta()?.essence || 0; if (!L.find(s => s.id === pickSkill)) pickSkill = (L.find(s => state(s) === 'can') || L[0])?.id
      const xs = L.map(s => s.x), ys = L.map(s => s.y), nx = x => (x - Math.min(...xs)) / (Math.max(...xs) - Math.min(...xs) || 1) * 100, ny = y => (y - Math.min(...ys)) / (Math.max(...ys) - Math.min(...ys) || 1) * 100, by = Object.fromEntries(L.map(s => [s.id, s])), needs = s => [].concat(s.needs || []).map(n => n?.id || n).filter(n => by[n])
      function state(s) { const l = lvl(s.id); if (l >= s.max) return 'has'; if ([].concat(s.needs || []).map(n => n?.id || n).some(n => !lvl(n))) return 'shut'; return safe(() => s.cost(l), 99) <= es ? 'can' : l ? 'has part' : '' }
      const p = by[pickSkill], l = p ? lvl(p.id) : 0, st = p && state(p), c = p && l < p.max ? safe(() => p.cost(l), 0) : 0
      return `<div class="pages wide"><div class="pg"><div class="heads hd">${(meta().branches || []).map(b => `<span style="left:${nx(b.x)}%">${esc(b.name)}</span>`).join('')}</div><div class="tree"><svg preserveAspectRatio="none">${L.flatMap(s => needs(s).map(n => `<line class="${lvl(n) ? 'on' : ''}" x1="${nx(by[n].x)}%" y1="${ny(by[n].y)}%" x2="${nx(s.x)}%" y2="${ny(s.y)}%"/>`)).join('')}</svg>${L.map(s => `<button class="node ${state(s)} ${s.id === pickSkill ? 'sel' : ''}" style="left:${nx(s.x)}%;top:${ny(s.y)}%" data-a="skill:${s.id}" aria-label="${esc(s.name)} ${lvl(s.id)}/${s.max}">${skillIcon(s)}<span class="pips">${Array.from({ length: s.max }, (_, i) => `<b class="${i < lvl(s.id) ? 'on' : ''}"></b>`).join('')}</span></button>`).join('')}</div></div>
<div class="pg"><h2>${T('Jouw kristallen', 'Your gems')}<small class="gems">${ic('gem', 'b')}${es}</small></h2>${p ? `<div class="detail"><span class="big" style="display:grid;place-items:center;transform:scale(1.9)">${skillIcon(p)}</span><h3>${esc(p.name)}</h3><p>${esc(p.desc)}</p><span class="pips in">${Array.from({ length: p.max }, (_, i) => `<b class="${i < l ? 'on' : ''}"></b>`).join('')}</span>${l >= p.max ? `<span class="rarl" style="background:#4d8a3f">${T('Klaar!', 'Done!')}</span>` : st === 'shut' ? `<p>${ic('lock')} ${T('Leer eerst: ', 'Learn first: ')}${needs(p).filter(n => !lvl(n)).map(n => esc(by[n].name)).join(', ')}</p>` : btn('buyskill:' + p.id, `${T('Leer', 'Learn')} ${ic('gem')}${c}`, st === 'can' || c <= es ? 'go big' : 'off')}</div>` : ''}</div></div>` },
    quests() { const q = meta()?.quests || []; return `<div class="pages one"><div class="pg"><h2>${T('Klusjes', 'Chores')}</h2>${q.map(x => `<div class="quest ${x.done ? 'done' : ''}">${ic(x.done ? 'check' : 'quest', 'x')}<div>${esc(x.text)}<div class="track"><b style="width:${H.clamp(x.n / x.goal, 0, 1) * 100}%"></b></div></div><span class="num">${Math.min(x.n, x.goal)}/${x.goal}</span><span class="rew">+${rew(x.reward)}</span></div>`).join('')}<h2>${T('Verzamelingen', 'Collections')}</h2><div class="colls">${(meta()?.sets || []).filter(s => !s.worn).map(s => `<div class="${s.active ? 'on' : ''}"><b class="hd">${esc(s.name)} ${s.have}/${s.need}</b><div class="strip">${s.hats.slice(0, 7).map(h => `<img src="${hatU(h)}" alt="" class="${owned()[h] ? '' : 'no'}">`).join('')}</div>${chips(s.bonus)}</div>`).join('')}</div></div></div>` },
    cups() { let a = safe(() => typeof meta().achievements === 'function' ? meta().achievements() : meta().achievements, []); if (!Array.isArray(a)) a = Object.entries(a || {}).map(([id, v]) => ({ id, ...(typeof v === 'object' ? v : { done: v }) })); const got = x => x.done || x.got || x.have
      return `<div class="pages one"><div class="pg"><h2>${T('Prijzenkast', 'Trophy shelf')}<small>${a.filter(got).length}/${a.length}</small></h2><div class="ach">${a.map(x => `<div class="${got(x) ? 'on' : ''}">${ic('cup', 'x')}<div><b>${esc(x.name || x.id)}</b>${esc(x.desc || x.text || '')}${!got(x) && x.goal > 1 ? ` <b>${Math.min(x.n || 0, x.goal)}/${x.goal}</b>` : ''}</div></div>`).join('')}</div></div></div>` },
    heroes() { const all = [...H.HEROES, ...H.BOSSES], met = h => metHero(h); if (!all.includes(pickHero)) pickHero = all.find(met) || all[0]
      const h = pickHero, i = info(h), m = met(h), nem = (S()?.nemeses || []).filter(n => n.type === h), row = (t, l, c) => l.length ? `<div class="wk" style="justify-content:center"><b>${t}</b>${l.map(x => img(trapU(x), esc(info(x).name))).join('')}</div>` : ''
      return `<div class="pages"><div class="pg"><h2>${T('Wie ken je al?', 'Who have you met?')}<small>${all.filter(met).length}/${all.length}</small></h2><div class="grid">${all.map(x => `<button class="cell ${met(x) ? '' : 'no'} ${x === h ? 'sel' : ''}" data-a="hero:${x}" aria-label="${met(x) ? esc(info(x).name) : '???'}">${met(x) ? img(heroU(x)) : '<span class="hd qm">?</span>'}</button>`).join('')}</div></div><div class="pg"><div class="detail" style="border:0">${m ? `<img class="big por" src="${heroU(h)}" alt="">` : '<span class="big qm hd">?</span>'}<h3>${m ? esc(i.name) : '???'}</h3>${m ? `<p>${esc(i.desc)}</p>${row(T('Werkt goed', 'Works well'), i.weak)}${row(T('Werkt slecht', 'Works badly'), i.strong)}${!i.weak.length && !i.strong.length ? `<p>${T('Alles werkt. Ga je gang.', 'Everything works. Go ahead.')}</p>` : ''}<div class="bag"><div class="f-plate">${ic('skull', 'b')}${S()?.stats?.byHero?.[h] || 0}</div>${['h_' + h, 'h_' + h + '2'].filter(x => H.HATS.includes(x)).map(x => `<div class="f-plate"><img src="${hatU(x)}" alt="" class="${owned()[x] ? '' : 'no'}">${owned()[x] || 0}</div>`).join('')}</div>${nem.length ? `<p>${ic('eye')} ${T('Boos op jou: ', 'Angry at you: ')}${nem.slice(0, 3).map(n => esc(n.name)).join(', ')}</p>` : ''}` : `<p>${T('Deze held was hier nog niet.', 'This hero has not been here yet.')}</p>`}</div></div></div>` }
  }
  const metHero = h => seen.has(h) || !!(S()?.stats?.byHero?.[h] || (S()?.preview || []).some(p => p.type === h) || owned()['h_' + h] || owned()['h_' + h + '2'])
  const rew = r => typeof r === 'number' ? r + ic('gem') : typeof r === 'string' ? esc(r) : r ? Object.entries(r).map(([k, v]) => k === 'gold' ? v + ic('coin') : k === 'essence' ? v + ic('gem') : k === 'hat' ? img(hatU(v)) : `${v}`).join(' ') : ''
  const MI = [[/^bite|flag_(freebite|bitelow)/, 'bite'], [/^spit|flag_spit/, 'spit'], [/^slam|flag_slam/, 'slam'], [/^(goldMul|startGold|interest)|gold/, 'coin'], [/^cdAll/, 'clock'], [/^hearts|heart/, 'heart'], [/^trapSlots/, 'slot'], [/^(luckHat|hatPow)/, 'hat'], [/^combo/, 'combo'], [/^heroSpeed/, 'boot'], [/^(price|refund)/, 'sell'], [/^rareHero/, 'dice'], [/^burnPow/, 'fire'], [/^freezeDur/, 'frost'], [/^slowPow/, 'glue'], [/^chain/, 'tesla'], [/^dmgAll/, 'axe']]
  const modIcon = m => { for (const k of Object.keys(m || {})) { const t = H.TRAPS.find(t => k.includes(t)); if (t) return t; const h = MI.find(x => x[0].test(k)); if (h) return h[1] } }
  const skillIcon = s => s.icon ? anyIcon(s.icon) : modIcon({ ...s.mods, ...s.dyn }) ? anyIcon(modIcon({ ...s.mods, ...s.dyn })) : anyIcon(H.TRAPS.find(t => s.id.includes(t)) || ['bite', 'spit', 'slam', 'heart', 'gold', 'hat'].map(k => s.id.toLowerCase().includes(k) ? k === 'gold' ? 'coin' : k : 0).find(Boolean) || 'skill')
  const NEWS = n => `<div class="win f-wood" style="text-align:center;width:44cqw">${`<h2 class="ol">${T('Nieuwe val!', 'New trap!')}</h2>`}<div class="lesson f-parch" style="flex-direction:column;text-align:center;padding:1.4cqw">${`<img src="${trapU(n.type)}" alt="" style="width:calc(var(--p)*72);height:calc(var(--p)*72)">`}<h2 style="color:#6a2b3c">${esc(info(n.type).name)}</h2><p>${esc(info(n.type).desc)}</p></div><div class="btns">${btn('news', T('Hebben!', 'Gimme!'), 'go big')}</div></div>`

  // ---------- uitleg ----------
  const tutNow = () => { const s = S(), t = s?.tut; if (!t || stack.length || news.length || t.id === 'start') return null
    const at = 'slot:' + t.slot
    if (/^place/.test(t.id)) return sel?.type === 'spikes' ? { k: t.id + 1, t: t.text, at } : { k: t.id, t: T('Pak eerst de prikkers.', 'Grab the spikes first.'), at: 'trap:spikes' }
    if (t.id === 'move') return sel?.from != null ? { k: 'move1', t: T('Nu een ander vak.', 'Now another tile.'), at: 'free' } : ring === t.slot ? { k: 'move2', t: T('Klik op Verplaats.', 'Click Move.'), at: '[data-a="mv"]' } : { k: t.id, t: t.text, at }
    return { k: t.id, t: t.text, at: t.id } }
  // rechthoek in scenepixels van een doel
  const toScene = el => { if (!el) return null; const a = el.getBoundingClientRect(), b = stage.getBoundingClientRect(), k = PX / b.width; return { x: (a.left - b.left) * k, y: (a.top - b.top) * k, w: a.width * k, h: a.height * k } }
  const bestTrap = () => { const s = S(), u = s.unlocked.filter(t => cost(t) <= s.gold), sc = t => groups().reduce((n, p) => n + (info(p.type).weak.includes(t) ? p.n : info(p.type).strong.includes(t) ? -p.n : 0), 0) - .01 * s.traps.filter(q => q?.type === t).length; let b = u[0]; for (const t of u) if (sc(t) > sc(b)) b = t; return b }
  const bestSlot = () => { const s = S(), l = s.route || 0, bad = new Set((s.preview || []).flatMap(p => p.memory || [])); for (const pass of [0, 1]) for (const c of [2, 1, 3, 0, 4]) { const q = l * 5 + c; if (!s.traps[q] && (pass || !bad.has(q))) return q } return s.traps.findIndex((t, i) => !t && slotOpen(i)) }
  const target = at => { if (!at) return null
    if (typeof at === 'object') return at
    if (at === 'free') { const q = bestSlot(); if (q < 0) return null; const p = H.slotPos(q); return { x: p.x - 28, y: p.y - 46, w: 56, h: 54 } }
    if (at.startsWith('slot:')) { const p = H.slotPos(+at.slice(5)); return { x: p.x - 28, y: p.y - 46, w: 56, h: 54 } }
    if (at === 'trap') return toScene(E.bar.querySelector(`[data-trap="${bestTrap()}"]`)); if (at.startsWith('trap:')) return toScene(E.bar.querySelector(`[data-trap="${at.slice(5)}"]`))
    if (at === 'lever') { const l = (S().route + 1) % S().lanesOpen; return { x: 70, y: H.LANES[l] - 36, w: 34, h: 40 } }
    if (at === 'hazard') { const z = S().hazard; if (z?.slot != null) { const p = H.slotPos(z.slot); return { x: p.x - 28, y: p.y - 46, w: 56, h: 54 } } if (z?.x != null) return { x: z.x - 20, y: z.y - 40, w: 40, h: 44 }; return null }
    if (at === 'hero') { let b; for (const h of S().heroes) if (h.state === 'lane' && (!b || h.x > b.x)) b = h; return b ? { x: b.x - 20, y: b.y - 40, w: 40, h: 46 } : null }
    if (at === 'who') return toScene(E.who.firstElementChild); if (at === 'gloop' || at === 'walk') { const g = S().gloop; return { x: g.x - 30, y: g.y - 48, w: 60, h: 52 } }
    return toScene(root.querySelector(at.length < 9 ? `[data-a="${at}"],[data-a^="${at}:"]` : at)) }

  // ---------- opbouw en verversing ----------
  const refresh = () => {
    const s = S(), ph = phase()
    if (ph !== lastPhase) { lastPhase = ph; step = 0; picked = null; sel = null; ring = -1; tipOn = null; idle = 0; cursor = -1; err = null; if (ph === 'reward' || ph === 'over' || ph === 'win') { toasts = []; toastT = 0; E.toast.innerHTML = '' } if (ph === 'title') stack = stack.filter(m => m.id !== 'pause'); syncPause(); if (document.activeElement !== document.body && !stack.length) document.activeElement?.blur?.() }
    const game = s && (ph === 'prep' || ph === 'night'), L = H.lang
    // schermen
    const sk = SCREENS[ph] ? `${ph}|${step}|${L}|${s?.night}|${ph === 'title' ? safe(() => sim().hasSave(), 0) : ''}` : ''
    if (paint(E.screen, sk, () => sk ? SCREENS[ph]() : '')) E.screen.className = 'screen ' + (sk ? 'on ' : '') + (ph === 'title' ? 'title' : 'dark')
    // vensters
    const m = stack.at(-1), nw = !m && news.length && ph === 'prep'
    const mk = m ? `${m.id}|${L}|${JSON.stringify(H.opts)}|${m.id === 'book' ? [bookTab, pickHat, pickSkill, pickHero, meta()?.equipped, meta()?.essence, s?.night].join() + (bookTab === 'quests' ? (meta()?.quests || []).map(q => q.n) : '') : ''}` : nw ? 'news' + news[0].type + L : ''
    const was = E.modals._id
    if (paint(E.modals, mk, () => m ? `<div class="modal" role="dialog" aria-modal="true">${MOD[m.id](m.arg)}</div>` : nw ? `<div class="modal" role="dialog" aria-modal="true">${NEWS(news[0])}</div>` : '')) { const id = m?.id || (nw ? 'news' : ''); if (id && id === was) { const b = E.modals.querySelector('.modal'); b.style.animation = 'none'; b.firstElementChild.style.animation = 'none' } E.modals._id = id; E.hud.inert = E.screen.inert = !!mk }
    css(E.hud, 'display', game ? '' : 'none')
    if (!game) { css(E.tut, 'display', 'none'); E.tut._k = null; paint(E.world, '', () => ''); return }
    // hud
    paint(E.hearts, s.hearts + '/' + s.maxHearts, () => Array.from({ length: Math.max(s.maxHearts, s.hearts) }, (_, i) => ic(i < s.hearts ? 'heart' : 'heart0')).join('')); attr(E.hearts, 'aria-label', `${s.hearts} ${T('harten', 'hearts')}`)
    E.hl.classList.toggle('hp-low', s.hearts === 1)
    const alive = s.heroes.reduce((n, h) => n + (/dying|eaten/.test(h.state) ? 0 : 1), 0), total = s.waveTotal || 1, left = (s.queueLeft || 0) + alive, dn = H.clamp(total - left, 0, total)
    const c = Math.min(4, Math.floor((s.night - 1) / 6)), chief = H.BOSSES[c], isBoss = s.night % 6 === 0
    if (paint(E.hc, `${ph}${s.night}${L}`, () => ph === 'prep' ? `<div class="banner f-wood"><h2 class="ol">${T('Nacht', 'Night')} ${s.night}</h2><small>${CH()[c]}${s.info?.name ? ' · ' + esc(s.info.name) : ''}</small>${s.night > 2 && s.goal ? `<div class="goal">${ic('star', 't')} ${esc(s.goal.text)}</div>` : ''}</div>` : `<div class="wave f-wood"><div class="row"><span class="hd ol">${T('Nacht', 'Night')} ${s.night}</span><div class="track ${isBoss ? 'end' : ''}"><b></b><img src="${gloopU()}" alt="">${isBoss ? ic('skull', 'b') : ''}</div><span class="hd ol" id="wn"></span></div></div>`)) E.wave = null
    if (ph === 'night') { const w = `${dn}/${total}`; if (E.wave !== w) { E.wave = w; const p = dn / total * 100; E.hc.querySelector('.track>b').style.width = p + '%'; E.hc.querySelector('.track>img').style.left = p + '%'; E.hc.querySelector('#wn').textContent = w } }
    const todo = (meta()?.skills || []).some(k => { const l = safe(() => meta().skillLvl(k.id), 0); return l < k.max && safe(() => k.cost(l), 99) <= (meta().essence || 0) && ![].concat(k.needs || []).some(n => !safe(() => meta().skillLvl(n?.id || n), 1)) })
    paint(E.hr, ph + L, () => (ph === 'prep' ? btn('book', ic('book', 'b'), 'sq', T('Boek (B)', 'Book (B)')) + btn('map', ic('map', 'b'), 'sq', T('Kaart (M)', 'Map (M)')) + btn('set', ic('gear', 'b'), 'sq', T('Instellingen', 'Settings')) : `<div class="seg" role="group" aria-label="${T('Tempo', 'Speed')}">${[1, 2, 3].map(n => btn('speed:' + n, n + 'x', '', T('Tempo ', 'Speed ') + n)).join('')}</div>` + btn('pause', ic('pause', 'b'), 'sq', T('Pauze (Esc)', 'Pause (Esc)')))); E.spd = ph === 'night' ? [...E.hr.querySelectorAll('.seg .btn')] : []
    if (ph === 'prep') E.hr.firstElementChild.classList.toggle('dot', todo)
    // balk
    if (paint(E.bar, ph + L + s.unlocked.map(t => t + cost(t)) + (ph === 'night' && lavaOn()), () => ph === 'prep' ? barPrep() : barNight())) { E.pow = ph === 'night' ? Object.fromEntries(['bite', 'spit', 'slam', 'lava'].map(k => [k, E.bar.querySelector('.pow.' + k)]).filter(x => x[1])) : null; E.cnt = E.bar.querySelector('#cnt'); E.trapB = [...E.bar.querySelectorAll('[data-trap]')]; E.startB = E.bar.querySelector('.start'); }
    const ns = nextStep()
    {
      const n = nTraps(); paint(E.cnt, n + '/' + s.trapLimit + L, () => `${ic('lever', 't')} ${T('Vallen', 'Traps')} ${n}/${s.trapLimit}`)
      for (const b of E.trapB) { const t = b.dataset.trap; b.classList.toggle('poor', cost(t) > s.gold || n >= s.trapLimit && !sel); b.classList.toggle('sel', sel?.type === t && sel.from == null); attr(b, 'aria-pressed', sel?.type === t); b.classList.toggle('fresh', freshTraps.has(t)) }
      E.startB?.classList.toggle('glow', ns?.at === 'start')
      for (let i = 0; i < 15; i++) okSlots[i] = slotOpen(i) ? sel && sel.from == null ? can(i, sel.type) : null : 'lane'
    }
    if (ph === 'night') {
      for (const b of E.spd) { const on = b.dataset.a === 'speed:' + H.opts.speed; b.classList.toggle('on', on); attr(b, 'aria-pressed', on) }
      for (const k in E.pow) E.pow[k].classList.toggle('want', !tutNow() && ns?.at === k)
    }
    css(E.who, 'display', ph === 'prep' ? '' : 'none')
    if (ph === 'prep') { if (s.preview !== lastBuilt?.p || lastBuilt.n !== s.preview?.length) lastBuilt = { p: s.preview, n: s.preview?.length, v: (lastBuilt?.v || 0) + 1 }; paint(E.who, `${lastBuilt.v}|${L}|${sel?.type || ''}|${s.unlocked.length}|${s.lanesOpen}`, who) }
    // tip boven de balk
    const tp = !stack.length && !tutNow() ? sel && (ph === 'night' || sel.from != null || drag?.on) ? null : tipOn || (sel ? 'trap:' + sel.type : null) : null, keep = tipOn; tipOn = tp
    if (paint(E.tip, tp ? tp + L + lastBuilt?.v + !!sel : '', tip)) { E.tip.style.display = tp ? '' : 'none'; if (tp) { const r = tp.startsWith('hero') ? null : toScene(E.bar.querySelector(`[data-a="${tp}"]`)); E.tip.className = 'tip f-parch'; if (sel && r) E.tip.style.cssText = 'left:15.6cqw;bottom:auto;top:6.2cqw;width:29.6cqw'; else if (r) { E.tip.style.cssText = `left:${H.clamp((r.x + r.w / 2) / 6.4, 17.5, 82)}cqw` } else E.tip.style.cssText = 'left:58cqw;bottom:auto;top:12cqw' } }
    tipOn = keep
    // hint
    const tut = tutNow(), hint = tut ? null : ns
    paint(E.hint, hint && !(ph === 'night' && !hint.e && s.night > 6 && hint.at !== 'hazard') ? hint.t + (hint.e ? '!' : '') + L : '', () => hint ? `<div class="f-parch">${img(gloopU())}<span class="${hint.e ? 'err' : ''}">${hint.t}</span></div>` : '')
    css(E.hint, 'top', ph === 'prep' ? s.night > 2 && s.goal ? '9.4cqw' : '' : '5.6cqw')
    // baas
    const boss = ph === 'night' && s.heroes.find(h => h.boss && !/dying|eaten/.test(h.state))
    paint(E.boss, boss ? boss.uid + L : '', () => boss ? `<div class="hd ol">${esc(boss.name || info(boss.type).name)}</div><div class="track"><b></b></div>` : ''); if (boss) { const w = Math.ceil(boss.hp / boss.maxHp * 100); if (E.bossW !== w) { E.bossW = w; E.boss.querySelector('b').style.width = Math.max(0, w) + '%' } css(E.hint, 'top', '11cqw') }
    // ring
    const tr = buildRing(); if (ring >= 0 && !tr) ring = -1
    paint(E.world, tr ? `${ring}${tr.type}${tr.lvl}${s.gold >= upCost(ring)}${L}` : '', () => { if (!tr) return ''; const p = H.slotPos(ring), up = upCost(ring), top = p.lane === 0
      const B = (a, cls, x, y, i, n, pr) => `<button class="${cls}" data-a="${a}" style="left:${x}cqw;top:${y}cqw;--fx:${-x}cqw;--fy:${-y}cqw" aria-label="${n}">${ic(i, 'b')}<em>${n} ${pr != null ? `<span class="price">${ic('coin', 't')}${pr}</span>` : ''}</em></button>`
      return `<div class="ring" style="left:${p.x / 6.4}cqw;top:${(p.y - 24) / 6.4}cqw"><div class="lab f-parch" style="bottom:5.6cqw"><span class="hd">${esc(info(tr.type).name)}</span> ${[1, 2, 3].map(i => ic(i <= tr.lvl ? 'star' : 'star0', 't')).join('')}</div>${B('up', 'up ' + (tr.lvl >= 3 || up > s.gold ? 'off' : ''), -9, 1, 'up', tr.lvl >= 3 ? T('Op zijn best', 'Maxed') : T('Beter', 'Upgrade'), tr.lvl >= 3 ? null : up)}${B('mv', '', 0, 6.4, 'move', T('Verplaats', 'Move'))}${B('sell', 'se', 9, 1, 'sell', T('Verkoop', 'Sell'), safe(() => sim().sellValue(ring), 0))}</div>` })
    // uitleg met spot
    const tk = tut ? tut.k + L + tut.t : '', r = tut && target(tut.at)
    css(E.tut, 'display', tut ? '' : 'none')
    if (tut) {
      if (paint(E.tut, tk, () => `<div class="spot"></div><i class="arrow"></i><div class="talk"><img src="${gloopU()}" alt="Gloop"><div class="f-parch">${tut.t}</div></div>${btn('skip', T('Sla uitleg over', 'Skip lessons'), 'skip')}`)) { E.tut._r = '' }
      const rk = r ? [r.x | 0, r.y | 0, r.w | 0, r.h | 0].join() : '-'
      if (E.tut._r !== rk) { E.tut._r = rk; const sp = E.tut.children[0], ar = E.tut.children[1], tl = E.tut.children[2], q = v => v / 6.4 + 'cqw'; sp.className = r ? 'spot' : 'spot none'
        if (r) { sp.style.cssText = `left:${q(r.x - 3)};top:${q(r.y - 3)};width:${q(r.w + 6)};height:${q(r.h + 6)}`; const cx = r.x + r.w / 2; arrow(ar, r); const low = r.y > 190; tl.style.cssText = low ? `left:${q(H.clamp(cx - 150, 110 - (r.y > 190 || r.x > 110 ? 86 : 0), 260))};top:${q(Math.max(60, Math.min(r.y - 125, 190)))}` : `left:${q(H.clamp(cx - 150, 110 - (r.y > 190 || r.x > 110 ? 86 : 0), 260))};top:${q(Math.min(r.y + r.h + 6, 220))}` }
        else { sp.style.cssText = 'left:50%;top:50%;width:0;height:0'; ar.style.display = 'none'; tl.style.cssText = 'left:20cqw;top:20cqw' } }
    } else E.tut._k = null
    // zelfde dansende pijl als hulp bij twijfel
    const lost = !tut && !stack.length && !news.length && ring < 0 && ns && !ns.e && ns.at && (ph === 'prep' ? idle > (s.night < 3 ? 1.5 : 9) || !!sel && s.night < 4 : ns.at === 'hazard'), rr = lost ? target(ns.at) : null, ak = rr ? [rr.x | 0, rr.y | 0].join() : ''
    if (E.arrow._r !== ak) { E.arrow._r = ak; if (rr) arrow(E.arrow, rr); else E.arrow.style.display = 'none' }
  }
  const arrow = (el, r) => { const side = r.w > 200, q = v => v / 6.4 + 'cqw'; el.className = 'arrow'; el.style.cssText = `display:block;background-image:url(${iurl('hand')});left:${q(H.clamp(r.x + r.w / 2, 16, 624))};top:${q(Math.max(36, r.y - 2))}` }

  // elke stap: alleen kleine dingen die echt bewegen
  const RD = {}
  const update = dt => {
    if (!root) return
    const s = S(), ph = phase(); idle += dt
    if (errT > 0 && (errT -= dt) <= 0) { err = null; tick = 0 }
    if (ph !== lastPhase || (tick -= dt) <= 0) { tick = .1; refresh() }
    if (!s) return
    if (Math.round(goldShown) !== s.gold) { const d = s.gold - goldShown; goldShown = Math.abs(d) < 1 ? s.gold : goldShown + d * Math.min(1, dt * 9) + Math.sign(d) * Math.min(Math.abs(d), dt * 6); const v = Math.round(goldShown); if (E.gold._v !== v) { E.gold._v = v; E.gold.textContent = v } }
    if (ph === 'night' && E.pow) for (const k in E.pow) { const hz = k === 'lava' ? s.hazCtl : null, cd = (hz ? hz.ready ? 0 : hz.cd : s.gloop[k + 'Cd']) || 0, mx = (hz ? hz.cdMax : s.gloop[k + 'Max']) || 1, p = cd > 0 ? Math.round((1 - cd / mx) * 50) * 2 : 100, b = E.pow[k]; if (RD[k] !== p || b._f !== p) { if (p === 100 && RD[k] < 100 && RD[k] > 0) sfx('ready'); RD[k] = b._f = p; b.style.setProperty('--k', p); b.classList.toggle('wait', p < 100) } const sc = cd > 1 ? Math.ceil(cd) : ''; if (b._s !== sc) { b._s = sc; b.children[1].textContent = sc } }
    // meldingen, een tegelijk
    if (toastT > 0) { if ((toastT -= dt) <= 0) E.toast.innerHTML = '' } else if (toasts.length && !stack.length) { const t = toasts.shift(); E.toast.innerHTML = `<div class="f-parch">${img(t.icon).replace('<img', '<img style="height:calc(var(--p)*28)"')}<div>${t.html}</div></div>`; toastT = 2.6 }
    if (E.comboOn && !(s.combo?.n > 1 && s.combo.t > 0) && (E.comboT -= dt) <= 0) { E.comboOn = false; E.combo.innerHTML = '' }
  }

  // ---------- muis, aanraking, toetsen ----------
  const slotAt = (x, y) => { for (let l = 0; l < 3; l++) if (y > H.LANES[l] - 48 && y < H.LANES[l] + 10) for (let c = 0; c < 5; c++) if (Math.abs(x - H.COLS[c]) <= 36) return l * 5 + c; return -1 }
  const signAt = (x, y) => { const s = S(); if (!s || s.lanesOpen < 2) return -1; for (let l = 0; l < s.lanesOpen; l++) if (x > 68 && x < 101 && y > H.LANES[l] - 40 && y < H.LANES[l] + 6) return l; return -1 }
  const heroAt = (x, y) => { let b = null, bd = 22; for (const h of S().heroes) { if (/dying|eaten/.test(h.state)) continue; const d = Math.hypot(h.x - x, h.y - 12 - y); if (d < bd) { bd = d; b = h } } return b }
  const onScene = e => e.target === H.view || e.target === root || e.target === stage
  const locate = e => { const b = stage.getBoundingClientRect(); mouse.x = (e.clientX - b.left) / b.width * PX; mouse.y = (e.clientY - b.top) / b.width * PX; mouse.touch = e.pointerType === 'touch' }
  const track = e => { const sc = !stack.length && !news.length && (onScene(e) || drag?.on), s = S(); hoverSign = sc && s && playing() ? signAt(mouse.x, mouse.y) : -1; hover = sc && s && playing() && hoverSign < 0 ? slotAt(mouse.x, mouse.y) : -1; hoverHero = sc && s && phase() === 'night' && !mouse.touch ? heroAt(mouse.x, mouse.y) : null
    const hz = s?.hazard, cur = hover >= 0 && (sel || s.traps[hover]) || hoverSign >= 0 || hoverHero || hz && hazardHit(hz) ? 'pointer' : ''; if (stage._c !== cur) stage.style.cursor = stage._c = cur }
  const hazardHit = hz => { const r = hazardClick(hz) && target('hazard'); return r && mouse.x > r.x && mouse.x < r.x + r.w && mouse.y > r.y && mouse.y < r.y + r.h }
  const walkTo = (x, y) => { const l = H.LANES.findIndex(q => y > q - 50 && y < q + 12); if (x > H.HALL_X && y > 180) sim().goTo(x, 2); else if (l >= 0 && l < S().lanesOpen && x > 68 && x < 490) sim().goTo(x, l) }
  const sceneClick = () => { const s = S(); if (!s || stack.length || news.length) return; idle = 0
    if (hoverSign >= 0) return route(hoverSign)
    if (phase() === 'prep' || phase() === 'night' && sel && !H.paused) { if (hover >= 0) actSlot(hover); else { sel = null; ring = -1 } }
    else if (phase() === 'night' && !H.paused) { if (s.hazard && hazardHit(s.hazard)) return sim().useHazard(); const h = heroAt(mouse.x, mouse.y); if (h) { if (s.gloop.spitCd > 0) { const b = E.pow.spit; b.classList.remove('zap'); void b.offsetWidth; b.classList.add('zap'); sfx('error') } else sim().spit(h.x, h.y - 10) } else if (hover >= 0 && s.traps[hover]) actSlot(hover); else { ring = -1; walkTo(mouse.x, mouse.y) } }
  }
  const wire = () => {
    stage.addEventListener('pointerdown', e => { if (e.button) return; keyUsed = false; idle = 0; locate(e); track(e); noClick = false; const tb = e.target.closest?.('[data-trap]'), s = S(); drag = null; if (!playing() || stack.length || news.length || !s) return
      if (tb && s.unlocked.includes(tb.dataset.trap)) drag = { type: tb.dataset.trap, x: e.clientX, y: e.clientY }; else if (hover >= 0 && s.traps[hover] && !sel) drag = { from: hover, type: s.traps[hover].type, x: e.clientX, y: e.clientY } })
    addEventListener('pointermove', e => { locate(e)
      if (drag && !drag.on && Math.hypot(e.clientX - drag.x, e.clientY - drag.y) > 9) { if (drag.from == null && (cost(drag.type) > S().gold || nTraps() >= S().trapLimit)) { const t = drag.type; drag = null; noClick = true; A.trap(t); return } drag.on = true; sel = drag.from != null ? { from: drag.from, type: drag.type } : { type: drag.type }; ring = -1; sfx('click'); refresh() }
      const el = e.target.closest?.('[data-tip]'), t = e.pointerType === 'touch' ? null : el?.dataset.tip || null; if (t !== tipOn) { tipOn = t; tick = 0 } track(e) })
    addEventListener('pointerup', e => { if (!drag?.on) { drag = null; return } locate(e); track(e); const d = drag; drag = null; noClick = true; setTimeout(() => noClick = false, 60)
      if (hover >= 0 && (d.from != null ? hover !== d.from : !S().traps[hover])) actSlot(hover); else if (hover >= 0 && d.from == null) wrong(T('Hier staat al iets', 'Already taken')); sel = null; tick = 0; if (d.from == null) sel = null })
    addEventListener('pointercancel', () => { if (drag?.on) sel = null; drag = null })
    stage.addEventListener('click', e => { if (noClick) { noClick = false; e.preventDefault(); return } const b = e.target.closest?.('[data-a]'); if (b) { if (b.disabled) return; if (e.detail) b.blur(); doA(b.dataset.a, b); refresh(); return } if (e.target.classList?.contains('modal') && stack.length && stack.at(-1).id !== 'ask') return close(); if (onScene(e)) { locate(e); track(e); sceneClick(); tick = 0; if (S()) refresh() } })
    stage.addEventListener('contextmenu', e => { e.preventDefault(); if (playing() && hover >= 0 && !sel && S().traps[hover]) ring = hover; else sel = null, ring = -1; tick = 0 })
    addEventListener('keydown', key); addEventListener('keyup', keyUp); addEventListener('blur', () => { held.clear(); sim().steer(0) })
    document.addEventListener('visibilitychange', () => { if (document.hidden && phase() === 'night' && !stack.length) open('pause') })
  }
  // lopen: ingedrukt houden met A en D of de pijlen
  const held = new Set(), LEFT = /^(a|arrowleft)$/, RIGHT = /^(d|arrowright)$/
  const steer = () => { let l = 0, r = 0; for (const k of held) { if (LEFT.test(k)) l = 1; if (RIGHT.test(k)) r = 1 } sim().steer(phase() === 'night' && !H.paused ? r - l : 0) }
  const keyUp = e => { if (held.delete(e.key.toLowerCase())) steer() }
  const walkKey = (k, e) => { if (phase() !== 'night' || stack.length) return false; if (LEFT.test(k) || RIGHT.test(k)) { held.add(k); steer() } else if (/^(w|arrowup)$/.test(k)) { if (!e.repeat) sim().ooze(-1) } else if (/^(s|arrowdown)$/.test(k)) { if (!e.repeat) sim().ooze(1) } else return false; e.preventDefault(); return true }
  const key = e => { if (e.ctrlKey || e.metaKey || e.altKey) return; const k = e.key.toLowerCase(), ph = phase(), on = document.activeElement?.closest?.('button'), s = S(); keyUsed = true; idle = 0; tick = 0
    if (k === 'tab') return
    if (walkKey(k, e)) return
    if (k === 'escape') { if (news.length && !stack.length) A.news(); else if (stack.length) close(); else if (sel || ring >= 0) { sel = null; ring = -1 } else if (ph === 'night') open('pause'); else open('settings'); return e.preventDefault() }
    if ((k === ' ' || k === 'enter') && on) return // de knop doet het zelf
    if (stack.length) { if (stack.at(-1).id === 'book' && (k === 'arrowleft' || k === 'arrowright')) { const l = ['hats', 'skills', 'quests', 'cups', 'heroes']; A.tab(l[(l.indexOf(bookTab) + (k === 'arrowright' ? 1 : 4)) % 5]) } return }
    if (news.length && ph === 'prep') { if (k === ' ' || k === 'enter') { A.news(); e.preventDefault() } return }
    if (k === 'b' && ph !== 'night') return open('book'); if (k === 'm') return open('map')
    if (ph === 'title' && (k === 'enter' || k === ' ')) return A.play()
    if (ph === 'reward') { if (step === 1 && '123'.includes(k)) { const id = s.offer?.relics?.[k - 1]; if (id) A.relic(id) } else if (k === ' ' || k === 'enter') { if (step === 0) A.next(); else if (step === 2) A.onward() } return }
    if (ph === 'over' && (k === 'enter' || k === ' ')) return A.retry()
    if (k === 'r' && s?.lanesOpen) return cycle()
    if (ph === 'prep') {
      if (/^\d$/.test(k)) A.trap(H.TRAPS[(+k + 9) % 10])
      else if (k.startsWith('arrow')) { if (on) on.blur(); if (cursor < 0) cursor = bestSlot(); else { let l = Math.floor(cursor / 5), c = cursor % 5; if (k === 'arrowleft') c = (c + 4) % 5; if (k === 'arrowright') c = (c + 1) % 5; if (k === 'arrowup') l = (l + s.lanesOpen - 1) % s.lanesOpen; if (k === 'arrowdown') l = (l + 1) % s.lanesOpen; cursor = l * 5 + c } E.live.textContent = `${T('Gang', 'Lane')} ${Math.floor(cursor / 5) + 1}, ${T('vak', 'tile')} ${cursor % 5 + 1}${s.traps[cursor] ? ', ' + info(s.traps[cursor].type).name : ''}`; e.preventDefault() }
      else if (k === 'enter' && cursor >= 0) { actSlot(cursor); refresh(); if (ring >= 0) E.world.querySelector('button')?.focus() }
      else if (ring >= 0 && k === 'u') A.up(); else if (ring >= 0 && (k === 'x' || k === 'delete')) A.sell()
      else if (k === ' ') { start(); e.preventDefault() }
    } else if (ph === 'night') { if (k === ' ') { power('bite'); e.preventDefault() } else if (k === 'q') power('spit'); else if (k === 'e') power('slam'); else if (k === 'f') power('lava'); else if (/^\d$/.test(k)) A.trap(H.TRAPS[(+k + 9) % 10]); else if (k === 't') A.speed(H.opts.speed % 3 + 1); else if (k === 'p') open('pause') }
  }

  // ---------- tekenen in de scene ----------
  let spr = null
  const sprites = () => {
    const mk = (w, h, f) => { const g = H.mk(w, h); f((x, y, W, h2, c) => { g.fillStyle = c; g.fillRect(x, y, W, h2) }, g); return g.canvas }, o = {}
    const plate = (a, b, c, d) => mk(58, 9, r => { r(1, 0, 56, 9, '#170c20'); r(0, 1, 58, 7, '#170c20'); r(1, 1, 56, 6, b); r(2, 1, 54, 1, a); r(1, 1, 1, 5, a); r(1, 6, 56, 2, c); r(28, 1, 1, 5, c); r(29, 1, 1, 5, a); for (const x of [4, 24, 32, 52]) { r(x, 3, 2, 2, d); r(x, 3, 1, 1, a) } r(12, 4, 5, 1, c); r(40, 3, 4, 1, c) })
    o.tile = plate('#a698b8', '#7b6d92', '#4e4366', '#5d5075'); o.tileH = plate('#fff0c0', '#c5a56c', '#86643f', '#a07c4c')
    const corner = c => mk(60, 50, (r, g) => { for (const [x, y, sx, sy] of [[0, 0, 1, 1], [59, 0, -1, 1], [0, 49, 1, -1], [59, 49, -1, -1]]) { const R = (a, b, w, h) => r(sx > 0 ? x + a : x - a - w + 1, sy > 0 ? y + b : y - b - h + 1, w, h, c); R(0, 0, 9, 2); R(0, 0, 2, 9) } })
    o.ok = corner('#9cf06a'); o.no = corner('#ff5a4c'); o.gold = corner('#ffd257'); o.red = corner('#d83a48')
    o.shadeOk = mk(56, 8, r => { r(0, 0, 56, 8, '#5fbf4a'); r(0, 0, 56, 2, '#b8f78a') }); o.shadeNo = mk(56, 8, r => { r(0, 0, 56, 8, '#a02a3a'); r(0, 0, 56, 2, '#ff7a66') })
    o.eye = artCanvas(ART.eye); o.arrow = mk(8, 9, r => { for (let i = 0; i < 4; i++) { r(i * 2, i, 2, 2, '#ffe277'); r(i * 2, 8 - i - (i === 0 ? 1 : 1), 2, 2, '#ffe277') } }); o.down = mk(9, 6, r => { for (let i = 0; i < 4; i++) { r(i, i, 2, 2, '#ffe277'); r(7 - i, i, 2, 2, '#ffe277') } })
    o.signFill = mk(31, 36, r => { r(4, 2, 25, 13, '#4f9a3c'); for (let i = 0; i < 3; i++) for (let k = 0; k < 4; k++) { r(8 + i * 7 + k, 5 + k, 2, 1, '#e8ffb0'); r(8 + i * 7 + k, 11 - k, 2, 1, '#e8ffb0') } for (let k = 0; k < 12; k++) r(8 + k / 2 | 0, 18 + k, 2, 1, '#c8803c'); r(5, 16, 5, 5, '#e0453f') })
    o.signH = mk(35, 40, r => { for (const [x, y, w, h] of [[0, 0, 35, 1], [0, 39, 35, 1], [0, 0, 1, 40], [34, 0, 1, 40]]) r(x, y, w, h, '#ffe277') })
    o.aim = mk(34, 34, r => { for (const [x, y, w, h] of [[14, 0, 6, 2], [14, 32, 6, 2], [0, 14, 2, 6], [32, 14, 2, 6], [16, 0, 2, 6], [16, 28, 2, 6], [0, 16, 6, 2], [28, 16, 6, 2]]) r(x, y, w, h, '#d5ff8a'); for (const [x, y] of [[4, 4], [28, 4], [4, 28], [28, 28]]) r(x, y, 2, 2, '#8fe06a') })
    return o
  }
  const ghost = { type: '', a: null, b: null }
  const makeGhost = (type, lvl) => { if (ghost.type === type + lvl) return; ghost.type = type + lvl; const a = ghost.ga ||= H.mk(96, 80), b = ghost.gb ||= H.mk(96, 80); for (const g of [a, b]) { g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, 96, 80); g.setTransform(1, 0, 0, 1, 48 - H.COLS[0], 66 - H.LANES[0]) } const n = H.lights.length, tr = { slot: 0, type, lvl, cd: 0, cdMax: 1, fired: -9, spin: 0 }; if (H.trapart?.draw) safe(() => { H.trapart.draw(a, b, tr); H.trapart.drawFront?.(a, b, tr) }); else { a.setTransform(1, 0, 0, 1, 0, 0); a.drawImage(blank(type, TRAPCOL[type]), 36, 42) } H.lights.length = Math.min(n, H.lights.length); ghost.a = a.canvas; ghost.b = b.canvas }
  const drawWorld = (ctx, emi) => {
    const s = S(); if (!s) return; const ph = phase(); if (ph !== 'prep' && ph !== 'night') return; spr ||= sprites()
    const t = H.t, blink = .5 + .5 * Math.sin(t * 5), n = s.lanesOpen || 1
    ctx.globalAlpha = emi.globalAlpha = 1; ctx.globalCompositeOperation = emi.globalCompositeOperation = 'source-over'
    if (s.tut?.id === 'lever' && n > 1) { const l = (s.route + 1) % n; emi.globalAlpha = .35 + .35 * blink; emi.drawImage(spr.signFill, 72, H.LANES[l] - 34) }
    if (hoverSign >= 0 && hoverSign !== s.route) { emi.globalAlpha = .6 + .4 * blink; emi.drawImage(spr.signH, 70, H.LANES[hoverSign] - 36) }
    emi.globalAlpha = 1
    if (ph === 'prep' || sel) {
      const y1 = H.LANES[s.route] - 3, off = Math.floor(t * 26) % 22
      emi.globalAlpha = .75; for (let y = 96 + off; y < y1 - 20; y += 22) emi.drawImage(spr.down, H.SHAFT_X - 4, y)
      emi.globalAlpha = .6; for (let x = 100 + off; x < 484; x += 22) { const c = (x - 94) % 72; if (c > 60 || c < 10 || true) emi.drawImage(spr.arrow, x - 4, y1 + 4 - 2) }
      const act = sel && !stack.length, hv = hover >= 0 ? hover : cursor
      for (let i = 0; i < n * 5; i++) {
        const x = H.COLS[i % 5], y = H.LANES[i / 5 | 0], tr = s.traps[i], ok = okSlots[i] == null, me = sel?.from === i
        if (!tr && (ph === 'prep' || act)) { ctx.globalAlpha = 1; ctx.drawImage(hv === i ? spr.tileH : spr.tile, x - 29, y - 1); emi.globalAlpha = act ? .1 : .2; emi.drawImage(spr.tile, x - 29, y - 1) }
        if (act && (ok || hv === i) && !me) { emi.globalAlpha = hv === i ? 1 : .35 + .3 * blink; emi.drawImage(ok ? spr.shadeOk : spr.shadeNo, x - 28, y); emi.drawImage(ok ? spr.ok : spr.no, x - 30, y - 45) }
        else if (hv === i || ring === i || me) { emi.globalAlpha = .9; emi.drawImage(spr.gold, x - 30, y - 45) }
      }
      ctx.globalAlpha = 1
      // terugkeerders weten deze vakken
      const pv = s.preview || []; let m = 0; for (let k = 0; k < pv.length; k++) if (pv[k].visits > 0 && pv[k].memory) for (const q of pv[k].memory) m |= 1 << q
      for (let i = 0; i < n * 5; i++) if (m >> i & 1) { const x = H.COLS[i % 5], y = H.LANES[i / 5 | 0]; emi.globalAlpha = .5; if (!act) emi.drawImage(spr.red, x - 30, y - 45); emi.fillStyle = '#ff4a4a'; emi.globalAlpha = .8; for (let q = -26 + Math.floor(t * 8) % 6; q < 26; q += 6) emi.fillRect(x + q, y + 9, 3, 1); emi.globalAlpha = .95; const by = y - 44 + Math.round(Math.sin(t * 3 + i) * 1.5); if (Math.floor(t * 2 + i) % 7) emi.drawImage(spr.eye, x - 7, by); else { emi.fillRect(x - 5, by + 5, 10, 1) } }
      emi.globalAlpha = 1
      // spookbeeld
      if (act && (hv >= 0 || drag?.on)) { const lv = sel.from != null ? s.traps[sel.from]?.lvl || 1 : 1; makeGhost(sel.type, lv); const p = hv >= 0 && slotOpen(hv) && !s.traps[hv], x = p ? H.COLS[hv % 5] : Math.round(mouse.x), y = p ? H.LANES[hv / 5 | 0] : Math.round(mouse.y) + 14; if (p || drag?.on) { ctx.globalAlpha = .75; ctx.drawImage(ghost.a, x - 48, y - 66); emi.globalAlpha = .35 + .15 * blink; emi.drawImage(ghost.a, x - 48, y - 66); emi.drawImage(ghost.b, x - 48, y - 66) } }
    }
    if (ph === 'night') {
      if (hover >= 0 && s.traps[hover] && !sel && !hoverHero) { emi.globalAlpha = .6; emi.drawImage(spr.gold, H.COLS[hover % 5] - 30, H.LANES[hover / 5 | 0] - 45) }
      if (hoverHero && !/dying|eaten/.test(hoverHero.state)) { emi.globalAlpha = s.gloop.spitCd > 0 ? .3 : .95; emi.drawImage(spr.aim, Math.round(hoverHero.x) - 17, Math.round(hoverHero.y) - 29) }
      if (s.hazard && hazardClick(s.hazard)) { const r = target('hazard'); if (r) { emi.globalAlpha = .5 + .5 * blink; emi.drawImage(spr.gold, Math.round(r.x + r.w / 2) - 30, Math.round(r.y + r.h / 2) - 25) } }
    }
    ctx.globalAlpha = emi.globalAlpha = 1
  }

  // ---------- begin ----------
  const init = () => {
    root = document.getElementById('ui'); stage = document.getElementById('stage')
    try { const o = JSON.parse(localStorage.getItem('hotf_opts') || 'null'); if (o) { if (o.lang) H.lang = o.lang; delete o.lang; Object.assign(H.opts, o) } } catch (e) {}
    document.documentElement.lang = H.lang; makeFrames(root)
    root.innerHTML = `<div class="hud"><div id="combo" class="ol"></div><div id="hc"></div><div id="hl" class="f-wood"><div class="hearts" role="img"></div><div class="purse ol">${ic('coin', 'b')}<b>0</b></div></div><div id="hr"></div><div id="boss"></div><div id="who"></div><div id="hint" role="status" aria-live="polite"></div><div id="bar"></div><div class="tip" style="display:none"></div><div id="rw"></div><i class="arrow" style="display:none"></i></div><div class="tut" style="display:none"></div><div class="hud"><div id="toast" role="status" aria-live="polite"></div></div><div class="screen"></div><div id="mods"></div><div id="live" aria-live="polite" style="position:absolute;width:1px;height:1px;overflow:hidden;opacity:0"></div>`
    const q = x => root.querySelector(x)
    E = { hud: q('.hud'), combo: q('#combo'), hc: q('#hc'), hl: q('#hl'), hearts: q('.hearts'), gold: q('.purse b'), hr: q('#hr'), boss: q('#boss'), who: q('#who'), hint: q('#hint'), bar: q('#bar'), tip: q('.hud>.tip'), world: q('#rw'), arrow: q('.hud>.arrow'), tut: q('.tut'), toast: q('#toast'), screen: q('.screen'), modals: q('#mods'), live: q('#live') }
    const tn = document.createElement('div'); tn.id = 'turn'; tn.innerHTML = `<img class="ph" src="${iurl('phone')}" alt=""><img src="${gloopU()}" width="104" alt=""><div>${T('Draai je telefoon', 'Turn your phone')}</div><button>${T('Schermvullend spelen', 'Play full screen')}</button><button class="q">${T('Toch zo spelen', 'Play like this anyway')}</button>`
    tn.children[3].onclick = () => { mouse.touch = true; full() }; tn.children[4].onclick = () => tn.classList.add('skip'); document.body.append(tn)
    wire()
    H.on('gold', d => { if (phase() === 'night') night.gold += d.n || 0; const p = E.gold.parentNode; if (!p.classList.contains('pop')) { p.classList.add('pop'); setTimeout(() => p.classList.remove('pop'), 320) } })
    H.on('hatGet', d => { night.hats.push({ id: d.id, fresh: !!d.fresh }); if (d.fresh && phase() === 'night') say(`<div class="hd">${T('Nieuwe hoed!', 'New hat!')}</div><small>${esc(hatInfo(d.id).name)}</small>`, hatU(d.id)) })
    H.on('heroSpawn', d => { if (d.h) seen.add(d.h.type) })
    H.on('unlock', d => { if (d.type && H.TRAPS.includes(d.type)) { news.push(d); freshTraps.add(d.type); tick = 0 } })
    H.on('quest', d => { say(`<div class="hd">${T('Klusje klaar!', 'Chore done!')}</div><small>${esc(d.q?.text || '')}</small>`, iurl('quest')) })
    H.on('achieve', d => say(`<div class="hd">${esc(d.a?.name)}</div><small>${esc(d.a?.desc)}</small>`, iurl('cup')))
    H.on('combo', d => { if (!(d.n > 1)) return; const n = d.n || 1; E.combo.className = 'ol' + (n >= 8 ? ' h2' : n >= 4 ? ' h1' : ''); E.combo.innerHTML = `<div>${n > 1 ? `<div class="n">x${n}</div>` : ''}<div class="w">combo</div></div>`; E.comboOn = true; E.comboT = 1.6 })
    let hp = null; const lose = () => { const s = S(); if (!s || phase() !== 'night') return; const r = toScene(E.hearts); const i = s.hearts; for (const w of ['L', 'R']) { const c = document.createElement('i'); c.className = 'crack' + (w === 'R' ? ' r' : ''); c.style.cssText = `background-image:url(${iurl('crack' + w)});left:${(r.x + i * 17 - 8) / 6.4}cqw;top:${(r.y - 6) / 6.4}cqw`; E.hud.append(c); setTimeout(() => c.remove(), 950) } }
    H.on('heroEscape', () => lose())
    H.on('nightStart', () => { night = { gold: 0, hats: [] } })
    root.style.setProperty('--ready', 1); refresh()
  }
  H.ui = { init, update, drawWorld, open, close, toast: say, refresh: () => { tick = 0; refresh() }, pic: { trap: trapU, hat: hatU, hero: heroU }, get sel() { return sel }, _art: ART }
})()
