// Alles wat Gloop kan opslokken, en de dieren. Elk ding heeft een tekening van hooguit 18 pixels, die ook in zijn buik past.
D.T.planken = () => doe(34, 26, p => { [[2, 3], [4, 11], [1, 19]].forEach(([x, y], i) => { p.rect(x, y, 29, 5, '#a86f4a').rect(x, y, 29, 1, '#e0ac74').rect(x, y + 4, 29, 1, '#6b4038').rect(x + 2, y + 2, 1, 1, '#4b4f68').rect(x + 26, y + 2, 1, 1, '#4b4f68'); void i; }); });
// hek van opzij gezien, poortje en een nachthok voor de kippen
D.T.hekzij = () => doe(8, 22, p => p.rect(3, 0, 3, 21, '#9a6648').rect(3, 0, 1, 21, '#d9a470').rect(5, 0, 1, 21, '#7d4c40').rect(2, 3, 5, 14, '#b67e54').rect(2, 3, 1, 14, '#e8b87e').rect(6, 3, 1, 14, '#7d4c40').rect(2, 2, 5, 1, '#f3cc92'), false);
D.T.hekpaal = () => doe(9, 20, p => p.rect(2, 2, 5, 16, '#b67e54').rect(2, 2, 1, 16, '#e8b87e').rect(6, 2, 1, 16, '#7d4c40').rect(2, 1, 5, 2, '#f3cc92'));
D.T.poort = () => doe(26, 20, p => { p.rect(1, 5, 24, 3, '#c98f5a').rect(1, 5, 24, 1, '#f0cb92').rect(1, 13, 24, 3, '#a86f4a').rect(1, 13, 24, 1, '#dba66c'); for (let x = 2; x < 24; x += 5) p.rect(x, 3, 3, 14, '#c08a58').rect(x, 3, 1, 14, '#f3cc92'); p.rect(20, 9, 3, 2, '#4b4f68'); });
D.T.kippenhok = () => doe(46, 46, p => { p.rect(6, 36, 3, 8, '#6b4038').rect(37, 36, 3, 8, '#6b4038').rect(5, 18, 36, 20, '#b67e54'); for (let y = 21; y < 38; y += 4) p.rect(5, y, 36, 1, '#8f5a42'); p.rect(5, 18, 2, 20, '#dba66c').rect(39, 18, 2, 20, '#7d4c40'); for (let y = 0; y < 18; y++) { const b = 17 + y * .3; for (let x = -Math.round(b); x <= b; x++) p.set(23 + x, 2 + y, y % 5 === 4 ? '#7c2f3d' : y < 1 ? '#e58a5e' : (x + (y / 5 | 0) * 4 + 60) % 8 === 0 ? '#8c3844' : '#a8434a'); } p.rect(12, 24, 10, 13, '#2a1a30').rect(11, 23, 12, 1, '#f3cc92').rect(28, 25, 8, 7, '#76b4c4').rect(28, 25, 8, 1, '#4d7c98').rect(31, 25, 1, 7, '#7a4a3c'); for (let i = 0; i < 8; i++) p.rect(10 - (i >> 1), 36 + i, 12, 1, i % 2 ? '#8f5a42' : '#dba66c'); });
D.SPUL = (() => {
  const pal = { h: '#ffe9bd', t: '#9c6b4a', q: '#4f3036', a: '#c8505c', A: '#e88088', e: '#8e3450', E: '#eadcb8', k: '#3b2a3e', w: '#fffaf0', b: '#8f5a34', B: '#c88a52', l: '#f0c890', r: '#d8405c', R: '#ff8a9c', p: '#e0509c', P: '#ff9ac4', d: '#8a2a6c', y: '#f0b23c', Y: '#ffe07a', o: '#d9742c', g: '#4f9a50', G: '#94d066', s: '#7e869b', S: '#c9d0cc', D: '#4b4f68', v: '#2a6350', c: '#ffd772' };
  const maak = (t, extra) => doe(Math.max(...t.map(r => r.length)) + 2, t.length + 2, p => p.tekst(1, 1, t, extra ? { ...pal, ...extra } : pal));
  return {
    lantaarn: { naam: 'Lantaarn', een: 'de lantaarn', groot: 1, c: maak(['...DD...', '..DssD..', '.DDDDDD.', '.DcwwcD.', '.DcwccD.', '.DccccD.', '.DDDDDD.', '...Ds...', '...Ds...', '...Ds...', '...Ds...', '..DDss..']) },
    plank: { naam: 'Plank', een: 'een plank', c: maak(['hhhhhhhhhhhhhhl', 'lDllllBBBlllDlB', 'lllBBllllllllBB', 'llllllllBBBlllB', 'lDlllllllllllDB', 'BBBBBBBBBBBBBBb', 'bbbbbbbbbbbbbbb']) },
    plakplank: { naam: 'Plakplank', een: 'een plakplank', c: maak(['....PPPP.......', 'hhhPppppPhhhPPl', 'lDPpwppppplPppd', 'lllppppppplpppB', 'llldpppppdllpdB', 'lDllddpddlllpDB', 'BBBBBBpBBBBBdBb', 'bbbbbbpbbbbbbbb', '......d........']) },
    stok: { naam: 'Stok', een: 'een stok', c: maak(['...........qq.', '....GG....qq..', '...Ggv...bq...', '....v.q.bq....', '.....qtbq..q..', '......tbqbq...', '.....tbq......', '....tbq.......', '..qtbq........', '.tbqq.........', 'tbq...........', 'bq............']) },
    steen: { naam: 'Steen', een: 'een steen', c: maak(['...SSSs...', '.SSSssss..', 'SSsssssss.', 'SssssssssD', 'sssssssDDD', '.DDDDDDD..']) },
    bloem: { naam: 'Bloem', een: 'een bloem', c: maak(['..R.R...', '.RrRrR..', '..RYYr..', '.RrYrR..', '..r.r...', '...g..G.', '.G.g.Gg.', '.gGgGg..', '...g....']) },
    ei: { naam: 'Ei', een: 'een ei', c: maak(['..ww..', '.wwwl.', 'wwwwwl', 'wwwwll', 'wwwlll', '.llll.']) },
    honing: { naam: 'Honing', een: 'een pot honing', c: maak(['.bBBBBb.', '..llll..', '.yYYYyo.', 'yYYyyyoo', 'yYyyyyoo', 'yyyyyooo', '.oooooo.']) },
    jam: { naam: 'Roze slijm?', een: 'een klodder roze spul', c: maak(['....PP...', '..PPrpp..', '.PrpppPp.', 'Pppprpppd', 'ppppppddd', '.dddddd..']) },
    beslag: { naam: 'Taartbeslag', een: 'taartbeslag', c: maak(['..YlYl..', '.lYYYlY.', 'SlYlYYls', 'SSssssss', '.SssssD.', '..sDDD..']) },
    verf: { naam: 'Verf', een: 'een pot verf', c: maak(['..DDDD..', '.D....D.', 'SRrRrrRs', 'SSrrssss', 'SSsrssss', 'SSssssss', '.sDDDDs.']) },
    ijzer: { naam: 'Krom ijzer', een: 'een krom stuk ijzer', bewijs: 1, c: maak(['..SSss..', '.Ss..sD.', 'Ss....sD', 'Ss....sD', 'Ss.....D', 'Ss......', '.Ss.....', '..Ss....']) },
    ton: { naam: 'Regenton', een: 'een volle regenton', groot: 1, c: doe(16, 18, p => { for (let y = 3; y < 17; y++) { const b = 5 + (y > 5 && y < 14 ? 1 : 0); for (let x = -b; x <= b; x++) p.set(8 + x, y, y === 7 || y === 13 ? (x < 0 ? '#a9adc0' : '#5d6480') : x < -3 ? '#c98f5a' : x > 3 ? '#6b4038' : (x + 9) % 3 === 0 ? '#7d4c40' : '#a06a48'); } p.rect(4, 1, 9, 1, '#e2b27a').rect(2, 2, 13, 2, '#e2b27a').rect(4, 4, 9, 1, '#c08a58').rect(4, 2, 9, 2, '#4893b4').rect(5, 2, 4, 1, '#a8e4e4'); }) },
    hoepel: { naam: 'Hoepel', een: 'een hoepel van ijzer', c: doe(17, 17, p => D.T.ring(p, 8, 8, 6, 6)) },
    wekker: { naam: 'Wekker', een: 'een wekker', c: maak(['.yy..yy.', 'yYy..yYy', '..DDDD..', '.DwwwwD.', 'DwwkwwwD', 'DwwkwwwD', 'DwwwkkwD', '.DwwwwD.', '..DDDD..', '.D....D.']) },
    behang: { naam: 'Grijs beslag', een: 'grijs beslag', c: maak(['..sSSs..', '.SsssDs.', 'SssDsssS', 'SSssDsss', 'S.SsssD.', '..sDDD..']) },
    laars: { naam: 'Laars', een: 'een laars', c: maak(['.pppppp...', '.PddddD...', '.Pdddpp...', '.PdddpD...', '.PdGdpD...', '.PddgpD...', '.PdddppD..', '.PdddddppD', '.PdddddddD', '.DDDDDDDDD', '.kkk.kkkkk'].map(r => r.replace(/p/g, 'x').replace(/P/g, 'X').replace(/d/g, 'z')), { x: '#5a4585', X: '#a48cc6', z: '#43336a' }) },
    vis: { naam: 'Vis', een: 'een vis', c: maak(['....SS......', '..SSssSS..s.', '.SkSssssSss.', 'SSSssssssSs.', '.SssssssDss.', '..DDssDD..s.', '....DD......']) },
    pot: { naam: 'Lege jampot', een: 'een lege jampot', c: maak(['.rrrrrr.', '.RrrrrR.', '..SSSS..', '.SwSssS.', '.SwllsS.', '.SwllsS.', '.SsrrsS.', '..SSSS..']) },
    slijm: { naam: 'Slijm', een: 'slijm', c: maak(['...PP...', '..PppP..', '.PppppP.', 'PwppppPp', 'pwpppppd', 'ppppppdd', '.dddddd.']) },
    deken: { naam: 'Deken', een: 'je deken', c: maak(['..AAAEEAAAAEEA..', '.AaaaEEaaaaEEaa.', '.EEEEAAEEEEAAEee', 'aaaaaEEaaaaEEaee', 'eeeeeeeeeeeeeeea', '.AaaaEEaaaaEEaee', 'aaaaaEEaaaaEEaee', 'eeeeeeeeeeeeeeea', '.EEEEAAEEEEAAEee', 'aaaaaEEaaaaEEae.', '.eeeeeeeeeeeeee.']) },
    brood: { naam: 'Brood', een: 'een brood', c: maak(['.....lllll....', '...llhllhlll..', '..lhBllBlloBB.', '.llBllBlloBBB.', '.lBlloBllBBBob', 'lBlloBBBBBBoob', 'BBBBBBBBBBoobb', '.bBBoooooobbb.', '..bbbbbbbbbb..']) },
    klont: { naam: 'Een oude klont', een: 'een klont', c: maak(['..kkkk..', '.kddddk.', 'kddkkddk', 'kdkddkdk', '.kddddk.', '..kkkk..']) },
    kip: { naam: 'Kip', een: 'een kip', groot: 1, dier: 1, c: maak(['.....rr...', '....wwww..', 'w...wkwwoo', 'ww.wwwwrr.', 'wwwwwwww..', '.wwwllww..', '.wwlllw...', '..wwww....', '...o.o....']) },
    eend: { naam: 'Eend', een: 'een eend', groot: 1, dier: 1, c: maak(['.....YYY..', '....YYkYoo', 'Y...YYYY..', 'YYYYYYYy..', '.YYyyyYy..', '.yYYYYy...', '..yyyy....']) }
  }; })();
// de hond: staan, twee pasjes en kwispelen
D.hond = (() => { const pal = { b: '#c88a52', d: '#8f5a34', l: '#f3cc92', k: '#2a2140', w: '#fff8ec', r: '#d8405c' }, kop = ['............dd...', '...........dbbbd.', '...........bbkbb.', '...........dblllk', '..........rrbll..'], lijf = ['..bbbbbbbbbbbb...', '..bbbbbbbbbbl....', '..dbbbbbbbbll....', '..ddddddddll.....'];
  const poot = [['..dd.dd..bb.bb...', '..d...d..b...b...'], ['...dd.d...bbb....', '..d..d....b.b....'], ['..d.dd...bb.b....', '.d...d..b....b...']];
  return poot.map((q, i) => doe(20, 14, p => p.tekst(1, 1, [...kop, ...lijf, ...q], pal).rect(i === 1 ? 0 : 1, i === 1 ? 4 : 2, 3, 2, '#c88a52').rect(2, 4, 2, 3, '#c88a52'))); })();
D.boot = doe(48, 22, p => { for (let y = 0; y < 12; y++) { const b = 22 - y * y * .06; for (let x = -Math.round(b); x <= b; x++) p.set(24 + x, 7 + y, y < 2 ? '#dba66c' : y % 4 === 3 ? '#6b4038' : '#8f5a42'); } p.rect(8, 9, 32, 2, '#3b2432'); });
D.voetstap = doe(16, 12, p => p.rect(2, 2, 5, 3, '#6a4632').rect(8, 3, 2, 2, '#6a4632').rect(6, 7, 5, 3, '#6a4632').rect(12, 8, 2, 2, '#6a4632'), false);
