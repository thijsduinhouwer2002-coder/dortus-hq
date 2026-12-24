// De intro van een halve minuut: Gloop hoort bij het dorp, wordt weggelokt, een namaak-Gloop sloopt alles, en Gloop krijgt de schuld.
(() => {
  const S = D.S, w = D.wereld, { ik, hond, wie, loopNaar, kijk, roep, toon, klank, ruis } = D.spel, $ = id => document.getElementById(id), W = D.W, H = D.H, R = D.hash;
  let t = 0, na = null, stappen = [], donker = 1, doof = 0, schud = 0, zoom = 1, vlekken = null, feest = false, los = [], muziekT = 0, noot = 0, tocht = [], cam = null, volg = null, wacht = 0, rondje = 0, sporen = [], vlucht = [], dreun = 0, stil = false;
  const tekst = (s, midden) => { $('filmtekst').textContent = s || ''; $('filmtekst').className = midden ? 'midden' : ''; };

  // het dorp heel of kapot zetten, steeds dezelfde dingen
  const breek = (k, stuk) => { k.ding.weg = false; Object.assign(k.ding, stuk ? k.puin : { c: k.heel, x: k.hx, y: k.hy }); if (k.lamp) k.lamp.uit = stuk; };
  const dorp = stuk => { w.kapot.forEach(k => { k.puin = k.puin || { c: k.ding.c, x: k.ding.x, y: k.ding.y }; breek(k, stuk); }); w.daken.forEach(d => { d.weg = !stuk; }); w.posters.forEach(d => { d.weg = true; }); };
  const lampen = uit => w.lampen.forEach(l => { if (!w.kapot.some(k => k.lamp === l) || feest) l.uit = uit; });

  // slingers met lampjes boven het plein
  const bol = [], lijn = (a, b, n, hang) => { for (let i = 0; i <= n; i++) { const u = i / n; bol.push([a[0] + (b[0] - a[0]) * u | 0, a[1] + (b[1] - a[1]) * u + Math.sin(u * Math.PI) * hang | 0]); } };
  lijn([505, 318], [616, 318], 14, 16); lijn([505, 318], [502, 436], 12, 0); lijn([616, 318], [620, 434], 12, 0); lijn([502, 436], [620, 434], 14, 14);
  const WARM = [255, 205, 130], feestlicht = [[530, 350], [590, 350], [508, 400], [614, 400], [560, 446]].map(([x, y]) => ({ x, y, r: 74, koel: WARM }));
  const stof = (x, y, n, kl) => { for (let i = 0; i < n; i++) los.push({ kl: kl[i % kl.length], x, y: y - 6, vx: (R(i, x, t) - .5) * 150, vy: -40 - R(i, y, t) * 110, g: 260, t: 0, s: 2 + (i & 1), leef: .9 }); };
  const PUIN = ['#8a5a3c', '#c88a52', '#5d6480', '#6b4038'];

  // De namaak-Gloop: stof in plaats van slijm. Vast van vorm, met naden, een opgestikte lap, geschilderde ogen, en eronder een broek en laarzen.
  const K = D.kleur, pak = (() => { const t = ['#3a1238', '#5c1c54', '#86306e', '#a8447e', '#c0608e'].map(K), maak = r => { const p = new D.Doek(60, 56), cx = 30, bot = 50, hh = 48, zij = r === 'rechts';
      for (let y = 0; y <= hh; y++) { const u = y / hh, b = Math.round(u < .4 ? Math.sqrt(1 - (1 - u / .4) ** 2) * 21 : 21 + (u - .4) * 8), rim = Math.round(Math.sin(u * 9) * .8); for (let x = -b; x <= b + (u > .5 ? rim : 0); x++) { const a = x / 25, plooi = u > .45 && (x + 60 + Math.round(u * 3)) % 9 === 0, li = .78 - u * .5 - a * .36; let k = li > .84 ? 4 : li > .6 ? 3 : li > .34 ? 2 : li > .08 ? 1 : 0; if (plooi) k = Math.max(0, k - 1); if (u > .95) k = Math.max(0, k - 1); if (y === hh && (x + 60) % 7 < 2) continue; p.set(cx + x, bot - hh + y, t[k]); } }
      const naad = (x, y, dx, dy, n) => { for (let i = 0; i < n; i++) { const X = Math.round(x + dx * i), Y = Math.round(y + dy * i); p.set(X, Y, t[0]); if (i % 4 === 1) for (const e of [-1, 1]) p.set(X + (dy ? e : 0), Y + (dy ? 0 : e), '#e8c8a0'); } };
      naad(zij ? cx - 6 : cx, 24, 0, 1, 26); if (r !== 'onder') naad(cx - 14, 14, 1, .1, 24); if (r === 'boven') naad(cx, 4, 0, 1, 20);
      p.rect(cx + (zij ? -18 : 9), 33, 9, 8, t[3]).rect(cx + (zij ? -18 : 9), 33, 9, 1, '#e8c8a0').rect(cx + (zij ? -18 : 9), 40, 9, 1, '#e8c8a0');
      // ogen van verf: ze kijken nergens naar, en ze staan niet recht
      const oog = (x, y, w) => { p.rect(x, y, w, 10, '#cfc4b4').rect(x + 1, y - 1, w - 2, 12, '#cfc4b4').rect(x + 3, y + 3, w - 6, 5, '#120a18').rect(x, y + 9, w, 1, '#8a7c78'); }; if (r === 'onder') { oog(cx - 14, 13, 11); oog(cx + 4, 15, 11); p.rect(cx - 7, 29, 15, 1, '#1c0818'); for (let i = 0; i < 4; i++) p.rect(cx - 6 + i * 4, 28, 1, 3, '#e8c8a0'); } if (zij) { oog(cx + 3, 14, 9); oog(cx + 14, 15, 7); p.rect(cx + 8, 29, 12, 1, '#1c0818'); }
      return p.rand(.25).klaar(); }; return { onder: maak('onder'), boven: maak('boven'), rechts: maak('rechts') }; })();
  // een laars met schacht, gesp, zool en hak. De neus wijst naar rechts of naar voren
  const laars = zij => { const p = new D.Doek(16, 18), w = zij ? 3 : 0; p.rect(3, 1, 7, 4, '#4a4258').rect(3, 1, 2, 4, '#665c78').rect(2, 4, 9, 9, '#6a4632').rect(2, 4, 3, 9, '#a07048').rect(9, 4, 2, 9, '#4a2e28').rect(2, 4, 9, 1, '#b88858').rect(2, 9, 9, 1, '#3a2222').rect(zij ? 5 : 6, 8, 3, 3, '#e0c070').rect(zij ? 6 : 7, 9, 1, 1, '#3a2222').rect(2, 12, 9 + w, 3, '#6a4632').rect(2, 12, 3, 2, '#a07048').rect(9, 11, w + 1, 1, '#8a5c3e').rect(2, 15, 9 + w, 1, '#1c1018'); if (zij) p.rect(2, 16, 4, 1, '#1c1018'); return p.rand(.25).klaar(); }, LAARS = { z: laars(1), v: laars(0) };
  // n.f telt stappen: om de beurt gaat er een laars omhoog, en het hele pak helt mee
  const nep = (g, cx, cy) => { const n = S.nep, X = Math.round(n.x) - cx, Y = Math.round(n.y) - cy, q = n.f % 2, L = q < 1 ? Math.sin(q * Math.PI) : 0, M = q >= 1 ? Math.sin((q - 1) * Math.PI) : 0, zij = n.r === 'rechts', hel = Math.round(M - L) * (zij ? 0 : 1), op = Math.round(Math.max(L, M) * 2);
    g.fillStyle = 'rgba(14,8,34,.5)'; g.fillRect(X - 24, Y - 3, 48, 5); g.fillRect(X - 20, Y - 4, 40, 7); g.save(); g.translate(X, 0); if (n.links) g.scale(-1, 1); const c = zij ? LAARS.z : LAARS.v;
    const a = zij ? [Math.round(-9 + L * 4 - M * 5), Math.round(1 - L * 5 + M * 4)] : [-15, 3]; if (zij) { g.drawImage(c, a[1], Y - 16 - Math.round(M * 4)); g.drawImage(c, a[0], Y - 15 - Math.round(L * 4)); } else { g.drawImage(c, a[0], Y - 15 - Math.round(L * 5)); g.save(); g.scale(-1, 1); g.drawImage(c, -a[1] - 13, Y - 15 - Math.round(M * 5)); g.restore(); }
    g.drawImage(pak[n.r], -30 + hel, Y - 61 - op); g.restore(); };

  // het feest: iedereen staat bij iemand, niemand staat in de rij
  const FEEST = [['bol', 526, 428, 'rechts'], ['truus', 612, 440, 'rechts', 1], ['kaat', 522, 484, 'rechts'], ['mina', 590, 474, 'boven'], ['prul', 600, 408, 'rechts', 1], ['sjaan', 500, 446, 'rechts']];
  const zet = (id, x, y, r, links) => Object.assign(wie[id], { x, y, r, links: !!links, binnen: false, loopt: false, route: null, hop: 0, rent: false, hoed: wie[id].eigen });
  const extra = [], lampje = (x, y, r, koel = WARM) => { const l = { x, y, r, koel, film: 1 }; extra.push(l); w.lampen.push(l); return l; }, zonderFeest = () => { feest = false; w.lampen.splice(0, w.lampen.length, ...w.lampen.filter(l => !feestlicht.includes(l) && !l.film)); extra.length = 0; };
  const start = klaar => { na = klaar; t = 0; donker = 1; doof = 0; zoom = 1; schud = 0; los = []; tocht = []; sporen = []; vlucht = []; volg = null; wacht = 0; rondje = 1; noot = 0; muziekT = 0; dreun = 0; stil = false; feest = true; vlekken = []; S.nep = null; S.fase = 'film'; S.ballon = []; S.rook = []; S.tijd = 1236; dorp(false); w.lampen.push(...feestlicht); w.lampen.forEach(l => { l.uit = false; });
    Object.assign(ik, { weg: false, hop: 0, hoed: null, links: false, r: 'onder', x: 566, y: 446, route: null, loopt: false }); Object.assign(hond, { weg: false, x: 594, y: 450, r: 'rechts', links: true, hop: 0, route: null, loopt: false });
    FEEST.forEach(q => zet(...q)); beeld(1, 560, 396, 560, 408, 5); tekst(''); $('briefje').hidden = true; $('film').hidden = false; stappen = [...PLAN]; };
  const beeld = (z, x, y, x2 = x, y2 = y, duur = 1) => { zoom = z; volg = null; cam = [x, y, x2, y2, duur]; }, achterna = (z, o, dy) => { zoom = z; cam = null; volg = [o, dy]; };

  const schrik = () => { roep(wie.bol, 'Gloop?', .95); S.mensen.forEach((m, i) => { m.route = null; m.vlucht = t + [1, .6, .3, .7, .7, .9][i]; }); klank.gil(); };
  const klap = (k, x, y) => { if (k !== null) breek(w.kapot[k], true); stof(x, y, 22, PUIN); schud = .35; wacht = .22; klank.klop(); ruis(.4, .2, 420, 60); toon(70, .4, .16, 'sawtooth', 0, 34); };
  // een stuk hout van de kraam vliegt in een boog naar een dak
  const gooi = (x, y, daken) => { vlucht.push({ x0: S.nep.x, y0: S.nep.y - 40, x, y, t: 0, daken }); wacht = .3; ruis(.3, .08, 300, 900); };
  // waar het monster langs stampt, en wat het raakt
  const ROUTE = [[634, 442, () => { klap(0, 652, 420); }], [628, 384, () => { klap(1, 616, 350); achteraf(); }], [600, 382, () => { klap(3, 600, 360); gooi(588, 240, [1]); }], [520, 374, () => gooi(347, 282, [0])], [490, 430, () => { klap(2, 502, 460); gooi(778, 288, [2, 3]); }]];
  const achteraf = () => beeld(1, 560, 372, 550, 372, 2);

  const PLAN = [
    [.5, () => tekst(D.INTRO.thuis)],
    [3.1, () => { tekst(D.INTRO.leuk); beeld(2, 556, 424, 572, 428, 3); }],
    // het briefje
    [5.6, () => { tekst(D.INTRO.brief); rondje = 0; stil = true; beeld(2, 566, 436); kijk(wie.bol, -1, 0); kijk(wie.truus, 1, 0); kijk(wie.kaat, -1, 0); wie.mina.loopt = false; klank.pak(); $('briefje').textContent = D.INTRO.briefje; $('briefje').hidden = false; }],
    [8.2, () => { $('briefje').hidden = true; tekst(D.INTRO.weg); ik.route = hond.route = null; S.weg = [[664, 380], [900, 392]]; beeld(1, 566, 420, 660, 404, 2.2); }],
    [9.6, () => kijk(wie.truus, 1, 0)],
    // de lampen gaan een voor een uit, van buiten naar het plein
    [10.6, () => { S.weg = false; ik.weg = hond.weg = true; tekst(D.INTRO.wind); beeld(1, 660, 404, 560, 410, 1.6); ruis(2.6, .2, 260, 900); dreun = 1; }],
    [13.2, () => { donker = .55; S.tijd = 1400; }],
    // alleen de laarzen, in het licht van de laatste lamp
    [13.7, () => { tekst(''); donker = 0; dreun = 0; S.tijd = 1410; S.nep = { x: 474, y: 496, r: 'rechts', f: 0, doel: [578, 496], v: 46 }; lampje(520, 476, 54); lampje(570, 476, 46); S.mensen.forEach(m => { m.binnen = true; }); beeld(5, 524, 489, 540, 489, 2.2); }],
    [15.9, () => { S.nep.doel = null; FEEST.forEach(([id]) => { wie[id].binnen = false; }); [['bol', 512, 424], ['kaat', 506, 478], ['mina', 488, 486], ['truus', 618, 440], ['prul', 606, 402], ['sjaan', 484, 450]].forEach(([id, x, y]) => Object.assign(wie[id], { x, y })); tekst(D.INTRO.nep); Object.assign(S.nep, { x: 566, y: 452, r: 'onder', links: false, f: 0 }); extra.forEach(l => { l.uit = true; }); lampje(566, 440, 80); beeld(2, 562, 432, 562, 424, 1.6); schud = .3; toon(62, 1.9, .16, 'sawtooth', 0, 41); toon(93, 1.9, .07, 'sawtooth', 0, 58); S.mensen.forEach(m => kijk(m, 566 - m.x, 446 - m.y)); }],
    [17.5, () => { beeld(1, 560, 400); schrik(); }],
    [18.5, () => { zonderFeest(); lampje(560, 400, 120, [150, 130, 200]); tocht = ROUTE.map(q => [...q]); achterna(2, S.nep, -22); }],
    // het loopt weg langs een omgevallen lantaarn, het plein is leeg
    [22.6, () => { tekst(''); tocht = []; Object.assign(S.nep, { x: 482, y: 496, r: 'rechts', links: false, doel: [640, 496], v: 54 }); extra.forEach(l => { l.uit = true; }); lampje(516, 474, 60); lampje(576, 476, 50); beeld(3, 520, 484, 552, 484, 2.4); }],
    [24.2, () => { doof = 1; }],
    // de volgende ochtend komt de echte terug
    [25, () => { donker = 1; doof = 0; S.nep = null; sporen = []; zonderFeest(); tekst(D.INTRO.later, 1); toon(196, 1.6, .05, 'sine'); toon(233, 1.6, .04, 'sine', .3); }],
    [26.2, () => { tekst(D.INTRO.terug); vlekken = null; dorp(true); lampen(false); S.tijd = 500; doof = -1; S.mensen.forEach(m => { Object.assign(m, { rent: false, route: null, loopt: false, vlucht: 0 }); }); [['sjaan', 492, 446], ['kaat', 514, 458], ['bol', 536, 446], ['prul', 562, 444], ['truus', 588, 448], ['mina', 604, 462]].forEach(([id, x, y]) => zet(id, x, y, 'boven')); Object.assign(ik, { weg: false, x: 722, y: 500, route: null }); Object.assign(hond, { weg: false, x: 700, y: 504, route: null }); S.heen = true; achterna(2, ik, -26); }],
    [28.5, () => { S.heen = false; ik.loopt = hond.loopt = false; ik.r = hond.r = 'rechts'; ik.links = true; hond.links = true; tekst(D.INTRO.jij); toon(98, 1.8, .1, 'triangle', 0, 82); beeld(2, 586, 446, 592, 446, 2); S.mensen.forEach(m => kijk(m, ik.x - m.x, 0)); }],
    [30.4, () => { ik.r = 'onder'; ik.links = false; beeld(3, ik.x, ik.y - 14, ik.x, ik.y - 11, 1.8); tekst(D.INTRO.niet); S.ballon = []; }],
    [32.2, () => klaar()]];

  const deun = dt => { if ((muziekT -= dt) > 0) return; muziekT = .27; const l = [0, 4, 7, 4, 9, 7, 4, 7, 5, 9, 12, 9, 11, 7, 5, 2], b = 294; if (noot % 4 !== 3) toon(b * 2 ** (l[noot % 16] / 12), .3, .034, 'triangle'); if (noot % 4 === 0) toon(b / 4 * 2 ** ([0, 0, 5, 7][(noot >> 2) % 4] / 12), .5, .06, 'triangle'); noot++; };
  // een zware stap: laars neer, dreun, een afdruk in de grond
  const stamp = n => { toon(58, .22, .2, 'sine', 0, 32); ruis(.12, .1, 240, 80); schud = Math.max(schud, zoom > 2 ? .1 : .07); sporen.push([n.x - (n.links ? -4 : 4) | 0, n.y - 1 + (Math.floor(n.f) & 1 ? 2 : -1) | 0, n.links ? 1 : 0]); };
  const ga = (n, x, y, v, dt) => { const a = x - n.x, b = y - n.y, l = Math.hypot(a, b), s = v * dt, f = Math.floor(n.f); n.f += dt * v / 19; if (Math.floor(n.f) !== f) stamp(n); if (l <= s) { n.x = x; n.y = y; return true; } n.x += a / l * s; n.y += b / l * s; kijk(n, a, b); return false; };
  const stap = dt => { t += dt; ik.f += dt * (ik.loopt ? 9 : 3); hond.f += dt * 2; while (stappen.length && t >= stappen[0][0]) { stappen.shift()[1](); if (S.fase !== 'film') return; }
    if (volg) { const [o, dy] = volg, doel = [o.x, o.y + dy]; S.cam = S.cam && Math.hypot(S.cam[0] - doel[0], S.cam[1] - doel[1]) < 90 ? S.cam.map((v, i) => v + (doel[i] - v) * Math.min(1, dt * 5)) : doel; }
    if (cam) { cam[5] = Math.min(1, (cam[5] || 0) + dt / cam[4]); const u = cam[5], q = u * u * (3 - 2 * u); S.cam = [cam[0] + (cam[2] - cam[0]) * q, cam[1] + (cam[3] - cam[1]) * q]; }
    schud = Math.max(0, schud - dt); if (schud) S.cam = [S.cam[0] + Math.sin(t * 70) * schud * 7, S.cam[1] + Math.cos(t * 83) * schud * 6];
    if (t < 9) { if (!stil) deun(dt); donker = Math.max(0, 1 - t / .9); }
    // Mina rent een rondje om Gloop
    if (rondje) { const m = wie.mina, h = 1.2 + t * 1.9, x = 566 + Math.cos(h) * 34, y = 452 + Math.sin(h) * 22; kijk(m, x - m.x, y - m.y); m.x = x; m.y = y; m.loopt = true; m.f += dt * 9; }
    // de verste lamp gaat het eerst uit
    if (dreun) { const uit = 1 - (t - 10.8) / 2.3; for (const l of w.lampen) if (!l.uit && !w.kapot.some(k => k.lamp === l && !feest) && Math.hypot(l.x - 560, l.y - 400) > uit * 420) { l.uit = true; if (Math.abs(l.x - 560) < 330) toon(150, .05, .05, 'square', 0, 60); } S.tijd = Math.min(1400, S.tijd + dt * 60); S.mensen.forEach(m => { if (uit < .55 && !m.schrok) { m.schrok = 1; kijk(m, m.x < 560 ? -1 : 1, 0); } }); }
    if (doof) donker = Math.max(0, Math.min(1, donker + doof * dt / .8));
    if (S.weg) { if (loopNaar(ik, ...S.weg[0], 92, dt) && S.weg[1]) { S.weg.shift(); ik.route = null; } if (ik.x < hond.x + 26) { hond.loopt = false; hond.route = null; } else { hond.route = null; loopNaar(hond, ik.x - 14, ik.y + 2, 90, dt); } }
    if (S.heen) { loopNaar(ik, 648, 480, 38, dt); loopNaar(hond, 624, 492, 44, dt); }
    S.mensen.forEach(m => { if (m.vlucht && t > m.vlucht) m.rent = true; if (m.rent && !m.binnen && loopNaar(m, m.huis[0], m.huis[1], 92, dt)) m.binnen = true; });
    const n = S.nep; if (n) { if (n.doel) ga(n, ...n.doel, n.v, dt); else if (tocht.length) { if ((wacht -= dt) <= 0) { const [x, y, f] = tocht[0]; if (ga(n, x, y, 128, dt)) { tocht.shift(); f(); } vlekken.push([n.x | 0, n.y | 0]); } } }
    vlucht = vlucht.filter(q => { if ((q.t += dt / .55) < 1) return true; q.daken.forEach(i => { w.daken[i].weg = false; }); stof(q.x, q.y, 18, PUIN); klank.klop(); ruis(.3, .14, 500, 90); schud = .25; return false; });
    los = los.filter(q => { q.t += dt; q.x += q.vx * dt; q.y += q.vy * dt; if (q.g) q.vy += q.g * dt; return q.t < (q.leef || 3.5); }); };
  // het schone dorp, met smurrie waar het monster geweest is
  const spoor = (g, cx, cy) => { for (const [x, y, l] of sporen) { const X = x - cx, Y = y - cy; g.fillStyle = 'rgba(28,14,34,.62)'; g.fillRect(X - (l ? 6 : 3), Y - 1, 9, 3); g.fillRect(l ? X + 4 : X - 6, Y - 1, 2, 3); } };
  const grond = (g, cx, cy) => { if (!vlekken) return g.drawImage(w.grond, -cx, -cy); g.drawImage(w.schoon, -cx, -cy); for (const [x, y] of vlekken) g.drawImage(w.grond, x - 22, y - 14, 44, 24, x - 22 - cx, y - 14 - cy, 44, 24); spoor(g, cx, cy); };
  const teken = (g, cx, cy) => {
    if (feest) bol.forEach(([x, y], i) => { if (S.nep && y > 390) return; const X = x - cx, Y = y - cy; g.fillStyle = '#4a2c38'; g.fillRect(X - 4, Y - 1, 9, 1); g.fillStyle = ['#ffd860', '#ff80b4', '#8fd4d8', '#a4dc78'][i % 4]; if (i % 2) { g.fillRect(X - 2, Y, 5, 2); g.fillRect(X - 1, Y + 2, 3, 2); g.fillRect(X, Y + 4, 1, 1); } else { g.fillRect(X - 1, Y, 3, 4); g.fillStyle = '#fff6d8'; g.fillRect(X, Y + 1, 1, 1); } });
    for (const q of vlucht) { const X = q.x0 + (q.x - q.x0) * q.t - cx | 0, Y = q.y0 + (q.y - q.y0) * q.t - Math.sin(q.t * Math.PI) * 46 - cy | 0, r = q.t * 14 | 0; g.fillStyle = '#2a1420'; g.fillRect(X - (r & 1 ? 8 : 3), Y - (r & 1 ? 3 : 8), r & 1 ? 16 : 6, r & 1 ? 6 : 16); g.fillStyle = '#a86f4a'; g.fillRect(X - (r & 1 ? 7 : 2), Y - (r & 1 ? 2 : 7), r & 1 ? 14 : 4, r & 1 ? 4 : 14); }
    for (const q of los) { g.fillStyle = q.kl; g.fillRect(q.x - cx | 0, q.y - cy | 0, q.s, q.s); } };
  // inzoomen en donker worden, over het hele beeld
  const slot = (g, cv) => { if (zoom > 1) g.drawImage(cv, W / 2 - W / zoom / 2, H / 2 - H / zoom / 2, W / zoom, H / zoom, 0, 0, W, H); if (donker > 0) { g.globalAlpha = donker; g.fillStyle = '#0d0814'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } };
  const klaar = () => { if (S.fase !== 'film') return; stappen = []; volg = cam = null; sporen = []; vlucht = []; dreun = 0; dorp(true); zonderFeest(); lampen(false); S.nep = null; S.weg = S.heen = false; ik.loopt = hond.loopt = false; S.mensen.forEach(m => Object.assign(m, { hop: 0, rent: false, route: null, loopt: false, vlucht: 0, schrok: 0, binnen: false })); hond.hop = 0; hond.route = ik.route = null; S.ballon = []; S.cam = null; $('film').hidden = true; $('briefje').hidden = true; na(); };
  $('film').onclick = klaar;
  D.film = { start, stap, grond, teken, slot, nep, klaar, get t() { return t; } };
})();
// Terwijl het dorp getekend wordt, weten de bewoners en dieren welk plaatje aan de beurt is (zie 30-wezens.js).
{ const teken = D.teken; D.teken = () => { const S = D.S; D.tekent = 1; for (const id of ['kip', 'eend']) D.dieren[id] = S.fase === 'spel' ? S.los.filter(d => d.id === id && (d.kamer || null) === S.kamer).sort((a, b) => a.y - b.y) : []; try { teken(); } finally { D.tekent = 0; } }; }
