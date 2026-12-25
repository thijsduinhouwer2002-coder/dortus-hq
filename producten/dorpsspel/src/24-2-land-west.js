// Ontdekkingen aan de westkant: pomp, egel onder een kistje, sok aan de waslijn, hooiwagen, droge sloot met kikkers, katten op een muurtje, beeld zonder hoofd.
// Schuiven doe je in PLEK hieronder. sok en hooi horen bij de waslijn en de hooiwagen die 20-wereld.js neerzet: schuiven die, zet dan hier dezelfde plek neer.
Object.assign(D.land.PLEK, {
  pomp: [694, 424],                                  // midden onder, de bak staat rechts
  egelkist: [420, 372], egelkist2: [370, 384],       // de egel loopt heen en weer tussen deze twee
  sok: [128, 566],                                   // de waslijn van Kaat
  hooi: [166, 860],                                  // de hooiwagen
  kikkersloot: [176, 732],                           // midden van de sloot
  kattenmuur: [702, 312],
  beeld: [848, 690],
});
(() => {
  const L = D.land, w = D.wereld, T = D.T, P = L.PLEK, S = () => D.S || {}, ik = () => D.S.ik, ver = (x, y) => Math.hypot(ik().x - x, ik().y - y), klem = (v, a, b) => Math.max(a, Math.min(b, v)), glad = t => t * t * (3 - 2 * t);
  const klink = (n, o = {}) => { try { window.Geluid.speel(n, { ruimte: 'dorp', ...o }); } catch (e) { /* dan zonder */ } };
  const spiegel = c => { const n = D.mk(c.width, c.height), g = n.getContext('2d'); g.translate(c.width, 0); g.scale(-1, 1); g.drawImage(c, 0, 0); return n; }, paar = c => [c, spiegel(c)];
  const uitTekst = (l, pal, rand = true) => doe(Math.max(...l.map(r => r.length)) + 2, l.length + 2, p => p.tekst(1, 1, l, pal), rand);
  const NIKS = D.mk(1, 1), ALTIJD = () => true;
  // een ding met een eigen 'weg' telt niet mee in de bewaarde spellen. Alles hier krijgt dat dus
  const zet = (naam, c, o = {}) => L.zet(naam, c, { als: ALTIJD, ...o });
  const los = (naam, c, voet) => { const d = { naam: 'land-' + naam, c, x: 0, y: 0, voet, wieg: 0, uit: true }; Object.defineProperty(d, 'weg', { get: () => d.uit, set: () => { }, enumerable: true, configurable: true }); w.dingen.push(d); return d; };
  const verzet = (d, v) => { if (Math.abs(d.voet - v) < .7) return; const l = w.dingen; l.splice(l.indexOf(d), 1); d.voet = v; let i = l.findIndex(q => q.voet > v); if (i < 0) i = l.length; l.splice(i, 0, d); };
  // even later iets denken. Niet met M.straks: daar past er maar een in, en die is van het verhaal
  let gedachte = null; const straks = (t, l, als) => { gedachte = { t, l, als }; }; L.tik((dt, s, M) => { if (!gedachte || (gedachte.t -= dt) > 0) return; const q = gedachte; gedachte = null; if (!q.als || q.als()) M.denk(q.l); });
  const dag = s => s.stap[0] !== 'n', kan = s => dag(s) && !bezig && !s.ik.weg && !s.zit;

  // ================= Gloop die ergens in of op springt. Er is er hooguit een bezig, en alles wat ertussen komt zet hem meteen weer op de grond
  let bezig = null;
  const spring = (naar, hoog, duur) => ({ van: [ik().x, ik().y, ik().hop || 0], naar, hoog, duur, t: 0 });
  const vlieg = (q, dt) => { const i = ik(); q.t += dt; const u = Math.min(1, q.t / q.duur), h = q.van[2] + (q.naar[2] - q.van[2]) * u; i.x = q.van[0] + (q.naar[0] - q.van[0]) * u; i.y = q.van[1] + (q.naar[1] - q.van[1]) * u; i.hop = h + Math.sin(u * Math.PI) * q.hoog; return u >= 1; };
  const stilte = () => { const s = S(); s.ballon = s.ballon.filter(b => b.o !== s.ik); gedachte = null; };   // een oude gedachte zou precies voor het beeld hangen
  // onderweg en in het hooi doet E even niets, ook niet voor de hond die ernaast staat
  L.doe('hooi', { t: null, r: 900, voor: 2000, als: () => !!bezig && !(bezig.p === P.beeld && bezig.fase === 1), f: () => { } });
  const klaarmet = () => { const b = bezig, i = ik(); if (!b) return; bezig = null; i.hop = 0; if (b.weg) i.weg = false; b.eind?.(); const s = S(); if (s.fase === 'spel' && !s.kamer && !s.oord && Math.hypot(i.x - b.p[0], i.y - b.p[1]) < 90) [i.x, i.y] = D.motor.zoekVrij(...b.terug); };
  const stoor = s => bezig && (s.fase !== 'spel' || s.zwart || s.kamer || s.oord || D.praatNu?.() || bezig.weg && !s.ik.weg || !bezig.weg && s.ik.weg);
  { let gemeld = 0; const oud = D.opknap.tik; D.opknap.tik = (...a) => { if (!gemeld && D.bewaar) { gemeld = 1; D.bewaar.erbij('landwest', () => bezig?.weg ? false : { n: 0 }, () => { D.S.ik.hop = 0; }); } if (stoor(S())) klaarmet(); return oud(...a); }; }   // deze loopt altijd, ook tijdens een gesprek of een zwart beeld

  // ---- wat Gloop op zijn kop heeft: een sok of stro. De plek rekent zich elk beeld uit, dus het loopt nooit achter
  const opkop = (naam, c, diep) => { const d = los(naam, c, 3); d.af = 0; const stand = () => { const i = ik(), [ox, top] = D.gloop.kruin(i.r, i.f, i.loopt), b = i.bol > 0 ? Math.round(Math.sin(i.bol * Math.PI) * 3) : 0; return [Math.round(i.x) + (i.links ? -ox : ox - 1), Math.round(i.y) - 32 - Math.round(i.hop || 0) + Math.round(top + b * (1 - top / 34)) + diep]; };
    Object.defineProperties(d, { x: { get: () => d.vast ? d.vast[0] : stand()[0] - (d.c.width >> 1), set: () => { }, enumerable: true }, y: { get: () => d.vast ? d.vast[1] : stand()[1] - d.c.height + 2, set: () => { }, enumerable: true } });
    Object.defineProperty(d, 'weg', { get: () => d.uit || !d.vast && (ik().weg || !!S().kamer), set: () => { }, enumerable: true }); d.stand = stand; return d; };

  // ================= 1. de pomp
  { const IJ = ['#234a50', '#2f6a62', '#468a7c', '#78b8a0', '#b4dcc4'], ST = ['#5a5870', '#777a90', '#9b9eae', '#c3c6ca'];
    // zwengel: 0 rust (omlaag), 1 halverwege, 2 omhoog. water: 0 geen, 1 en 2 stromend
    const maak = (zw, wat) => doe(48, 48, p => {
      p.rect(8, 41, 16, 4, ST[1]).rect(8, 41, 16, 1, ST[3]).rect(8, 44, 16, 1, ST[0]).rect(14, 41, 1, 4, ST[0]);
      const E2 = [[4, 27], [2, 19], [4, 9]][zw]; for (let i = 0; i <= 14; i++) { const u = i / 14, x = Math.round(13 + (E2[0] - 13) * Math.sin(u * 1.57)), y = Math.round(13 + (E2[1] - 13) * (1 - Math.cos(u * 1.57))); p.rect(x, y, 2, 2, IJ[1]).set(x, y, IJ[3]); } p.rect(E2[0] - 1, E2[1], 3, 3, '#a86f4a').rect(E2[0] - 1, E2[1], 3, 1, '#e0ac74');
      p.rect(12, 11, 8, 30, IJ[2]).rect(12, 11, 2, 30, IJ[3]).rect(18, 11, 2, 30, IJ[1]).rect(11, 37, 10, 4, IJ[2]).rect(11, 37, 10, 1, IJ[4]).rect(20, 38, 1, 3, IJ[1]).rect(11, 24, 10, 2, IJ[2]).rect(11, 24, 10, 1, IJ[4]).rect(11, 26, 10, 1, IJ[0]);
      p.rect(11, 9, 10, 3, IJ[2]).rect(11, 9, 10, 1, IJ[4]).rect(11, 11, 10, 1, IJ[0]).rect(13, 6, 6, 3, IJ[2]).rect(13, 6, 3, 1, IJ[4]).rect(15, 3, 2, 3, IJ[3]).rect(17, 4, 1, 2, IJ[1]);
      p.rect(20, 17, 10, 4, IJ[2]).rect(20, 17, 10, 1, IJ[4]).rect(20, 20, 8, 1, IJ[0]).rect(28, 18, 3, 5, IJ[2]).rect(28, 18, 1, 5, IJ[3]).rect(30, 19, 1, 4, IJ[1]);
      // de stenen bak
      p.rect(23, 33, 21, 12, ST[1]).rect(23, 33, 21, 2, ST[3]).rect(23, 35, 3, 10, ST[2]).rect(41, 36, 3, 9, ST[0]).rect(23, 44, 21, 1, ST[0]).rect(31, 39, 5, 1, ST[0]).rect(35, 40, 1, 3, ST[0]).rect(25, 34, 17, 2, '#3b7fa8').rect(26, 34, 7, 1, '#8fd4d8'); p.rect(23, 42, 4, 2, '#5a9e50').rect(24, 41, 2, 1, '#7dbb52').rect(40, 43, 3, 1, '#3f7d50');
      if (wat) { for (let y = 23; y < 34; y++) p.rect(28, y, 2, 1, (y + wat * 2) % 4 < 2 ? '#e4fbf4' : '#a8dfe8').set(30, y, '#5fb0c2'); p.rect(wat === 1 ? 25 : 27, 33, 6, 1, '#e4fbf4').rect(wat === 1 ? 33 : 24, 32, 1, 1, '#c8ecec').rect(wat === 1 ? 26 : 34, 31, 1, 1, '#ffffff'); } });
    const B = [0, 1, 2].map(z => [0, 1, 2].map(q => maak(z, q))); L.ruim(P.pomp[0] - 26, P.pomp[1] - 14, 54, 26); const d = zet('pomp', B[0][0], { b: [38, 8] });
    const plas = [[6, 2], [10, 3], [14, 5]].map(([a, b]) => doe(32, 14, p => { for (let y = -b; y <= b; y++) for (let x = -a; x <= a; x++) { const q = Math.hypot(x / (a + .4), y / (b + .4)) + (D.noise((x + 40) / 4, (y + 20) / 3, 90) - .5) * .3; if (q < 1) p.set(16 + x, 7 + y, q > .78 ? '#3f6f64' : y < -b * .3 ? '#3b7fa8' : '#4f9cbc'); } p.rect(16 - (a >> 1), 6, a >> 1, 1, '#8fd4d8'); }, false));
    const pl = zet('pomp', NIKS, { plat: 1, dx: 12, dy: 6 }); let t = 0, n = 0, droog = 0; const px = pl.x, py = pl.y;
    const slag = (s, M) => { t = 1.25; ik().bol = 1; klink('kraak', { toon: 1.7, volume: .7 }); n++; if (n % 3 === 0) straks(1.1, ['Een druppel olie en hij piept niet meer.', 'Koud water. Mijn voeten zijn nu ook schoon.']); };
    L.doe('pomp', { t: 'pompen', dy: 4, r: 34, voor: -8, hoog: 46, als: s => dag(s) && t <= 0 && !bezig && !s.ik.weg, f: slag });
    L.tik(dt => { if (droog > 0 && (droog -= dt) <= 0) { n = 0; pl.c = NIKS; } if (t <= 0) return; const was = t; t -= dt; if (was > .85 && t <= .85) { klink('kraak', { toon: 2.05, volume: .5 }); klink('plonsklein', { volume: .7 }); } const z = t > 1.1 ? 1 : t > .85 ? 2 : t > .72 ? 1 : 0, f = t < .85 && t > .1 ? 1 + ((t * 12 | 0) & 1) : 0; d.c = B[z][f];
      if (was > .4 && t <= .4 && n >= 3) { const c = plas[Math.min(2, n - 3)]; Object.assign(pl, { c, x: px - 16, y: py - 7 }); droog = 100; } if (t <= 0) d.c = B[0][0]; }); }

  // ================= 2. het appelkistje met de egel
  { const kist = v => doe(26, 19, p => { p.rect(2, 2, 22, 5, '#c98f5a').rect(2, 2, 22, 1, '#f3cc92').rect(2, 4, 22, 1, '#8f5a42').rect(2, 7, 22, 10, '#a86f4a'); for (const y of [7, 12]) p.rect(2, y, 22, 4, '#b67e54').rect(2, y, 22, 1, '#e0ac74').rect(2, y + 4, 22, 1, '#4a2c38'); p.rect(2, 7, 3, 10, '#c98f5a').rect(2, 7, 1, 10, '#f0cb92').rect(21, 7, 3, 10, '#8f5a42').rect(3, 9, 1, 1, '#4b4f68').rect(22, 9, 1, 1, '#4b4f68').rect(3, 14, 1, 1, '#4b4f68').rect(22, 14, 1, 1, '#4b4f68'); if (v) p.rect(9, 7, 1, 4, '#8f5a42').rect(15, 12, 3, 1, '#c98f5a'); else p.tekst(9, 7, ['...gg..', '.rrgrr.', 'rRrrrrr', 'rrrrrrd', 'rrrrrdd', '.rrrdd.'], { r: '#d8405c', R: '#ffbcd0', d: '#96384e', g: '#4f9a50' }); });
    const appel = doe(8, 8, p => p.tekst(1, 1, ['..g...', '.rrrr.', 'rRrrrd', 'rrrrdd', '.rrdd.'], { r: '#d8405c', R: '#ffbcd0', d: '#96384e', g: '#6b4038' }));
    const EP = { s: '#5f4238', S: '#b8926c', t: '#8a6450', f: '#ecca9f', k: '#2a2140', p: '#a8785a' }, romp = ['...S.S.S.....', '..sStSsSs....', '.StsSsStsS...', 'sSsStsSsSsf..', 'StsSsStsSffkf', 'sSsStsSsffffk', '.ssssssfffff.'], egel = [['..pp...pp....'], ['.pp.....pp...'], ['...p...p.....']].map(q => paar(uitTekst([...romp, ...q], EP)));
    const gat = doe(24, 9, p => { for (let y = 0; y < 9; y++) for (let x = 0; x < 24; x++) { const q = Math.hypot((x - 11.5) / 11.5, (y - 4) / 4.4); if (q < 1) p.set(x, y, q > .8 ? '#3f8650' : D.hash(x, y, 91) > .7 ? '#8f6452' : '#6f4a48'); } }, false);
    const N = ['egelkist', 'egelkist2'], K2 = N.map((n, i) => { L.ruim(P[n][0] - 18, P[n][1] - 14, 36, 22); const g = zet(n, gat, { plat: 1, dy: 1, voet: 2.6 }), d = zet(n, kist(i), { b: [20, 7] }); return { d, g, y0: d.y, h: 0, op: 0, tot: 9 }; }), B2 = los('egel', egel[0][0], 300);
    zet('egelkist', appel, { dx: 17, dy: 2, schaduw: false }); zet('egelkist', appel, { dx: 14, dy: 6, schaduw: false }); zet('egelkist2', appel, { dx: -16, dy: 3, schaduw: false });
    let e = null; const waar = () => D.land.geheugen().egel ? 1 : 0;
    const til = i => (s, M) => { K2[i].op = 1.5; K2[i].tot = 9; ik().bol = .7; klink('kist', { volume: .5, toon: 1.2 }); if (waar() !== i) return M.denk(['Leeg. Dan zit hij in het andere.']); D.land.geheugen().egel = 1 - i; e = { i, t: 0, x: P[N[i]][0], y: P[N[i]][1] + 1, naar: 1 - i, u: 0 }; straks(.7, ['O, bezet. Neem je tijd.', 'Sorry. Ik wist niet dat je thuis was.']); };
    N.forEach((n, i) => L.doe(n, { t: 'optillen', dy: 3, r: 27, voor: -8, als: s => dag(s) && !e && !bezig && !s.ik.weg && K2[0].op <= 0 && K2[1].op <= 0, f: til(i) }));
    L.tik(dt => { for (const k of K2) { if (k.op <= 0 && k.h <= 0) continue; const was = k.h; k.op -= dt; k.h = klem(k.h + (k.op > 0 ? 34 : -42) * dt, 0, k.tot); k.d.y = k.y0 - Math.round(k.h); if (was > 0 && k.h <= 0) klink('plankleg', { volume: .35, toon: 1.3 }); }
      if (!e) return; const a = P[N[e.i]], z = P[N[e.naar]]; e.t += dt; if (e.t < .9) { K2[e.i].op = Math.max(K2[e.i].op, .5); } else { // eerst naar voren onder de rand uit, dan om de kist heen naar de andere
        const r = [[a[0], a[1] + 9], [z[0], z[1] + 9], [z[0], z[1] - 1]], q = r[e.u], l = Math.hypot(q[0] - e.x, q[1] - e.y), v = 15 * dt; if (l <= v) { [e.x, e.y] = q; e.u++; } else { e.x += (q[0] - e.x) / l * v; e.y += (q[1] - e.y) / l * v; } K2[e.i].op = Math.max(K2[e.i].op, e.u < 1 ? .3 : 0); if (e.u === 1 && l < 16 || e.u === 2) { K2[e.naar].op = .3; K2[e.naar].tot = 3; } }
      const gaat = e.t > .9, li = z[0] < a[0] ? 1 : 0; B2.uit = e.u > 2; if (B2.uit) { e = null; return; } B2.c = egel[gaat ? 1 + ((e.t * 6 | 0) & 1) : 0][li]; B2.x = Math.round(e.x) - 7; B2.y = Math.round(e.y) - 9; verzet(B2, e.y - .3 - (e.u === 2 ? 1 : 0)); }); }

  // ================= 3. de waslijn: loop eronderdoor en je neemt een sok mee
  { const [X, Y] = P.sok, SP = { y: '#f0b23c', Y: '#ffd878', w: '#fff4d8', r: '#c8505c', R: '#96384e' }, hang = uitTekst(['Yyyy', 'wwww', 'Yyyy', 'wwww', 'Yyyy', 'wwwwr', 'Yyyyrr', '.rrrrR'], SP), kop = uitTekst(['.........rr.', '...Yyyyyrrrr', '..wwwwwwwrrR', '.YYyyyyyy.R.', '.wwwwwwwww..', 'YYyyyyyyyyy.'], SP), plat = uitTekst(['.........rr', 'YwYywywyrrr', 'YwyywywyrR.'], SP);
    // het ene botsvak van de lijn wordt twee palen, dan kun je eronderdoor
    const vak = w.bots.find(b => b[2] === 58 && b[3] === 4 && b[0] === X - 29 && b[1] === Y - 4); if (vak) { vak[2] = 6; w.bots.push([X + 23, Y - 4, 6, 4]); }
    let st = 0, t = 0; zet('sok', hang, { voet: Y + .1, schaduw: false, ox: 0, oy: 0, dx: 5, dy: -24, als: () => st === 0 }); const d = opkop('sokkop', kop, 3);
    const terug = () => { st = 0; d.uit = true; d.vast = null; };
    L.tik((dt, s, M) => { const i = ik(); if (st === 0) { if (dag(s) && !bezig && !i.weg && !i.hoed && Math.abs(i.x - X) < 23 && Math.abs(i.y - Y + 2) < 4 && i.loopt) { st = 1; t = 0; d.uit = false; d.vast = null; d.c = kop; i.bol = .8; klink('hoedop'); straks(.8, ['Eentje maar. Waar is de andere?', 'Hij is nog nat.'], () => st === 1); } return; }
      if (st === 1) { t += dt; verzet(d, i.y + 4); if (t > 3.6 || i.hoed) { const [a, b] = d.stand(); st = 2; t = 0; d.v = [a + (i.links ? 4 : -4), b, i.y + 1, i.links ? 1 : -1]; klink('hoedaf', { volume: .7 }); } }
      if (st === 2) { t += dt; const u = Math.min(1, t / .45), [a, b, g, r] = d.v; d.c = u < 1 ? kop : plat; d.vast = [Math.round(a + r * u * 11) - (d.c.width >> 1), Math.round(b + (g - b) * u * u - Math.sin(u * Math.PI) * 5) - d.c.height + 2]; verzet(d, u < 1 ? i.y + 4 : g); if (u >= 1) st = 3; }
      if (st === 3 && ver(X, Y) > 380 && Math.hypot(i.x - d.vast[0], i.y - d.vast[1]) > 380) terug(); }); }   // uit beeld hangt hij weer aan de lijn

  // ================= 4. de hooiwagen
  const HK = ['#8f5a34', '#dca544', '#f4cd62', '#ffe99a'];
  { const [X, Y] = P.hooi, wagen = w.dingen.find(d => d.c?.width === 66 && d.voet === Y && Math.abs(d.x + 33 - X) < 3), bx = wagen ? wagen.x : 0;
    const ogen = [1, 0].map(o => doe(20, 11, p => { for (let y = 0; y < 11; y++) for (let x = 0; x < 20; x++) { const q = Math.hypot((x - 9.5) / 9, (y - 5) / 4.8) + (D.hash(x, y, 93) - .5) * .25; if (q < 1) p.set(x, y, q > .75 ? '#8f5a34' : '#54313a'); } for (const x of [4, 11]) if (o) p.rect(x, 3, 5, 5, '#fffdf0').rect(x + 1, 2, 3, 7, '#fffdf0').rect(x + (x < 9 ? 2 : 1), 4, 3, 3, '#1c2440').set(x + (x < 9 ? 2 : 1), 4, '#ffffff'); else p.rect(x, 5, 5, 1, '#e0509c'); }, false));
    const kijk = los('hooiogen', ogen[0], Y + .2); kijk.x = X - 8; kijk.y = Y - 35;
    // stro op zijn kop, in vijf standen van veel naar weinig
    const SPR = [[2, 6, 9, 3], [8, 7, 17, 4], [6, 8, 13, 1], [4, 3, 13, 7], [10, 8, 16, 7], [1, 8, 8, 7], [12, 5, 19, 8], [9, 2, 11, 7]], bos = [8, 6, 4, 3, 1].map(n => doe(22, 12, p => { SPR.slice(0, n).forEach(([a, b, c, d], i) => { const N = Math.max(Math.abs(c - a), Math.abs(d - b)); for (let k = 0; k <= N; k++) p.set(Math.round(a + (c - a) * k / N), Math.round(b + (d - b) * k / N), HK[1 + (i + (k > N / 2 ? 1 : 0)) % 3]); }); })), kop = opkop('stro', bos[0], 4); let stro = 0;
    const spriet = [[[0, 1], [1, 0], [2, 0], [3, 0]], [[0, 0], [1, 0], [2, 1], [3, 1]], [[0, 0], [0, 1], [1, 2], [1, 3]]].map((l, i) => doe(4, 4, p => l.forEach(([x, y]) => p.set(x, y, HK[1 + i])), false)), vl = Array.from({ length: 12 }, (_, i) => ({ d: los('sprietje', spriet[i % 3], Y + 6), t: 9 }));
    let vn = 0; const strooi = (x, y, g, n, v = 40) => { for (let k = 0; k < n; k++) { const q = vl[vn++ % 12], r = z => D.hash(vn, z, 94); Object.assign(q, { x, y, g: g + r(1) * 5, vx: (r(2) - .5) * v * 1.6, vy: -r(3) * v - 8, t: 0, l: 1.6 + r(4) }); verzet(q.d, g + 6); } };
    const eind = () => { kijk.uit = true; if (wagen) wagen.x = bx; };
    const erin = s => { stilte(); const i = ik(), p = [X, Y]; bezig = { p, eind, terug: [i.x, i.y], fase: 0, t: 0, v: spring([X + 2, Y + .5, 24], 16, .42) }; klink('hoedop', { toon: .8 }); };
    L.doe('hooi', { t: 'erin springen', dy: 3, r: 42, voor: -8, hoog: 48, als: s => kan(s) && !!wagen, f: erin });
    L.tik((dt, s, M) => { const b = bezig; for (const q of vl) { if (q.t > 8) continue; q.t += dt; q.vy += 90 * dt; q.vx *= 1 - dt * 1.5; if (q.vy > 26) q.vy = 26; if (q.y < q.g) { q.x += q.vx * dt; q.y += q.vy * dt; } q.d.uit = q.t > q.l + 1; q.d.x = Math.round(q.x); q.d.y = Math.round(q.y); if (q.d.uit) q.t = 9; }
      if (stro > 0 && !ik().weg) { const was = Math.ceil(stro / 1.5); stro -= dt * (ik().loopt ? 1.3 : 1); kop.uit = stro <= 0; const nu = Math.ceil(stro / 1.5); verzet(kop, ik().y + 4); if (nu !== was) { kop.c = bos[klem(5 - nu, 0, 4)]; const [x, y] = kop.stand(); strooi(x, y - 4, ik().y - 1, 2, 16); } }
      if (!b || b.p[0] !== X || b.p[1] !== Y) return; b.t += dt; const i = ik();
      if (b.fase === 0 && vlieg(b.v, dt)) { b.fase = 1; b.t = 0; b.weg = true; i.weg = true; i.hop = 0; strooi(X, Y - 32, Y - 1, 6); klink('hark', { volume: .8 }); }
      else if (b.fase === 1) { wagen.x = bx + (b.t < .35 || b.t > 1.45 ? (b.t * 22 | 0) & 1 : 0); kijk.uit = b.t < .5 || b.t > 1.5; kijk.c = ogen[b.t > .95 && b.t < 1.07 ? 1 : 0]; if (b.t > 1.65) { eind(); b.fase = 2; b.weg = false; i.weg = false; Object.assign(i, { x: X + 2, y: Y + .5, hop: 24, r: 'onder', links: false }); const [a, c] = M.zoekVrij(...b.terug); b.v = spring([a, c, 0], 14, .42); stro = 7.5; kop.c = bos[0]; kop.uit = false; strooi(X, Y - 32, Y - 1, 6); klink('hark', { volume: .6, toon: 1.2 }); } }
      else if (b.fase === 2 && vlieg(b.v, dt)) { b.terug = [b.v.naar[0], b.v.naar[1]]; klaarmet(); i.bol = 1; M.denk(['Het prikt. Verder prima.', 'Er zat al iemand. Een muis.', 'Nog een keer kan ook.']); } }); }

  // ================= 5. de droge sloot met kikkers
  { const [X, Y] = P.kikkersloot, N = D.noise, BB = 108, HH = 40; L.ruim(X - 58, Y - 16, 116, 36);
    const ST = ['#454a68', '#5d6480', '#7e869b', '#a3abb5', '#c9d0cc'].map(K);
    zet('kikkersloot', doe(BB, HH, p => { for (let x = 0; x < BB; x++) { const u = (x - 54) / 52, cy = 19 + Math.sin(x / 21) * 2.4, h = 12.5 * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(u), 3.2)), .55) + (N(x / 7, 1, 95) - .5) * 3.4; if (h < 1.5) continue;
        for (let y = Math.ceil(cy - h); y <= cy + h; y++) { const v = y - (cy - h), o = cy + h - y, wand = 4 + h * .32; let c; if (v < 1) c = '#3f8650'; else if (v < 2.2) c = '#4a2f40'; else if (v < wand) c = N(x / 3, y / 2, 96) > .62 ? '#6a4d54' : N(x / 6, y / 3, 97) > .5 ? '#7e5e5c' : '#8f6e64'; else if (o < 1.2) c = '#3f8650'; else if (o < 2.6) c = '#caa27c'; else { const z = N(x / 9, y / 4, 98) + (R(x >> 1, y, 99) - .5) * .2; c = v < wand + 1.5 ? '#80604f' : z > .62 ? '#c49a70' : z > .36 ? '#b0875f' : '#9c7556'; if (Math.abs(N(x / 5, y / 3.5, 100) - .5) < .035) c = '#80604f'; } p.set(x, y, c); } }
      // in het diepste stuk is het nog een beetje nat
      for (let y = -3; y <= 3; y++) for (let x = -13; x <= 13; x++) { const q = Math.hypot(x / 13, y / 3.2); if (q < 1) p.set(50 + x, 23 + y, q > .75 ? '#6f5650' : y < 0 ? '#3f7f94' : '#4f9cbc'); } p.rect(44, 22, 6, 1, '#8fd4d8');
      for (const [x, y, a, b, s] of [[17, 21, 3, 2, 1], [23, 24, 2, 1.6, 2], [70, 24, 4, 2.6, 3], [77, 21, 2, 1.7, 4], [88, 24, 3, 2, 5], [34, 27, 2, 1.5, 6], [66, 28, 1.7, 1.3, 7]]) { p.rect(x - a + 1, y + b, a * 2, 1, '#6f5650'); p.schaduwbol(x, y, a, b, ST, s, .1); }
      for (let i = 0; i < 26; i++) { const x = 6 + R(i, 1, 101) * 96 | 0, onder = i & 1; let y = onder ? HH - 3 : 0; while (y > 0 && y < HH - 1 && !p.get(x, y) || !y) y += onder ? -1 : 1; if (!p.get(x, y)) continue; const g = i % 3 ? '#5a9e50' : '#7dbb52'; p.rect(x, y - 3, 1, 4, g).rect(x + 2, y - 2, 1, 3, '#3f8650').set(x - 1, y - 2, '#94d066'); } }, false), { plat: 1, oy: 20 });
    const riet = [[3, 6, 9, 13, 16], [4, 8, 11, 14]].map((l, k) => doe(20, 28, q => l.forEach((x, i) => { const t = 5 + (i * 7 + k * 4) % 10; q.rect(x, t, 1, 26 - t, i & 1 ? '#3a7f50' : '#7dbb52'); if (i % 2 === k) q.rect(x - 1, t - 2, 2, 5, '#845440'); })));
    [[-46, -5, 0], [-33, -10, 1], [38, -9, 0], [51, 2, 1], [24, 15, 1]].forEach(([x, y, k]) => zet('kikkersloot', riet[k], { dx: x, dy: y, wieg: 1, schaduw: false }));
    const zit = [0, 1, 2].map(i => paar(T.jaagkikker(i))), VP = { g: '#6fb860', G: '#a4dc78', d: '#3f7a50', w: '#fff8ec', k: '#1c2440' };
    // de blijver, recht van voren. l, m, r is waar hij kijkt, z is met zijn ogen dicht
    const voor = Object.fromEntries(Object.entries({ l: ['kw', 'kw'], m: ['wk', 'kw'], r: ['wk', 'wk'], z: ['dd', 'dd'] }).map(([n, [a, b]]) => [n, uitTekst([`.${a}...${b}.`, `g${a}GGG${b}g`, 'ggGGGGGgg', 'gkkkkkkkg', 'dgwwwwwgd', 'dggwwwggd', 'gg.d.d.gg'], VP)])), blijf = zet('kikkersloot', voor.m, { dx: -4, dy: 6, voet: Y + 6, schaduw: false });
    // [thuis x en y, twee plekken om naartoe te vluchten]
    const F = [[-28, 5, [-62, -22], [-40, 36]], [-14, 8, [-30, 40], [-44, -30]], [22, 4, [28, -36], [44, 38]], [36, 7, [78, -14], [66, 30]]].map(([x, y, a, b], i) => ({ i, x: X + x, y: Y + y, th: [X + x, Y + y], vl: [a, b].map(q => [X + q[0], Y + q[1]]), d: los('kikker', zit[0][i & 1], Y + y), st: 0, l: i & 1, w: 0, u: 1 })); F.forEach(k => { k.d.uit = false; });
    let weg = 0, gezegd = 0; const hup = (k, naar) => { k.naar = naar; k.w = k.i * .07; k.u = 1; };
    L.tik((dt, s, M) => { const a = ver(X, Y); if (a > 520) { if (weg) { weg = 0; F.forEach(k => { [k.x, k.y] = k.th; k.naar = null; k.u = 1; k.st = 0; }); } return; } const i = ik();
      { const q = s.t % 5.3, dx = i.x - X + 4; blijf.c = q < .14 || q > .3 && q < .42 ? voor.z : a > 200 || Math.abs(dx) < 14 ? voor.m : dx < 0 ? voor.l : voor.r; }
      if (!i.weg && Math.hypot((i.x - X) / 1.7, i.y - Y) < 46) weg = Math.max(weg, 1); if (weg && a > 170 && (weg += dt) > 7) weg = 0; else if (weg && a <= 170) weg = 1;
      if (weg && !gezegd && Math.hypot(i.x - X + 4, i.y - Y - 6) < 30 && !s.ballon.length && !F.some(k => k.naar)) { gezegd = 1; M.denk(['Die ene blijft gewoon zitten.', 'Hij kijkt alsof ik in zijn huis sta.']); klink('kikker', { volume: .8 }); }
      if (!weg) gezegd = 0;
      for (const k of F) { if (weg && !k.st) { k.st = 1; const v = k.vl.slice().sort((p, q) => Math.hypot(q[0] - i.x, q[1] - i.y) - Math.hypot(p[0] - i.x, p[1] - i.y)); hup(k, v[0]); if (k.i === 1) klink('kikker', { toon: 1.2 }); } else if (!weg && k.st) { k.st = 0; hup(k, k.th); }
        let h = 0; if (k.naar) { if (k.u >= 1) { k.w -= dt; const x = k.naar[0] - k.x, y = k.naar[1] - k.y, l = Math.hypot(x, y); if (l < 1) { k.naar = null; k.l = +(i.x < k.x); } else if (k.w <= 0) { const z = Math.min(1, 18 / l); k.a = [k.x, k.y]; k.b = [k.x + x * z, k.y + y * z]; k.u = 0; k.l = +(x < 0); } } else { k.u = Math.min(1, k.u + dt / .27); k.x = k.a[0] + (k.b[0] - k.a[0]) * k.u; k.y = k.a[1] + (k.b[1] - k.a[1]) * k.u; h = Math.sin(k.u * Math.PI) * 8; if (k.u >= 1) k.w = k.st ? .08 : .3; } }
        k.d.c = zit[k.u < 1 ? 2 : (s.t + k.i * 1.7) % 6 < .25 ? 1 : 0][k.l]; k.d.x = Math.round(k.x) - (k.d.c.width >> 1); k.d.y = Math.round(k.y - h) - k.d.c.height + 2; verzet(k.d, k.y); } }); }

  // ================= 6. twee katten op een muurtje
  { const [X, Y] = P.kattenmuur, ST = ['#454a68', '#5d6480', '#7e869b', '#a3abb5', '#c9d0cc'].map(K); L.ruim(X - 32, Y - 14, 64, 24);
    zet('kattenmuur', doe(64, 26, p => { p.rect(4, 8, 56, 15, '#3d3a52'); const rij = [[17, 7, 9, [0, 9, 19, 28, 38, 47]], [11, 6, 10, [-1, 5, 15, 24, 34, 43, 52]]]; rij.forEach(([y, h, b, l], r) => l.forEach((x, i) => { const n = (l[i + 1] ?? 56) - x - 1, a = Math.max(0, x), e = Math.min(56, x + n); for (let j = 0; j < h - 1; j++) for (let k = a; k < e; k++) { if ((j === 0 || j === h - 2) && (k === a || k === e - 1)) continue; const q = R(i, r, 102); p.set(4 + k, y + j, j === 0 ? ST[4] : j === h - 2 || k === e - 1 ? ST[1] : k === a ? ST[3] : R(k >> 1, j, 103) > .82 ? ST[2 + (q > .5)] : ST[q > .45 ? 3 : 2]); } }));
      for (let x = 2; x < 62; x++) { const n = x % 14; p.set(x, 5, n === 13 ? ST[1] : ST[4]); for (let y = 6; y < 9; y++) p.set(x, y, n === 13 ? ST[0] : n === 0 ? ST[4] : ST[3]); p.set(x, 9, ST[1]); }
      for (const [x, y, b] of [[5, 5, 7], [6, 6, 4], [44, 5, 6], [49, 6, 6], [22, 12, 4], [40, 18, 5], [8, 20, 5]]) p.rect(x, y, b, 2, '#5a9e50').rect(x, y, b - 2, 1, '#8ace6a'); for (const x of [3, 7, 20, 33, 46, 55, 60]) p.rect(x, 20, 1, 4, '#5a9e50').set(x + 1, 21, '#94d066'); }), { b: [58, 7] });
    const A = { a: '#b4bccb', b: '#7e869b', w: '#fff4e0', p: '#e2708c', g: '#5a9e50', k: '#2a2140', l: '#dfe4ea' } /* grijs: de enige oranje kat hoort bij dag 2 */, Z = { a: '#4a4462', b: '#332e48', w: '#fff4e0', p: '#e2708c', g: '#f4c752', k: '#1c1830', l: '#6e6890' };
    const KOP = { kijk: ['.a......a..', '.ap....pa..', '.aalbblaa..', '.laabbaaa..', '.agkaagka..', '.aawppwaa..', '..awwwwa...'], dicht: ['.a......a..', '.ap....pa..', '.aalbblaa..', '.laabbaaa..', '.abbaabba..', '.aawppwaa..', '..awwwwa...'], weg: ['..a.....a..', '..aa...aa..', '..laabbaaa.', '.laaaabbaa.', '.laaaaabba.', 'waaaaaaaaa.', '.waaaaaaa..'] };
    const LIJF = ['..laaaaa...', '.laawwaaa..', '.laawwaaba.', 'laaawwaaaa.', 'laaawwaabba', 'laaaaaaaaaa', '.wwa.awwaa.'], staart = [['aa.....', '.aa....', '..a....', '..aa...', '...a...', '...bb..'], ['aa.....', '.a.....', '.a.....', '.a.....', '.aa....', '..b....'], ['aa.....', '.a.....', '.a.....', 'aa.....', 'a......', 'bb.....']];
    const eerste = k => staart.map(q => doe(20, 23, p => { p.tekst(10, 13, q, A); p.tekst(1, 8, LIJF, A); p.tekst(1, 1, KOP[k], A); })), E1 = { kijk: eerste('kijk'), dicht: eerste('dicht'), weg: eerste('weg') };
    const LIG = o => ['.a...a.............', '.aa.aa..aaaaaaa....', '.aaaaa.lllaaaaaaa..', o ? '.gkagkaaaaaaaaaaaa.' : '.bbabbaaaaaaaaaaaa.', '.awpwaaaaaaaaaaaaab', '..wwwaaaaaabaaaaabb', '.wwaawwaaaabbbbbbb.'], E2 = [1, 0].map(o => staart.map(q => doe(24, 18, p => { p.tekst(14, 8, q.map(r => r.replace(/b/g, 'a')), Z); p.tekst(1, 1, LIG(o), Z); })));
    // zwiepen: meestal stil, dan heen en weer. Elk op zijn eigen tijd
    const zw = (t, r) => { const q = t % r; return q < 1.6 ? [1, 0, 0, 1, 2, 2, 1, 1][q * 5 | 0] : 1; }; let mok = 0;
    const kat = (c, dx, oy) => zet('kattenmuur', c, { dx, voet: Y + .2, oy, schaduw: false });
    kat(() => { const t = S().t || 0; return E1[mok > 0 ? 'weg' : t % 4.7 < .16 ? 'dicht' : 'kijk'][zw(t, 3.7)]; }, -13, 34); kat(() => { const t = (S().t || 0) + 2; return E2[mok > 0 || t % 11 < 2.2 ? 0 : 1][zw(t, 5.3)]; }, 15, 27);
    L.doe('kattenmuur', { t: 'groeten', dy: 4, r: 36, voor: -8, hoog: 40, als: s => dag(s) && mok <= 0 && !bezig && !s.ik.weg, f: (s, M) => { mok = 5; klink('hoedaf', { volume: .4, toon: 1.3 }); M.denk(['Voor die kat besta ik niet.', 'De zwarte doet tenminste zijn ogen open.', 'Ze praten vandaag niet.']); } }); L.tik(dt => { if (mok > 0) mok -= dt; }); }

  // ================= 7. het beeld zonder hoofd
  { const [X, Y] = P.beeld, ST = ['#4d4a63', '#5a5870', '#6c6e86', '#777a90', '#9294a4', '#b1b2b8', '#c9cac8']; L.ruim(X - 24, Y - 14, 34, 48);
    const c = doe(48, 66, p => { const r = (x, y, b, h, k) => p.rect(x, y, b, h, ST[k]);
      // voetstuk
      r(5, 59, 38, 5, 3); r(5, 59, 38, 1, 6); r(5, 59, 3, 5, 4); r(5, 63, 38, 1, 1); r(9, 47, 30, 12, 3); r(9, 47, 5, 12, 4); r(34, 47, 5, 12, 2); r(7, 45, 34, 3, 4); r(7, 45, 34, 1, 6); r(7, 47, 34, 1, 1); r(16, 50, 16, 6, 1); r(16, 50, 16, 1, 0); r(18, 52, 9, 1, 5); r(18, 54, 6, 1, 4);
      // de benen, en erachter de panden van zijn jas
      for (let y = 36; y < 46; y++) { const b = 7 + (y - 36) * .32; for (let x = -Math.round(b); x <= b; x++) p.set(24 + x, y, ST[x < -5 ? 4 : x > 4 ? 1 : 0]); } r(18, 37, 5, 9, 4); r(18, 37, 2, 9, 5); r(26, 37, 5, 9, 3); r(26, 37, 1, 9, 4); r(17, 43, 6, 3, 5); r(17, 45, 6, 1, 2); r(26, 43, 6, 3, 4); r(26, 45, 6, 1, 1); p.rect(23, 37, 3, 9, '#38344c');
      // de jas: brede schouders, revers, knopen, een riem
      for (let y = 23; y < 38; y++) { const v = y - 23, b = v < 2 ? 6 + v * 1.5 : v < 9 ? 9 - v * .28 : 6.8 + (v - 9) * .2; for (let x = -Math.round(b); x <= b; x++) { const u = x / b; p.set(24 + x, y, ST[v < 1 ? 6 : u < -.6 ? 6 : u < -.1 ? 5 : u < .5 ? 4 : 3]); } }
      for (let i = 0; i < 6; i++) { p.rect(20 + (i >> 1), 24 + i, 2, 1, ST[6]).rect(22 + (i >> 1), 24 + i, 1, 1, ST[1]).rect(27 - (i >> 1), 24 + i, 2, 1, ST[5]).rect(26 - (i >> 1), 24 + i, 1, 1, ST[1]); } r(24, 30, 1, 7, 1); r(26, 31, 1, 1, 6); r(26, 34, 1, 1, 6); r(18, 32, 12, 2, 2); r(18, 32, 6, 1, 3); r(23, 32, 3, 2, 6);
      // zijn linkerhand in zijn zij, met een gat tussen arm en lijf. Rechts leunt hij op een stok
      for (let i = 0; i < 6; i++) p.rect(14 - (i * .5 | 0), 24 + i, 4, 1, ST[4]).rect(14 - (i * .5 | 0), 24 + i, 1, 1, ST[6]); for (let i = 0; i < 5; i++) p.rect(12 + i, 30 + (i >> 1), 3, 3, ST[i ? 4 : 5]); r(16, 32, 3, 2, 6);
      for (let i = 0; i < 9; i++) p.rect(31 + (i * .35 | 0), 24 + i, 4, 1, ST[3]).rect(34 + (i * .35 | 0), 24 + i, 1, 1, ST[1]); r(33, 33, 4, 3, 5); r(33, 35, 4, 1, 2); r(34, 36, 2, 9, 3); r(34, 36, 1, 9, 5); r(33, 32, 4, 1, 6);
      // de hals, schuin afgebroken
      r(21, 20, 7, 4, 4); r(21, 20, 2, 4, 5); r(26, 20, 2, 4, 2); r(21, 19, 3, 1, 6); r(23, 20, 5, 1, 6); r(24, 21, 2, 1, 2); r(20, 23, 8, 1, 6);
      p.rect(35, 48, 1, 5, ST[0]).rect(36, 52, 1, 4, ST[0]);
      for (const [x, y, b] of [[7, 45, 6], [8, 46, 3], [33, 59, 8], [36, 58, 3], [13, 27, 4], [10, 57, 5], [29, 23, 4], [6, 60, 4], [19, 37, 4]]) p.rect(x, y, b, 2, '#5a9e50').rect(x, y, b - 2, 1, '#8ace6a'); for (const x of [6, 10, 38, 41]) p.rect(x, 60, 1, 5, '#5a9e50').set(x + 1, 61, '#94d066'); });
    const d = zet('beeld', c, { b: [36, 10] }), eind = () => { delete d.beelden; }, HALS = 41;
    const af = (M, wil) => { const b = bezig, i = ik(), r = wil || (i.r === 'boven' ? [0, -22] : i.r === 'onder' ? [0, 14] : [i.links ? -28 : 28, 2]); let n = M.zoekVrij(X + r[0], Y + r[1]); if (Math.hypot(n[0] - X, n[1] - Y) > 60) n = M.zoekVrij(...b.terug); b.terug = n; b.fase = 2; b.v = spring([n[0], n[1], 0], 9, .4); klink('hoedaf', { volume: .6 }); };
    L.doe('beeld', { t: 'erop klimmen', dy: 4, r: 34, voor: -8, hoog: 52, als: s => kan(s), f: () => { stilte(); bezig = { p: P.beeld, eind, terug: [ik().x, ik().y], fase: 0, t: 0, v: spring([X, Y - 1, HALS], 12, .5) }; klink('hoedop', { toon: .8 }); } });
    L.doe('beeld', { t: 'eraf', r: 60, voor: 90, hoog: 66, als: () => bezig?.p === P.beeld && bezig.fase === 1 && bezig.t > .3, f: (s, M) => af(M, [bezig.terug[0] - X, bezig.terug[1] - Y]) });
    L.tik((dt, s, M) => { const b = bezig; if (b?.p !== P.beeld) return; const i = ik(); b.t += dt;
      if (b.fase === 0 && vlieg(b.v, dt)) { b.fase = 1; b.t = 0; b.los = 0; i.bol = .8; d.beelden = [c]; klink('steenleg', { volume: .35 }); }                    // met beelden blijft het beeld dicht, ook als hij erachter zit
      else if (b.fase === 1) { if (!i.loopt) b.los = 1; else if (b.los || b.t > .9) return af(M); Object.assign(i, { x: X, y: Y - 1, hop: HALS, r: 'onder', links: false }); if (!b.zei && b.t > .7) { b.zei = 1; const h = D.land.geheugen(); h.beeld = ((h.beeld ?? -1) + 1) % 3; M.roep({ x: X, y: Y, bhoog: 26 }, ['Nu heeft hij weer een hoofd.', 'Er staat een naam op, maar ik kan hem niet lezen.', 'Zo ziet Prul zichzelf ook graag.'][h.beeld], 3.4); } }
      else if (b.fase === 2 && vlieg(b.v, dt)) { klaarmet(); i.bol = 1; } }); }

  Object.assign(D.TALEN.en.zinnen, {
    'pompen': 'pump', 'optillen': 'lift', 'erin springen': 'jump in', 'erop klimmen': 'climb up', 'eraf': 'get down',
    'Een druppel olie en hij piept niet meer.': 'One drop of oil would fix that squeak.', 'Koud water. Mijn voeten zijn nu ook schoon.': 'Cold water. Now I have clean feet too.',
    'O, bezet. Neem je tijd.': 'Oh, a hedgehog. Don\'t get up for me.', 'Sorry. Ik wist niet dat je thuis was.': 'Sorry. I did not know you were home.', 'Leeg. Dan zit hij in het andere.': 'Empty. He must be in the other one.',
    'Eentje maar. Waar is de andere?': 'Just the one. Where is the other?', 'Hij is nog nat.': 'It is still wet.',
    'Het prikt. Verder prima.': 'Itchy. Otherwise fine.', 'Er zat al iemand. Een muis.': 'Someone was already in there. A mouse.', 'Nog een keer kan ook.': 'I could do that again.',
    'Die ene blijft gewoon zitten.': 'That one is not going anywhere.', 'Hij kijkt alsof ik in zijn huis sta.': 'He looks at me like I am standing in his house.',
    'Voor die kat besta ik niet.': 'As far as that cat is concerned, I am not here.', 'De zwarte doet tenminste zijn ogen open.': 'At least the black one opened its eyes.', 'Ze praten vandaag niet.': 'They are not talking today.',
    'Nu heeft hij weer een hoofd.': 'There. Now he has a head again.', 'Er staat een naam op, maar ik kan hem niet lezen.': 'There is a name on it, but I cannot read it.', 'Zo ziet Prul zichzelf ook graag.': 'Piffle would like one of these.' });
})();
