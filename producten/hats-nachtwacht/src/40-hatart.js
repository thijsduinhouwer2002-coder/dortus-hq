'use strict'
;(() => {
  // Alle hoeden. Elke hoed is een raster van letters: letter = materiaal (kleine letter: gewoon, HOOFDLETTER: twee tinten donkerder).
  // Schaduw, licht van boven links en omlijning worden een keer uitgerekend en bewaard.
  const R = { // tinten van donker naar licht: koel in de schaduw, warm in het licht
    straw: '6b3f2a a56a2c dba03a f6cd5a fff0a0', red: '561237 8f1c3c cf3040 f25b4a ffa06c', purple: '2a1a4e 452a78 6a42ad 9668d6 cba2f5',
    dusk: '1f1a38 322a55 4a4175 6b619a 9a92c4', steel: '39405f 5e6a8d 8f9fbd c3d1e0 f7fcff', blue: '1c2363 2b3e9c 3b67d2 5a9bef a4dcff',
    green: '123a3c 1b5f45 2f8f4b 63bf55 b5e673', teal: '0f3a56 14637a 1f9797 47c9b4 a4f3d4', white: '737099 a3a3c6 d2d6e8 f3f3f7 ffffff',
    gold: '74331f b0601f e6a02a ffd04c fff6b0', brown: '3c1f2c 63352f 91563a bd8150 e6b87d', fur: '4a2d33 75503f a97f58 d5b183 f6e2b9',
    bone: '7d6a72 af9a8c dccbaa f6ebcd fffdf0', black: '14122a 25223f 3b3a5c 5a5c82 8c93b5', orange: '7a2130 b93d25 ef6c26 ff9c42 ffd28a',
    pink: '6d1f5a a5327c e0559b ff8abb ffc9da', ice: '2c5a9c 4390cf 74c6ee b3ebfb f4ffff', ember: '3a1428 5e1d2b 8a2f2c b5512f e08a48',
    rose: '6e2c3e a44c4c dd8064 ffb48c ffe2c4', mint: '125055 1b8573 35bf90 78ecb4 d3ffe0', night: '15173f 232a68 364699 5872c9 95b4f0'
  }
  const RAMP = {}; for (const k in R) RAMP[k] = R[k].split(' ').map(h => [0, 2, 4].map(i => parseInt(h.substr(i, 2), 16)))
  const hex = h => [1, 3, 5].map(i => parseInt(h.substr(i, 2), 16))
  // vaste kleuren voor elke hoed, '!' = geeft zelf licht
  const FIX = { '*': '#ffffff', '+': '#ffe066', '%': '#241736', '@': '#ff4d6d', '&': '#4de1ff', '$': '#7dffa8', '^': '!#ffd34d', '~': '!#ff8a2b', '=': '!#fff3b8', '?': '!#ff4d2e', '!': '!#8ff4ff', ';': '!#c79bff' }
  const G = (s) => s.split('\n').filter(l => l.trim()).map(l => l.trim().replace(/\|/g, ''))
  const D = {}
  const hat = (id, pal, frames, o = {}) => { D[(H.SECRET_HATS.includes(id) ? '' : 'h_') + id] = { id, pal, frames: (Array.isArray(frames) ? frames : [frames]).map(G), ...o } }

  hat('peasant', { y: 'straw', r: 'red' }, `
    ..........y.....
    .....yyyyyy.....
    ....yyyyyyyyy...
    ....yYyyYyyYy...
    ....rrrrrrrrr...
    .yyyyyyyyyyyyyyy
    yyYyyyYyyyYyyyYy
    .yy.yyy.yyy.yy.y`, { s: 5 })
  hat('peasant2', { y: 'gold', r: 'teal', g: 'red' }, `
    ....$...........
    ...$$$..gg......
    ....$.yggggy....
    ....yyyggyyyy...
    ....yYyyYyyYy...
    ....rrrr@rrrr...
    .yyyyyyyyyyyyyyy
    yyYyyyYyyyYyyyYy
    .yy.yyy.yyy.yy.y`, { s: 6, tw: [[6, 5], [13, 6]] })
  hat('thief', { k: 'dusk', m: 'red', w: 'white', r: 'red' }, `
    ...........kkkk.
    .......kkkkkkkkk
    .....kkkkkkkKkkk
    ....kkkkkkkkKkk.
    ...kkkkkkkkkkKk.
    m.kkkkkkkkkkkkkm
    mmmmmmmmmmmmmmmm
    mmwww%mmwww%mmmm
    .mw*w%mmw*w%mm.m
    .mmmmmmmmmmmm..m
    ..kkkk..kkkkk...`, { s: 7 })
  hat('thief2', { k: 'purple', m: 'gold', w: 'black' }, `
    .............$..
    ............k$k.
    .......kkkkkkkkk
    .....kkkkkkkKkk.
    ....kkkkkkkkKkk.
    ...kkkkkkkkkkKk.
    m.kkkkkk@kkkkkkm
    mmmmmmm@@@mmmmmm
    .mww!mmm@mw!wmm.
    .mm!!mmmmm!!wmm.
    ..mmmmm.mmmmmm..`, { s: 8, tw: [[8, 7], [13, 1]] })
  hat('knight', { s: 'steel', r: 'red', g: 'gold' }, `
    ........rrrrr...
    ......rrrrrrrrr.
    ......rrRrrrRrrr
    .....ssssssrrRrr
    ...sssssssssrrrr
    ..ssssssssssssrr
    ..ssssgsssssss.r
    ..ggggggggggggg.
    ..%%%%g%%%%%sss.
    ..ssssgsssssSss.
    ..sSsSgSsSsssss.
    ...sssgsssssss..`, { s: 8 })
  hat('knight2', { s: 'gold', r: 'blue', g: 'red', w: 'white' }, `
    .......rrrrr....
    .....rrrrrrrrr..
    ....rrrRrrrRrrr.
    ....rrRsssrrRrrr
    .ww..ssssssrrRrr
    wwww.sssssssrrrr
    wwwwsssss@sssrr.
    .wwwggggggggggw.
    ..ww%%g%%%%%sww.
    ..sssgsssssSss..
    ..sSsgsSsSssss..
    ...ssgsssssss...`, { s: 8, tw: [[9, 6], [5, 5]] })
  hat('mage', { b: 'blue', g: 'gold' }, `
    ..........bbb...
    ........bbbbbb..
    .......bbbB..bb.
    .......bbbb..+..
    ......bb+bbb....
    ......b+++bb....
    .....bbb+bbbb...
    ....bbbbbbb+b...
    ....b+bbbbbbbb..
    ....ggggggggggg.
    .bbbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbb
    ..bbbbbbbbbbbb..`, { s: 7 })
  hat('mage2', { b: 'night', g: 'gold', p: 'pink' }, `
    ..........^^^...
    .........^^=^^..
    ........bb^^^...
    ........bbb^....
    .......bbbB.....
    ......bb;bbb....
    ......b;=;bb....
    .....bbb;bbbb...
    ....bbbbbbbb;...
    ....g;gggggggg..
    ...gggg&gggggg..
    .bbbbbbbbbbbbbbb
    ggbbbbbbbbbbbbgg
    ..gggggggggggg..`, { s: 8, tw: [[7, 6], [7, 10]] })
  hat('bard', { r: 'pink', w: 'teal', g: 'gold' }, `
    ...........www..
    .........wwwwww.
    ........wwwWwwww
    ........wwWww.w.
    ....rrrwwWwww...
    ..rrrrrwWww.rr..
    .rrrrrrwWwrrrrr.
    .rrrrrr+Wrrrrrrr
    ..rRrrrRrrrRrrr.
    ...ggggggggggg..`, { s: 6 })
  hat('bard2', { r: 'purple', w: 'pink', g: 'gold', o: 'gold' }, `
    ......wwww......
    ....wwwwwwww....
    ..wwwwWwwwwwww..
    .wwwWw..wwWwwww.
    .wwW.rrrrrrrWwww
    wwW.rrrrrrrrr.ww
    ww.rrrrrrrrrr.ww
    .w.rrrrrrrRrr.w.
    ...g@ggg$gg@g...
    ooorrrrrrrrrrooo
    .ooorrrrrrrrooo.
    ...oooooooooo...`, { s: 7, tw: [[4, 8], [8, 8]] })
  hat('priest', { w: 'white', g: 'gold' }, `
    .......ww.......
    ......wwww......
    .....wwggww.....
    ....wwwggwwww...
    ....wggggggww...
    ...wwggggggwww..
    ...wwwwggwwwWw..
    ...wwwwggwwwWw..
    ...wwwwwwwwwww..
    ...gggggggggggg.
    ...gGgGgGgGgGgg.
    ............gg..`, { s: 8 })
  hat('priest2', { w: 'purple', g: 'gold', v: 'white' }, `
    .......==.......
    ......=^^=......
    .......gg.......
    ......gwwg......
    .....gwggwg.....
    ....gwwggwwg....
    ...gwggggggwg...
    ...gwgg@@ggwg...
    ..gwwwwggwwwwg..
    ..gwwwwggwwwwg..
    ..gwwwwwwwwwwg..
    ..vvvvvvvvvvvvv.
    ..g&gg@gg&gg@gg.`, { s: 9, tw: [[7, 1], [7, 7]] })
  hat('dwarf', { y: 'orange', s: 'steel', b: 'brown' }, `
    .......yyy......
    .....yyyyyyy....
    ...sssyyYyyyy...
    ..s===syYyyyyy..
    ..s=^=syYyyyyyy.
    ..s===syYyyyyyy.
    ...sssyyYyyyyyy.
    ..bbbbbbbbbbbbb.
    yyyyyyyyyyyyyyyy
    .yyYyyyyyyYyyyy.`, { s: 6 })
  hat('dwarf2', { y: 'gold', s: 'steel', b: 'red', w: 'bone', f: 'white' }, `
    ....^^..........
    ....^=^.........
    .....f..^^......
    .....fyy^=^.....
    ....yfyyyfyy....
    ...sssyyYfyyy...
    ..s===syYyyyyy..
    ..s=^=syYyyy&yy.
    ..s===syYyyyyyy.
    ...sssyyYyyyyyy.
    ..bb@bbbb@bbbbb.
    yyyyyyyyyyyyyyyy
    .yyYyyyyyyYyyyy.`, { s: 7, tw: [[12, 7], [4, 10]] })
  hat('ranger', { g: 'green', r: 'red', b: 'brown' }, `
    ............rr..
    ...........rrr..
    ......gg..rrRr..
    .....ggggrrRr...
    ....gggGgrRrr...
    ...gggggGrrgg...
    ..ggggggGgggggg.
    ..bbbbbbbbbbbbb.
    gggggggggggggggg
    ..GgggggggggGg..`, { s: 5 })
  hat('ranger2', { g: 'teal', r: 'gold', b: 'gold', w: 'white', l: 'green' }, `
    ....w.......w...
    ..w.w.w...w.w.w.
    ..wwwww...wwwww.
    ....ww.....ww.r.
    ....wwggg.ww.rrr
    .....ggggwwrrRr.
    ....gggGggrrRr..
    ..lgggggGgrRrgg.
    .lllggggGgggggg.
    ..lbbbb$bbbbbbb.
    gggggggggggggggg
    ..GgggggggggGg..`, { s: 6, tw: [[7, 9], [14, 4]] })
  hat('barbarian', { s: 'steel', h: 'bone', f: 'fur', b: 'brown' }, `
    h..............h
    hh............hh
    hh.....ss.....hh
    hhh..ssssss..hhh
    .hhhssssbsssshh.
    ..hhsSssbssSshh.
    ...sssssbsssss..
    ..ffffffffffffff
    .fFffFfffFffFff.
    ..ff.fff.ff.fff.`, { s: 6, w: 1 })
  hat('barbarian2', { s: 'gold', h: 'red', f: 'white', b: 'bone', k: 'black' }, `
    h................h
    hh..............hh
    hhh...bbbbb....hhh
    hhh..bbbbbbb...hhh
    .hhh.b%%b%%b..hhh.
    .hhhhb%%b%%b.hhhh.
    ..hhhsbbbbbssshh..
    ....sssb%bsssss...
    ...ssss@sss@ssss..
    ..ffffffffffffffff
    .fFffFfffFffFfFff.
    ..ff.fff.ff.fff.f.`, { s: 7, tw: [[11, 8], [4, 7]] })
  hat('ghost', { w: 'white', g: 'gold' }, `
    ....g..g..g.....
    ....gg.gg.gg....
    ....ggg@gggg....
    ....ggggggggw...
    ..wwwwwwwwwwww..
    .wwww%%www%%www.
    .wwww%%www%%www.
    .wwwwwwwwwwwwWww
    wwWwwwwWwwwwWwww
    ww.wwww.wwww.www`, { s: 6 })
  hat('ghost2', { w: 'mint', g: 'purple' }, `
    .......!!.......
    ...!..!==!..!...
    ...g..g!!g..g...
    ...gg.gggg.gg...
    ...ggg&ggg&gg...
    ...gggggggggw...
    ..wwwwwwwwwwww..
    .www!!wwww!!www.
    .www!%wwww!%www.
    .wwwwwwwwwwwwWww
    wwWwwwwWwwwwWwww
    ww.wwww.wwww.www`, { s: 8, tw: [[7, 1], [10, 4]] })
  hat('pirate', { k: 'black', g: 'gold', w: 'bone' }, `
    .......kkkk.....
    ..g..kkkkkkkk..g
    .gkgkkwwwwwkkkgk
    .gkkkwwwwwwwkkkk
    ggkkkw%%w%%wkkkg
    .gkkkkwwwwwkkkgg
    .ggkkkkw%wkkkgg.
    ..gggkkkkkkggg..
    ....ggggggggg...`, { s: 5 })
  hat('pirate2', { k: 'red', g: 'gold', w: 'bone', p: 'green', y: 'gold' }, `
    ............pp..
    ...........p%ppy
    ...........ppppy
    .......kkkk.ppp.
    ..g..kkkkkkkppPp
    .gkgkkwwwwwkypyk
    .gkkkwwwwwwwkkkk
    ggkkkw@@w%%wkkkg
    .gkkkkwwwwwkkkgg
    .ggkkkkw%wkkkgg.
    ..gggkkkkkkggg..
    ....ggggggggg...`, { s: 6, tw: [[6, 7], [2, 6]] })
  const flask = b => `
    .......bbb......
    .......www......
    .......w.w......
    ......w${b[0]}..w.....
    .....w..${b[1]}.*w....
    ....w$$$$$$$w...
    ....wm$${b[2]}$$mw...
    .....wmmmmmw....
    ...llllllllllll.
    ..lgggllgggllll.
    ..g&&&gg&&&glll.
    ..lgggllgggllll.
    ..LlllllllllllL.`
  hat('alchemist', { b: 'brown', w: 'white', m: 'mint', l: 'brown', g: 'gold' }, [flask('.$='), flask('$.$'), flask('..=')], { s: 10, fps: 4 })
  const flask2 = b => `
    ......bbbb......
    ......wwww......
    ......w.${b[0]}w......
    .....ww..ww.....
    ....w..${b[1]}..*w....
    ...w;;;;;;;;w...
    ...w;*;;${b[2]};;;w...
    ...wmmmmmmmmw...
    ....wmmmmmmw....
    ..lllllllllllll.
    .lggggllggggllll
    .lg@@gggg@@gllll
    .lggggllggggllL.
    ..ggggggggggggg.`
  hat('alchemist2', { b: 'gold', w: 'white', m: 'pink', l: 'green', g: 'gold' }, [flask2(';.='), flask2('.;;'), flask2('..=')], { s: 10, fps: 4, tw: [[3, 11], [9, 11]] })
  const band = (a, b, c) => `
    .....kkkkkk.....
    ...kkkkkkkkkk...
    ..kkkkkkkkkkkk..
    .rrwwwwwwwwwrr${a}
    .rrww%w%w%wwrr${b}
    .rrwwwwwwwwwrr${c}
    .kkkkkkkkkkkkk..
    .kkKkkkkkkkKkk..
    ..kkkkkkkkkkk...`
  hat('ninja', { r: 'red', w: 'steel', k: 'dusk' }, [band('..r', '.rr', 'rr.'), band('r..', 'rrr', '..r')], { s: 7, fps: 5 })
  const band2 = (a, b, c) => `
    .g............g....
    .gg..........gg....
    .ggg........ggg....
    ..gggg.@@.gggg.....
    ....ggg@@ggg.......
    ...kkkkggkkkkk.....
    ..kkkkkggkkkkkk${a}
    .kkkkkkggkkkkkk${b}
    .ggggggggggggggg${c}
    .rrrrrrrrrrrrrrr...
    rrRrrRrrRrrRrrRrr..`
  hat('ninja2', { r: 'purple', k: 'dusk', g: 'gold' }, [band2('..rr', '.rrr', 'rr.'), band2('.rr.', 'rrrr', '..r')], { s: 7, fps: 5, tw: [[1, 1], [14, 1]] })
  hat('tourist', { k: 'black', s: 'steel', w: 'white', r: 'red', b: 'blue' }, `
    .....kkk...==...
    ...ssssssssssss.
    ...kkkkkkkkkkkk.
    ...kkkwwwwkkk@k.
    ...kkww&&wwkkkk.
    ...kkw&*&&wkkkk.
    ...kkww&&wwkkkk.
    ...kkkwwwwkkkkk.
    ....rrrrrrrrrr..
    ...rrrrrwwrrrrr.
    ..rrrrrrwwrrrrr.
    bbbbbbbbbbbbbbb.
    .bbbbbbbbb......`, { s: 10, x: 1 })
  hat('tourist2', { k: 'gold', s: 'white', w: 'white', p: 'teal', r: 'pink', b: 'orange' }, `
    .....kkk...==...
    ...ssssssssssss.
    ...kkkkkkkkkkkk.
    ...kkkwwwwkkk$k.
    ...kkww;;wwkkkk.
    ...kkw;*;;wkkkk.
    ...kkww;;wwkkkk.
    ...kkkwwwwkkkkk.
    ....pppppppp.rr.
    ...ppppwwppprrrr
    ..pppppwwpppr+rr
    bbbbbbbbbbbbrrrr
    .bbbbbbbbb...rr.`, { s: 10, x: 1, tw: [[7, 5], [13, 10]] })
  // bazen
  hat('kingpip', { g: 'gold', r: 'red', f: 'white' }, `
    ........gg........
    .......g**g.......
    .@......gg......@.
    ggg....rggr....ggg
    .gg..rrrggrrr..gg.
    .ggrrrrrggrrrrrgg.
    .gggrrrrggrrrRggg.
    .ggggrrgggggrgggg.
    .gg@gggg&&gggg@gg.
    .gGggggg&&ggggGgg.
    .ffffffffffffffff.
    .ff%fff%fff%fff%f.`, { s: 8, tw: [[8, 1], [8, 8]] })
  hat('frostqueen', { i: 'ice', s: 'steel', w: 'white' }, `
    ........i.........
    ........ii........
    .......iii........
    ....i..iiii..i....
    ....ii.i!!i.ii....
    .i..iiii!!iiii..i.
    .ii.iiiiiiiiii.ii.
    .iiiiisiiisiiiiii.
    ..iiss!sss!ssiii..
    ..ssssssssssssss..
    ...ss..sss..sss...`, { s: 5, tw: [[8, 1], [4, 4], [13, 4]] })
  const fire = r => r + `
    kk...kk~~~~kk...kk
    kk..kkkkrrkkkk..kk
    kkkkkkkkrrkkkkkkkk
    .kkkkkkkrrkkkkkkk.
    ...kkkkkrrkkkkk...
    ...k===krrk===k...
    ...kk==krrk==kk...
    ...kkkkkrrkkkkk...
    ...kr~r~rr~r~rk...
    ....KkkkrrkkkK....`
  hat('baronember', { k: 'black', r: 'ember' }, [fire(`
    ........?.........
    ....?..??..?......
    ...??.?~~?.??.....
    ...?~?~~^~?~?.?...
    ....?~^^=^~~~??...
    ....~^^===^^~~....`), fire(`
    .........?........
    ......?.??...?....
    .....??~?~?.??....
    ...?.?~~^~~?~?....
    ...??~^=^^~~~?....
    ....~^^===^^~~....`), fire(`
    .......?..........
    ...?...??..?......
    ...??.?~~??.?.....
    ....?~~^~~~??..?..
    ...?~^^=^~~~~??...
    ....~^^===^^~~....`)], { s: 8, fps: 8 })
  hat('archmage', { p: 'purple', g: 'gold', n: 'night' }, `
    ..............pp....
    ...........pppppp...
    .........pppppP.pp..
    ........pppppP...^..
    ........ppppp...^=^.
    .......pp;pppp...^..
    .......p;=;ppp......
    ......ppp;ppppp.....
    ......pppppppPp.....
    .....pp++ppppppp....
    .....p++ppp;pppp....
    ....pp++pppppppPp...
    ....ppp++ppppppppp..
    ....ggggg&&gggggggg.
    ...gGgGgg&&gGgGgGgg.
    .pppppppppppppppppp.
    pppppppppppppppppppp
    ppPppppppppppppPpppp
    ..gggggggggggggggg..`, { s: 11, tw: [[9, 13], [17, 4]] })
  hat('hatmaker', { t: 'teal', r: 'red', w: 'white', y: 'straw', b: 'blue', p: 'pink', g: 'gold', k: 'black' }, `
    .....y....b.......
    ....yyy..bbb.g.g..
    ...yyyyybbbbbggg..
    ..tttttttttttttt..
    ..ttttttttttttTt..
    ...tttttttttttt...
    ...tttttttttTtt...
    ...ttttttttwwtt...
    ...ttttttttwwwt...
    ...rrrrrrrw%w%w...
    ...rrppprrwwwww...
    ...rppppprr%ww....
    ..trrrrrrrrrrrrt..
    tttttttttttttttttt
    .tttTtttttttttTtt.`, { s: 11, tw: [[14, 1]] })
  // geheim
  hat('party', { p: 'pink', w: 'white', y: 'gold', b: 'teal' }, `
    ....b..yy..y....
    ...y..yyyy..b...
    .....yyyyyy.....
    ......yyyy......
    ......pppp......
    ......pwww......
    .....wwwwpp.....
    .....wwpppp.....
    ....ppppppww....
    ....pppwwwww....
    ...pwwwwwwwpp...
    ...wwwwwppppp...
    ..wwpppppppppp..
    ..yyyyyyyyyyyy..`, { s: 9 })
  hat('sombrero', { y: 'straw', r: 'red', g: 'green', b: 'teal' }, `
    ........yyyyy.........
    .......yyyyyyy........
    ......yyyyyyyyy.......
    ......yyyyyyyyy.......
    y.....rgrgrgrgr......y
    yy...yrrrrrrrrry....yy
    .yyyyyyyyyyyyyyyyyyyy.
    .rryybbyyrryybbyyrryy.
    ..yrryybbyyrryybbyyr..
    ....yyyyyyyyyyyyyy....`, { s: 6 })
  hat('chef', { w: 'white', r: 'red' }, `
    .....www..www...
    ...wwwwwwwwwwww.
    .wwwwwwwWwwwwwww
    wwwwwWwwwwwWwwww
    wwwwwwwwwwwwwwww
    .wwwwwwwWwwwwww.
    ...wwWwwwwWwww..
    ....wWwwwwWww...
    ....wwwWwwwww...
    ...wwwwwwwwwww..
    ...wwwwwwwwwww..
    ...WwwwwwwwwwW..`, { s: 8 })
  const prop = r => r + `
    .......kk.......
    .....rryybb.....
    ...rrrryybbbb...
    ..rrrryyyybbbb..
    ..rrrryyyybbbbb.
    ..rrrryyyybbbbb.
    .ggggggggggggggg
    gggggg..........`
  hat('propeller', { r: 'red', y: 'gold', b: 'blue', g: 'green', k: 'black', s: 'orange', t: 'orange' }, [
    prop(`sssss..ss..ttttt\n.ssssssssttttt..`), prop(`...sss.ss.ttt...\n....ssssstttt...`), prop(`.......ss.......\n......ssst......`), prop(`...ttt.ss.sss...\n....ttttssss....`)], { s: 7, fps: 14 })
  hat('cone', { o: 'orange', w: 'white' }, `
    .......oo.......
    ......oooo......
    ......oooo......
    .....wwwwww.....
    .....wwwwww.....
    .....oooooo.....
    ....oooooooo....
    ....wwwwwwww....
    ...wwwwwwwwww...
    ...oooooooooo...
    ..oooooooooooo..
    oooooooooooooooo
    ooOooooooooooOoo`, { s: 9 })
  hat('halo', { g: 'gold' }, `
    ....=^^^^^^=....
    ..=^^......^^^..
    .=^..........^^.
    .^^..........^^.
    ..^^^......^^^..
    ....^^^^^^^^....
    ................
    ................
    ................`, { s: 8, tw: [[2, 1]] })
  hat('moonhat', { n: 'night', g: 'gold' }, `
    .....=^^........
    ...=^^..........
    ..=^^......^....
    ..=^^.....^=^...
    .=^^^......^....
    .=^^^^..........
    ..^^^^^....^^...
    ..=^^^^^^^^^^^..
    ....^^^^^^^^^...
    ...nnnnnnnnnnn..
    ..nn;nnnn;nnnnn.
    ..nnnnnn;nnn;nn.
    ..gggggggggggggg`, { s: 9, tw: [[3, 1]] })

  // ---- raster naar pixels ----
  const cache = {}, clear = [0, 0, 0, 0]
  const bakeFrame = (d, rows) => {
    const w0 = Math.max(...rows.map(r => r.length)), h0 = rows.length, w = w0 + 2, h = h0 + 1
    const px = new Array(w * h).fill(null), gl = new Array(w * h).fill(false)
    const at = (x, y) => { const c = rows[y]?.[x]; return !c || c === '.' ? '' : c }
    const low = c => c.toLowerCase()
    for (let y = 0; y < h0; y++) for (let x = 0; x < w0; x++) {
      const c = at(x, y); if (!c) continue
      const i = (y + 1) * w + x + 1, m = low(c), p = d.pal[m]
      if (FIX[c] && !p) { const f = FIX[c], g = f[0] === '!'; px[i] = hex(g ? f.slice(1) : f); gl[i] = g; continue }
      const ramp = RAMP[p]; if (!ramp) { console.error('hoed ' + d.id + ': onbekend teken ' + c); continue }
      let a = x, b = x; while (at(a - 1, y)) a--; while (at(b + 1, y)) b++
      while (low(at(a, y)) !== m) a++; while (low(at(b, y)) !== m) b--
      const n = b - a, u = n ? (x - a) / n : .4
      let t = n < 2 ? 2.7 : 3 - 2.1 * u * u + (u > .1 && u < .42 ? .7 : 0) - (u < .08 ? .2 : 0)
      const up = at(x, y - 1), dn = at(x, y + 1)
      if (!up) t += .8; else if (low(up) !== m && !FIX[up]) t -= .9
      if (!dn) t -= .8
      if (c !== m) t -= 1.7
      px[i] = ramp[Math.max(0, Math.min(4, Math.round(t)))]
    }
    // gekleurde omlijning: donkere versie van de buurkleur
    const out = px.slice()
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const i = y * w + x; if (px[i]) continue
      let r = 0, g = 0, b = 0, n = 0
      for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const X = x + dx, Y = y + dy; if (X < 0 || Y < 0 || X >= w || Y >= h) continue; const j = Y * w + X; if (px[j] && !gl[j]) { r += px[j][0]; g += px[j][1]; b += px[j][2]; n++ } }
      if (n) out[i] = [r / n * .2 + 20, g / n * .16 + 10, b / n * .24 + 32]
    }
    return { w, h, px: out, gl, ax: Math.floor(w / 2) + (d.x || 0) }
  }
  const scale2 = a => { // houdt pixelranden netjes bij draaien
    const { w, h, px } = a, W = w * 2, o = new Array(W * h * 2)
    const P = (x, y) => x < 0 || y < 0 || x >= w || y >= h ? null : px[y * w + x]
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const p = P(x, y), u = P(x, y - 1), r = P(x + 1, y), l = P(x - 1, y), b = P(x, y + 1), i = y * 2 * W + x * 2
      o[i] = l === u && l !== b && u !== r ? u : p; o[i + 1] = u === r && u !== l && r !== b ? r : p
      o[i + W] = b === l && b !== r && l !== u ? l : p; o[i + W + 1] = r === b && r !== u && b !== l ? b : p
    }
    return { w: W, h: h * 2, px: o }
  }
  const paint = (w, h, get) => { const g = H.mk(w, h), im = g.createImageData(w, h); let any = false; for (let i = 0; i < w * h; i++) { const c = get(i); if (c) { im.data.set([c[0], c[1], c[2], 255], i * 4); any = true } } g.putImageData(im, 0, 0); return any ? g.canvas : null }
  const get = id => {
    let e = cache[id]; if (e) return e
    const d = D[id] || D.h_peasant
    e = cache[id] = { d, fr: d.frames.map(r => { const f = bakeFrame(d, r); f.rot = {}; return f }) }
    e.w = e.fr[0].w; e.h = e.fr[0].h; e.sit = d.s || 6
    return e
  }
  const STEP = Math.PI / 32
  const view = (f, q, flip) => {
    const k = q * 2 + (flip ? 1 : 0); let v = f.rot[k]; if (v) return v
    if (!q) {
      const src = i => flip ? (i - i % f.w) + f.w - 1 - i % f.w : i
      v = { c: paint(f.w, f.h, i => f.px[src(i)]), e: paint(f.w, f.h, i => f.gl[src(i)] ? f.px[src(i)] : null), ox: flip ? f.w - f.ax : f.ax, oy: f.h }
    } else {
      if (!f.big) { f.big = scale2(scale2(f)); const b = scale2(scale2({ w: f.w, h: f.h, px: f.px.map((p, i) => f.gl[i] ? p : null) })); f.bigE = b }
      const R = Math.ceil(Math.hypot(f.w, f.h)) + 1, n = R * 2, a = q * STEP, co = Math.cos(a), si = Math.sin(a), ax = flip ? f.w - f.ax : f.ax
      const samp = B => i => {
        const dx = i % n + .5 - R, dy = Math.floor(i / n) + .5 - R
        let x = dx * co + dy * si + ax; const y = -dx * si + dy * co + f.h
        if (flip) x = f.w - x
        const X = Math.floor(x * 4), Y = Math.floor(y * 4)
        return X < 0 || Y < 0 || X >= B.w || Y >= B.h ? null : B.px[Y * B.w + X]
      }
      v = { c: paint(n, n, samp(f.big)), e: f.gl.includes(true) ? paint(n, n, samp(f.bigE)) : null, ox: R, oy: R }
    }
    return f.rot[k] = v
  }
  const draw = (ctx, id, x, y, o = {}) => {
    const e = get(id), d = e.d, n = e.fr.length
    const f = e.fr[n > 1 ? Math.floor(H.t * (d.fps || 6) + (x & 7)) % n : 0]
    let q = Math.round((o.rot || 0) / STEP) % 64; if (q > 32) q -= 64; if (q < -31) q += 64
    const v = view(f, q, !!o.flip)
    x = Math.round(x); y = Math.round(y)
    if (v.c) ctx.drawImage(v.c, x - v.ox, y - v.oy)
    const emi = o.emi; if (!emi) return
    if (v.c) { emi.globalCompositeOperation = 'destination-out'; emi.drawImage(v.c, x - v.ox, y - v.oy); emi.globalCompositeOperation = 'source-over' } // gloed van wat erachter staat afdekken
    if (v.e) { emi.globalAlpha = .75; emi.drawImage(v.e, x - v.ox, y - v.oy); emi.globalAlpha = 1 }
    if (d.tw && !q) { // af en toe een fonkeling op goud en edelstenen
      const s = H.t * .7 + H.hash(id.length * 7 + d.s + (x >> 5)), k = s % 1, p = d.tw[Math.floor(s) % d.tw.length]
      if (k < .22) {
        const X = x - v.ox + (o.flip ? f.w - 2 - p[0] : p[0] + 1), Y = y - v.oy + p[1] + 1, l = k > .06 && k < .16 ? 2 : 1
        for (const g of [ctx, emi]) { g.fillStyle = '#fff6d0'; g.fillRect(X - l, Y, l * 2 + 1, 1); g.fillRect(X, Y - l, 1, l * 2 + 1) }
      }
    }
  }
  const icons = {}
  const icon = id => {
    if (icons[id]) return icons[id]
    const e = get(id), f = e.fr[0], v = view(f, 0, false), g = H.mk(24, 24)
    let a = f.w, b = 0, t = f.h, u = 0; f.px.forEach((p, i) => { if (p) { const x = i % f.w, y = (i - x) / f.w; a = Math.min(a, x); b = Math.max(b, x); t = Math.min(t, y); u = Math.max(u, y) } })
    g.drawImage(v.c, Math.round(12 - (a + b + 1) / 2), Math.round(12 - (t + u + 1) / 2)); return icons[id] = g.canvas
  }
  H.hatart = {
    init() { for (const id of H.HATS) { const e = get(id); for (const f of e.fr) view(f, 0, false) } },
    draw, icon,
    size: id => { const e = get(id); return { w: e.w, h: e.h, sit: e.sit } } // sit = hoeveel hoger de volgende hoed in de toren rust
  }
})()
