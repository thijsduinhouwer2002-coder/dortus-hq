// De intro, ongeveer 80 tellen. Zeven scènes, elk in een eigen bestand (45-intro-1 tot en met 7), op volgorde van D.SCENELIJST.
// Dit bestand is de projector: het dorp heel of kapot zetten, camera, lopers, grot, plein in de regen, en alles netjes terugzetten.
// Een scène is een functie van F die teruggeeft: { duur, begin(), plan: [[tel, doe]], stap(dt, u), onder(g, cx, cy), teken(g, cx, cy), over(g, cx, cy) }. u telt vanaf het begin van de scène.
// Met F.vraag(tekst, { houd, klaar }) wacht de scène op E. Doet de speler niets, dan gaat het na drie tellen vanzelf.
// Van de ander op het plein laten we alleen de rug zien. Nooit een gezicht, arm, mouw, naad, voet of hoed.
D.SCENES = {}; D.SCENELIJST = ['morgen', 'dak', 'vijver', 'later', 'feest', 'kaars', 'plein'];
D.INTRO = { thuis: 'Acht jaar woont hij hier nu.', leuk: 'Ze zijn aan hem gewend geraakt.', taart: 'Die avond kreeg hij het eerste stuk taart.', cider: 'Op het feest dronk hij mee. Drie glazen cider.', licht: 'Er brandde licht bij de grot.', verdwaald: 'Misschien was er iemand verdwaald.', wacht: 'Hij wachtte of er nog iemand kwam.' };
(() => {
  const S = D.S, w = D.wereld, { ik, hond, wie, kijk } = D.spel, $ = id => document.getElementById(id), W = D.W, H = D.H, K = D.kleur;
  let t = 0, na = null, stappen = [], donker = 1, doof = 0, zoom = 1, cam = null, feest = false, rondje = 0, slok = null, grot = null, lopers = [], stapT = 0, plein = null, snip = [], blad = 0, schok = 0;
  const tekst = s => { $('filmtekst').textContent = s || ''; $('filmtekst').className = ''; };
  // geluid: alles mag ontbreken
  const G = (f, ...a) => { if (window.Geluid && Geluid[f]) Geluid[f](...a); }, eigen = {}, fx = (n, volume = 1, pan = 0) => { const f = window.Geluid?._G?.fx[n]; if (f && eigen[n]) f._b = eigen[n]; G('speel', n, { volume, pan }); };
  // Donder en gesnurk staan niet in 01-geluid.js. We rekenen ze uit terwijl het titelscherm staat, zodat er in de film niets hapert.
  { const A = window.Geluid, Q = A && A._G; if (Q && A.klaarzetten) { const S2 = Q.SR;
    Q.fx.donder = { varianten: 2, v: .95, speling: .03, galm: .25, ruimte: 'nacht', maak: (r, k) => { const b = Q.leeg(k ? 1.9 : 2.8), a = 1 - Math.exp(-Q.TAU * 170 / S2), c = 1 - Math.exp(-Q.TAU * 900 / S2); let x = 0, y = 0, z = 0; for (let i = 0; i < b.length; i++) { const t = i / S2, n = r() * 2 - 1; x += (n - x) * a; y += (x - y) * a; z += (n - z) * c; b[i] = Math.tanh(y * 16) * .8 * (Math.min(1, t * 14) * Math.exp(-t * 1.5) * (.7 + .3 * Math.sin(t * 17 + k) * Math.sin(t * 6.3))) + z * .5 * Math.exp(-t * 13) * (.6 + .4 * Math.sin(t * 90)); } return Q.piek(Q.rond(b, .002, .3), .85); } };
    Q.fx.filmsnurk = { varianten: 1, v: .3, speling: .04, galm: .2, ruimte: 'nacht', maak: r => { const b = Q.leeg(1.1), f = Q.filter('bp', 260, 2.2); for (let i = 0; i < b.length; i++) { const t = i / S2, w = (t * (46 + 5 * Math.sin(t * 5))) % 1; b[i] = f((r() * .7 + .3) * (1 - w) ** 3 * Math.sin(Math.PI * Math.min(1, t / 1.05)) ** 1.5); } return Q.piek(Q.rond(b, .02, .1), .6); } };
    const namen = ['donder', 'filmsnurk', 'lampuit', 'plankleg']; setTimeout(() => A.klaarzetten(...namen).then(() => namen.forEach(n => { eigen[n] = Q.fx[n]._b; })), 1500);
    // het stuk loopt mee: feest 0, drinken 9, stil bij het licht 11,4, lopen 14,9, grot 17, zwart 22, en onder de slapende Gloop zijn eigen thema, 29. Een tel in de noten is een halve seconde
    const s = Q.stukken.intro; if (s?.momenten?.ochtend === 22.5) { const uit = [], bij = (e, t, d = e.d) => uit.push({ ...e, t, d });
      for (const e of s.noten) { if (e.t < 18) uit.push(e); else if (e.t < 26) { if (e.t < 22.5) bij(e, e.t); if (e.t < 22.4) bij(e, e.t + 11.8); } else if (e.t < 44) bij(e, e.t + 8); else if (e.t < 56) bij(e, e.t + 12.6); }
      const p = uit.find(e => e.i === 'piano' && e.t >= 34); if (p) bij(p, 24.4, 3); // een losse toon als hij het licht ziet
      s.noten = uit.sort((a, b) => a.t - b.t); s.lengte = 72; Object.assign(s.momenten, { grot: 17, zwart: 22, stil: 22, ochtend: 29, eind: 34 }); s._p = s._lijst = null; } } }

  // het dorp heel of kapot zetten, steeds dezelfde dingen
  const breek = (k, stuk) => { k.ding.weg = false; Object.assign(k.ding, stuk ? k.puin : { c: k.heel, x: k.hx, y: k.hy }); if (k.lamp) k.lamp.uit = stuk; };
  // in de film druipt er niets roze uit de daken: wat er gebeurd is, laten we open
  const gaten = w.daken.map(d => { const c = D.mk(d.c.width, d.c.height), g = c.getContext('2d'); g.drawImage(d.c, 0, 0); const b = g.getImageData(0, 0, c.width, c.height), q = b.data; for (let i = 0; i < q.length; i += 4) if (q[i] > 200 && q[i + 2] > 120) q[i + 3] = 0; g.putImageData(b, 0, 0); return [d.c, c]; }), dakfilm = aan => w.daken.forEach((d, i) => { d.c = gaten[i][aan ? 1 : 0]; });
  const dorp = stuk => { w.kapot.forEach(k => { k.puin = k.puin || { c: k.ding.c, x: k.ding.x, y: k.ding.y }; breek(k, stuk); }); w.daken.forEach(d => { d.weg = !stuk; }); w.posters.forEach(d => { d.weg = true; }); };

  // slingers met lampjes boven het plein
  const bol = [], lijn = (a, b, n, hang) => { for (let i = 0; i <= n; i++) { const u = i / n; bol.push([a[0] + (b[0] - a[0]) * u | 0, a[1] + (b[1] - a[1]) * u + Math.sin(u * Math.PI) * hang | 0]); } };
  lijn([755, 318], [866, 318], 14, 16); lijn([716, 476], [904, 476], 19, -16); lijn([736, 480], [806, 464], 8, 8); lijn([814, 464], [888, 482], 8, 8);
  const WARM = [255, 205, 130], feestlicht = [[780, 350], [840, 350], [758, 510], [864, 510], [810, 556]].map(([x, y]) => ({ x, y, r: 74, koel: WARM }));

  // de feesttafel: taart in het midden, een glas aan zijn kant. weg: hoeveel punten eruit zijn, bord: een punt klaar op een bord, glazen: hoeveel volle er nog voor hem staan
  const punt = (p, x, y) => { for (let j = 0; j < 5; j++) p.rect(x + j, y + j, 9 - j * 2, 1, j ? '#eebc58' : '#f0bd6a'); p.rect(x + 1, y + 1, 7, 1, '#ffe9a8').rect(x + 4, y + 2, 1, 1, '#fff6d8').rect(x + 3, y + 5, 3, 1, '#c07a3a'); };
  const tafel = (weg, bord, glazen = 0) => { const p = new D.Doek(76, 29);
    p.rect(6, 20, 4, 8, '#7d4c40').rect(66, 20, 4, 8, '#5a3640').rect(2, 7, 72, 11, '#f7ecd4').rect(2, 7, 72, 1, '#fffaf0').rect(2, 18, 72, 6, '#d8c4b8'); for (let x = 2; x < 74; x += 6) p.rect(x, 18, 1, 6, '#b9a2a4').rect(x + 2, 24, 3, 1, '#d8c4b8');
    // taart: korst, vulling, stukjes appel, en een hap uit de rechterkant
    for (let y = -6; y <= 8; y++) for (let x = -15; x <= 15; x++) { const top = Math.hypot(x / 15, y / 6), wand = y > 0 && Math.abs(x) <= 15 && y - 3 <= Math.sqrt(Math.max(0, 1 - (x / 15) ** 2)) * 6, hoek = Math.atan2(y / 6, x / 15), uit = hoek > -.35 && hoek < -.35 + weg * .75; if (uit && (top <= 1 || wand && x > 4)) { if (top <= 1) p.set(33 + x, 8 + y, top > .9 ? '#a89a9c' : '#e4dcd8'); continue; } if (top <= 1) p.set(33 + x, 8 + y, top > .84 ? (y < 0 ? '#e0a050' : '#f0bd6a') : D.hash(x >> 1, y >> 1, 7) > .6 ? '#ffe9a8' : D.hash(x, y, 8) > .75 ? '#c8842c' : '#eebc58'); else if (wand) p.set(33 + x, 8 + y, x < -8 ? '#dca050' : x > 7 ? '#8f5a34' : '#c07a3a'); }
    const glas = (x, y) => p.rect(x, y, 5, 6, '#c8ecec').rect(x, y + 2, 5, 4, '#e2a23c').rect(x, y + 2, 1, 4, '#ffe08a').rect(x + 4, y, 1, 6, '#8fb4b8'); glas(65, 6); glas(5, 9); glas(11, 5);
    if (bord) { p.rect(50, 11, 13, 4, '#cfc4c4').rect(51, 10, 11, 4, '#fffaf0'); punt(p, 52, 7); }
    // drie glazen op een rij voor zijn neus. Bij het derde ligt een klein wit propje, en dat gaat mee naar binnen
    if (glazen) for (let i = 0; i < 3; i++) { const x = 47 + i * 6, y = 11; p.rect(x, y, 4, 5, '#c8ecec').rect(x + 3, y, 1, 5, '#8fb4b8'); if (i >= 3 - glazen) p.rect(x, y + 1, 4, 4, '#e2a23c').rect(x, y + 1, 1, 4, '#ffe08a'); } if (glazen) p.rect(65, 13, 3, 2, '#fffdf2').rect(66, 12, 1, 1, '#ffffff').rect(67, 14, 1, 1, '#d8c4b8');
    return p.rand(.3).klaar(); };
  const TAFELS = [tafel(0), tafel(1), tafel(2, 1), tafel(3, 0, 3), tafel(3, 0, 2), tafel(3, 0, 1), tafel(3)], LOSPUNT = (() => { const p = new D.Doek(12, 8); punt(p, 1, 1); return p.rand(.3).klaar(); })();
  const T = { x: 738, y: 527, voet: 554, film: 1 }, kaal = () => { for (let i = w.dingen.length; i--;) if (w.dingen[i].film) w.dingen.splice(i, 1); };
  const zetTafel = i => { T.c = TAFELS[i]; if (!w.dingen.includes(T)) { const k = w.dingen.findIndex(d => d.voet > T.voet); w.dingen.splice(k < 0 ? w.dingen.length : k, 0, T); } };

  // het feest: iedereen staat bij iemand, niemand staat in de rij
  const FEEST = [['bol', 794, 530, 'onder'], ['truus', 892, 556, 'rechts', 1], ['kaat', 744, 564, 'rechts'], ['mina', 840, 584, 'boven'], ['prul', 838, 508, 'rechts'], ['sjaan', 766, 580, 'rechts', 1]];
  const zet = (id, x, y, r, links) => Object.assign(wie[id], { x, y, r, links: !!links, binnen: false, loopt: false, route: null, hop: 0, rent: false, hoed: wie[id].eigen });
  // op de maat van de muziek (twee tellen per seconde): wie danst, wie wiegt, wie proost
  const DANS = { truus: [3, 0], kaat: [2, .25], sjaan: [1, .5], bol: [1, 0], prul: [1, .25] };
  const zonderFeest = () => { feest = false; snip = []; rondje = 0; slok = null; kaal(); w.lampen.splice(0, w.lampen.length, ...w.lampen.filter(l => !feestlicht.includes(l) && l !== KAARSLICHT && !l.film)); ZWAM.forEach(l => { l.uit = false; }); };
  const beeld = (z, x, y, x2 = x, y2 = y, duur = 1, z2 = z) => { cam = [x, y, x2, y2, duur, 0, z, z2]; zoom = z; };
  // iemand in een rechte lijn laten lopen; aan het eind doet hij f
  const loop = (o, x, y, v, f) => { lopers = lopers.filter(q => q.o !== o); lopers.push({ o, x, y, v, f }); };

  // ---- scènes
  let u = 0, sc = null, nr = -1, vraag = null, houdt = false, water = 0;
  const LEEGC = D.mk(1, 1);
  const doeblok = $('filmdoe'), hint = v => { doeblok.hidden = !v; if (v) { doeblok.children[0].textContent = v.houd ? D.v('E vasthouden') : 'E'; doeblok.children[1].textContent = D.v(v.tekst); } };
  const zin = k => D.INTRO_80[k][D.TAAL === 'en' ? 0 : 1], feestaan = () => { feest = true; w.lampen.push(...feestlicht); snip = Array.from({ length: 46 }, (_, i) => ({ x: 630 + D.hash(i, 1, 300) * 370, y: 400 + D.hash(i, 2, 300) * 190, v: 9 + D.hash(i, 3, 300) * 12, i })); };
  const leeg = () => { lopers = []; plein = grot = null; blad = schok = water = 0; vraag = null; houdt = false; hint(null); S.ballon = []; S.fx.length = 0; S.nep = null; delete S.sloop; zonderFeest(); tekst(''); S.mensen.forEach(m => Object.assign(m, { binnen: true, loopt: false, hop: 0, route: null, rent: false, hoed: m.eigen, beeld: m.beeld0 || m.beeld })); Object.assign(hond, { weg: true, hop: 0, loopt: false, route: null }); Object.assign(ik, { weg: true, hop: 0, bol: 0, oog: null, hoed: null, route: null, loopt: false }); };
  const naarscene = i => { sc?.weg?.(); leeg(); nr = i; const n = D.SCENELIJST[i]; if (!n) return klaar(); sc = D.SCENES[n](F); stappen = [...sc.plan]; u = 0; donker = 1; doof = -(sc.op || 1.8); sc.begin?.(); };
  // wat een scène mag gebruiken
  const F = { S, w, ik, hond, wie, kijk, fx, G, loop, beeld, zin, breek, zet: (id, x, y, r = 'onder', links) => zet(id, x, y, r, links),
    bij: k => { S.ballon = []; tekst(k ? zin(k) : ''); }, zeg: (o, k, tijd = 2.2) => { tekst(''); S.ballon = [{ o, tekst: zin(k), tijd, op: S.t, ver: false }]; },
    vraag: (label, o = {}) => { vraag = { tekst: label, houd: 0, ...o, t: 0, n: 0 }; hint(vraag); }, doof: v => { doof = v; }, schok: v => { schok = v; },
    // iets wat alleen in deze scène bestaat. voet: waar het op de grond staat, dus wie ervoor en wie erachter is
    // een ding zonder tekening is even onzichtbaar, anders valt het eerste beeld om
    ding: o => { const d = Object.assign(o, { film: 1, c: o.c || LEEGC }), k = w.dingen.findIndex(q => q.voet > d.voet); w.dingen.splice(k < 0 ? w.dingen.length : k, 0, d); return d; },
    op: (d, voet) => { d.voet = voet; const i = w.dingen.indexOf(d); if (i < 0) return; if ((w.dingen[i - 1]?.voet ?? 0) <= voet && (w.dingen[i + 1]?.voet ?? 1e9) >= voet) return; w.dingen.splice(i, 1); const k = w.dingen.findIndex(q => q.voet > voet); w.dingen.splice(k < 0 ? w.dingen.length : k, 0, d); },
    lamp: l => { l.film = 1; w.lampen.push(l); return l; }, feest: () => feestaan(), tafel: i => zetTafel(i), dakgat: { c: gaten[0][1], x: w.daken[0].x, y: w.daken[0].y }, dorp, WARM,
    // een voor een stuk maken: een ding uit w.kapot op zijn plek, een dak, of alles wat om een huis heen staat (S.sloop, 21-opknap.js)
    stuk: (x, y) => { const k = w.kapot.find(q => q.x === x && q.y === y); k.puin = k.puin || { c: k.ding.c, x: k.ding.x, y: k.ding.y }; breek(k, true); }, dakstuk: i => { w.daken[i].weg = false; }, sloop: plek => { (S.sloop ||= {})[plek] = 1; },
    get u() { return u; }, get grot() { return grot; }, set grot(v) { grot = v; }, get plein() { return plein; }, set plein(v) { plein = v; }, set regen(v) { water = v; }, set donker(v) { donker = v; }, set blad(v) { blad = v; }, get LAMPEN() { return LAMPEN; }, get KAARSLICHT() { return KAARSLICHT; }, get ZWAM() { return ZWAM; } };
  // drukt de speler op E?
  const druk = aan => { if (aan && vraag && !vraag.houd) vraag.n = 1; houdt = aan; };
  // de rode kraam staat in de film op zijn plek aan de slinger. In het spel staat hij verder van het winkeldak
  const ROOD = w.dingen.find(d => d.naam === 'rodekraam'), ROODNU = { x: ROOD.x, y: ROOD.y, voet: ROOD.voet }, roodfilm = aan => { Object.assign(ROOD, aan ? { x: ROODNU.x - 14, y: ROODNU.y + 28, voet: ROODNU.voet + 28 } : ROODNU); w.dingen.sort((a, b) => a.voet - b.voet); };
  const start = (klaar, van = 0) => { na = klaar; t = 0; roodfilm(true); Object.assign(S, { fase: 'film', nep: null, ballon: [], rook: [], tijd: 600 }); dorp(false); dakfilm(1); w.lampen.forEach(l => { l.uit = false; }); S.mensen.forEach(m => { m.beeld0 ||= m.beeld; });
    $('film').hidden = false; G('start'); naarscene(van); donker = 1; if (!doof) doof = -1; };

  // het shot op het plein: de lantaarns van buiten naar binnen, en wie waar in de kring staat
  const LAMPEN = [[1218, 528], [300, 530], [750, 651], [755, 350], [866, 350], [752, 578], [856, 580]].map(([x, y]) => w.lampen.find(l => !l.raam && l.x === x && l.y === y - 32)).filter(Boolean);
  const KRING = [['prul', 774, 522, 'onder'], ['truus', 848, 520, 'onder'], ['kaat', 767, 559, 'rechts'], ['bol', 893, 568, 'rechts', 1], ['sjaan', 786, 595, 'boven'], ['mina', 833, 594, 'boven']];
  // het lichtje bij de grot: de paddenstoelen eromheen zijn uit, dan zie je alleen dat
  const KAARSLICHT = { x: 1490, y: 258, r: 30, flik: 1 }, ZWAM = w.lampen.filter(l => l.koel && l.x > 1410 && l.y < 360);
  const stap = dt => { t += dt; ik.f += dt * (ik.loopt ? 9 : 3); hond.f += dt * 2; ik.bol = Math.max(0, ik.bol - dt * 3); 
    if (vraag) { const q = vraag; q.t += dt; if (q.houd) { if (houdt) q.zelf = 1; if (houdt || q.t > 2 && !q.zelf || q.auto) { if (!houdt) q.auto = 1; q.n = Math.min(1, q.n + dt / q.houd); q.stap?.(q.n); } } else if (q.t > 2) q.n = 1; if (q.n >= 1) { vraag = null; hint(null); q.klaar?.(); } }
    else { u += dt; const nu = nr; while (stappen.length && u >= stappen[0][0] && nu === nr && !vraag) stappen.shift()[1](); if (!sc) return; if (!vraag && u >= sc.duur - .4 && doof <= 0 && !sc.hard) doof = 1; if (!vraag && u >= sc.duur) { naarscene(nr + 1); if (!sc || S.fase !== 'film') return; } }
    sc.stap?.(dt, u);
    if (cam) { cam[5] = Math.min(1, cam[5] + dt / cam[4]); const u = cam[5], q = u * u * (3 - 2 * u); zoom = cam[6] + (cam[7] - cam[6]) * q; const b = schok * schok * 5; schok = Math.max(0, schok - dt * 2.2); S.cam = [cam[0] + (cam[2] - cam[0]) * q + Math.sin(t * 71) * b, cam[1] + (cam[3] - cam[1]) * q + Math.sin(t * 93) * b]; }
    if (doof) donker = Math.max(0, Math.min(1, donker + doof * dt / (doof < 0 ? .9 : .4)));
    if (plein) stapPlein(dt); if (blad) blad += dt;
    // het feest danst op de maat, de snippers dwarrelen
    if (feest) { for (const id in DANS) { if (wie[id].binnen) continue; const [h, u] = DANS[id], m = wie[id]; if (!m.loopt) m.hop = Math.abs(Math.sin((t + u) * Math.PI * 2)) * h; if ((id === 'truus' || id === 'kaat') && !m.loopt) m.links = ((t + u) | 0) % 2 === (id === 'kaat' ? 0 : 1); } if (!ik.loopt && !slok) ik.hop = Math.abs(Math.sin(t * Math.PI * 2)) * 1.4; snip.forEach(s => { s.y += s.v * dt; s.x += Math.sin(t * 2 + s.i) * 9 * dt; if (s.y > 596) s.y = 396; }); if (hond.loopt) hond.hop = 0; }
    const er = []; lopers = lopers.filter(q => { const { o } = q, a = q.x - o.x, b = q.y - o.y, l = Math.hypot(a, b), s = q.v * dt; o.loopt = true; if (o !== ik) o.f = (o.f || 0) + dt * (o === grot ? 9 : Math.max(3, q.v / 5)); if (l <= s) { o.x = q.x; o.y = q.y; o.loopt = false; er.push(q); return false; } o.x += a / l * s; o.y += b / l * s; kijk(o, a, b); return true; }); er.forEach(q => q.f?.());
    if ((ik.loopt && !ik.weg || grot?.loopt) && (stapT -= dt) <= 0) { stapT = .3; fx(grot ? 'stapsteen' : 'stap', .7); }
    if (slok && (slok.t += dt / .7) >= 1) { slok = null; ik.bol = 1; ik.r = 'onder'; ik.links = false; fx('slok', 1, .1); ik.oog = 1; }
    if (grot) { if (!grot.loopt) grot.f = (grot.f || 0) + dt * 2; if (grot.zit) { grot.zak = Math.min(1, grot.zak + dt * 2.5); if (grot.slaapt !== undefined) grot.slaapt += dt; grot.kaars = Math.max(.05, grot.kaars - dt * .02); } if (grot.flits) grot.flits = Math.max(0, grot.flits - dt / 1.1); if (grot.uit) grot.uit += dt; if (grot.geeuw && (grot.geeuw += dt / .8) >= 1) grot.geeuw = 0; } };

  const slinger = (g, cx, cy, wind, aan) => bol.forEach(([x, y], i) => { const X = x - cx, Y = y - cy + Math.round(Math.sin(S.t * wind + x * .03) * (wind > 2 ? 2.4 : 1.4)); g.fillStyle = '#4a2c38'; g.fillRect(X - 4, Y - 1, 9, 1); g.fillStyle = ['#ffd860', '#ff80b4', '#8fd4d8', '#a4dc78'][i % 4]; if (i % 2) { g.fillRect(X - 2, Y, 5, 2); g.fillRect(X - 1, Y + 2, 3, 2); g.fillRect(X, Y + 4, 1, 1); } else { g.fillRect(X - 1, Y, 3, 4); g.fillStyle = '#fff6d8'; g.fillRect(X, Y + 1, 1, 1); if ((i * 7 % 13) / 13 < aan && (aan < 1 || Math.sin(S.t * 3 + i * 2.1) > .3)) { g.globalAlpha = .28; g.fillStyle = '#ffd860'; g.fillRect(X - 3, Y - 1, 7, 7); g.globalAlpha = 1; } } });
  const grond = (g, cx, cy) => { g.drawImage(w.schoon, -cx, -cy); if (plein) grondPlein(g, cx, cy); };
  { const o = D.reis.onder; D.reis.onder = (g, cx, cy) => { o(g, cx, cy); if (S.fase === 'film') sc?.onder?.(g, cx, cy); }; }
  const teken = (g, cx, cy) => { sc?.teken?.(g, cx, cy);
    if (slok) { const u = slok.t, x = 556 + (586 - 556) * u - cx, y = 424 + 13 * u - Math.sin(u * Math.PI) * 16 - cy, q = u < .75 ? 1 : 1 - (u - .75) * 2.4; g.drawImage(LOSPUNT, x - 6 * q | 0, y - 4 * q | 0, 12 * q | 0, 8 * q | 0); }
    if (feest) slinger(g, cx, cy, 1.7, 1); if (plein) losPlein(g, cx, cy);
    if (feest) snip.forEach(s => { g.fillStyle = ['#ff80b4', '#ffd860', '#8fd4d8', '#fff6d8'][s.i & 3]; const k = Math.sin(t * 5 + s.i) > 0; g.fillRect(s.x - cx | 0, s.y - cy | 0, k ? 2 : 1, k ? 1 : 2); });
    // blaadjes die voorbij waaien
    if (blad) for (let i = 0; i < 16; i++) { const x = ((D.hash(i, 1, 310) * 760 + blad * (46 + i % 5 * 12)) % 760 + 760) % 760 - 40, y = 60 + D.hash(i, 2, 310) * 290 + Math.sin(blad * 2 + i) * 9; g.fillStyle = ['#e2a23c', '#c8623c', '#8fae48'][i % 3]; const k = Math.sin(blad * 6 + i) > 0; g.fillRect(x | 0, y | 0, k ? 3 : 2, k ? 1 : 2); } };

  // De grot tekenen we zelf, over het hele beeld: rots, een paar stenen, een kaars op een platte steen, en het licht daarvan.
  const licht = D.mk(W >> 1, H >> 1), lg = licht.getContext('2d'), KX = 306, KY = 206, STENEN = [[210, 160, 3], [246, 236, 5], [424, 170, 7], [398, 252, 9], [470, 214, 4]].map(([x, y, n]) => ({ x, y, c: D.T.steen(n) })), ZUILEN = [[238, 196, 1], [410, 196, 2], [360, 142, 0]].map(([x, y, n]) => ({ x, y, c: D.T.zuil(n) }));
  const plaat = (() => { const p = new D.Doek(38, 16); p.schaduwbol(18, 8, 16, 6, ['#454a68', '#5d6480', '#7e869b', '#a3abb5'].map(K), 6, .12); return p.rand().klaar(); })();
  const schijn = (x, y, rx, ry, k, a) => { const v = lg.createRadialGradient(0, 0, 0, 0, 0, 1); [[0, 1], [.25, .72], [.5, .34], [.75, .1], [1, 0]].forEach(([q, n]) => v.addColorStop(q, `rgba(${k},${n * a})`)); lg.save(); lg.translate(x / 2, y / 2); lg.scale(rx / 2, ry / 2); lg.fillStyle = v; lg.fillRect(-1, -1, 2, 2); lg.restore(); };
  const tekenGrot = g => { const q = grot, dx = -Math.round(S.cam[0] - W / 2), dy = -Math.round(S.cam[1] - H / 2), kamer = D.kamers.grot, lang = Math.round(4 + q.kaars * 13), flik = .9 + .1 * Math.sin(S.t * 9.7) * Math.sin(S.t * 6.1), top = KY - 9 - lang;
    g.fillStyle = '#0d0814'; g.fillRect(0, 0, W, H); g.save(); g.translate(dx, dy); g.drawImage(kamer.grond, 0, 0);
    const gloop = () => { const X = Math.round(q.x), Y = Math.round(q.y), p = D.gloop.nu(q.r, q.f), z = Math.round(q.zak * 3 + (q.slaapt === undefined ? 0 : .8 - Math.cos(q.slaapt * 4.2) * 1.1)); g.fillStyle = 'rgba(12,8,30,.5)'; g.fillRect(X - 10, Y - 3, 21, 4); g.fillRect(X - 12 - z, Y - 2, 25 + z * 2, 2); g.save(); g.translate(X, 0); if (q.links) g.scale(-1, 1); g.drawImage(p, -19 - z, Y - p.height + 2 + z, p.width + z * 2, p.height - z); g.restore();
      if (q.geeuw) { const n = Math.sin(q.geeuw * Math.PI), h = Math.round(n * 5), b = 2 + Math.round(n * 2); if (h) { g.fillStyle = '#5a1454'; g.fillRect(X - b, Y - 6 + z - (h >> 1), b * 2, h); g.fillRect(X - b + 1, Y - 7 + z - (h >> 1), b * 2 - 2, h + 2); if (h > 3) { g.fillStyle = '#ff80b4'; g.fillRect(X - 1, Y - 5 + z, 3, 1); } } } };
    const kaars = () => { g.drawImage(plaat, KX - 18, KY - 13); g.fillStyle = '#d8c8a8'; g.fillRect(KX - 6, KY - 9, 12, 2); g.fillStyle = '#f7ecd4'; g.fillRect(KX - 3, top, 6, lang); g.fillStyle = '#c9b48c'; g.fillRect(KX + 1, top, 2, lang); g.fillStyle = '#fffaf0'; g.fillRect(KX - 4, top + 1, 1, 3); g.fillStyle = '#3b2a3e'; g.fillRect(KX, top - 2, 1, 2); };
    [...STENEN, ...ZUILEN].map(s => [s.y, () => g.drawImage(s.c, s.x - (s.c.width >> 1), s.y - s.c.height + 2)]).concat([[KY, kaars], [q.y, gloop]]).sort((a, b) => a[0] - b[0]).forEach(s => s[1]());
    // licht: bijna donker, warm rond de kaars, een koude streep bij de ingang
    lg.globalCompositeOperation = 'source-over'; lg.fillStyle = '#2a2852'; lg.fillRect(0, 0, W >> 1, H >> 1); lg.globalCompositeOperation = 'lighter'; lg.globalAlpha = 1; const vuur = q.uit ? Math.max(0, 1 - q.uit * 5) : 1, r = (120 + q.kaars * 70) * flik * (.3 + .7 * vuur); if (vuur) { schijn(KX, KY - 4, r, r * .8, '253,192,142', vuur); schijn(KX, KY - 4, r * .5, r * .4, '76,48,28', vuur); } schijn(320, 330, 90, 70, '90,110,170', .6); if (q.uit) schijn(336, 214, 70, 50, '96,84,140', .7);
    if (q.flits) { const f = fel(q.flits); lg.globalAlpha = f; lg.drawImage(kamer.straal, 0, 0); lg.drawImage(kamer.straal, 0, 0); lg.globalAlpha = 1; schijn(320, 316, 210, 190, '190,206,255', f); schijn(326, 250, 120, 110, '150,170,240', f * .8); }
    g.globalCompositeOperation = 'multiply'; g.imageSmoothingEnabled = true; g.drawImage(licht, 0, 0, W, H); g.globalCompositeOperation = 'lighter'; g.imageSmoothingEnabled = false; g.globalAlpha = .5; g.drawImage(kamer.gloed, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
    // vlam, of het laatste rookje
    if (q.uit) { g.fillStyle = '#c8c0d8'; for (let i = 0; i < 9; i++) { const u = (q.uit * .5 + i * .1) % .9; if (q.uit < i * .08) continue; g.globalAlpha = .55 * (1 - u / .9) * Math.max(0, 1 - q.uit * .6); g.fillRect(KX + Math.round(Math.sin(u * 9 + 1) * 3 * u), top - 3 - Math.round(u * 26), 2, 2); } g.globalAlpha = 1; } else { const wieg = Math.sin(S.t * 7) > .5 ? 1 : 0, hoog = Math.sin(S.t * 11) > 0 ? 1 : 0; g.fillStyle = 'rgba(255,170,70,.13)'; for (const s of [13, 9, 6]) for (let y = -s; y <= s; y++) { const b = Math.round(Math.sqrt(s * s - y * y)); g.fillRect(KX - b, top - 5 + y, b * 2 + 1, 1); } g.fillStyle = '#f0823c'; g.fillRect(KX - 2, top - 7, 5, 5); g.fillRect(KX - 1 + wieg, top - 10 - hoog, 3, 4 + hoog); g.fillStyle = '#ffd772'; g.fillRect(KX - 1, top - 7, 3, 4); g.fillRect(KX + wieg, top - 9, 1, 3); g.fillStyle = '#fff6cf'; g.fillRect(KX, top - 6, 1, 3); }
    // hij slaapt: twee kleine z'jes die opstijgen
    if (q.slaapt > .25) for (let i = 0; i < 2; i++) { const u = (q.slaapt * .62 + i * .5) % 1; if (q.slaapt * .62 + i * .5 < .5 + i * .5) continue; const n = 3 + Math.round(u * 2), x = Math.round(q.x + 9 + u * 13 + Math.sin(u * 7) * 2), y = Math.round(q.y - 17 - u * 21); g.globalAlpha = Math.min(1, u * 5, (1 - u) * 2.5) * .85; g.fillStyle = '#ffd9e6'; g.fillRect(x, y, n, 1); g.fillRect(x, y + n - 1, n, 1); for (let j = 1; j < n - 1; j++) g.fillRect(x + n - 1 - j, y + j, 1, 1); g.globalAlpha = 1; }
    g.restore(); };
  // ---- HET PLEIN IN DE NACHT. Alles is hier een keer getekend; in de film wordt alleen gekopieerd.
  // de ander: van achteren, twee keer zo hoog als Gloop. Alleen een rug
  const ANDER = [0, 1, 2, 3, 4, 5].map(f => { const p = new D.Doek(60, 52), s = Math.sin(f / 6 * Math.PI * 2), c = Math.cos(f / 6 * Math.PI * 2), hh = 38 - s * 1.4, bw = 20 + s, cx = 29, bot = 46, tint = ['#7a1f6e', '#ad2f86', '#e0509c', '#ff80b4', '#ffbcd0'].map(K);
    for (let y = 0; y <= hh; y++) { const u = y / hh, b = u < .55 ? Math.sqrt(1 - (1 - u / .55) ** 2) * bw * .88 : bw * (.88 + (u - .55) * .32), o = Math.sin(f / 6 * Math.PI * 2 + 1) * (1 - u) * 1.6, B = Math.round(b); for (let x = -B; x <= B; x++) { const a = x / bw, li = .8 - u * .55 - a * .38 + (D.noise((x + 40) / 5, y / 6, 5) - .5) * .12; let k = li > .9 ? 4 : li > .64 ? 3 : li > .36 ? 2 : li > .12 ? 1 : 0; if (u > .94) k = Math.max(0, k - 1); p.set(cx + Math.round(x + o), Math.round(bot - hh + y), tint[k]); } }
    // druipende rand, glans op de kruin en belletjes, net als bij Gloop
    [-19, -13, -6, 1, 7, 14].forEach((x, i) => p.rect(cx + x, bot, 4 + (i & 1), 2 + ((f + i * 2) % 6 < 3 ? 1 : 0) + (i % 3 === 1 ? 1 : 0), tint[1])); const top = Math.round(bot - hh), o = Math.round(Math.sin(f / 6 * Math.PI * 2 + 1) * 1.4);
    p.rect(cx - 11 + o, top + 4, 7, 2, '#fff0f4').rect(cx - 13 + o, top + 6, 3, 3, '#fff0f4'); [[13, 0], [-14, 2], [4, 4], [-5, 1], [9, 3]].forEach(([x, i]) => { const y = bot - 6 - (f + i * 1.7) % 6 * 3 | 0; p.rect(cx + x, y, 2, 2, tint[3]).set(cx + x, y, tint[4]); }); return p.rand(.3).klaar(); });
  const slag = (c, voet) => { const b = D.mk(c.width + 34, 26), q = b.getContext('2d'); q.setTransform(1, 0, -.62, .42, 16, 23); q.drawImage(c, -(c.width >> 1), -voet); q.setTransform(1, 0, 0, 1, 0, 0); q.globalCompositeOperation = 'source-in'; q.fillStyle = 'rgba(16,14,52,.62)'; q.fillRect(0, 0, b.width, b.height); return b; }, ANDERSLAG = slag(ANDER[0], 49);
  const nep = (g, cx, cy) => { const f = S.t * (plein?.ren ? 9 : 1.6); g.drawImage(ANDER[Math.floor(f) % 6], Math.round(S.nep.x) - cx - 29, Math.round(S.nep.y) - cy - 48); };
  // nat plein: plasjes op de stenen
  const PLASJES = Array.from({ length: 60 }, (_, i) => [712 + D.hash(i, 1, 340) * 196 | 0, 462 + D.hash(i, 2, 340) * 104 | 0, 5 + D.hash(i, 3, 340) * 13 | 0]).filter(([x, y, b]) => Math.hypot((Math.abs(x - 810) + b) / 98, (y - 512) / 55) < .96 && !(Math.abs(x - 810) < 26 + b && y > 508 && y < 534));
  const NAT = (() => { const p = new D.Doek(220, 130); PLASJES.forEach(([x, y, b], n) => { for (let j = -3; j <= 3; j++) for (let i = -b; i <= b; i++) { const r = Math.hypot(i / b, j / (2 + b / 9)) + (D.noise((x + i) / 4, (y + j) / 2, n) - .5) * .5; if (r < 1) p.set(x + i - 700, y + j - 450, r > .8 ? '#5f6288' : j < 0 ? '#7f8cc0' : '#9db0dc', 170); } }); return p.klaar(); })();
  const grondPlein = (g, cx, cy) => { g.drawImage(NAT, 700 - cx, 450 - cy); if (plein.zwart && !plein.leeg) { if (S.nep) g.drawImage(ANDERSLAG, Math.round(S.nep.x) - cx - 16, Math.round(S.nep.y) - cy - 23); } };
  // regen: twee tegels die naadloos schuiven
  const DRUP = [[90, 7, .3, 1], [60, 13, .55, 2]].map(([n, lang, a, s]) => { const c = D.mk(256, 256), q = c.getContext('2d'); for (let i = 0; i < n; i++) { const x = D.hash(i, s, 350) * 256 | 0, y = D.hash(i, s + 5, 350) * 256 | 0, l = lang * (.7 + D.hash(i, s + 9, 350) * .6) | 0; for (let j = 0; j < l; j++) { q.fillStyle = `rgba(190,208,255,${(a * (j + 2) / l).toFixed(2)})`; q.fillRect((x - Math.floor(j * .22) + 256) % 256, (y + j) % 256, 1, 1); } } return c; });
  const regen = (g, i, v, a) => { const y = (t * v) % 256, x = (-t * v * .22) % 256; g.globalAlpha = a; for (let X = x - cxr % 256 - 256; X < W; X += 256) for (let Y = y - cyr % 256 - 256; Y < H; Y += 256) if (X > -256 && Y > -256) g.drawImage(DRUP[i], X | 0, Y | 0); g.globalAlpha = 1; }; let cxr = 0, cyr = 0;
  // regen in het licht van een lantaarn, en dat licht op de natte grond
  const KEGEL = [0, 1, 2, 3, 4, 5].map(f => { const c = D.mk(80, 76), q = c.getContext('2d'); for (let i = 0; i < 46; i++) { const x = D.hash(i, 1, 360) * 80, y0 = (D.hash(i, 2, 360) * 76 + f * 76 / 6) % 76, d = Math.hypot((x - 40) / 38, (y0 - 26) / 46); if (d > 1) continue; q.fillStyle = `rgba(255,214,150,${((1 - d) * .9).toFixed(2)})`; q.fillRect(x - y0 * .22 + 6 | 0, y0 | 0, 1, 6); } return c; });
  const GLANS = [0, 1, 2, 3].map(f => { const c = D.mk(30, 26), q = c.getContext('2d'); for (let y = 0; y < 26; y++) { const b = 3 + D.hash(y, f, 370) * 8 * (1 - y / 30); if (D.hash(y, f, 371) > .78) continue; q.fillStyle = `rgba(255,170,80,${(.5 * (1 - y / 26)).toFixed(2)})`; q.fillRect(15 - b + (D.hash(y, f, 372) - .5) * 4 | 0, y, b * 2 | 0, 1); } return c; });
  const VIGNET = (() => { const c = D.mk(W >> 1, H >> 1), q = c.getContext('2d'), v = q.createRadialGradient(160, 94, 26, 160, 94, 104); v.addColorStop(0, '#ffffff'); v.addColorStop(.45, '#a4aad8'); v.addColorStop(1, '#262858'); q.fillStyle = v; q.fillRect(0, 0, 320, 180); return c; })();
  // de kraam die omvalt: twaalf standen om zijn rechterpoot, daarna ligt het puin er
  const KRAAM = w.kapot.find(k => k.naam === 'de kraam'), VAL = Array.from({ length: 13 }, (_, i) => { const h = KRAAM.heel, c = D.mk(150, 90), q = c.getContext('2d'); q.imageSmoothingEnabled = false; q.translate(70, 84); q.rotate((i / 12) * 1.42); q.drawImage(h, -60, -52); return c; });
  const FRUIT = Array.from({ length: 16 }, (_, i) => ({ x: 890 + D.hash(i, 1, 380) * 44, v: 14 + D.hash(i, 2, 380) * 62, h: 26 + D.hash(i, 3, 380) * 26, y: 544 + D.hash(i, 4, 380) * 26, k: ['#e2553f', '#f0a93c', '#6fb653', '#8f5ab0'][i & 3], l: ['#ff9a6c', '#ffe08a', '#c4ea80', '#cf9ae0'][i & 3] }));
  // wat los over het plein ligt of vliegt, nog onder het licht
  // brokken die wegvliegen: hout, pannen en glas. kl: [donker, licht] om en om
  const brokken = (x, y, z, n, kl, wijd = 20) => { (plein.brok ||= []).push(...Array.from({ length: n }, (_, i) => { const a = D.hash(i, x, 400) * 6.28, v = 40 + D.hash(i, x, 401) * 130; return { x: x + (D.hash(i, x, 402) - .5) * wijd * 2, y: y + D.hash(i, x, 403) * 8, z: z * (.3 + D.hash(i, x, 404) * .7), vx: Math.cos(a) * v, vy: Math.sin(a) * v * .35 + 12, vz: 60 + D.hash(i, x, 405) * 130, k: kl[i % kl.length], b: 3 + D.hash(i, x, 406) * 8 | 0 }; })); };
  F.brokken = brokken;
  const losPlein = (g, cx, cy) => { plein.brok?.forEach(b => { const x = b.x - cx | 0, y = b.y - b.z - cy | 0, kort = b.stil || (S.t * 12 + b.b | 0) & 1; if (b.z > 2) { g.fillStyle = 'rgba(16,14,52,.4)'; g.fillRect(x, b.y - cy | 0, b.b, 1); } g.fillStyle = b.k[0]; g.fillRect(x, y - 2, kort ? b.b + 1 : 3, kort ? 3 : b.b + 1); g.fillStyle = b.k[1]; g.fillRect(x, y - 2, kort ? b.b : 1, kort ? 1 : b.b); }); if (!plein.leeg) slinger(g, cx, cy, 6, plein.sling || 0); const u = plein.val; if (u === null || u < .15) return; const n = u - .15; FRUIT.forEach(f => { const T0 = Math.sqrt(f.h / 170), z = n < T0 ? f.h - 170 * n * n : Math.abs(Math.sin((n - T0) * 9)) * 6 * Math.max(0, 1 - (n - T0) * 2), d = 1 - Math.exp(-n * 2.2), x = f.x + f.v * d - cx | 0, y = f.y - z - cy | 0; g.fillStyle = f.k; g.fillRect(x, y - 3, 4, 4); g.fillStyle = f.l; g.fillRect(x, y - 3, 1, 2); }); };
  const stapPlein = dt => { const p = plein; p.t += dt;
    // een lamp flikkert twee keer en is dan weg
    if (p.uit) { const u = p.uit[1] += dt; p.uit[0].uit = u > .12 || u < .045; if (u > .12) p.uit = null; }
    p.vaag = p.zwart ? 1 : Math.min(.62, .1 + p.t * .3); if (p.flits) p.na = 1; p.flits = Math.max(0, p.flits - dt / (p.duur || 1));
    // de ander ramt: ren = [naar x, naar y, in hoeveel tellen, wat er dan gebeurt]. Hij komt op gang, raakt, en veert een stukje terug
    if (p.ren && S.nep) { const r = p.ren; r.van ||= [S.nep.x, S.nep.y]; r.t = (r.t || 0) + dt / r[2]; const q = Math.min(1, r.t) ** 2; S.nep.x = r.van[0] + (r[0] - r.van[0]) * q; S.nep.y = r.van[1] + (r[1] - r.van[1]) * q; if (r.t >= 1) { p.ren = null; p.veer = [r[0], Math.sign(r.van[0] - r[0]) * 9, 0]; r[3]?.(); } }
    if (p.veer && S.nep && !p.ren) { p.veer[2] = Math.min(1, p.veer[2] + dt / .35); S.nep.x = p.veer[0] + p.veer[1] * Math.sin(p.veer[2] * Math.PI / 2); if (p.veer[2] >= 1) p.veer = null; }
    if (p.brok) { for (const b of p.brok) { if (b.stil) continue; b.x += b.vx * dt; b.y += b.vy * dt; b.z += b.vz * dt; b.vz -= 330 * dt; if (b.z <= 0) { b.z = 0; if (b.vz > -50) b.stil = 1; else { b.vz *= -.36; b.vx *= .5; b.vy *= .5; } } } }
    if (p.val !== null && !p.leeg) { p.val += dt; const u = Math.min(1, p.val / .48), i = Math.round(u * u * 12); if (p.val < .56) Object.assign(KRAAM.ding, { c: VAL[i], x: KRAAM.hx - 10, y: KRAAM.hy - 32 }); else if (!p.neer) { p.neer = 1; breek(KRAAM, true); S.fx.push({ stof: 1, x: 1070, y: 542, t: 0 }); } } else if (p.val !== null) p.val += dt; };
  // hoe fel de bliksem is: meteen vol, een kleine dip, nog eens vol, en dan wegzakken
  const fel = f => { const u = 1 - f; return f <= 0 ? 0 : u < .14 ? 1 : u < .22 ? .62 : u < .6 ? 1 : (1 - (u - .6) / .4) ** 2; };
  const ZWART = [20, 22, 56], DONKER = [62, 68, 134], LICHT = [226, 230, 255];
  const tekenPlein = g => { const p = plein, cx = Math.round(Math.max(0, Math.min(D.WW - W, S.cam[0] - W / 2))), cy = Math.round(Math.max(0, Math.min(D.WH - H, S.cam[1] - H / 2))), k = p.zwart ? fel(p.flits) : 0; cxr = cx; cyr = cy;
    const kl = p.zwart ? D.mix(p.val === null && !p.na ? ZWART : DONKER, LICHT, k) : D.mix([255, 255, 255], [96, 100, 170], p.vaag);
    // bliksem haalt de kleur uit het gras, maar niet uit het roze
    if (p.zwart) { g.globalAlpha = .26; g.fillStyle = '#4a5090'; g.fillRect(0, 0, W, H); g.globalAlpha = k * .75; if (S.nep) nep(g, cx, cy); g.globalAlpha = 1; }
    g.globalCompositeOperation = 'multiply'; g.fillStyle = `rgb(${kl[0] | 0},${kl[1] | 0},${kl[2] | 0})`; g.fillRect(0, 0, W, H); if (p.zwart) { g.imageSmoothingEnabled = true; g.globalAlpha = 1 - .7 * k; g.drawImage(VIGNET, 0, 0, W, H); g.globalAlpha = 1; g.imageSmoothingEnabled = false; }
    g.globalCompositeOperation = 'lighter'; if (k > .9 && p.flits > .86) { g.fillStyle = 'rgba(150,160,220,.35)'; g.fillRect(0, 0, W, H); }
    if (!p.zwart) LAMPEN.forEach((l, i) => { if (l.uit) return; const nat = l.y < 510 && Math.abs(l.x - 810) < 90, x = l.x - cx, y = l.y - cy; if (nat) g.drawImage(GLANS[(t * 9 + i | 0) & 3], x - 15, y + 33); g.globalAlpha = .75; g.drawImage(KEGEL[(t * 26 + i * 2 | 0) % 6], x - 40, y - 24); g.globalAlpha = 1; });
    // de feestlampjes, zolang ze branden
    if (p.sling) bol.forEach(([x, y], i) => { if ((i * 7 % 13) / 13 >= p.sling) return; const X = x - cx, Y = y - cy + Math.round(Math.sin(S.t * 6 + x * .03) * 2.4); g.fillStyle = ['#c89a30', '#b84878', '#4a9ca0', '#6c9c40'][i % 4]; g.fillRect(X - 1, Y + 1, 3, 4); g.globalAlpha = .3; g.fillRect(X - 4, Y - 1, 9, 8); g.globalAlpha = 1; });
    g.globalCompositeOperation = 'source-over';
    // spatjes op de grond
    const a = .22 + k * .6; g.fillStyle = '#c8d6ff'; for (let i = 0; i < 90; i++) { const u = t * 3.4 + D.hash(i, 1, 390), n = Math.floor(u), v = u - n; if (v > .5) continue; const x = D.hash(i, n, 391) * W | 0, y = D.hash(i, n, 392) * H | 0; g.globalAlpha = a * (1 - v * 2); if (v < .16) g.fillRect(x, y - 1, 1, 2); else { const r = v < .33 ? 1 : 2; g.fillRect(x - r, y - (r === 1 ? 1 : 0), 1, 1); g.fillRect(x + r, y - (r === 1 ? 1 : 0), 1, 1); } }
    regen(g, 0, 460, .5 + k * .5); regen(g, 1, 640, .55 + k * .45); };
  // Bewegen en inzoomen doet de browser met het hele beeld. Zo schuift de camera ook tussen twee spelpixels in, in plaats van met schokjes.
  // midden: het punt van het beeld (in spelpixels) dat in het midden van het scherm komt. Ingezoomd mag de camera verder naar de rand van het dorp dan het hele beeld kan
  const v = $('s'), midden = () => { const b = W / zoom, h = H / zoom, as = (c, maat, kijk, wereld) => { if (grot) return maat / 2 + c - maat / 2 - Math.round(c - maat / 2); const basis = Math.round(Math.max(0, Math.min(wereld - maat, c - maat / 2))); return Math.max(kijk / 2, Math.min(wereld - kijk / 2, c)) - basis; }; return [as(S.cam[0], W, b, D.WW), as(S.cam[1], H, h, D.WH), b, h]; };
  const camera = () => { let s = ''; if (S.cam) { const [x, y] = midden(); s = `translate(${(50 - zoom * x / W * 100).toFixed(4)}%,${(50 - zoom * y / H * 100).toFixed(4)}%) scale(${+zoom.toFixed(4)})`; } if (v.style.transform !== s) v.style.transform = s; };
  const kader = () => { if (!S.cam) return { x: 0, y: 0, w: W, h: H, ver: 1 }; const [x, y, b, h] = midden(); return { x: x - b / 2, y: y - h / 2, w: b, h, ver: 1 }; };
  const rand0 = () => [Math.round(Math.max(0, Math.min(D.WW - W, S.cam[0] - W / 2))), Math.round(Math.max(0, Math.min(D.WH - H, S.cam[1] - H / 2)))];
  // gewone regen over het beeld, buiten het plein: strepen en spatjes op de grond
  const bui = g => { [cxr, cyr] = rand0(); g.fillStyle = '#c8d6ff'; for (let i = 0; i < 70; i++) { const q = t * 3.2 + D.hash(i, 1, 393), n = Math.floor(q), v = q - n; if (v > .4) continue; g.globalAlpha = water * .4 * (1 - v * 2.4); const x = D.hash(i, n, 394) * W | 0, y = D.hash(i, n, 395) * H | 0; if (v < .16) g.fillRect(x, y - 1, 1, 2); else { g.fillRect(x - 1, y, 1, 1); g.fillRect(x + 1, y, 1, 1); } } regen(g, 0, 460, .55 * water); regen(g, 1, 640, .6 * water); };
  const slot = (g, cv) => { if (plein) tekenPlein(g); if (grot) tekenGrot(g); if (water) bui(g); if (sc?.over) sc.over(g, ...rand0()); camera(); if (donker > 0) { g.globalAlpha = donker; g.fillStyle = '#0d0814'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } };
  // klaar of overgeslagen: alles wat de film heeft aangeraakt gaat terug, op welk moment dan ook
  const klaar = () => { if (S.fase !== 'film') return; v.style.transform = ''; zoom = 1; sc?.weg?.(); sc = null; leeg(); plein = null; schok = 0; S.fx.length = 0; blad = 0; stappen = []; lopers = []; cam = grot = null; roodfilm(false); dorp(true); dakfilm(0); zonderFeest(); w.lampen.forEach(l => { if (!w.kapot.some(k => k.lamp === l)) l.uit = false; }); Object.assign(ik, { weg: false, loopt: false, oog: null, bol: 0, route: null, x: 810, y: 590, r: 'onder', links: false }); Object.assign(hond, { weg: false, loopt: false, hop: 0, route: null }); S.mensen.forEach(m => Object.assign(m, { hop: 0, rent: false, route: null, loopt: false, binnen: false })); S.nep = S.cam = null; S.ballon = []; $('film').hidden = true; tekst(''); G('muziek', null, { over: nr >= D.SCENELIJST.length ? 2 : .6 }); G('omgeving', null); na(); };
  $('sla').onclick = e => { e.stopPropagation(); klaar(); }; $('film').onpointerdown = () => druk(true); $('film').onpointerup = () => druk(false);
  D.film = { start, stap, grond, teken, slot, klaar, nep, druk, kader, naar: naarscene, get t() { return t; }, get u() { return u; }, get scene() { return D.SCENELIJST[nr]; }, get vraag() { return vraag; } };
})();
// Terwijl het dorp getekend wordt, weten de bewoners en dieren welk plaatje aan de beurt is (zie 30-wezens.js).
{ const teken = D.teken; D.teken = () => { const S = D.S; D.tekent = 1; for (const id of ['kip', 'eend']) D.dieren[id] = S.fase === 'spel' ? S.los.filter(d => d.id === id && (d.kamer || null) === S.kamer).sort((a, b) => a.y - b.y) : []; try { teken(); } finally { D.tekent = 0; } }; }
