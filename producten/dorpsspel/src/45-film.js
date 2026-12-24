// De intro van 32 seconden. Gloop hoort bij het dorp, gaat na een briefje alleen naar de grot, valt in slaap, en komt terug in een kapot dorp.
// Wat er die nacht gebeurde, laten we nergens zien: de speler mag denken dat Gloop het zelf was.
D.INTRO = { thuis: 'Acht jaar woont hij hier nu.', leuk: 'Ze zijn aan hem gewend geraakt.', taart: 'Die avond kreeg hij het eerste stuk taart.', brief: 'Later lag er een briefje bij zijn glas.', briefje: 'Kom naar de grot. Alleen.', weg: 'Hij ging.', wacht: 'Hij wachtte.', later: 'De volgende ochtend.', zes: 'Zes getuigen.', een: 'Zes getuigen. Eén verdachte.' };
(() => {
  const S = D.S, w = D.wereld, { ik, hond, wie, kijk } = D.spel, $ = id => document.getElementById(id), W = D.W, H = D.H, K = D.kleur;
  let t = 0, na = null, stappen = [], donker = 1, doof = 0, zoom = 1, cam = null, feest = false, rondje = 0, slok = null, grot = null, lopers = [], stapT = 0;
  const tekst = s => { $('filmtekst').textContent = s || ''; $('filmtekst').className = ''; };
  // geluid: alles mag ontbreken
  const G = (f, ...a) => { if (window.Geluid && Geluid[f]) Geluid[f](...a); }, fx = (n, volume = 1, pan = 0) => G('speel', n, { volume, pan });

  // het dorp heel of kapot zetten, steeds dezelfde dingen
  const breek = (k, stuk) => { k.ding.weg = false; Object.assign(k.ding, stuk ? k.puin : { c: k.heel, x: k.hx, y: k.hy }); if (k.lamp) k.lamp.uit = stuk; };
  // in de film druipt er niets roze uit de daken: wat er gebeurd is, laten we open
  const gaten = w.daken.map(d => { const c = D.mk(d.c.width, d.c.height), g = c.getContext('2d'); g.drawImage(d.c, 0, 0); const b = g.getImageData(0, 0, c.width, c.height), q = b.data; for (let i = 0; i < q.length; i += 4) if (q[i] > 200 && q[i + 2] > 120) q[i + 3] = 0; g.putImageData(b, 0, 0); return [d.c, c]; }), dakfilm = aan => w.daken.forEach((d, i) => { d.c = gaten[i][aan ? 1 : 0]; });
  const dorp = stuk => { w.kapot.forEach(k => { k.puin = k.puin || { c: k.ding.c, x: k.ding.x, y: k.ding.y }; breek(k, stuk); }); w.daken.forEach(d => { d.weg = !stuk; }); w.posters.forEach(d => { d.weg = true; }); };

  // slingers met lampjes boven het plein
  const bol = [], lijn = (a, b, n, hang) => { for (let i = 0; i <= n; i++) { const u = i / n; bol.push([a[0] + (b[0] - a[0]) * u | 0, a[1] + (b[1] - a[1]) * u + Math.sin(u * Math.PI) * hang | 0]); } };
  lijn([505, 318], [616, 318], 14, 16); lijn([505, 318], [418, 314], 11, 12); lijn([616, 318], [703, 316], 11, 12);
  const WARM = [255, 205, 130], feestlicht = [[530, 350], [590, 350], [508, 400], [614, 400], [560, 446]].map(([x, y]) => ({ x, y, r: 74, koel: WARM }));

  // de feesttafel: taart in het midden, een glas aan zijn kant. weg: hoeveel punten eruit zijn, bord: een punt klaar op een bord, brief: het briefje
  const punt = (p, x, y) => { for (let j = 0; j < 5; j++) p.rect(x + j, y + j, 9 - j * 2, 1, j ? '#eebc58' : '#f0bd6a'); p.rect(x + 1, y + 1, 7, 1, '#ffe9a8').rect(x + 4, y + 2, 1, 1, '#fff6d8').rect(x + 3, y + 5, 3, 1, '#c07a3a'); };
  const tafel = (weg, bord, brief) => { const p = new D.Doek(76, 29);
    p.rect(6, 20, 4, 8, '#7d4c40').rect(66, 20, 4, 8, '#5a3640').rect(2, 7, 72, 11, '#f7ecd4').rect(2, 7, 72, 1, '#fffaf0').rect(2, 18, 72, 6, '#d8c4b8'); for (let x = 2; x < 74; x += 6) p.rect(x, 18, 1, 6, '#b9a2a4').rect(x + 2, 24, 3, 1, '#d8c4b8');
    // taart: korst, vulling, stukjes appel, en een hap uit de rechterkant
    for (let y = -6; y <= 8; y++) for (let x = -15; x <= 15; x++) { const top = Math.hypot(x / 15, y / 6), wand = y > 0 && Math.abs(x) <= 15 && y - 3 <= Math.sqrt(Math.max(0, 1 - (x / 15) ** 2)) * 6, hoek = Math.atan2(y / 6, x / 15), uit = hoek > -.35 && hoek < -.35 + weg * .75; if (uit && (top <= 1 || wand && x > 4)) { if (top <= 1) p.set(33 + x, 8 + y, top > .9 ? '#a89a9c' : '#e4dcd8'); continue; } if (top <= 1) p.set(33 + x, 8 + y, top > .84 ? (y < 0 ? '#e0a050' : '#f0bd6a') : D.hash(x >> 1, y >> 1, 7) > .6 ? '#ffe9a8' : D.hash(x, y, 8) > .75 ? '#c8842c' : '#eebc58'); else if (wand) p.set(33 + x, 8 + y, x < -8 ? '#dca050' : x > 7 ? '#8f5a34' : '#c07a3a'); }
    const glas = (x, y) => p.rect(x, y, 5, 6, '#c8ecec').rect(x, y + 2, 5, 4, '#e2a23c').rect(x, y + 2, 1, 4, '#ffe08a').rect(x + 4, y, 1, 6, '#8fb4b8'); glas(65, 6); glas(5, 9); glas(11, 5);
    if (bord) { p.rect(50, 11, 13, 4, '#cfc4c4').rect(51, 10, 11, 4, '#fffaf0'); punt(p, 52, 7); }
    if (brief) p.rect(51, 8, 12, 9, '#a8707c').rect(52, 8, 10, 8, '#fffdf2').rect(52, 8, 10, 1, '#ffffff').rect(57, 9, 1, 7, '#d8c4b8').rect(54, 11, 7, 1, '#6a4a5a').rect(54, 13, 4, 1, '#6a4a5a');
    return p.rand(.3).klaar(); };
  const TAFELS = [tafel(0), tafel(1), tafel(2, 1), tafel(3, 0, 1)], LOSPUNT = (() => { const p = new D.Doek(12, 8); punt(p, 1, 1); return p.rand(.3).klaar(); })();
  const T = { x: 510, y: 417, voet: 444, film: 1 }, kaal = () => { for (let i = w.dingen.length; i--;) if (w.dingen[i].film) w.dingen.splice(i, 1); };
  const zetTafel = i => { T.c = TAFELS[i]; if (!w.dingen.includes(T)) { const k = w.dingen.findIndex(d => d.voet > T.voet); w.dingen.splice(k < 0 ? w.dingen.length : k, 0, T); } };

  // het feest: iedereen staat bij iemand, niemand staat in de rij
  const FEEST = [['bol', 544, 420, 'onder'], ['truus', 642, 446, 'rechts', 1], ['kaat', 494, 454, 'rechts'], ['mina', 590, 474, 'boven'], ['prul', 588, 398, 'rechts'], ['sjaan', 516, 470, 'rechts', 1]];
  const zet = (id, x, y, r, links) => Object.assign(wie[id], { x, y, r, links: !!links, binnen: false, loopt: false, route: null, hop: 0, rent: false, hoed: wie[id].eigen });
  const zonderFeest = () => { feest = false; rondje = 0; slok = null; kaal(); w.lampen.splice(0, w.lampen.length, ...w.lampen.filter(l => !feestlicht.includes(l))); };
  const beeld = (z, x, y, x2 = x, y2 = y, duur = 1) => { zoom = z; cam = [x, y, x2, y2, duur, 0]; };
  // iemand in een rechte lijn laten lopen; aan het eind doet hij f
  const loop = (o, x, y, v, f) => { lopers = lopers.filter(q => q.o !== o); lopers.push({ o, x, y, v, f }); };

  const start = klaar => { na = klaar; t = 0; donker = 1; doof = 0; feest = true; rondje = 1; slok = null; grot = null; lopers = []; stapT = 0;
    Object.assign(S, { fase: 'film', nep: null, ballon: [], rook: [], tijd: 1236 }); dorp(false); dakfilm(1); w.lampen.push(...feestlicht); w.lampen.forEach(l => { l.uit = false; }); zetTafel(0);
    Object.assign(ik, { weg: false, hop: 0, bol: 0, oog: null, hoed: null, links: false, r: 'onder', x: 592, y: 447, route: null, loopt: false }); Object.assign(hond, { weg: false, x: 624, y: 474, r: 'rechts', links: true, hop: 0, route: null, loopt: false });
    FEEST.forEach(q => zet(...q)); beeld(1, 564, 396, 566, 408, 4); tekst(''); $('briefje').hidden = true; $('film').hidden = false; stappen = [...PLAN]; G('start'); G('muziek', 'intro'); };

  const draai = id => { const m = wie[id]; kijk(m, ik.x - m.x, 0); };
  const PLAN = [
    [.5, () => tekst(D.INTRO.thuis)],
    [1.6, () => fx('glas', .5, -.2)],
    [3.1, () => { tekst(D.INTRO.leuk); beeld(2, 574, 428, 584, 428, 3); loop(wie.prul, 608, 414, 14, () => kijk(wie.prul, 1, 0)); }],
    [4.4, () => { rondje = 0; wie.mina.loopt = false; loop(wie.mina, 580, 478, 60, () => kijk(wie.mina, 0, -1)); }],
    // hij slokt een punt taart op, en Bol snijdt al een tweede af
    [5.8, () => { tekst(D.INTRO.taart); beeld(2, 578, 424, 578, 428, 3); ik.r = 'rechts'; ik.links = true; }],
    [6.5, () => { zetTafel(1); slok = { t: 0 }; }],
    [7.5, () => { ik.oog = null; kijk(wie.bol, 1, 0); }],
    [7.9, () => { zetTafel(2); fx('glas', .5, -.1); }],
    // later op de avond: iedereen staat ergens anders, en bij zijn glas ligt iets
    [9, () => { tekst(D.INTRO.brief); zetTafel(3); S.tijd = 1330; ik.r = 'rechts'; ik.links = true; beeld(3, 582, 432, 578, 430, 1.5); zet('bol', 500, 420, 'rechts', 1); zet('sjaan', 482, 428, 'rechts'); zet('kaat', 520, 474, 'rechts'); zet('mina', 538, 478, 'rechts', 1); zet('prul', 606, 400, 'boven'); zet('truus', 656, 450, 'rechts'); Object.assign(hond, { x: 634, y: 464, links: true }); }],
    [10, () => { fx('blader', .8); $('briefje').textContent = D.INTRO.briefje; $('briefje').hidden = false; }],
    [11.4, () => { $('briefje').hidden = true; tekst(D.INTRO.weg); beeld(2, 636, 432, 646, 432, 1.6); loop(ik, 604, 480, 110, () => loop(ik, 900, 480, 140)); }],
    // de hond kijkt hem na, maar gaat niet mee
    [11.9, () => { hond.links = false; }],
    [12.65, () => { doof = 1; }],
    // de grot: er brandt al een kaars, er is niemand
    [13, () => { zonderFeest(); ik.weg = true; lopers = []; tekst(''); donker = 1; doof = -1; grot = { x: 320, y: 330, r: 'boven', links: false, loopt: true, zak: 0, kaars: 1 }; beeld(1, 320, 180, 320, 176, 2); G('omgeving', 'hol'); loop(grot, 342, 218, 78, () => { grot.r = 'rechts'; grot.links = true; }); }],
    [14.6, () => { beeld(2, 326, 188, 326, 192, 3); grot.r = 'onder'; grot.links = false; ik.oog = 2; }],
    [15.1, () => { ik.oog = 3; }],
    [15.6, () => { ik.oog = 0; grot.zit = 1; tekst(D.INTRO.wacht); }],
    [16.2, () => { ik.oog = 4; beeld(3, 334, 200, 336, 203, 2); }],
    [16.6, () => { ik.oog = 1; }], [16.75, () => { ik.oog = 4; }], [17.15, () => { ik.oog = 1; G('omgeving', null); }],
    [17.25, () => { doof = 1; }],
    // zwart en stil
    [18, () => { doof = 0; donker = 1; grot = null; tekst(''); ik.oog = null; }],
    // de volgende ochtend
    [22.5, () => { doof = -1; tekst(D.INTRO.later); dorp(true); w.lampen.forEach(l => { if (!w.kapot.some(k => k.lamp === l)) l.uit = false; }); S.tijd = 500; G('omgeving', 'dag');
      [['sjaan', 486, 452, 'boven'], ['kaat', 512, 470, 'rechts', 1], ['bol', 536, 438, 'boven'], ['prul', 562, 448, 'boven'], ['truus', 596, 438, 'boven'], ['mina', 584, 470, 'rechts', 1]].forEach(q => zet(...q));
      Object.assign(ik, { weg: false, x: 836, y: 480 }); Object.assign(hond, { x: 536, y: 478, r: 'rechts', links: true, loopt: false }); beeld(1, 640, 410, 606, 410, 3.6); loop(ik, 664, 478, 50, () => { ik.r = 'rechts'; ik.links = true; }); }],
    [23.4, () => fx('puin', .35, -.4)], [24.6, () => fx('hark', .5, -.2)], [25.3, () => fx('hark', .5, -.2)],
    // een voor een draaien ze zich om
    [26, () => { tekst(''); beeld(2, 590, 444, 580, 444, 3.4); hond.links = false; }],
    [26.4, () => draai('mina')], [26.65, () => draai('truus')], [26.8, () => draai('kaat')], [27.05, () => draai('prul')], [27.15, () => { draai('sjaan'); G('omgeving', null); }], [27.6, () => draai('bol')],
    [28, () => tekst(D.INTRO.zes)],
    [29.4, () => { ik.r = 'onder'; ik.links = false; ik.oog = 0; beeld(3, ik.x, ik.y - 13, ik.x, ik.y - 10, 2.6); tekst(D.INTRO.een); fx('klokslag', .8); }],
    [32, () => klaar()]];

  const stap = dt => { t += dt; ik.f += dt * (ik.loopt ? 9 : 3); hond.f += dt * 2; ik.bol = Math.max(0, ik.bol - dt * 3); while (stappen.length && t >= stappen[0][0]) { stappen.shift()[1](); if (S.fase !== 'film') return; }
    if (cam) { cam[5] = Math.min(1, cam[5] + dt / cam[4]); const u = cam[5], q = u * u * (3 - 2 * u); S.cam = [cam[0] + (cam[2] - cam[0]) * q, cam[1] + (cam[3] - cam[1]) * q]; }
    if (t < 1) donker = Math.max(0, 1 - t / .9); if (doof) donker = Math.max(0, Math.min(1, donker + doof * dt / (doof < 0 ? .9 : .4)));
    // Mina rent rondjes om de tafel
    if (rondje) { const m = wie.mina, h = .8 + t * 1.5, x = 572 + Math.cos(h) * 66, y = 446 + Math.sin(h) * 36; kijk(m, x - m.x, y - m.y); m.x = x; m.y = y; m.loopt = true; m.f += dt * 11; }
    const er = []; lopers = lopers.filter(q => { const { o } = q, a = q.x - o.x, b = q.y - o.y, l = Math.hypot(a, b), s = q.v * dt; o.loopt = true; if (o !== ik) o.f = (o.f || 0) + dt * (o === grot ? 9 : Math.max(3, q.v / 5)); if (l <= s) { o.x = q.x; o.y = q.y; o.loopt = false; er.push(q); return false; } o.x += a / l * s; o.y += b / l * s; kijk(o, a, b); return true; }); er.forEach(q => q.f?.());
    if ((ik.loopt && !ik.weg || grot?.loopt) && (stapT -= dt) <= 0) { stapT = .3; fx(grot ? 'stapsteen' : 'stap', .7); }
    if (slok && (slok.t += dt / .7) >= 1) { slok = null; ik.bol = 1; ik.r = 'onder'; ik.links = false; fx('slok', 1, .1); ik.oog = 1; }
    if (grot) { if (!grot.loopt) grot.f = (grot.f || 0) + dt * 2; if (grot.zit) { grot.zak = Math.min(1, grot.zak + dt * 2.5); grot.kaars = Math.max(.2, grot.kaars - dt * .55); } } };

  const grond = (g, cx, cy) => g.drawImage(w.schoon, -cx, -cy);
  const teken = (g, cx, cy) => {
    if (slok) { const u = slok.t, x = 556 + (586 - 556) * u - cx, y = 424 + 13 * u - Math.sin(u * Math.PI) * 16 - cy, q = u < .75 ? 1 : 1 - (u - .75) * 2.4; g.drawImage(LOSPUNT, x - 6 * q | 0, y - 4 * q | 0, 12 * q | 0, 8 * q | 0); }
    if (feest) bol.forEach(([x, y], i) => { const X = x - cx, Y = y - cy; g.fillStyle = '#4a2c38'; g.fillRect(X - 4, Y - 1, 9, 1); g.fillStyle = ['#ffd860', '#ff80b4', '#8fd4d8', '#a4dc78'][i % 4]; if (i % 2) { g.fillRect(X - 2, Y, 5, 2); g.fillRect(X - 1, Y + 2, 3, 2); g.fillRect(X, Y + 4, 1, 1); } else { g.fillRect(X - 1, Y, 3, 4); g.fillStyle = '#fff6d8'; g.fillRect(X, Y + 1, 1, 1); } }); };

  // De grot tekenen we zelf, over het hele beeld: rots, een paar stenen, een kaars op een platte steen, en het licht daarvan.
  const licht = D.mk(W >> 1, H >> 1), lg = licht.getContext('2d'), KX = 306, KY = 206, STENEN = [[210, 160, 3], [246, 236, 5], [424, 170, 7], [398, 252, 9], [470, 214, 4]].map(([x, y, n]) => ({ x, y, c: D.T.steen(n) })), ZUILEN = [[238, 196, 1], [410, 196, 2], [360, 142, 0]].map(([x, y, n]) => ({ x, y, c: D.T.zuil(n) }));
  const plaat = (() => { const p = new D.Doek(38, 16); p.schaduwbol(18, 8, 16, 6, ['#454a68', '#5d6480', '#7e869b', '#a3abb5'].map(K), 6, .12); return p.rand().klaar(); })();
  const schijn = (x, y, rx, ry, k, a) => { const v = lg.createRadialGradient(0, 0, 0, 0, 0, 1); [[0, 1], [.25, .72], [.5, .34], [.75, .1], [1, 0]].forEach(([q, n]) => v.addColorStop(q, `rgba(${k},${n * a})`)); lg.save(); lg.translate(x / 2, y / 2); lg.scale(rx / 2, ry / 2); lg.fillStyle = v; lg.fillRect(-1, -1, 2, 2); lg.restore(); };
  const tekenGrot = g => { const q = grot, dx = Math.round(W / 2 - S.cam[0]), dy = Math.round(H / 2 - S.cam[1]), kamer = D.kamers.grot, lang = Math.round(3 + q.kaars * 11), flik = .9 + .1 * Math.sin(S.t * 9.7) * Math.sin(S.t * 6.1), top = KY - 9 - lang;
    g.fillStyle = '#0d0814'; g.fillRect(0, 0, W, H); g.save(); g.translate(dx, dy); g.drawImage(kamer.grond, 0, 0);
    const gloop = () => { const c = D.gloop[q.r]; const X = Math.round(q.x), Y = Math.round(q.y), p = c[Math.floor(q.f || 0) % c.length], z = Math.round(q.zak * 3); g.fillStyle = 'rgba(12,8,30,.5)'; g.fillRect(X - 14, Y - 3, 29, 4); g.fillRect(X - 16 - z, Y - 2, 33 + z * 2, 2); g.save(); g.translate(X, 0); if (q.links) g.scale(-1, 1); g.drawImage(p, -19 - z, Y - p.height + 2 + z, p.width + z * 2, p.height - z); g.restore(); };
    const kaars = () => { g.drawImage(plaat, KX - 18, KY - 13); g.fillStyle = '#d8c8a8'; g.fillRect(KX - 6, KY - 9, 12, 2); g.fillStyle = '#f7ecd4'; g.fillRect(KX - 3, top, 6, lang); g.fillStyle = '#c9b48c'; g.fillRect(KX + 1, top, 2, lang); g.fillStyle = '#fffaf0'; g.fillRect(KX - 4, top + 1, 1, 3); g.fillStyle = '#3b2a3e'; g.fillRect(KX, top - 2, 1, 2); };
    [...STENEN, ...ZUILEN].map(s => [s.y, () => g.drawImage(s.c, s.x - (s.c.width >> 1), s.y - s.c.height + 2)]).concat([[KY, kaars], [q.y, gloop]]).sort((a, b) => a[0] - b[0]).forEach(s => s[1]());
    // licht: bijna donker, warm rond de kaars, een koude streep bij de ingang
    lg.globalCompositeOperation = 'source-over'; lg.fillStyle = '#2a2852'; lg.fillRect(0, 0, W >> 1, H >> 1); lg.globalCompositeOperation = 'lighter'; lg.globalAlpha = 1; const r = (120 + q.kaars * 70) * flik; schijn(KX, KY - 4, r, r * .8, '253,192,142', 1); schijn(KX, KY - 4, r * .5, r * .4, '76,48,28', 1); schijn(320, 330, 90, 70, '90,110,170', .6);
    g.globalCompositeOperation = 'multiply'; g.imageSmoothingEnabled = true; g.drawImage(licht, 0, 0, W, H); g.globalCompositeOperation = 'lighter'; g.imageSmoothingEnabled = false; g.globalAlpha = .5; g.drawImage(kamer.gloed, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
    // vlam
    const wieg = Math.sin(S.t * 7) > .5 ? 1 : 0, hoog = Math.sin(S.t * 11) > 0 ? 1 : 0; g.fillStyle = 'rgba(255,170,70,.13)'; for (const s of [13, 9, 6]) for (let y = -s; y <= s; y++) { const b = Math.round(Math.sqrt(s * s - y * y)); g.fillRect(KX - b, top - 5 + y, b * 2 + 1, 1); } g.fillStyle = '#f0823c'; g.fillRect(KX - 2, top - 7, 5, 5); g.fillRect(KX - 1 + wieg, top - 10 - hoog, 3, 4 + hoog); g.fillStyle = '#ffd772'; g.fillRect(KX - 1, top - 7, 3, 4); g.fillRect(KX + wieg, top - 9, 1, 3); g.fillStyle = '#fff6cf'; g.fillRect(KX, top - 6, 1, 3);
    g.restore(); };
  // inzoomen en donker worden, over het hele beeld
  const slot = (g, cv) => { if (grot) tekenGrot(g); if (zoom > 1) g.drawImage(cv, W / 2 - W / zoom / 2, H / 2 - H / zoom / 2, W / zoom, H / zoom, 0, 0, W, H); if (donker > 0) { g.globalAlpha = donker; g.fillStyle = '#0d0814'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } };
  // klaar of overgeslagen: alles wat de film heeft aangeraakt gaat terug, op welk moment dan ook
  const klaar = () => { if (S.fase !== 'film') return; stappen = []; lopers = []; cam = grot = null; dorp(true); dakfilm(0); zonderFeest(); w.lampen.forEach(l => { if (!w.kapot.some(k => k.lamp === l)) l.uit = false; }); Object.assign(ik, { weg: false, loopt: false, oog: null, bol: 0, route: null }); Object.assign(hond, { weg: false, loopt: false, hop: 0, route: null }); S.mensen.forEach(m => Object.assign(m, { hop: 0, rent: false, route: null, loopt: false, binnen: false })); S.nep = S.cam = null; S.ballon = []; $('film').hidden = true; $('briefje').hidden = true; tekst(''); G('muziek', null, { over: .6 }); G('omgeving', null); na(); };
  $('film').onclick = klaar;
  D.film = { start, stap, grond, teken, slot, klaar, get t() { return t; } };
})();
// Terwijl het dorp getekend wordt, weten de bewoners en dieren welk plaatje aan de beurt is (zie 30-wezens.js).
{ const teken = D.teken; D.teken = () => { const S = D.S; D.tekent = 1; for (const id of ['kip', 'eend']) D.dieren[id] = S.fase === 'spel' ? S.los.filter(d => d.id === id && (d.kamer || null) === S.kamer).sort((a, b) => a.y - b.y) : []; try { teken(); } finally { D.tekent = 0; } }; }
