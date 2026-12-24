// Lopen, stelen, praten, tijd en licht.
(() => {
  const w = D.wereld, W = D.W, H = D.H, $ = id => document.getElementById(id), cv = $('s'), g = cv.getContext('2d'); g.imageSmoothingEnabled = false;
  const licht = D.mk(W >> 1, H >> 1), lg = licht.getContext('2d'), toets = {};
  const DAGEN = 3, S = D.S = { fase: 'titel', dag: 1, tijd: 8 * 60, t: 0, pauze: false, rook: [], ballon: [], feiten: {}, tips: {}, hoeden: [], hand: null, wet: null, wetDag: 0, nachtDief: 0, gezien: {}, nieuws: [], gemaakt: 0, vis: 0, geoogst: 0, einde: null };
  const ik = S.ik = { x: 560, y: 768, r: 'onder', links: false, f: 0, loopt: false, hoed: null };
  const plein = [[522, 392], [600, 396], [540, 452], [590, 448], [500, 402]];
  const mens = (id, naam, uit, huis, dagdeel) => ({ id, naam, beeld: D.mens(uit), hoed: uit.hoed, eigen: uit.hoed, huis, dagdeel, x: huis[0], y: huis[1], r: 'onder', links: false, f: 0, wacht: D.hash(huis[0], 3) * 3, plek: 0, route: null, doet: 'loop', klok: 0, goed: 0, slecht: 0, gevoel: {}, sprak: {}, binnen: false, hoorde: 0, beurt: 0 });
  S.mensen = [
    mens('bol', 'Bakker Bol', { huid: '#f0b890', haar: '#7d4636', shirt: '#f3e6d4', broek: '#6a7a9c', schort: '#e88a6a', hoed: 'bakker' }, [378, 346], [[[404, 352], [440, 372]], [[470, 448], [425, 364]], [[540, 380], [400, 356]]]),
    mens('prul', 'Burgemeester Prul', { huid: '#e8a880', haar: '#cfc8c4', shirt: '#5a4585', broek: '#3c3560', hoed: 'hoog', baard: '#d8d2cc' }, [560, 312], [[[560, 326], [540, 340]], [[600, 392], [560, 344]], [[520, 384], [580, 330]]]),
    mens('truus', 'Smid Truus', { huid: '#b87a5c', haar: '#3a2638', shirt: '#7a8a9c', broek: '#54414e', schort: '#7d4c40', hoed: 'doek' }, [740, 350], [[[714, 364], [760, 368]], [[690, 380], [640, 392]], [[730, 372], [610, 452]]]),
    mens('kaat', 'Boerin Kaat', { huid: '#f4c49c', haar: '#d98a3c', shirt: '#5a9b7c', broek: '#5f7396', hoed: 'stro', lang: 1, jurk: 1 }, [200, 444], [[[466, 520], [400, 372]], [[462, 480], [300, 446]], [[520, 452], [280, 430]]]),
    mens('mina', 'Mina', { huid: '#e2a07c', haar: '#96477a', shirt: '#f0bd6a', broek: '#a8434a', lang: 1, jurk: 1, hoed: 'strik' }, [560, 664], [[[585, 540], [640, 474]], [[690, 500], [590, 460]], [[730, 520], [560, 520]]])];
  const HUISVAN = Object.fromEntries(S.mensen.map(m => [m.eigen, m]));
  const vrij = (x, y) => !w.vast(x, y - 1) && !w.vast(x, y - 6) && !w.vast(x - 6, y - 1) && !w.vast(x + 6, y - 1) && !w.vast(x - 6, y - 6) && !w.vast(x + 6, y - 6);
  const plaats = (o, dx, dy) => { let ok = false; if (dx && vrij(o.x + dx, o.y)) { o.x += dx; ok = true; } if (dy && vrij(o.x, o.y + dy)) { o.y += dy; ok = true; } return ok; };
  const kijk = (o, dx, dy) => { if (Math.abs(dx) > Math.abs(dy)) { o.r = 'rechts'; o.links = dx < 0; } else { o.r = dy < 0 ? 'boven' : 'onder'; o.links = false; } };
  const afst = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
  const ziet = (m, o, ver = S.dag === 3 ? 60 : 84) => { const X = o.x - m.x, Y = o.y - m.y, l = Math.hypot(X, Y); if (l > ver) return false; const k = m.r === 'rechts' ? [m.links ? -1 : 1, 0] : [0, m.r === 'boven' ? -1 : 1]; return l < 1 || (X * k[0] + Y * k[1]) / l > .3; };
  const roep = (o, tekst, tijd = 2.4) => { S.ballon = S.ballon.filter(b => b.o !== o); S.ballon.push({ o, tekst, tijd }); };
  let meldT = 0; const meld = (t, d = 4) => { $('meld').textContent = t; $('meld').hidden = false; meldT = d; };
  const kent = m => S.wet === 'welkom' || m.id === 'mina' || m.goed - m.slecht >= 3;      // rent niet weg voor een kale Gloop
  const rol = () => ik.hoed || 'geen';

  // geluid: korte tonen, zelf berekend
  let ac = null, stil = false; const toon = (f, d = .1, v = .05, soort = 'triangle', w8 = 0, naar) => { if (!ac || stil) return; const o = ac.createOscillator(), q = ac.createGain(), t = ac.currentTime + w8; o.type = soort; o.frequency.setValueAtTime(f, t); if (naar) o.frequency.exponentialRampToValueAtTime(naar, t + d); q.gain.setValueAtTime(0, t); q.gain.linearRampToValueAtTime(v, t + .01); q.gain.exponentialRampToValueAtTime(.0001, t + d); o.connect(q).connect(ac.destination); o.start(t); o.stop(t + d + .02); };
  const klank = { pak: () => [440, 660, 880].forEach((f, i) => toon(f, .14, .06, 'triangle', i * .06)), gil: () => toon(900, .35, .04, 'sawtooth', 0, 300), praat: () => toon(300 + Math.random() * 120, .06, .04, 'square'), feit: () => [523, 659, 784, 1047].forEach((f, i) => toon(f, .3, .06, 'triangle', i * .1)), klop: () => toon(200, .1, .08, 'square', 0, 90), fout: () => toon(200, .25, .06, 'sawtooth', 0, 110) };
  const wijs = [0, 4, 7, 9, 12, 9, 7, 4, 2, 5, 9, 12, 14, 12, 9, 5]; let muziekT = 0, noot = 0;
  const muziek = dt => { if ((muziekT -= dt) > 0) return; muziekT = .42; const nacht = S.tijd > 1200, b = nacht ? 196 : 262; if (D.hash(noot, 3, 9) > .3) toon(b * 2 ** (wijs[noot % 16] / 12), .9, .018, 'sine'); if (noot % 8 === 0) toon(b / 2 * 2 ** ((noot % 16 ? 2 : 0) / 12), 2.4, .025, 'sine'); noot++; };

  // hoeden
  const pakHoed = (m, stiekem) => { const h = m.hoed; m.hoed = null; if (!S.hoeden.includes(h)) S.hoeden.push(h); ik.hoed = h; klank.pak(); S.nieuws.push({ wie: m.id, tekst: `Heb je het gehoord? ${D.ROL[h][0].toUpperCase() + D.ROL[h].slice(1)} is zomaar verdwenen!` }); meld(`Je hebt ${D.HOED[h]}. Iedereen denkt nu dat jij ${D.ROL[h]} bent.`, 5); if (!stiekem) { m.doet = 'zoek'; m.klok = 4; m.route = null; roep(m, 'Mijn hoed?!'); } hoedbalk(); };
  const steel = m => { if (!m.hoed) return; if (ziet(m, ik)) { m.slecht++; klank.gil(); roep(m, 'Blijf van mijn hoed af!'); m.r = m.r; S.mensen.forEach(q => { if (q !== m && !q.binnen && ziet(q, ik, 110)) q.slecht++; }); if (!ik.hoed && !kent(m)) schrik(m); else { m.wacht = 2; } meld('Betrapt! Kom van achteren, dan ziet niemand je.'); return; } pakHoed(m); };
  const geef = m => { const h = ik.hoed; if (!h || m.hoed) return; m.hoed = h; S.hoeden = S.hoeden.filter(q => q !== h); ik.hoed = null; m.doet = 'loop'; m.route = null; m.wacht = 1; klank.pak(); if (h === m.eigen) { m.goed++; roep(m, 'Mijn hoed! Dank je!'); meld(`${m.naam} is weer zichzelf en onthoudt dat jij dit deed.`); } else { roep(m, `Ik ben ${D.ROL[h]}!`); meld(`${m.naam} denkt nu dat hij of zij ${D.ROL[h]} is.`); } hoedbalk(); };
  const terug = m => { m.hoed = m.eigen; S.hoeden = S.hoeden.filter(h => h !== m.eigen); if (ik.hoed === m.eigen) ik.hoed = null; m.doet = 'loop'; m.route = null; m.wacht = 1.5; m.slecht++; klank.fout(); roep(m, 'Hebbes! Mijn hoed!'); meld(`${m.naam} heeft de hoed teruggepakt.`); hoedbalk(); };
  const schrik = m => { if (m.doet === 'vlucht') return; m.doet = 'vlucht'; m.klok = 5; m.route = null; klank.gil(); roep(m, ['MONSTER!', 'Help! Het is terug!', 'Aaaah!'][Math.floor(D.hash(S.t * 9, m.x) * 3)]); };
  const zetOp = h => { ik.hoed = ik.hoed === h ? null : h; klank.praat(); hoedbalk(); };
  const hoedbalk = () => { const b = $('hoeden'); b.innerHTML = ''; S.hoeden.forEach((h, i) => { const k = document.createElement('button'); k.className = 'vak' + (ik.hoed === h ? ' aan' : ''); const c = D.mk(24, 16); c.getContext('2d').drawImage(D.hoeden[h], 0, 0); const n = document.createElement('i'); n.textContent = i + 1; k.append(c, n); k.title = D.HOED[h]; k.onclick = () => { if (!gesprek) zetOp(h); k.blur(); }; b.append(k); }); $('wie').textContent = 'Ze zien: ' + D.ROL[rol()]; };

  // gesprekken en keuzes
  let gesprek = null, tikker = null;
  const toonDoos = (naam, kop, tekst, keuzes) => { gesprek = { keuzes, m: gesprek?.m }; const d = $('praat'); d.hidden = false; d.querySelector('b').textContent = naam; const p = d.querySelector('p'), l = $('keuzes'); l.innerHTML = ''; p.textContent = tekst; klank.praat(); const c = d.querySelector('canvas'), pg = c.getContext('2d'); c.hidden = !kop; if (kop) { pg.imageSmoothingEnabled = false; pg.clearRect(0, 0, 26, 26); kop(pg); }
    (keuzes || [['Verder', sluit]]).forEach(([t, f], i) => { const b = document.createElement('button'); b.textContent = (keuzes ? (i + 1) + '. ' : '') + t; b.onclick = () => f(); l.append(b); }); };
  const sluit = () => { $('praat').hidden = true; gesprek = null; };
  const kopVan = m => pg => { pg.drawImage(m.beeld.onder[0], 1, 4); if (m.hoed) pg.drawImage(D.hoeden[m.hoed], 1, -2); };
  const feit = id => { if (S.feiten[id]) return; S.feiten[id] = 1; klank.feit(); meld('Nieuw geheim in je boekje (B)', 5); };
  const GAVE = { brood: 'een warm honingbrood', kool: 'een verse kool', vis: 'een vis' };
  const spreek = m => {
    const P = D.PRAAT[m.id], h = rol(), wat = P[h], naam = m.hoed ? m.hoed === m.eigen ? m.naam : `${m.naam} (als ${D.ROL[m.hoed]})` : `${m.naam} (zonder hoed)`; kijk(m, ik.x - m.x, ik.y - m.y); kijk(ik, m.x - ik.x, m.y - ik.y); const kop = kopVan(m);
    const zeg = (t, k) => { toonDoos(naam, kop, t, k); gesprek.m = m; };
    const gave = S.hand && [`Geef ${GAVE[S.hand]}`, () => { S.hand = null; m.goed += 2; m.gevoel[h] = (m.gevoel[h] || 0) + 2; roep(m, '♥'); zeg('Voor mij? Dat is lief. Dat onthoud ik.'); }];
    if (h === m.eigen || (h === 'eigen')) return zeg(h === 'eigen' ? (S.feiten.mina ? 'Dat hoedje... dus dat was van jou. Dan snap ik ineens veel.' : 'Leuk hoedje. Wie ben jij eigenlijk?') : P.ik, gave ? [gave, ['Tot straks', sluit]] : null);
    // een geheim komt pas los als aan de voorwaarde is voldaan
    if (wat?.feit && !S.feiten[wat.feit]) { const id = wat.feit, brengt = id === 'kaat' ? 'brood' : id === 'mina' ? 'vis' : null, kan = brengt ? S.hand === brengt : id === 'bol' ? S.tijd >= 1020 : id === 'truus' ? S.gemaakt >= 2 : S.dag >= 2;
      if (!kan) { if (!S.tips[id]) { S.tips[id] = 1; meld('Tip in je boekje (B)'); } return zeg(wat.eerst, gave ? [gave, ['Tot straks', sluit]] : null); } if (brengt) { S.hand = null; m.goed += 1; roep(m, '♥'); } }
    if (wat && !m.sprak[h]) { m.sprak[h] = S.dag; if (wat.feit) feit(wat.feit); return zeg(wat.z, [...wat.k.map(([t, goed, gev, a]) => [t, () => { if (goed > 0) m.goed += goed; else m.slecht -= goed; m.gevoel[h] = (m.gevoel[h] || 0) + gev; if (gev) roep(m, gev > 0 ? '♥' : '!'); if (goed <= -2 && h === 'geen') { sluit(); schrik(m); return; } zeg(a); }]), ...(gave && S.hand ? [gave] : [])]); }
    let t; const nieuw = S.nieuws.slice(m.hoorde).find(n => n.wie !== m.id); if (nieuw) { m.hoorde = S.nieuws.indexOf(nieuw) + 1; t = nieuw.tekst; }
    else if (!m.hoed) t = D.KAAL; else if (m.hoed !== m.eigen) t = D.VERWARD[m.hoed]; else { const v = m.gevoel[h] || 0; t = m.beurt++ % 2 ? D.DAG[m.id][S.dag - 1] : v > 0 ? P.hart : v < 0 ? P.boos : D.DAG[m.id][S.dag - 1]; }
    zeg(t, gave ? [gave, ['Tot straks', sluit]] : null); };

  // dingen die je op een plek kunt doen, afhankelijk van je hoed
  const heeft = h => ik.hoed === h;
  const plekken = [
    { x: 428, y: 340, r: 24, hoed: 'bakker', t: 'Honingbrood bakken', f: () => { S.hand = 'brood'; klank.pak(); meld('Een warm honingbrood. Geef het aan iemand.'); } },
    { x: 520, y: 326, r: 24, hoed: 'hoog', t: 'Een wet ophangen', f: () => { if (S.wetDag === S.dag) return meld('Een wet per dag is genoeg.'); toonDoos('Prikbord van het raadhuis', null, 'Jij bent nu de burgemeester. Welke wet geldt vandaag?', D.WET.map(([n, u, k]) => [`${n}: ${u}`, () => { wet(k, n); sluit(); }])); } },
    { x: 384, y: 494, r: 78, hoed: 'stro', t: 'Een kool oogsten', f: () => { S.hand = 'kool'; S.geoogst++; klank.klop(); meld('Een verse kool. Geef hem aan iemand.'); } },
    { x: 735, y: 520, r: 34, hoed: 'strik', t: 'Vissen', f: () => { const i = S.vis++ % 3; meld(D.VIS[i], 5); klank.pak(); if (i === 1) S.hand = 'vis'; } },
    ...w.kapot.map(k => ({ x: k.x, y: k.y + 6, r: 32, hoed: 'doek', kan: () => !k.gemaakt, t: `Repareer ${k.naam}`, f: () => { k.gemaakt = true; S.gemaakt++; Object.assign(k.ding, { c: k.heel, x: k.hx, y: k.hy }); if (k.lamp) k.lamp.uit = false; klank.klop(); setTimeout(klank.klop, 160); S.mensen.forEach(m => { if (m.id !== 'prul') m.goed += .5; }); meld(`Heel! Nog ${w.kapot.filter(q => !q.gemaakt).length} te gaan. Het dorp ziet het.`); } })),
    { x: 560, y: 310, r: 18, hoed: 'doek', kan: () => S.feiten.prul && !S.hoeden.includes('eigen'), t: 'Open de kist in het raadhuis', f: () => { S.hoeden.push('eigen'); ik.hoed = 'eigen'; klank.feit(); hoedbalk(); toonDoos('Gloop', pg => { pg.drawImage(D.gloop.onder[0], -6, 2); pg.drawImage(D.hoeden.eigen, 1, -4); }, 'Mijn hoedje! Nu weet ik het weer. Ik sliep. Iemand pakte het af. En toen rook ik honing. Ga naar de put op het plein, daar kan ik het dorp bij elkaar roepen.'); } },
    { x: 560, y: 424, r: 32, kan: () => S.hoeden.includes('eigen'), t: 'Roep het dorp bij elkaar', f: () => vergader() },
    { x: 560, y: 758, r: 30, kan: () => S.tijd >= 600, t: 'Slapen tot morgen', f: () => slaap() }];
  const deuren = S.mensen.map(m => ({ x: m.huis[0], y: m.huis[1], r: 18, kan: () => m.binnen && S.tijd >= 1290 && m.hoed && S.nachtDief !== S.dag, t: `Sluip naar binnen en pak ${D.HOED[m.eigen]}`, f: () => { S.nachtDief = S.dag; pakHoed(m, true); meld(`Zachtjes gepikt: ${D.HOED[ik.hoed]}. Een inbraak per nacht is genoeg.`, 5); } })); plekken.unshift(...deuren);
  const wet = (k, n) => { S.wet = k; S.wetDag = S.dag; klank.feit(); S.nieuws.push({ wie: 'prul', tekst: `Nieuwe wet: ${n.toLowerCase()}. Wie verzint zoiets?` }); meld(`Vanaf nu geldt: ${n.toLowerCase()}.`, 5); if (k === 'ruil') { const l = S.mensen.filter(m => m.hoed), h = l.map(m => m.hoed); l.forEach((m, i) => { m.hoed = h[(i + 1) % h.length]; roep(m, `Ik ben ${D.ROL[m.hoed]}!`); m.route = null; }); } if (k === 'plein') S.mensen.forEach(m => { m.route = null; m.wacht = 0; }); };
  const persoon = () => S.mensen.filter(m => !m.binnen && m.doet !== 'vlucht').map(m => [afst(m, ik), m]).sort((a, b) => a[0] - b[0]).find(q => q[0] < 34)?.[1];
  const plek = () => plekken.find(p => Math.hypot(p.x - ik.x, p.y - ik.y) < p.r && (!p.hoed || heeft(p.hoed)) && (!p.kan || p.kan()));
  // wie vlak naast je staat gaat voor, anders de plek waar je staat, anders wie verderop staat
  const kies = () => { const m = persoon(), p = plek(); return p && (!m || afst(m, ik) > Math.min(20, afst(p, ik))) ? { p } : { m, p }; };
  const doeE = () => { if (S.fase !== 'spel') return; if (gesprek) { if (!gesprek.keuzes) sluit(); return; } const { m, p } = kies(); if (m && !(rol() === 'geen' && !kent(m))) return spreek(m); if (p) p.f(); };
  const doeF = () => { if (S.fase !== 'spel' || gesprek) return; const m = persoon(); if (!m) return; if (m.hoed) steel(m); else geef(m); };
  Object.assign(D, { doeE, doeF, ziet, kent, praatNu: () => gesprek });

  const TIPHOED = { bol: 'hoog', prul: 'doek', truus: 'stro', kaat: 'bakker', mina: 'geen' };
  const boekje = () => { const b = $('boek'); if (!b.hidden) { b.hidden = true; return; } const l = $('lijst'); l.innerHTML = ''; Object.entries(D.FEIT).forEach(([k, f]) => { const li = document.createElement('li'); li.className = S.feiten[k] ? 'weet' : ''; li.textContent = S.feiten[k] ? f.weet : S.tips[k] ? D.PRAAT[k][TIPHOED[k]].tip : f.vraag; l.append(li); }); b.hidden = false; };
  const nieuweDag = () => { S.tijd = 480; S.wet = null; sluit(); S.mensen.forEach(m => { m.x = m.huis[0]; m.y = m.huis[1]; m.binnen = false; m.doet = m.hoed ? 'loop' : 'zoek'; m.klok = 0; m.route = null; m.plek = 0; m.wacht = D.hash(m.x, S.dag) * 4; }); Object.assign(ik, { x: 560, y: 768, r: 'onder', links: false }); };
  const slaap = () => { if (S.dag >= DAGEN) return vergader(); S.dag++; nieuweDag(); doek(`Dag ${S.dag}`, S.dag === DAGEN ? 'Regen. Mensen zien je minder snel. Vanavond om acht uur vergadert het dorp over jou.' : 'Marktdag. Tot een uur staat iedereen op het plein.'); hoedbalk(); };
  const doek = (a, b, d = 2.6) => { const e = $('doek'); e.querySelector('h1').textContent = a; e.querySelector('p').textContent = b; e.hidden = false; S.fase = 'doek'; S.doekT = d; };

  // het einde: wat ze zich herinneren bepaalt wie er voor je opstaat
  const vergader = D.vergader = () => { S.fase = 'einde'; $('praat').hidden = true; $('boek').hidden = true; $('tip').hidden = true; S.tijd = 1200; Object.assign(ik, { x: 560, y: 446, r: 'boven', links: false }); S.mensen.forEach((m, i) => { Object.assign(m, { x: plein[i][0], y: plein[i][1], binnen: false, loopt: false, doet: 'loop' }); kijk(m, ik.x - m.x, ik.y - m.y); }); S.ballon = [];
    const n = Object.keys(S.feiten).length, eigen = S.hoeden.includes('eigen'), k = [['Hoed af. Ik ben het monster, en het spijt me.', () => slot('eerlijk')]];
    if (n >= 3) k.push([`Vertel wat de burgemeester deed (${n} van de 5 geheimen)`, () => slot('waarheid')]); if (S.hoeden.includes('hoog')) k.push(['Zet de hoge hoed op: ik ben hier de baas', () => slot('baas')]); k.push(['Sloop het dorp nog een keer', () => slot('sloop')]);
    toonDoos('Dorpsvergadering', null, `Het hele dorp staat om de put. "Dat monster moet weg!" roept Prul. Iedereen kijkt naar jou.${eigen ? ' Je propeller draait zachtjes.' : ''}`, k); };
  const voorJou = () => S.mensen.filter(m => m.id !== 'prul' && m.goed > m.slecht);
  const slot = soort => { sluit(); const v = voorJou(), n = Object.keys(S.feiten).length, r = []; let kop, t;
    if (soort === 'waarheid') { if (v.length >= 2) { kop = 'De burgemeester loopt rood aan'; t = `Je vertelt van de taart, het hek en je hoedje. ${v.map(m => m.naam.split(' ').pop()).join(', ').replace(/, (?=[^,]*$)/, ' en ')} zeg${v.length > 1 ? 'gen' : 't'}: het klopt. Prul moet het slijm opruimen. Met een lepeltje.`; } else { kop = 'Niemand gelooft je'; t = 'Je vertelt de waarheid, maar je hebt ze te vaak voor de gek gehouden. Een monster met een verhaal blijft een monster.'; } }
    if (soort === 'eerlijk') { if (v.length >= 3) { kop = 'Je mag blijven'; t = 'Het blijft lang stil. Dan zegt iemand: zonder hoed ziet hij er eigenlijk best aardig uit. Het lege huis aan de oostkant is voor jou.'; } else { kop = 'Terug naar het bos'; t = 'Sorry is een mooi begin. Maar te weinig mensen kennen jou echt. Ze kennen alleen de hoeden die je droeg.'; } }
    if (soort === 'baas') { kop = 'Burgemeester Gloop'; t = 'Niemand merkt iets. Prul roept dat hij de echte is, maar hij heeft geen hoed op. Je eerste wet: elke dag honingtaart.'; ik.hoed = 'hoog'; const p = HUISVAN.hoog; p.hoed = null; }
    if (soort === 'sloop') { kop = 'Weer kapot'; t = 'Het was heerlijk. Vijf minuten lang. Daarna was het heel stil, en had niemand meer brood.'; }
    S.mensen.forEach(m => { const g = m.goed - m.slecht; r.push(`${m.naam}: ${m.id === 'prul' && soort === 'waarheid' && v.length >= 2 ? '"Het was maar een klein taartje!"' : soort === 'sloop' ? '"Ik wist het."' : g >= 3 ? '"Jij hoort hier."' : g > 0 ? '"Je valt me mee."' : g === 0 ? '"Wie was jij ook alweer?"' : '"Ik ben niet vergeten wat je deed."'}`); });
    S.einde = { soort, voor: v.length, feiten: n }; $('slotkop').textContent = kop; $('slottekst').textContent = t; const l = $('slotlijst'); l.innerHTML = ''; r.forEach(x => { const li = document.createElement('li'); li.textContent = x; l.append(li); }); $('slotcijfer').textContent = `${v.length} van de 4 dorpelingen staan achter je. ${n} van de 5 geheimen gevonden. ${S.gemaakt} van de ${w.kapot.length} dingen gerepareerd.`; hoedbalk(); $('slot').hidden = false; };

  // opening
  let bladz = 0; const opening = () => { if (bladz >= D.OPENING.length) { $('begin').hidden = true; nieuweDag(); hoedbalk(); doek('Dag 1', 'Zoek uit wat er die nacht is gebeurd. Je hebt drie dagen.'); return; } $('begintekst').textContent = D.OPENING[bladz++]; $('beginknop').textContent = bladz === D.OPENING.length ? 'Naar het dorp' : 'Verder'; klank.praat(); };
  $('beginknop').onclick = () => { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); S.fase = 'opening'; $('titel').hidden = true; opening(); };
  $('opnieuw').onclick = () => location.reload(); $('boekknop').onclick = e => { if (S.fase === 'spel') boekje(); e.target.blur(); };
  addEventListener('keydown', e => { const k = e.key.toLowerCase(); if (/^arrow|^ $/.test(k)) e.preventDefault(); if (e.repeat) return; if (!$('begin').hidden) { if (k === 'e' || k === ' ' || k === 'enter') { e.preventDefault(); $('beginknop').click(); } return; } toets[k] = 1;
    if (S.fase === 'spel' || S.fase === 'einde') { if (/^[1-9]$/.test(k)) { if (gesprek?.keuzes) gesprek.keuzes[k - 1]?.[1](); else if (S.fase === 'spel' && S.hoeden[k - 1]) zetOp(S.hoeden[k - 1]); } }
    if (k === 'e' || k === ' ' || k === 'enter') { e.preventDefault(); doeE(); } if (k === 'f') doeF(); if (k === 'q' && !gesprek && ik.hoed) zetOp(ik.hoed); if (k === 'b' && S.fase === 'spel') boekje(); if (k === 'm') { stil = !stil; meld(stil ? 'Geluid uit' : 'Geluid aan', 1.5); } });
  addEventListener('keyup', e => { delete toets[e.key.toLowerCase()]; }); addEventListener('blur', () => { for (const k in toets) delete toets[k]; });

  // bewoners
  const loopNaar = (m, X, Y, v, dt) => { if (!m.route) { m.route = w.pad(m.x, m.y, X, Y) || []; } while (m.route.length && Math.hypot(m.route[0][0] - m.x, m.route[0][1] - m.y) < 3) m.route.shift(); if (!m.route.length) { m.loopt = false; return true; } const d = m.route[0], a = d[0] - m.x, b = d[1] - m.y, l = Math.hypot(a, b), s = Math.min(l, v * dt); m.x += a / l * s; m.y += b / l * s; kijk(m, a, b); m.loopt = true; m.f += dt * v / 5; return false; };
  const bewoner = (m, dt) => {
    if (gesprek?.m === m) { m.loopt = false; return; } m.klok -= dt;
    if (S.tijd >= 1260 && !m.binnen) { if (m.doet !== 'huis') { m.doet = 'huis'; m.route = null; } if (loopNaar(m, m.huis[0], m.huis[1], 52, dt)) m.binnen = true; return; } if (m.binnen) return;
    const kaal = !ik.hoed, zie = ziet(m, ik);
    if (kaal && zie && !kent(m) && m.doet !== 'vlucht') { schrik(m); return; }
    if (m.doet === 'vlucht') { if (m.klok <= 0 || loopNaar(m, m.huis[0], m.huis[1], 74, dt)) { if (m.klok <= 0) { m.doet = m.hoed ? 'loop' : 'zoek'; m.route = null; m.wacht = 1; } else { m.loopt = false; kijk(m, ik.x - m.x, ik.y - m.y); } } return; }
    if (!m.hoed && ik.hoed === m.eigen && m.klok <= 0 && ziet(m, ik, 100)) { if (m.doet !== 'jaag') { m.doet = 'jaag'; m.jaagT = 7; m.her = 0; roep(m, D.PRAAT[m.id].ik, 3); klank.fout(); } }
    if (m.doet === 'jaag') { m.jaagT -= dt; if (ik.hoed !== m.eigen || m.jaagT <= 0) { m.doet = 'zoek'; m.klok = 5; m.route = null; return; } if (afst(m, ik) < 15) return terug(m); if ((m.her -= dt) <= 0) { m.route = null; m.her = .5; } loopNaar(m, ik.x, ik.y, 80, dt); return; }
    if (m.wacht > 0) { m.wacht -= dt; m.loopt = false; if (m.wacht <= 0) m.route = null; return; }
    const baas = m.hoed && HUISVAN[m.hoed] || m, deel = S.tijd < 720 ? 0 : S.tijd < 1020 ? 1 : 2, i = S.mensen.indexOf(m), pl = S.wet === 'plein' || (S.dag === 2 && S.tijd < 780) ? [plein[i]] : baas.dagdeel[deel], d = pl[m.plek % pl.length];
    if (loopNaar(m, d[0], d[1], m.hoed ? 34 : 44, dt)) { m.plek++; m.wacht = 3 + D.hash(S.t * 10, m.x) * 5; m.r = ['onder', 'rechts', 'boven', 'rechts'][Math.floor(D.hash(S.t * 13, m.y) * 4)]; m.links = D.hash(S.t * 7, m.y) > .5; for (const q of S.mensen) if (q !== m && !q.binnen && afst(q, m) < 46 && q.hoed) { const v = m.gevoel[q.hoed] || 0; if (v) { roep(m, v > 0 ? '♥' : 'Hmpf!'); kijk(m, q.x - m.x, q.y - m.y); } } }
  };
  const doel = () => { if (!S.hoeden.length && !S.nieuws.length) return 'Sluip achter iemand en pak een hoed (F)'; const n = Object.keys(S.feiten).length; if (S.hoeden.includes('eigen')) return 'Ga naar de put en roep het dorp bij elkaar'; if (S.feiten.prul) return 'Ga als smid naar de deur van het raadhuis'; if (!n) return 'Praat met iedereen. Elke hoed hoort iets anders (B: boekje)'; return `Zoek uit wat er gebeurde: ${n} van de 5 geheimen (B)`; };

  D.stap = dt => {
    S.t += dt; muziek(dt); if ((meldT -= dt) <= 0) $('meld').hidden = true; S.ballon = S.ballon.filter(b => (b.tijd -= dt) > 0);
    if (D.hash(S.t * 60, 5) < dt * 5) { const r = D.rook[Math.floor(D.hash(S.t * 77, 6) * D.rook.length)]; S.rook.push({ x: r[0], y: r[1], l: 0 }); } S.rook = S.rook.filter(r => (r.l += dt) < 4);
    if (S.fase === 'doek') { if ((S.doekT -= dt) <= 0) { $('doek').hidden = true; S.fase = 'spel'; } return; } ik.f += dt * 3; if (S.fase !== 'spel') return;
    if (gesprek && !gesprek.m) return; if (!$('boek').hidden) return;
    if (!gesprek) S.tijd += dt * 2.4; if (S.dag === DAGEN && S.tijd >= 1200) return vergader(); if (S.tijd >= 1439) return slaap();
    let dx = (toets.d || toets.arrowright ? 1 : 0) - (toets.a || toets.arrowleft ? 1 : 0), dy = (toets.s || toets.arrowdown ? 1 : 0) - (toets.w || toets.arrowup ? 1 : 0); if (gesprek) dx = dy = 0;
    ik.loopt = !!(dx || dy); if (ik.loopt) { const v = 92 * dt / Math.hypot(dx, dy); let om = 0; if (!plaats(ik, dx * v, dy * v)) for (const n of [4, 8]) if (!om) for (const e of [1, -1]) if (dx ? !dy && vrij(ik.x + dx * v, ik.y + e * n) && plaats(ik, 0, e * v) : vrij(ik.x + e * n, ik.y + dy * v) && plaats(ik, e * v, 0)) { om = 1; break; } kijk(ik, dx * 1.01, dy); ik.f += dt * 7; }
    if (!gesprek) for (const m of S.mensen) bewoner(m, dt);
  };
  // kleur van de lucht per uur
  const uur = [[0, '#3a4588'], [5, '#4a5296'], [7, '#ffd0b0'], [9, '#fff6e4'], [15, '#fff8ea'], [18, '#ffc890'], [20, '#8a70a8'], [22, '#3f4a8c'], [24, '#3a4588']];
  const lucht = u => { let i = 1; while (uur[i][0] < u) i++; const a = uur[i - 1], b = uur[i]; return D.mix(D.rgb(a[1]), D.rgb(b[1]), (u - a[0]) / (b[0] - a[0])); };
  D.teken = () => {
    const cx = Math.round(Math.max(0, Math.min(D.WW - W, (S.cam ? S.cam[0] : ik.x) - W / 2))), cy = Math.round(Math.max(0, Math.min(D.WH - H, (S.cam ? S.cam[1] : ik.y - 20) - H / 2)));
    g.drawImage(w.grond, -cx, -cy);
    // glinstering op het water
    for (let i = 0; i < 90; i++) { const x = 700 + D.hash(i, 1, 90) * 190 | 0, y = 488 + D.hash(i, 2, 90) * 100 | 0; if (w.isWater[y * D.WW + x] !== 1 || w.isWater[y * D.WW + x + 7] !== 1) continue; const q = Math.sin(S.t * 1.4 + i * 1.7); if (q > .1) { g.fillStyle = q > .75 ? '#e4fbf4' : '#8fd4d8'; const l = 2 + q * 5 | 0; g.fillRect(x - cx, y - cy, l, 1); } }
    const wez = [...S.mensen.filter(m => !m.binnen && S.fase !== 'titel' && S.fase !== 'opening').map(m => ({ voet: m.y, m })), { voet: ik.y, m: ik, gloop: 1 }].sort((a, b) => a.voet - b.voet); let k = 0;
    const wezen = o => { const m = o.m, X = Math.round(m.x) - cx, Y = Math.round(m.y) - cy; g.fillStyle = 'rgba(27,42,99,.32)'; const b = o.gloop ? 14 : 8; g.fillRect(X - b + 2, Y - 3, b * 2 - 2, 4); g.fillRect(X - b, Y - 2, b * 2 + 2, 2); const s = o.gloop ? D.gloop[m.r] : m.beeld[m.r], c = s[Math.floor(o.gloop ? m.f : m.loopt ? m.f : 0) % s.length], ow = c.width >> 1, oh = c.height - 2; const hh = m.hoed && D.hoeden[m.hoed], hy = o.gloop ? Y - 22 + Math.round(Math.sin(Math.floor(m.f) % 6 / 6 * Math.PI * 2) * 2) : Y - 25 - (m.loopt && Math.floor(m.f) & 1 ? 1 : 0); g.save(); g.translate(X, 0); if (m.links) g.scale(-1, 1); g.drawImage(c, -ow, Y - oh); if (hh) g.drawImage(hh, -12, hy - 13); g.restore(); };
    for (const d of w.dingen) { while (k < wez.length && wez[k].voet <= d.voet) wezen(wez[k++]); const x = d.x - cx, y = d.y - cy, c = d.c; if (x > W || y > H || x + c.width < 0 || y + c.height < 0) continue; const achter = !d.huis && c.height > 60 && ik.y < d.voet && ik.y > d.voet - 62 && Math.abs(ik.x - d.x - c.width / 2) < 26; if (achter) g.globalAlpha = .5; if (d.wieg && c.height > 30) { const s = Math.round(Math.sin(S.t * 1.1 + d.x * .05) * .8), hh = c.height * .55 | 0; g.drawImage(c, 0, hh, c.width, c.height - hh, x, y + hh, c.width, c.height - hh); g.drawImage(c, 0, 0, c.width, hh, x + s, y, c.width, hh); } else g.drawImage(c, x, y); g.globalAlpha = 1; }
    while (k < wez.length) wezen(wez[k++]);
    for (const r of S.rook) { const s = 3 + r.l * 2.2 | 0; g.globalAlpha = .5 * (1 - r.l / 4); g.fillStyle = '#f4ece8'; const X = r.x - cx + Math.sin(r.l * 1.3 + r.x) * 3 + r.l * 4 | 0, Y = r.y - cy - r.l * 11 | 0; g.fillRect(X - s / 2 | 0, Y - (s >> 1) + 1, s, s - 2); g.fillRect((X - s / 2 | 0) + 1, Y - (s >> 1), s - 2, s); } g.globalAlpha = 1;
    if (S.dag === 3 && S.fase !== 'einde') { g.fillStyle = 'rgba(214,236,250,.75)'; for (let i = 0; i < 260; i++) { const q = D.hash(i, 1, 99), x = ((q * 900 - S.t * 60 - cx) % W + W) % W, y = ((D.hash(i, 2, 99) * 700 + S.t * (330 + q * 90) - cy) % H + H) % H; g.fillRect(x | 0, y | 0, 1, 6); if (i % 3 === 0) { const X = ((D.hash(i, S.t * 5 | 0, 98) * D.WW - cx) % W + W) % W; g.fillRect(X | 0, D.hash(i, S.t * 5 | 0, 97) * H | 0, 3, 1); } } }
    // licht: kleur van het uur, wolkenschaduw, lampen
    const u = S.tijd / 60, L = S.dag === 3 ? D.mix(lucht(u), [120, 140, 185], .5) : lucht(u), nacht = Math.max(0, Math.min(1, (200 - L[2] * .4 - L[0] * .6) / 90)); lg.globalCompositeOperation = 'source-over'; lg.fillStyle = `rgb(${L.map(v => v | 0)})`; lg.fillRect(0, 0, W >> 1, H >> 1);
    if (nacht < .5) { lg.fillStyle = 'rgba(90,110,190,.17)'; for (let i = 0; i < 4; i++) { const X = ((i * 420 + S.t * 9) % 1700 - 250 - cx) / 2, Y = (D.hash(i, 9) * 700 - cy) / 2; [[0, 0, 62, 26], [44, 12, 48, 20], [-42, 14, 44, 18]].forEach(e => { lg.beginPath(); lg.ellipse(X + e[0], Y + e[1], e[2], e[3], 0, 0, 7); lg.fill(); }); } }
    if (nacht > 0) { lg.globalCompositeOperation = 'lighter'; for (const l of w.lampen) { if (l.uit) continue; const X = (l.x - cx) / 2, Y = (l.y + (l.raam ? 8 : 14) - cy) / 2, r = l.r; if (X < -r || Y < -r || X > W / 2 + r || Y > H / 2 + r) continue; const q = lg.createRadialGradient(X, Y, 1, X, Y, r); q.addColorStop(0, `rgba(255,205,130,${.85 * nacht})`); q.addColorStop(.45, `rgba(205,140,95,${.36 * nacht})`); q.addColorStop(1, 'rgba(120,50,60,0)'); lg.fillStyle = q; lg.fillRect(X - r, Y - r, r * 2, r * 2); } }
    g.globalCompositeOperation = 'multiply'; g.imageSmoothingEnabled = true; g.drawImage(licht, 0, 0, W, H); g.imageSmoothingEnabled = false; g.globalCompositeOperation = 'lighter';
    if (nacht > 0) for (const l of w.lampen) { if (l.uit) continue; g.globalAlpha = nacht * (l.raam ? .5 : .75); g.fillStyle = '#ffb648'; const a = l.raam ? 6 : 3; g.fillRect(l.x - cx - a | 0, l.y - cy - a | 0, a * 2, a * 2); } g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
    D.kader(cx, cy);
  };
  const lagen = $('ballonnen'); D.kader = (cx, cy) => {
    const X = x => (x - cx) / W * 100 + '%', Y = y => (y - cy) / H * 100 + '%', spel = S.fase === 'spel' && !gesprek, { m, p } = spel ? kies() : {}, tip = $('tip'), r = [];
    if (m) { const zie = ziet(m, ik); if (!(rol() === 'geen' && !kent(m))) r.push('E: praten'); if (m.hoed) r.push(zie ? 'Pas op: ziet je!' : 'F: pak hoed'); else if (ik.hoed) r.push('F: zet jouw hoed op'); tip.style.left = X(m.x); tip.style.top = Y(m.y - 46); } else if (p) { r.push('E: ' + p.t); tip.style.left = X(ik.x); tip.style.top = Y(ik.y - 50); }
    tip.hidden = !r.length; const tt = r.join('   '); if (tip.textContent !== tt) tip.textContent = tt;
    while (lagen.children.length < S.ballon.length) { const e = document.createElement('div'); e.className = 'ballon'; lagen.append(e); } [...lagen.children].forEach((e, i) => { const b = S.ballon[i]; e.hidden = !b || b.o.binnen; if (b) { if (e.textContent !== b.tekst) e.textContent = b.tekst; e.style.left = X(b.o.x); e.style.top = Y(b.o.y - 38); } });
    const mi = Math.floor(S.tijd / 10) * 10; $('klok').textContent = `Dag ${S.dag}  ${String(mi / 60 | 0).padStart(2, '0')}:${String(mi % 60).padStart(2, '0')}`; $('doel').textContent = doel(); $('hand').textContent = S.hand ? 'In je hand: ' + GAVE[S.hand] : ''; $('hand').hidden = !S.hand; $('onder').hidden = $('toetsen').hidden = !!gesprek; $('hud').hidden = S.fase === 'titel' || S.fase === 'opening' || !$('slot').hidden;
  };
  const pas = () => { const s = Math.min(innerWidth / W, innerHeight / H), v = $('v'); v.style.width = W * s + 'px'; v.style.height = H * s + 'px'; v.style.fontSize = 7 * s + 'px'; }; addEventListener('resize', pas); pas(); hoedbalk();
  let vorig = 0; const rond = t => { if (!S.pauze) { if (S.fase === 'titel' || S.fase === 'opening') { S.cam = [560 + Math.sin(S.t * .06) * 90, 400]; S.tijd = 1300; } else S.cam = null; D.stap(Math.min(.05, (t - vorig) / 1000)); D.teken(); } vorig = t; requestAnimationFrame(rond); }; requestAnimationFrame(rond);
})();
