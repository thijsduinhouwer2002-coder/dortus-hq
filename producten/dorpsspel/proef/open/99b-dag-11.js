// Versie D: dag 11 in dezelfde vorm als dag 2 tot en met 10. Zinnen: 39-zzzzzzzzzzzzzzzzzz-dag11-en.js
// De dag zelf (de stoet, het oogsten, de lange tafel, de kaarten door het raam) blijft in src/59-w11-dag.js en src/59-kolen.js. Nieuw hier: kolen vangen bij Ivo. Test: test/open11.js
(() => {
  const E = D.boekje, V = D.vraag23, V11 = D.vrij11, L = D.DAG11_EN; if (!E || !V || !V11 || !L) return;
  const M = D.motor, { S, ik, klank, roep, afst } = M, G = D.GESPREK.vrij11, H = L.hint, leeg = { zag: {}, weet: { rij: {}, schenken: {} }, velden: {}, fase: '' }, n = () => S.vrij?.elf || leeg, z = () => n().zag, dag11 = () => E.vrij() && /^v11/.test(S.stap) && !!S.vrij.elf, vrij = () => dag11() && S.stap === 'v11vrij', pijl = V11.pijl, K = 'akkers';

  Object.assign(E.PIX, { d11rij: ['............', 'gg.gg.......', 'gg.gg.gg....', '......gg.gg.', '.........gg.', '............', 'bbbbbbbbbbbb', '.b.b.b.b.b.b', '............'], d11pet: ['............', '......bbbb..', '.....bbbbbb.', '...bbbbbbbb.', '............', 'dd.dd..dd.dd', '..d..dd..d..', 'dd.dd..dd.dd', '............'], d11knie: ['...bb..bb...', '...bb..bb...', '...bb..bb...', '...dd..dd...', '..dddddddd..', '...dd..dd...', '...bb..bb...', '...bb..bb...', '..ggg..ggg..'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen: tot het eten over de eerste rij, daarna over het vat
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t))), CLOU = { dot: 'knoop', cora: 'gaap' };
  V.ONDERWERP[11] = Object.fromEntries([...Object.keys(L.rij).map(k => ['vraag' + k, 'rij11']), ...Object.keys(L.vat).map(k => ['vat' + k, 'vat11'])]); V.BEKEND.rij11 = V.BEKEND.vat11 = () => false;
  V.RONDES[11] = id => { const q = V.vraag(11, id), na = !!n().weet.schenken.bol; return [na ? L.vat[id] && !z().sjaanvat ? [q('vat' + id, { altijd: 1, t: L.knop.vat, als: () => true, r: () => L.vat[id] })] : [] : L.rij[id] && !S.keus?.rij11 ? [q('vraag' + id, { altijd: 1, t: L.knop.vraag11, als: () => true, r: () => L.rij[id], dan: () => { if (CLOU[id]) n().weet.rij[CLOU[id]] ||= 9; } })] : [], ...rest3(id)]; };

  // wat er uit zichzelf komt, en wat je zelf kunt zeggen of geven
  const vangt = () => z().ivowerk && n().vang && n().vang.n < 8 && ['een', 'klaar'].includes(n().fase), gratis = id => !vrij() ? null : id === 'teun' && !z().wakker && n().fase !== 'klaar' ? { k: 'wakker', d: 11, e: ['wakker', V11.wakker] } : id === 'ivo' && n().vang?.n >= 8 && !z().ivowerkklaar ? { k: 'ivowerkklaar', d: 11, e: ['ivowerkklaar', m => E.metbuur(m, () => M.praat(L.vang[n().vang.goed > 4 ? 'goed' : 'slecht'](n().vang.goed), () => { z().ivowerkklaar = 1; M.hartje(m); klank.hersteld?.(); }))] } : null;
  const KN = { rijkaat: 'rijkaat', rijteun: 'rijteun', vat: 'sjaan', mina: 'mina' }, extra = m => { const k = vrij() && V11.kan(m.id); return k ? [[k[0], L.knop[KN[k[0]]], k[1]]] : []; };
  Object.assign(V.KLUS, { vang: { wie: 'ivo', dag: 11, zag: 'ivowerk', mag: () => ['een', 'klaar'].includes(n().fase), l: () => [['gloop', L.knop.vang], ...L.vang.l], ja: () => { z().ivowerk = 1; n().vang = { n: 0, goed: 0 }; }, loopt: () => !!vangt(), af: () => n().vang?.n >= 8, bord: () => [...L.bord.vang, pijl('ivo'), `${n().vang.goed}/${n().vang.n}`] } }); V.KLAAR.push('vang');
  if (G.sjaanvat.length === 4) { const l = G.sjaanvat, oud = l.slice(); G.sjaanvat = { slice: (a, b) => { const r = S.vrij?.v?.vatbetrapt ? [...oud.slice(0, 2), ...oud.slice(2), ...L.betrapt] : oud; return r.slice(a, b); } }; }

  // ---- kolen vangen: Ivo gooit, en de schaduw zegt waar hij neerkomt
  let bal = null, rust = 1; const VLAK = [884, 470, 1040, 600], kool = () => D.vrij11.kool?.(), doel = () => { for (let i = 0; i < 40; i++) { const a = Math.random() * 6.28, r = 34 + Math.random() * 56, x = ik.x + Math.cos(a) * r, y = ik.y + Math.sin(a) * r * .8; if (x > VLAK[0] && x < VLAK[2] && y > VLAK[1] && y < VLAK[3] && D.vrijNu(x, y) && Math.hypot(x - ivo().x, y - ivo().y) > 24) return [x, y]; } return null; }, ivo = () => D.buren.maak('ivo');
  const gooi = dt => { if (!vrij() || !vangt() || S.kamer !== K || D.praatNu() || S.zwart || V11.bezig) { bal = null; return; } const q = n().vang; if (!bal) { if ((rust -= dt) > 0 || afst(ivo(), ik) > 150) return; const d = doel(); if (!d) return; bal = { x0: ivo().x - 6, y0: ivo().y - 18, x: d[0], y: d[1], t: 0, d: 1.25 + Math.hypot(d[0] - ik.x, d[1] - ik.y) / 95 }; klank.slok?.(); return; }
    bal.t += dt / bal.d; if (bal.t < 1) return; const raak = Math.hypot(ik.x - bal.x, ik.y - bal.y) < 19; q.n++; if (raak) { q.goed++; klank.plop?.(); ik.hop = 3; } else { S.fx.push({ stof: 1, x: bal.x, y: bal.y, t: 0 }); klank.stap?.(); } const l = L.vang[raak ? 'raak' : 'mis']; S.ballon = S.ballon.filter(b => b.o !== ivo()); if (q.n < 8 && (q.n & 1 || !raak)) { klank.praat('ivo'); roep(ivo(), l[(q.n >> 1) % l.length], 1.8); } bal = null; rust = .9; };
  { const R = D.reis, onder = R.onder, teken = R.teken; R.onder = (g, cx, cy) => { onder(g, cx, cy); if (!bal || S.kamer !== K) return; const u = bal.t, b = 7 + 6 * u, X = Math.round(bal.x - cx), Y = Math.round(bal.y - cy); g.globalAlpha = .3 + .35 * u; g.fillStyle = '#2a1230'; g.beginPath(); g.ellipse(X, Y, b, b * .5, 0, 0, 7); g.fill(); g.globalAlpha = 1; g.strokeStyle = '#fff0cc'; g.setLineDash([3, 3]); g.beginPath(); g.ellipse(X, Y, 15, 8, 0, 0, 7); g.stroke(); g.setLineDash([]); };
    R.teken = (g, cx, cy) => { teken(g, cx, cy); const c = bal && kool(); if (!c || S.kamer !== K) return; const u = bal.t, x = bal.x0 + (bal.x - bal.x0) * u, y = bal.y0 + (bal.y - bal.y0) * u - Math.sin(u * Math.PI) * 54; g.save(); g.translate(Math.round(x - cx), Math.round(y - cy)); g.rotate(u * 7); g.drawImage(c, -c.width / 2 | 0, -c.height / 2 | 0); g.restore(); }; }

  V11.bal = () => bal; /* voor de proef */ V11.gooit = () => vrij() && !!vangt();

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && n().fase === 'klaar' && !!z().sjaanvat;
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => S.oord === K ? [[H.hek, pijl('kaat')]] : [[H.lopen, pijl('kaat')]],
    dag: () => { const f = n().fase, g = z(), w = n().weet.rij, l = [], wie_ = !S.keus?.rij11 && ['een', 'drie'].includes(f); if (f === 'tafel') return [[H.tafel, pijl('tafel')]]; if (f === 'drie' && !g.sjaanvat) l.push([H.sjaan, pijl('sjaan')]); if (f === 'een' && wie_ && !(w.scheef && w.afdruk)) l.push([H.rij, pijl('rij')]); if (f === 'een' && !g.wakker) l.push([H.wakker, pijl('teun')]); if (f === 'een') l.push([H.een, pijl('veld')]); if (f === 'drie') l.push([H.drie, pijl('veld')]); if (f === 'klaar' && !g.sjaanvat) l.push([H.sjaan, pijl('sjaan')]); if (wie_ && V11.sporen() > 1) l.push([H.wie, pijl('kaat')]); if (g.tafel && !g.mina) l.push([H.mina, pijl('mina')]); return l; },
    alleen: () => n().fase !== 'klaar' && !vangt(), binnen: () => [[H.eruit, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol'; return [...(z().raam ? [] : [[H.raam, inhol ? deur() : pijl('raam')]]), inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  const praat = new Proxy({}, { get: (_, id) => { const f = n().fase; return f === 'klaar' && G.na[id] ? [G.na[id]] : V11.aantafel(id) && L.tafel[id] ? L.tafel[id] : [G.veld[id], ...(G.los[id] || [])].filter(Boolean); } });
  V.meld(11, { naam: 'elf', api: V11, stappen: ['v11ochtend', 'v11vrij', 'v11avond'], R, extra, gratis, praat, wil: () => !vrij() ? [] : [...(gratis('teun') && n().fase === 'een' ? ['teun'] : []), ...(V11.kan('sjaan') ? ['sjaan'] : [])],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, Object.keys(q.weet.rij).length, Object.keys(q.weet.schenken).length, q.fase, Object.keys(q.velden).length, q.vang?.n]; }, voorbank: () => klaar() ? [] : [['gloop', L.open]], antwoord: () => klaar() && L.antwoord });

  // ---- wat Gloop zelf opschrijft
  const schrijf = (vlag, zin, l) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; let nieuw = 0; for (const [w, t, p] of l) if (p ? !E.ding(p) : !E.bladen().some(b => b.w === w && b.t.includes(t.slice(0, 18)))) { V.brief(11, w, t, p); nieuw = 1; } if (nieuw) { klank.schrijf?.(); M.meld(zin, 5); } };
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase !== 'spel' || !dag11()) { bal = null; return uit; } gooi(dt); if (vrij() && S.keus?.muts === 'muts' && !z().muts) M.wie.bol.hoed = null; /* hij durft hem pas weer op als Kate het zegt */ if (S.zwart || D.praatNu() || S.straks || V11.bezig) return uit; const g = z(), w = n().weet;
      if (S.stap === 'v11vrij' && V11.nacht5()) schrijf('b_kar', L.brief.kar, [['kaat', 'I never had his cart.'], ['teun', 'Then somebody scrubbed it and never said a word.']]);
      for (const [k, p] of [['scheef', 'd11rij'], ['afdruk', 'd11pet'], ['wakker', 'd11knie']]) if (w.rij[k]) schrijf('b_' + k, L.brief.rij, [['gloop', '', p]]);
      if (g.tafel) schrijf('b_vat', L.brief.vat, [['sjaan', 'I never left that barrel all night. My feet still hurt.'], ['bol', 'Actually, after eleven there was nobody at the barrel.']]); if (g.sjaanvat) schrijf('b_sjaan', L.brief.sjaan, [['sjaan', 'Pouring. Where else?']]); return uit; }; }

  // ---- meteen op dag 11 beginnen
  { const oud = D.sprong.v11; D.sprong.v11 = () => { const vers = !S.vrij?.tien; oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^11/.test(k))); bal = null; if (vers) for (const p of ['d10schaal', 'd10kar']) if (!E.ding(p)) V.brief(10, 'gloop', '', p); }; }
})();
