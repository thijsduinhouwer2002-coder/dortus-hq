// Dag 2: een dag op de boerderij, bij Kaat. Draaiboek: DAG-2.md, zinnen: 39-werkdagen.js, wat je ziet en doet: 46-w2-werk.js.
// Elke stap loopt op S.w2.f (waar we zijn) en S.w2.t (hoe lang al). Er hangt niets aan losse functies, dus na het laden gaat het gewoon verder.
// D.sprong.w2() is de ochtend van dag 2, daarna komt D.sprong.w3().
(() => {
  const M = D.motor, { S, ik, hond, wie, w, P, naar, praat, klank, roep, afst, tel, erin, eruit, kijk, noteer, zoekVrij, overgang } = M, E = D.w2erf, G = D.GESPREK.w2, DOEL = D.DOEL.w2, T = D.dagen, A = D.gebied.akkers;
  // de lichtste klok: elke stap heeft zijn stuk van de dag, en het licht schuift langzaam mee. [van, tot, minuten per tel]
  const TIJD = { w2deken: [490, 540, .7], w2mee: [540, 590, .9], w2kippen: [590, 700, .7], w2eieren: [700, 740, 1], w2kolen: [740, 1125, 2.6], w2mina: [840, 900, 1], w2soep: [1165, 1198, .6], w2thuis: [1198, 1230, .7], w2sjaan: [1230, 1275, 1.5], w2slaap: [1275, 1320, 1.5] };
  for (const st in TIJD) { M.STAPPEN.push(st); M.UUR[st] = TIJD[st][0]; M.DAGVAN[st] = 2; } D.bewaar.mag(...Object.keys(TIJD));
  Object.assign(D.BOEK, { w2deken: 'Mijn deken lag weer buiten. Ik sliep.', w2kaars: 'Van wie was die kaars? Misschien van Mina?' });
  // eigen zinnen: alleen waar er een ontbrak
  const Z = { bukken: 'Bukken.', laag: 'Ik ben al laag.', eieren: 'Voor Bol. Morgen.', binnen: ['Ha! Echt waar?', 'Schenk nog eens in, Sjaan.', 'En toen zei Prul...'], na: ['Is hij weg?', 'Ja. Hij is weg.', 'Goed. Waar waren we?'], kaat: { w2kippen: ['Ik tel tot drie. Verder kom ik niet, vandaag.', 'Loop maar rustig. Kippen horen haast.'], w2kolen: ['Tot de grond donker is. Dan is het genoeg.', 'Ze hangen erbij. Net als ik.'], w2eieren: null, rest: ['Straks.', 'Ik werk, Gloop.'] }, grens: 'Kaat is nog niet klaar.', schaduw: 'Niet op mijn schaduw staan.' };
  const W = () => S.w2 ||= { f: '', t: 0 }, f = (n, t = 0) => { const q = W(); q.f = n; q.t = t; }, doel = (k, p, n) => [...DOEL[k], p, n, 'w2' + k], boven = m => [m.x, m.y - 44, ...(S.w2oord ? ['akkers'] : [])], opA = (x, y) => [x, y, 'akkers'];
  const st = (n, ph = 'start') => { naar(n); f(ph); }, dichtbij = (x, y, r) => Math.hypot(ik.x - x, ik.y - y) < r, kijkaan = (m, o = ik) => kijk(m, o.x - m.x, o.y - m.y);
  // iemand loopt naar een plek op het erf of in het dorp
  const heen = (id, x, y, r = 'onder', l = 0, v = 50) => { const q = S.staat?.[id]; if (!q || q[0] !== x || q[1] !== y) D.zet(id, x, y, r, l, v); }, er = (id, x, y, r = 6) => Math.hypot(wie[id].x - x, wie[id].y - y) < r || !!wie[id].staatniet;
  // Kaat en Mina horen vandaag op de akkers. Ze zijn geleend, zodat de weg naar huis vanzelf klopt
  const opErf = (id, x, y, r = 'onder', l = false) => { const m = wie[id]; Object.assign(m, { geleend: m.geleend || [m.plekken[0][0], m.plekken[0][1]], gebied: 'akkers', kamer: 'akkers', bron: null, binnen: false }); if (x !== undefined) { Object.assign(m, { x, y, r, links: l, route: null, loopt: false, staatniet: 0 }); D.zet(id, x, y, r, l); } };
  const thuisweg = id => Object.assign(wie[id], { gebied: null, geleend: null, bron: null, kamer: null });
  const DEKEN = zoekVrij(548, 492), DEUR = { x: 560, y: 664 }, BOOM = [146, 590], KAATDEUR = [222, 470];

  // ---- het spoor: van je deur over het pad naar de deken. Een dun, glimmend veegje met plasjes erin. Eén keer getekend
  let spoor = null; const maakspoor = () => { const q = [[556, 748], [534, 714], [502, 696], [476, 672], [468, 634], [470, 598], [488, 574], [522, 554], [550, 530], DEKEN], l = [], R = D.hash, X0 = 440, Y0 = DEKEN[1] - 16, c = D.mk(150, 280), g = c.getContext('2d');
    for (let i = 0; i < q.length - 1; i++) { const a = q[Math.max(0, i - 1)], b = q[i], e = q[i + 1], h = q[Math.min(q.length - 1, i + 2)]; for (let j = 0; j < 40; j++) { const t = j / 40, k = z => .5 * (2 * b[z] + (e[z] - a[z]) * t + (2 * a[z] - 5 * b[z] + 4 * e[z] - h[z]) * t * t + (3 * b[z] - a[z] - 3 * e[z] + h[z]) * t * t * t); l.push([k(0) - X0, k(1) - Y0]); } }
    const zacht = i => { const k = i / 11, n = Math.floor(k), u = k - n; return R(n, 5, 31) * (1 - u) + R(n + 1, 5, 31) * u; }, lagen = [['#a03472', 1.2, 1], ['#dd5599', 0, 0], ['#f284bb', -1.5, -1]], ei = (x, y, r, k, p) => { g.fillStyle = k; for (let j = Math.ceil(-r * p); j <= r * p; j++) { const b = Math.sqrt(Math.max(0, r * r - (j / p) ** 2)); if (b >= .5) g.fillRect(Math.round(x - b), Math.round(y + j), Math.round(b * 2), 1); } };
    const plas = []; for (let i = 14, k = 0; i < l.length - 8; i += 16 + R(k, 1, 31) * 24, k++) { const [x, y] = l[i | 0]; plas.push([x + (R(k, 2, 31) - .5) * 7, y + (R(k, 3, 31) - .5) * 5, 4 + R(k, 4, 31) * 3.4]); if (k % 2) plas.push([x + (R(k, 6, 31) > .5 ? 10 : -10), y + R(k, 7, 31) * 6 - 2, 1.8 + R(k, 8, 31)]); }
    for (const [k, d, y0] of lagen) { l.forEach(([x, y], i) => { const z = zacht(i); if (z < .3) return; const r = (z - .3) * 4.6 + 1 + d; if (r > .7) ei(x, y + (y0 > 0 ? 1 : 0) + (y0 < 0 ? -.5 : 0), r, k, .7); }); for (const [x, y, r] of plas) if (r + d > .8) ei(x, y + y0 * .8, r + d, k, .58); }
    g.fillStyle = '#ffe2ee'; for (const [x, y, r] of plas) if (r > 4) { g.fillRect(Math.round(x - r * .45), Math.round(y - r * .3), 3, 1); g.fillRect(Math.round(x + r * .3), Math.round(y), 1, 1); }
    return { c, x: X0, y: Y0 }; };

  // ---- wat er op het bord staat, en waar de pijl naar wijst
  const leeg = () => D.LEEG, maakstap = (naam, o) => { T[naam] = { overal: true, ...o, spuug: (b, x) => o.spuug?.(b, x) || (S.oord === 'akkers' ? E.kipspuug(b) : null) || (x === 'ei' || x === 'deken' ? { id: x, t: null, f: () => { klank.fout(); if (x === 'ei') roep(ik, Z.eieren, 2.4); ik.bol = 1; } } : null), spreek: m => { if (o.spreek?.(m)) return true; if (m.w2z > S.t && (m.id === 'kaat' || m.id === 'mina')) return true; m.w2z = S.t + 3.6; if (m.id === 'kaat') { klank.praat('kaat'); const l = S.stap === 'w2thuis' ? ['Loop maar mee.'] : S.stap === 'w2kolen' && !/^(voor|rij)/.test(W().f) ? Z.kaat.rest : Z.kaat[S.stap] || Z.kaat.rest; roep(m, l[m.w2n = ((m.w2n ?? -1) + 1) % l.length], 3.4); if (!m.loopt) { m.wacht = 1; kijkaan(m); } return true; } if (m.id === 'mina') { klank.praat('mina'); kijkaan(m); if (S.stap === 'w2thuis') roep(m, Z.schaduw, 2.4); return true; } return false; } }; };

  // ---- 1. de deken
  const pak = () => { D.RUZIE.w2stil = []; const laatste = D.RUZIE.deken[D.RUZIE.deken.length - 1], gehoord = W().f === 'gehoord'; D.hoor('w2stil'); S.fx.push({ slok: 'deken', x: DEKEN[0], y: DEKEN[1], t: 0 }); klank.slok(); W().dekenweg = 1; M.krijg('deken'); noteer('w2deken', 1); f('opgepakt'); kijkaan(wie.kaat); kijkaan(wie.truus); praat([...(gehoord ? [] : [laatste]), ...G.deken], () => st('w2mee')); };
  maakstap('w2deken', { doel: () => doel('deken', [DEKEN[0], DEKEN[1] - 18]), voor: () => false, kansen: k => { if (!W().dekenweg) k({ x: DEKEN[0], y: DEKEN[1] }, 34, 'oppakken', pak, 60, 'deken oppakken'); },
    tik: () => { const q = W(); if (q.f === 'opgepakt') return st('w2mee'); if (q.f === 'start' && ik.y < 668) { f('hoort'); D.hoor('deken', () => { if (W().f === 'hoort') f('gehoord'); }); } if (q.f === 'hoort' && !D.hoortNu()) f('gehoord'); } });

  // ---- mee naar de akkers. Er ligt een boom over het karrenpad: een kar kan er niet langs, lopend net wel
  maakstap('w2mee', { doel: () => ['start', 'truus', 'buk', 'zwart', 'hang', 'gehangen'].includes(W().f) ? leeg() : doel('mee', S.w2oord ? null : boven(wie.kaat)),
    tik: dt => { const q = W(), k = wie.kaat; if (S.oord) return aankomst(dt);
      if (q.f === 'start') { D.zet('truus', 708, 372, 'onder', 0, 46); f('truus'); } else if (q.f === 'truus') { kijkaan(k, wie.truus); if (q.t > 2.2) { f('praat'); if (afst(k, ik) > 90) { const [x, y] = zoekVrij(ik.x + 34, ik.y); heen('kaat', x, y); } } } else if (q.f === 'praat') { if (afst(k, ik) < 90 || q.t > 4) { kijkaan(k); praat(G.mee, () => f('loop')); } }
      else if (q.f === 'loop') { if (!D.meeloopt()) D.loopmee('kaat', [[330, 566], BOOM], () => f('buk')); } else if (q.f === 'buk') { if (!q.b1) { q.b1 = 1; kijkaan(k); klank.praat('kaat'); roep(k, Z.bukken, 2.2); } if (q.t > 1.5 && !q.b2) { q.b2 = 1; roep(ik, Z.laag, 2.2); } if (q.t > 3.4) { f('zwart'); overgang(() => { naarErf(); f('erf'); }); } } else if (q.f === 'zwart') f('buk', 3.3); } });
  // de akkers zonder Riek en Teun: die leer je later kennen. En alles wat je daar aanraakt, is op dag 5 weer nieuw
  const naarErf = () => { W().oud ||= JSON.stringify(S.gebied?.akkers || null); D.reis.aan('akkers'); S.w2oord = 1; opErf('kaat', 1074, 354, 'rechts', true); opErf('mina', E.LUW[0], E.LUW[1]); Object.assign(ik, { r: 'rechts', links: true }); E.begin(); };
  const aankomst = dt => { const q = W(), k = wie.kaat; if (q.f === 'erf') { if (!D.meeloopt()) D.loopmee('kaat', [[960, 354], [784, 366], [766, 408]], () => f('hang')); }
    else if (q.f === 'hang') { heen('kaat', 766, 408, 'onder'); if (q.t > .5 && tel('deken')) { eruit('deken'); klank.spuug(); S.fx.push({ toon: 'deken', x: ik.x, y: ik.y, t: 0 }); } if (q.t > 1.3) q.hand = q.t < 3.6 ? 'lap' : null; if (q.t > 1.3 && q.t < 3.4) { k.r = 'rechts'; k.links = false; } if (q.t > 3.6) { q.deken = 'hek'; klank.kies?.(); f('gehangen'); } }
    else if (q.f === 'gehangen') { q.hand = null; q.arm = q.t < 2 ? 'buik' : null; if (q.t > 3.2) st('w2kippen'); } else f('erf'); };

  // ---- 2. drie kippen. Daarna komt Kaat naar jou toe
  const bezig = {}, werk = (naam, ronde, klaar) => { E.meld(); const n = D.werk.nu(); if (n?.plek === 'kaaterf' && n.naam === naam && n.ronde === ronde) { if (!bezig[naam + ronde]) { D.werk.hervat({ klaar }); bezig[naam + ronde] = 1; } return; } bezig[naam + ronde] = 1; D.werk.start('kaaterf', naam, { ronde, klaar: u => { bezig[naam + ronde] = 0; klaar(u); } }); };
  const wijst = (m, x, y) => { Object.assign(m, { wijst: 2.8, wx: x, wy: y }); kijk(m, x - m.x, y - m.y); m.wacht = 3; };
  maakstap('w2kippen', { doel: () => W().f === 'doen' ? doel('kippen', E.kipdoel(), `${E.inren()} van 3`) : W().f === 'klaar' ? leeg() : leeg(), voor: m => m.id === 'mina' && W().kip?.[2].w === 'schoot',
    kansen: k => { const m = wie.mina; if (W().f === 'doen' && W().kip[2].w === 'schoot' && !m.binnen) k(m, 44, 'praten', () => { ik.r = 'rechts'; ik.links = ik.x > m.x; praat(G.gerda, () => { const g = W().kip[2]; E.pose('mina', null); Object.assign(g, { w: 'los', hop: 1, vx: m.x, vy: m.y, nx: m.x + 16, ny: m.y + 14 }); W().gerda = S.t; }); }, 60, 'praten met Mina'); },
    tik: () => { const q = W(), k = wie.kaat; if (!S.oord) return; if (q.kip[2].w === 'schoot') { D.zet('mina', E.LUW[0], E.LUW[1]); E.pose('mina', { zit: 7 }); wie.mina.binnen = false; } else if (wie.mina.pose) E.pose('mina', null); else if (q.kip[2].w === 'ren' && !wie.mina.binnen) { const m = wie.mina; if (m.y < 318 && m.x < 720) heen('mina', 632, 334, 'onder', 0, 62); else heen('mina', 797, 312, 'boven', 0, 62); if (er('mina', 797, 312)) m.binnen = true; }
      if (q.f === 'start') { heen('kaat', 746, 404, 'onder'); if (q.t > .8) { wijst(k, q.kip[0].x, q.kip[0].y); klank.praat('kaat'); f('doen'); } return; }
      if (q.f === 'doen') { werk('kippen', 1, () => { klank.feit(); f('klaar'); }); const n = q.kip[1]; if (q.kip[0].w !== 'los' && n.w === 'los') heen('kaat', 898, 330, 'boven'); else if (q.kip[0].w !== 'los') heen('kaat', 746, 404, 'onder'); if (q.kip[0].w === 'ren' && n.w === 'los' && !q.wees2 && q.kip[0].hop === 0) { q.wees2 = 1; wijst(k, n.x, n.y); } return; }
      if (q.f === 'klaar') { const [x, y] = q.bij ||= zoekVrij(ik.x + (ik.x > 722 ? -36 : 36), Math.min(ik.y, 412)); heen('kaat', x, y, 'onder', 0, 62); if (er('kaat', x, y) && q.t > 1 || q.t > 7) { if (afst(k, ik) > 110 && q.t < 20) { q.bij = null; f('klaar', 1); return; } kijkaan(k); praat(G.kippen, () => f('rust')); } return; }
      if (q.f === 'rust') { q.arm = q.t < 4 ? (q.t * 1.6 | 0) & 1 ? 'over' : 'buik' : null; k.r = 'onder'; if (q.t > 6.5) { q.arm = null; st('w2eieren'); } } } });

  // ---- 3. even rondkijken: geen klus. Kaat loopt vast vooruit
  maakstap('w2eieren', { doel: () => W().f === 'gegeven' ? leeg() : doel('eieren', boven(wie.kaat)), kansen: k => { const m = wie.kaat; if (W().f === 'start' && er('kaat', ...E.BIJPUT, 40)) k(m, 46, 'praten', () => { kijkaan(m); kijkaan(ik, m); praat(G.eieren, () => { for (let i = 0; i < 2; i++) { M.krijg('ei'); S.fx.push({ slok: 'ei', x: m.x + i * 6 - 3, y: m.y - 12, t: -i * .16 }); } W().eieren = 1; klank.slok(); f('gegeven'); }); }, 60, 'praten met Kaat'); kijkkans(k); },
    tik: () => { const q = W(); if (q.f === 'start') heen('kaat', ...E.BIJPUT, 'onder', 0, 54); if (q.f === 'gegeven' && q.t > 2.4) st('w2kolen'); } });
  // overal mag je even kijken
  const KIJK = [[616, 226, 40, ['De ene kauwt. De andere kijkt hoe dat moet.', 'Ze kennen me. Koeien vergeten niks.']], [1106, 300, 34, ['Varkens gaan gewoon liggen als ze moe zijn.', 'Die linker lacht. Of hij slaapt.']], [968, 306, 26, ['De deur hangt scheef. Dat was de storm.']], [722, 470, 40, ['Drie. Ik tel ze ook even.']], [762, 592, 28, ['Hij staat er al jaren. Niemand is bang voor hem.']], [866, 534, 30, ['Sla. In rijtjes. Kaat houdt van rijtjes.']], [1040, 336, 26, ['Hij eet alles. Ook knopen.']]];
  const kijkkans = k => KIJK.forEach(([x, y, r, l], i) => k({ x, y, kamer: 'akkers' }, r, 'kijken', () => { const n = W().keek ||= []; n[i] = (n[i] ?? -1) + 1; roep(ik, l[n[i] % l.length], 3.4); if (i < 2) D.gebiedklank?.los[i ? 'varken' : 'koe']?.({ x, y }); }, -4));

  // ---- 4. water. Kaat doet rij 1 voor, dan Mina op de rand, dan rij 2 en rij 3
  const lijn = (m, x, y, v, dt) => { delete S.staat?.[m.id]; const klaar = E.stapje(m, x, y, v, dt); if (!klaar) { kijk(m, x - m.x, y - m.y); m.f += dt * v / 5; } return klaar; };
  // Kaat loopt met de gieter langs een rij: q.k is bij welke kool ze is, q.kt hoe lang al. Ze gaat altijd buitenom
  const gietrij = (r, dt, tempo, laatste = 8) => { const q = W(), k = wie.kaat, y = E.RIJ[r] + 13; if (!q.inrij) { q.gieter = 1; if (lijn(k, 948, Math.abs(k.x - 948) > 3 && k.y > 664 ? 676 : y, 50, dt) && Math.abs(k.y - y) > 2) { lijn(k, 948, y, 50, dt); return; } if (Math.abs(k.x - 948) < 3 && Math.abs(k.y - y) < 2) { q.inrij = 1; q.k = 7; q.kt = 0; } return; }
    while (q.k >= 0 && q.nat[r * 8 + q.k] >= 1) { q.k--; q.kt = 0; } if (q.k < 8 - laatste) { q.gietend = 0; return true; } const x = E.KX(q.k) + 21; if (lijn(k, x, y, 34, dt)) { k.r = 'rechts'; k.links = true; k.loopt = false; q.gietend = 1; E.giet(r * 8 + q.k, dt / tempo); } else q.gietend = 0; };
  const uitrij = (x, y, dt) => { const q = W(), k = wie.kaat; q.gietend = 0; if (q.inrij) { if (lijn(k, 948, k.y, 50, dt)) q.inrij = 0; return false; } return lijn(k, x, y, 50, dt); };
  const rijn = () => `rij ${Math.min(3, (W().nu ?? 0) + 1)} van 3`;
  maakstap('w2kolen', { doel: () => /^(praat|rust|na)/.test(W().f) ? leeg() : doel('kolen', W().f === 'voor' && W().water >= E.VOL - .5 && E.natrij(0) < 8 ? E.kooldoel() : E.kooldoel(), rijn()), spuug: E.spuit, voor: () => false,
    tik: dt => { const q = W(), k = wie.kaat; if (!S.oord) return; if (q.f === 'start') { q.nu = 0; f('voor'); }
      if (q.f === 'voor') { gietrij(0, dt, .95); if (E.natrij(0) >= 4 && !q.mf) { q.mf = 'komt'; opErf('mina', 797, 308); heen('mina', 834, 764, 'onder', 0, 62); } werk('kolen', 1, () => { q.nu = 1; q.gietend = 0; f('rust1'); }); return; }
      if (q.f === 'rust1') { uitrij(948, 612, dt); q.arm = q.inrij ? null : 'buik'; if (q.t > 2.5 && !q.inrij) { q.gieter = 0; q.arm = null; st('w2mina'); } return; }
      if (q.f === 'putpraat') { q.arm = null; if (q.inrij) { uitrij(948, 612, dt); return; } if (q.t < 1.2) return; if (afst(k, ik) < 58 || q.t > 14) { k.loopt = false; kijkaan(k); f('praat1'); } else komt(k); return; }
      if (q.f === 'praat1') return praat(G.put, () => f('rij2')); if (q.f === 'rij2' || q.f === 'rij3') { if (q.f === 'rij2') wandelslak(dt); else gietrij(2, dt, 3.4, 4) ; const r = q.f === 'rij2' ? 1 : 2; q.nu = r; q.uit = 0; werk('kolen', r + 1, () => { q.gietend = 0; f('rust' + (r + 1)); }); return; }
      // het gesprek komt precies tussen de rijen, met eerst even niets
      if (q.f === 'rust2' || q.f === 'rust3') { const r = q.f === 'rust2'; q.gieter = 0; if (q.t < 1.2) return; if (!q.tegen) q.tegen = 1; const klaar = q.uit || uitrij(Math.max(960, ik.x < 950 ? ik.x + 38 : 0), ik.x > 900 && ik.y < 664 ? ik.y : 628, dt); if (klaar && !q.uit) { q.uit = 1; q.bij = null; k.loopt = false; } if (q.t > 2.4 && (klaar || q.t > 9)) { if (afst(k, ik) < 96) f(r ? 'praat2' : 'praat3'); else komt(k); } return; }
      if (q.f === 'praat2') { k.loopt = false; kijkaan(k); return praat(G.knijpers, () => f('na2')); } if (q.f === 'na2') { q.tegen = 0; if (q.t > 2) f('rij3'); return; }
      if (q.f === 'praat3') { k.loopt = false; kijkaan(k); return praat(G.nietnogeens, () => { f('naklaar'); }); }
      // vijf tellen niets. Het water zakt in de aarde
      if (q.f === 'naklaar') { k.loopt = false; q.gieter = 0; if (q.t < 5.5) { k.r = 'boven'; if (q.t > 3.5) q.gezakt = 1; return; } kijkaan(k); return praat(G.kolenklaar, () => { q.water = 0; q.bank = 1; q.kom = 1; q.hap = 0; st('w2soep'); }); } f('voor'); } });
  // de vrager komt naar jou toe, en gaat naast je staan
  const komt = k => { const q = W(); if (!q.bij || Math.hypot(q.bij[0] - ik.x, q.bij[1] - ik.y) > 80) q.bij = zoekVrij(ik.x + (k.x > ik.x ? 40 : -40), ik.y); heen(k.id, q.bij[0], q.bij[1], 'onder', 0, 60); };
  // Kaat zoekt slakken: ze loopt langs de kant, bukt, en kijkt niet op
  const wandelslak = dt => { const q = W(), k = wie.kaat, p = [[948, 612], [948, 640], [948, 584]][(q.slak || 0) % 3]; if (q.inrij) { uitrij(948, 612, dt); return; } if (lijn(k, ...p, 26, dt)) { k.loopt = false; k.r = 'rechts'; k.links = true; q.arm = 'buik'; if ((q.slakt = (q.slakt || 3) - dt) <= 0) { q.slakt = 3 + D.hash(S.t * 7 | 0, 2) * 3; q.slak = (q.slak || 0) + 1; klank.kies?.(); q.arm = null; } } };

  // ---- Mina op de rand
  maakstap('w2mina', { doel: () => W().mf === 'weg' || W().f === 'weg' ? leeg() : W().randgezegd ? doel('mina', opA(E.STOEP[0], E.STOEP[1] - 26)) : doel('mina', opA(E.PUT[0], E.PUT[1] - 78)), voor: () => false, spuug: E.spuit,
    kansen: k => { if (!W().randgezegd && /komt|loopt/.test(W().mf)) k({ x: E.PUT[0], y: E.PUT[1], kamer: 'akkers', hoog: 80 }, 56, 'praten', rand, 90, 'praten met Mina'); },
    tik: dt => { const q = W(), k = wie.kaat; if (!S.oord) return; wandelslak(dt);
      if (q.f === 'weg') { if (q.t > 2.4) { q.arm = null; wie.mina.binnen = true; st('w2kolen', 'putpraat'); } return; }
      if (!q.mf || q.mf === 'komt') { opErf('mina'); if (!q.mf) { opErf('mina', 797, 308); q.mf = 'komt'; } heen('mina', 834, 764, 'onder', 0, 62); if (er('mina', 834, 764)) { q.mf = 'loopt'; q.mh = Math.PI * .8; klank.stap?.(); } else return; }
      if (q.mf === 'loopt' && !q.randgezegd) { q.mh += dt * .9; const m = wie.mina, dx = -Math.sin(q.mh); m.f += dt * 6; m.loopt = true; m.r = Math.abs(dx) > .5 ? 'rechts' : Math.sin(q.mh) > 0 ? 'onder' : 'boven'; m.links = m.r === 'rechts' && dx < 0; E.oprand(q.mh); m.loopt = true; if (dichtbij(...E.PUT, 40) && q.t > 1) rand(); return; }
      werk('kussen', 1, () => { f('weg'); }); } });
  const rand = () => { if (W().mf === 'komt') return; W().randgezegd = 1; kijkaan(ik, { x: E.PUT[0], y: E.PUT[1] - 20 }); wie.mina.loopt = false; praat(G.rand); };

  // ---- 5. soep. Het bankje, een lage zon, en er past nog iemand tussen
  const ZIT = [E.BANK[0] + 31, E.BANK[1]], KZIT = [E.BANK[0] - 32, E.BANK[1]], zitvast = () => { ik.x = ZIT[0]; ik.y = ZIT[1]; ik.loopt = false; ik.r = 'onder'; ik.links = false; ik.hop = 7; };
  const hap = n => { const q = W(); q.hap = n; ik.bol = 1; klank.slok(); f('hap' + n); };
  maakstap('w2soep', { doel: () => W().f === 'start' ? doel('soep', opA(ZIT[0], ZIT[1] - 34)) : leeg(), voor: () => false,
    kansen: k => { const q = W(); if (q.f === 'start') k({ x: ZIT[0], y: ZIT[1] + 6, kamer: 'akkers', hoog: 30 }, 44, 'zitten', () => { if (!er('kaat', ...KZIT, 8)) wie.kaat.staatniet = 1; klank.klont?.(); f('zit'); }, 90); const n = { zit: 1, na1: 2, na2: 3 }[q.f]; if (n && q.t > .8) k(ik, 90, 'een hap', () => hap(n), 90, 'een hap'); },
    tik: dt => { const q = W(), k = wie.kaat; if (!S.oord) return; q.afwas = q.f !== 'start' || er('mina', 797, 312) || wie.mina.binnen ? 1 : 0; wie.mina.binnen = true; if (q.arm && q.f !== 'vouw') q.arm = null;
      const zitkaat = () => { E.pose('kaat', { zit: 4 }); Object.assign(k, { x: KZIT[0], y: KZIT[1], loopt: false }); D.zet('kaat', ...KZIT); };
      if (q.f === 'start') { if (k.y > 560) { if (q.inrij) uitrij(948, 612, dt); else if (lijn(k, 948, 548, 66, dt)) { /* langs het veld omhoog */ } if (k.y < 562) heen('kaat', KZIT[0], KZIT[1] + 8, 'onder', 0, 66); return; } if (!k.pose) heen('kaat', KZIT[0], KZIT[1] + 8, 'onder', 0, 66); if (k.pose || er('kaat', KZIT[0], KZIT[1] + 8, 8)) zitkaat(); return; }
      zitvast(); if (!/^(haal|terug|vouw)/.test(q.f)) zitkaat();
      if (/^hap/.test(q.f)) { const n = +q.f[3]; if (q.t > 1.5) { if (n < 3) return praat(n === 1 ? G.soep1 : G.soep2, () => { if (n === 2) noteer('kaarsjes', 1); f('na' + n); }); E.pose('kaat', null); f('haal'); } return; }
      // Kaat haalt de deken van het hek en vouwt hem op, twee keer
      if (q.f === 'haal') { heen('kaat', 768, 408, 'onder', 0, 60); if (er('kaat', 768, 408) || q.t > 9) { q.deken = null; q.hand = 'lap'; klank.kies?.(); f('terug'); } return; }
      if (q.f === 'terug') { heen('kaat', E.BANK[0], KZIT[1] + 14, 'onder', 0, 54); if (er('kaat', E.BANK[0], KZIT[1] + 14) || q.t > 9) f('vouw'); return; }
      if (q.f === 'vouw') { k.r = 'onder'; q.arm = (q.t * 2 | 0) & 1 ? 'over' : 'buik'; if (q.t > .9 && q.hand === 'lap') { q.hand = 'vouw'; klank.kies?.(); } if (q.t > 2.2) { q.arm = null; return praat(G.soep3, () => { q.hand = null; M.krijg('deken'); S.fx.push({ slok: 'deken', x: k.x, y: k.y - 8, t: 0 }); klank.slok(); f('kijken'); }); } return; }
      // nog even kijken naar de zon
      if (q.f === 'kijken') { if (q.t > 6) { E.pose('kaat', null); st('w2thuis'); } } if (/^na/.test(q.f) && q.t < .1) kijkaan(k); } });

  // ---- met zijn drieën terug. Kaat loopt in het midden
  const naastkaat = () => { const m = wie.mina, k = wie.kaat; if (m.binnen) return; const opzij = k.r === 'rechts', dx = opzij && k.links ? -24 : 24, dy = opzij ? -5 : 1;   // Mina loopt voor, Kaat in het midden, jij sluit de rij
    const x = k.x + dx, y = k.y + dy, a = Math.hypot(m.x - x, m.y - y); if (a > 90) { heen('mina', Math.round(k.x), Math.round(k.y), 'onder', 0, 70); return; } delete S.staat?.mina; if (a > 5) { const v = Math.min(a, (a > 26 ? 74 : 50) * dt1), ox = m.x, oy = m.y; D.spel.plaats(m, (x - m.x) / a * v, (y - m.y) / a * v); kijk(m, x - ox, y - oy); m.f += dt1 * 10; m.loopt = true; } else { m.loopt = false; m.r = k.r; m.links = k.links; } m.wacht = 1; D.S.staat ||= {}; D.S.staat.mina = [m.x, m.y, m.r, m.links ? 1 : 0, 50]; }; let dt1 = 1 / 60;
  maakstap('w2thuis', { doel: () => /^(op|loop|dorp)/.test(W().f) ? doel('thuis', S.w2oord && /^loop$|^op/.test(W().f) ? boven(wie.kaat) : boven(wie.kaat)) : W().f === 'gedag' ? doel('thuis', boven(wie.mina)) : leeg(), voor: () => false,
    kansen: k => { if (W().f === 'gedag' && !wie.mina.binnen) k(wie.mina, 80, 'knikken', () => { f('geknikt'); klank.klont?.(); ik.bol = .8; kijkaan(ik, wie.mina); }, 90, 'knikken'); },
    tik: dt => { dt1 = dt; const q = W(), k = wie.kaat, m = wie.mina; if (S.oord) { q.afwas = 0; if (q.f === 'start') { q.kom = 0; q.hand = null; q.arm = null; opErf('mina', 797, 310); f('op'); } if (q.f === 'op') { heen('kaat', 832, 346, 'rechts', 0, 44); ik.hop = 0; if (dichtbij(...ZIT, 3)) { ik.y = ZIT[1] + 8; } naastkaat(); if (q.t > 2.2) f('loop'); } if (q.f === 'loop') { naastkaat(); if (!D.meeloopt()) D.loopmee('kaat', [[980, 356], [1096, 358]], () => f('zwart')); } if (q.f === 'zwart') { q.t = 0; f('zwart2'); overgang(() => { naarDorp(); f('dorp'); }); } else if (q.f === 'zwart2' && q.t > 1) f('zwart'); return; }
      if (q.f === 'dorp') { naastkaat(); if (!D.meeloopt()) D.loopmee('kaat', [[176, 560], KAATDEUR], () => f('bijdeur')); return; }
      if (q.f === 'bijdeur') { heen('mina', KAATDEUR[0] - 28, KAATDEUR[1] - 6, 'onder', 0, 50); if (q.t > 1.6 && (er('mina', KAATDEUR[0] - 28, KAATDEUR[1] - 6) || q.t > 6)) { m.r = 'onder'; kijkaan(m); f('gedag'); praat(G.gedag); } return; }
      if (q.f === 'gedag') { kijkaan(m); m.wacht = 1; k.r = 'rechts'; k.links = true; k.wacht = 1; if (!q.truuskomt) { q.truuskomt = 1; Object.assign(wie.truus, { binnen: false }); if (afst(wie.truus, ik) > 260) Object.assign(wie.truus, { x: 392, y: 566, route: null }); D.zet('truus', KAATDEUR[0] + 52, KAATDEUR[1] + 8, 'rechts', 1, 40); } return; }
      if (q.f === 'geknikt') { ik.loopt = false; ik.hop = q.t < 1 ? -Math.round(Math.abs(Math.sin(q.t * 6.3)) * 4) : 0; if (q.t > .5 && !q.hart) { q.hart = 1; M.hartje(m); } if (q.t > .7 && q.t < 2) kijkaan(k, ik); if (q.t > 2) { heen('mina', 200, 452, 'boven', 0, 50); if (er('mina', 200, 452, 8) || q.t > 6) { ik.hop = 0; m.binnen = true; klank.deurdoor?.(); thuisweg('mina'); f('zondag'); } } return; }
      if (q.f === 'zondag') { if (!q.hoort) { q.hoort = 1; heen('kaat', KAATDEUR[0] + 4, KAATDEUR[1], 'rechts', 0); D.hoor('zondag', () => { f('uit'); }); } else if (!D.hoortNu() && q.t > 1) f('uit'); return; }
      if (q.f === 'uit') { D.zet('truus', 740, 356, 'boven', 0, 50); heen('kaat', 200, 452, 'boven', 0, 44); f('naar'); return; } if (q.f === 'naar') { if (er('kaat', 200, 452, 8) || q.t > 4) { k.binnen = true; delete S.staat?.kaat; st('w2sjaan'); } return; } f('dorp'); } });
  const naarDorp = () => { E.weg(); const q = W(); S.los = S.los.filter(d => d.kamer !== 'akkers' && !D.kamers[d.kamer]?.gebied); for (const id of ['appel', 'zonnebloem']) while (tel(id)) eruit(id); if (S.gebied && q.oud) { const o = JSON.parse(q.oud); if (o) S.gebied.akkers = o; else delete S.gebied.akkers; } S.geweest = (S.geweest || []).filter(n => n !== 'akkers'); D.reis.aan(null); S.w2oord = 0; q.water = 0; const p = zoekVrij(...BOOM); Object.assign(ik, { x: p[0] - 4, y: p[1] + 14, r: 'rechts', links: false }); Object.assign(hond, { x: p[0] - 24, y: p[1] + 10, route: null }); ['kaat', 'mina'].forEach((id, i) => { thuisweg(id); const [x, y] = zoekVrij(BOOM[0] + 14 + i * 8, BOOM[1] - 2 - i * 14); D.meteen(id, x, y, 'rechts', false, null); }); for (const id of ['bol', 'prul', 'sjaan']) Object.assign(wie[id], { binnen: true, route: null, loopt: false }); };

  // ---- 6. de deur van Sjaan
  const klop = () => { klank.klop(); S.klopte = 1; f('stil'); S.ballon = []; }, deurpraat = (l, i) => { S.ballon = S.ballon.filter(b => b.o.w2 !== 1); klank.praat('sjaan'); roep({ x: DEUR.x + (i & 1 ? 26 : -26), y: DEUR.y - 6 - (i & 1) * 6, w2: 1 }, l[i], 2.3); };
  maakstap('w2sjaan', { doel: () => W().f === 'start' ? doel('sjaan', [DEUR.x, DEUR.y - 40]) : leeg(), voor: () => false, kansen: k => { if (W().f === 'start') k({ ...DEUR, hoog: 44 }, 38, 'aankloppen', klop, 90); },
    tik: () => { const q = W(), s = wie.sjaan; for (const id of ['bol', 'prul', 'mina', 'kaat', 'truus']) if (wie[id].binnen || id !== 'truus') wie[id].binnen = true; else if (er('truus', 740, 356)) { wie.truus.binnen = true; delete S.staat?.truus; }
      if (q.f === 'start') { s.binnen = true; if (dichtbij(DEUR.x, DEUR.y, 170)) { q.lt = (q.lt ?? .4) - 1 / 60; if (S.t > (q.volgende || 0)) { q.volgende = S.t + 2.6; q.li = ((q.li ?? -1) + 1) % 3; deurpraat(Z.binnen, q.li); } } return; }
      if (q.f === 'stil') { ik.r = 'boven'; if (q.t > 1.7) { Object.assign(s, { kamer: null, gebied: null }); D.meteen('sjaan', DEUR.x, DEUR.y + 5, 'onder', false, null); klank.deurdoor?.(); f('open'); if (dichtbij(DEUR.x, DEUR.y + 5, 24)) [ik.x, ik.y] = zoekVrij(DEUR.x, DEUR.y + 32); } return; }
      if (q.f === 'open') { ik.r = 'boven'; if (q.t > .6) praat(D.GESPREK.dicht, () => { f('dicht'); }); return; }
      if (q.f === 'dicht') { if (q.t > .5 && !s.binnen) { s.binnen = true; delete S.staat?.sjaan; klank.deurdoor?.(); klank.klop(); } const i = Math.floor((q.t - 2) / 2.2); if (i >= 0 && i < 3 && q.na !== i) { q.na = i; deurpraat(Z.na, i); } if (q.t > 9) { ik.r = 'onder'; praat(G.pasweg, () => st('w2slaap')); } return; } f('start'); } });

  // ---- slapen. Een dag gaat nooit vanzelf voorbij
  const morgen = () => { S.w2 = null; if (D.sprong.w3) return D.sprong.w3(); overgang(M.einde); };
  const slaap = () => { noteer('w2deken', 1); noteer('w2kaars', 1); f('in'); if (D.hol?.in) return D.hol.in(morgen); overgang(() => { S.dag++; eruit('deken'); morgen(); }); };
  maakstap('w2slaap', { doel: () => W().f === 'in' ? leeg() : doel('slaap', [P.hol.x, P.hol.y - 34]), voor: () => false, kansen: k => { if (W().f !== 'in') k(P.hol, 36, 'slapen', slaap, 90); }, tik: () => { S.mensen.forEach(m => { if (!m.gebied) m.binnen = true; }); if (W().f === 'in' && W().t > 2 && !D.hol?.aan) f('start'); } });

  // ---- wat op elke tik van dag 2 geldt: de klok, het erf, en niet weglopen
  const isw2 = () => /^w2/.test(S.stap);
  for (const n in TIJD) { const tik = T[n].tik, [van, tot, v] = TIJD[n]; T[n].tik = dt => { W().t += dt; M.UUR[n] = Math.max(S.tijd, Math.min(tot, S.tijd + dt * (S.tijd < van ? 7 : v))); tik(dt); }; }
  { const R = D.reis, { tik, stap, kansen, onder, teken, aan } = R;
    R.tik = dt => { tik(dt); if (S.fase !== 'spel') return; if (isw2()) { E.meld(); if (!S.oord && /^w2(deken|mee)$/.test(S.stap) && !S.zwart) A.alvast(ik.loopt ? 2 : 4); if (S.stap === 'w2soep' && W().f !== 'start') zitvast(); if (S.oord === 'akkers') for (const id of ['kaat', 'mina']) { const m = wie[id]; if (!m.gebied) opErf(id); m.bron = null; } } if (!D.praatNu()) E.tik(dt); else if (E.hier()) E.tik(0); };
    R.stap = dt => { if (isw2()) { if (S.oord === 'akkers') { if (ik.x > 1118) { ik.x = 1118; if (S.stap !== 'w2thuis' && !(S.w2.grens > S.t)) { S.w2.grens = S.t + 6; roep(ik, Z.grens, 2.4); } } if (ik.y > 838) ik.y = 838; } } return stap(dt); };
    // op het erf doet E alleen wat bij vandaag hoort
    R.kansen = k => { if (!isw2() || S.oord !== 'akkers') return kansen(k); };
    R.aan = (id, van) => { if (id !== 'akkers' || !(S.nieuwbegin && S.vdag === 2)) return aan(id, van); const b = A.bewoners; A.bewoners = []; try { return aan(id, van); } finally { A.bewoners = b; } };
    R.onder = (g, cx, cy) => { onder(g, cx, cy); if (S.fase !== 'spel') return; E.onder(g, cx, cy); if (!S.kamer && (S.stap === 'w2deken' || S.stap === 'w2mee')) { spoor ||= maakspoor(); g.drawImage(spoor.c, spoor.x - cx, spoor.y - cy); if (!S.w2?.dekenweg) { const c = D.T.dekenplat(); dp ||= c; g.drawImage(dp, DEKEN[0] - (dp.width >> 1) - cx, DEKEN[1] - (dp.height >> 1) - cy); } } }; let dp = null;
    R.teken = (g, cx, cy) => { teken(g, cx, cy); if (S.fase === 'spel') E.teken(g, cx, cy); }; }
  // de knop bij Mina hou je ingedrukt: dat zegt de hint ook
  { const oud = D.teken, tip = document.getElementById('tip'); D.teken = () => { oud(); const h = S.fase === 'spel' && isw2() && !D.praatNu() && !S.zwart && E.hint(); if (!h || tip.hidden) return; if (tip.firstChild?.textContent === h[0]) return; const k = document.createElement('kbd'), t = document.createElement('span'); k.textContent = h[0]; t.textContent = h[1]; t.dataset.t = 'opblazen'; tip._t = 'w2'; tip.replaceChildren(k, t); }; }

  // ---- de sprong: alles goedzetten, vanaf elke stand
  D.sprong ||= {};
  const klaarzetten = () => { E.weg(); D.zetLos(); D.werk?.stop(); S.nieuwbegin = 1; S.zei ||= {}; for (const [a, b] of [['smidse', 'groet'], ['kraam', 'stuk']]) S.zei[a] ||= b; w.kapot.slice(0, 3).forEach(k => { k.gemaakt = true; k.ding.weg = false; Object.assign(k.ding, { c: k.heel, x: k.hx, y: k.hy }); if (k.lamp) k.lamp.uit = false; });
    Object.assign(S, { lamp: 2, kraam: ['plakplank', 'plakplank'], gezakt: 1, zakt: 0, dag: 2, vdag: 2, nacht: 0, betrapt: 0, argwaan: 0, straks: null, zwartF: null, wachtOp: null, vis: null, ballon: [], fx: [], klopte: 0, w2oord: 0, geleerd: { ...S.geleerd, q: 1 } }); S.los = S.los.filter(d => d.id !== 'lantaarn' && d.id !== 'kip'); S.buik = []; ['brief', 'weet'].forEach(k => { S.boek[k] = 1; }); S.w2 = { f: 'start', t: 0 }; w.posters.forEach((d, i) => { d.weg = i !== 0 && i !== 4; }); };
  D.sprong.w2 = () => { klaarzetten(); M.wakker([], 560, 776); S.zwart = .49; Object.assign(ik, { r: 'boven', links: false, weg: false, hop: 0 }); D.meteen('kaat', DEKEN[0] + 32, DEKEN[1] - 6, 'rechts', true, null); D.meteen('truus', DEKEN[0] - 32, DEKEN[1] - 8, 'rechts', false, null); wie.truus.hoed = wie.truus.eigen; D.voorbewaar.buikbalk(); st('w2deken'); S.tijd = 490; spoor = null; };
})();
