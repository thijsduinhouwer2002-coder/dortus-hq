// Alles wat Gloop kan opslokken, en de dieren. Elk ding heeft een tekening van hooguit 18 pixels, die ook in zijn buik past.
D.T.planken = () => doe(34, 26, p => { [[2, 3], [4, 11], [1, 19]].forEach(([x, y], i) => { p.rect(x, y, 29, 5, '#a86f4a').rect(x, y, 29, 1, '#e0ac74').rect(x, y + 4, 29, 1, '#6b4038').rect(x + 2, y + 2, 1, 1, '#4b4f68').rect(x + 26, y + 2, 1, 1, '#4b4f68'); void i; }); });
D.SPUL = (() => {
  const pal = { k: '#3b2a3e', w: '#fffaf0', b: '#8f5a34', B: '#c88a52', l: '#f0c890', r: '#d8405c', R: '#ff8a9c', p: '#e0509c', P: '#ff9ac4', d: '#8a2a6c', y: '#f0b23c', Y: '#ffe07a', o: '#d9742c', g: '#4f9a50', G: '#94d066', s: '#7e869b', S: '#c9d0cc', D: '#4b4f68', v: '#2a6350', c: '#ffd772' };
  const maak = t => doe(Math.max(...t.map(r => r.length)) + 2, t.length + 2, p => p.tekst(1, 1, t, pal));
  return {
    lantaarn: { naam: 'Lantaarn', een: 'de lantaarn', groot: 1, c: maak(['...DD...', '..DssD..', '.DDDDDD.', '.DcwwcD.', '.DcwccD.', '.DccccD.', '.DDDDDD.', '...Ds...', '...Ds...', '...Ds...', '...Ds...', '..DDss..']) },
    plank: { naam: 'Plank', een: 'een plank', c: maak(['............ll', '.........lllBB', '......lllBBBbb', '...lllBBBbbb..', 'lllBBBbbb.....', 'BBBbbb........', 'bbb...........']) },
    plakplank: { naam: 'Plakplank', een: 'een plakplank', c: maak(['............ll', '......P..lllBB', '.....PpPlBBBbb', '...llPppPbbb..', 'lllBBBpp......', 'BPpbbb.p......', 'ppb....p......', '.p............']) },
    stok: { naam: 'Stok', een: 'een stok', c: maak(['..........lB', '.....l..lBb.', '.....BlBBb..', '....lBBb....', '..lBBb......', 'lBBb........', 'Bb..........']) },
    steen: { naam: 'Steen', een: 'een steen', c: maak(['...SSSs...', '.SSSssss..', 'SSsssssss.', 'SssssssssD', 'sssssssDDD', '.DDDDDDD..']) },
    bloem: { naam: 'Bloem', een: 'een bloem', c: maak(['..R.R...', '.RrRrR..', '..RYYr..', '.RrYrR..', '..r.r...', '...g..G.', '.G.g.Gg.', '.gGgGg..', '...g....']) },
    ei: { naam: 'Ei', een: 'een ei', c: maak(['..ww..', '.wwwl.', 'wwwwwl', 'wwwwll', 'wwwlll', '.llll.']) },
    honing: { naam: 'Honing', een: 'een pot honing', c: maak(['.bBBBBb.', '..llll..', '.yYYYyo.', 'yYYyyyoo', 'yYyyyyoo', 'yyyyyooo', '.oooooo.']) },
    jam: { naam: 'Roze slijm?', een: 'een klodder roze spul', c: maak(['....PP...', '..PPrpp..', '.PrpppPp.', 'Pppprpppd', 'ppppppddd', '.dddddd..']) },
    beslag: { naam: 'Taartbeslag', een: 'taartbeslag', c: maak(['..YlYl..', '.lYYYlY.', 'SlYlYYls', 'SSssssss', '.SssssD.', '..sDDD..']) },
    verf: { naam: 'Verf', een: 'een pot verf', c: maak(['..DDDD..', '.D....D.', 'SRrRrrRs', 'SSrrssss', 'SSsrssss', 'SSssssss', '.sDDDDs.']) },
    ijzer: { naam: 'Krom ijzer', een: 'een krom stuk ijzer', bewijs: 1, c: maak(['..SSss..', '.Ss..sD.', 'Ss....sD', 'Ss....sD', 'Ss.....D', 'Ss......', '.Ss.....', '..Ss....']) },
    slijm: { naam: 'Slijm', een: 'slijm', c: maak(['...PP...', '..PppP..', '.PppppP.', 'PwppppPp', 'pwpppppd', 'ppppppdd', '.dddddd.']) },
    klont: { naam: 'Een oude klont', een: 'een klont', c: maak(['..kkkk..', '.kddddk.', 'kddkkddk', 'kdkddkdk', '.kddddk.', '..kkkk..']) },
    kip: { naam: 'Kip', een: 'een kip', groot: 1, dier: 1, c: maak(['.....rr...', '....wwww..', 'w...wkwwoo', 'ww.wwwwrr.', 'wwwwwwww..', '.wwwllww..', '.wwlllw...', '..wwww....', '...o.o....']) },
    eend: { naam: 'Eend', een: 'een eend', groot: 1, dier: 1, c: maak(['.....YYY..', '....YYkYoo', 'Y...YYYY..', 'YYYYYYYy..', '.YYyyyYy..', '.yYYYYy...', '..yyyy....']) }
  }; })();
// de hond: staan, twee pasjes en kwispelen
D.hond = (() => { const pal = { b: '#c88a52', d: '#8f5a34', l: '#f3cc92', k: '#2a2140', w: '#fff8ec', r: '#d8405c' }, kop = ['............dd...', '...........dbbbd.', '...........bbkbb.', '...........dblllk', '..........rrbll..'], lijf = ['..bbbbbbbbbbbb...', '..bbbbbbbbbbl....', '..dbbbbbbbbll....', '..ddddddddll.....'];
  const poot = [['..dd.dd..bb.bb...', '..d...d..b...b...'], ['...dd.d...bbb....', '..d..d....b.b....'], ['..d.dd...bb.b....', '.d...d..b....b...']];
  return poot.map((q, i) => doe(20, 14, p => p.tekst(1, 1, [...kop, ...lijf, ...q], pal).rect(i === 1 ? 0 : 1, i === 1 ? 4 : 2, 3, 2, '#c88a52').rect(2, 4, 2, 3, '#c88a52'))); })();
D.voetstap = doe(16, 12, p => p.rect(2, 2, 5, 3, '#6a4632').rect(8, 3, 2, 2, '#6a4632').rect(6, 7, 5, 3, '#6a4632').rect(12, 8, 2, 2, '#6a4632'), false);
