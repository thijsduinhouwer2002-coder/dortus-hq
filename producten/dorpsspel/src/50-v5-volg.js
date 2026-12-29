// Iemand met een lampje door het donker volgen, zonder dat die jou ziet. Gemaakt voor dag 5, en later weer te gebruiken.
//   D.volg.begin({ beeld, stukken, van: 0, gezien: [regels], ver: [regels], klaar(uit), opgegeven() })
//   stuk = { oord: 'haven' of null, ik: [x, y], pad: [[x, y, wat?], ...], stuk?: fn(klaar) }   fn draait voor dat stuk begint
//   wat  = { stil: 1 } kijkt om   of   { doe: seconden, tekst, wie, dichtbij: fn } doet iets, en dan kijkt ze om. Van ver zie je het wel, maar hoor je niets
//   herrie = [[x, y, r, geluid, tekst]]   wie daar loopt terwijl zij loopt, maakt herrie
// Ze houdt altijd eerst een hele tel stil voor ze omkijkt. Houd spatie vast: dan ben je een plas, en die ziet ze niet.
(() => {
  const M = D.motor, { S, ik, klank, kijk, roep, zoekVrij } = M, R = D.reis, w = D.wereld;
  const VAART = 37, STIL = 1.05, KIJK = 1.7, ZICHT = 176, BOTS = 30, DICHT = 96;
  let v = null, spatie = false, plas = 0;

  // ---- haar silhouet: hetzelfde beeld, maar dan bijna helemaal schaduw
  const schimmen = new Map(), schim = c => { if (schimmen.has(c)) return schimmen.get(c); const n = D.mk(c.width, c.height), g = n.getContext('2d'); g.drawImage(c, 0, 0); g.globalCompositeOperation = 'source-atop'; g.globalAlpha = .8; g.fillStyle = '#231a38'; g.fillRect(0, 0, c.width, c.height); schimmen.set(c, n); return n; };
  const donker = beeld => { const uit = {}; for (const r of ['onder', 'boven', 'rechts']) uit[r] = beeld[r].map(schim); return uit; };

  // ---- de lamp die ze draagt. Hoort bij het gebied waar ze loopt
  const lamp = { r: 46, gloed: 15, flik: 1, get x() { return v ? v.m.x + (v.m.links ? -8 : 8) : -999; }, get y() { return v ? v.m.y - 10 : -999; }, get uit() { return !v || v.uit; }, set uit(q) { /* gaat vanzelf */ } };
  const hangop = () => { const l = (S.oord ? D.gebied[S.oord] : w).lampen; if (l && !l.includes(lamp)) l.push(lamp); };

  // zonder naam boven de ballon: je weet nog niet wie het is
  const mond = { get x() { return v ? v.m.x : -999; }, get y() { return v ? v.m.y : -999; }, get kamer() { return S.kamer; } };
  const stuk = () => v.o.stukken[v.nr], ver = () => Math.hypot(v.m.x - ik.x, v.m.y - ik.y), plat = () => plas > .75;
  const geluid = (n, vol = .5, toon = 1) => { const a = ver(); if (a < 300) try { window.Geluid.speel(n, { volume: vol * (1 - a / 320), toon, pan: Math.max(-.7, Math.min(.7, (v.m.x - ik.x) / 260)) }); } catch (e) { /* dan zonder */ } };

  const zet = () => { const s = stuk(), p = s.pad; Object.assign(v, { i: 1, modus: 'loop', t: 0, uit: false, wat: null, sus: 0, weg: 0, stap: 0 }); Object.assign(v.m, { x: p[0][0], y: p[0][1], kamer: s.oord || null, loopt: false, r: 'rechts', links: p[1][0] < p[0][0] }); if (S.kamer && S.kamer !== S.oord) M.naarBuiten(...s.ik, S.oord || undefined); /* eerst de kamer uit */ if (S.oord !== (s.oord || null)) R.aan(s.oord || null); const [x, y] = zoekVrij(...s.ik); Object.assign(ik, { x, y, weg: false, loopt: false }); S.drempel = { x, y, t: 2 }; M.hond.weg = true; S.ballon = []; plas = 0; hangop(); };
  const begin = o => { v = { o, nr: o.van || 0, keren: 0, dichtbij: {}, telt: 0, m: { id: 'lampje', naam: '', beeld: donker(o.beeld), f: 0, r: 'rechts', links: false, hop: 0, wacht: 0, x: 0, y: 0 } }; const f = stuk().vooraf; zet(); if (f) f(); };
  const stop = () => { const o = v?.o; v = null; spatie = false; plas = 0; ik.weg = false; M.hond.weg = false; return o; };

  // ---- betrapt: ze zegt iets, het lampje gaat uit, en je begint dit stuk opnieuw
  const soepel = () => !D.vraag23 || !v.keren ? 0 : v.keren > 2 ? 2 : 1; /* versie D: na een keer betrapt kijkt ze minder scherp, na drie keer alleen nog wie vlakbij staat */
  const gezien = () => { if (v.modus === 'betrapt') return; v.modus = 'betrapt'; v.t = 0; v.m.loopt = false; kijk(v.m, ik.x - v.m.x, ik.y - v.m.y); klank.praat('dot'); roep(mond, v.o.gezien[v.keren++ % v.o.gezien.length], 2.4); };
  const opnieuw = () => { v.uit = true; if (S.zwart) return; M.overgang(() => { const kwijt = v.o.kwijt; zet(); if (kwijt && v.keren === 1) M.straks(.6, () => M.praat(kwijt)); else if (kwijt && D.vraag23) M.straks(.6, () => roep(ik, kwijt[0][1], 6)); /* ook daarna: anders weet je niet waarom je weer achteraan staat */ }); };

  const schrik = (n, x, y, tekst) => { if (v.modus !== 'loop' || v.sus > 0) return; if (n) klank[n]?.(); if (tekst) roep({ x, y: y - 12, kamer: S.kamer }, tekst, 1.3); v.modus = 'stil'; v.t = 0; v.sus = 6; v.m.loopt = false; };
  const loop = dt => {
    const m = v.m, p = stuk().pad, a = ver(), q = p[v.i]; v.sus = Math.max(0, v.sus - dt);
    if (v.modus === 'loop') {
      if (!q) return volgende();
      // blijf je ver achter, dan loopt ze langzamer. Kwijtraken kan niet
      const snel = VAART * (v.keren > 1 ? .85 : 1) * (a > 300 ? 0 : a > 220 ? .5 : 1), X = q[0] - m.x, Y = q[1] - m.y, l = Math.hypot(X, Y), s = snel * dt;
      m.loopt = snel > 0; if (snel) { kijk(m, X, Y); m.f += dt * snel / 5; if ((v.stap += dt) > .42) { v.stap = 0; geluid('stap', .22, 1.1); } }
      if (a > 220 && (v.telt -= dt) <= 0) { v.telt = 7; roep(mond, v.o.ver[v.vn = ((v.vn ?? -1) + 1) % v.o.ver.length], 2.6); }
      if (l <= s + .5) { m.x = q[0]; m.y = q[1]; v.i++; if (q[2]) { m.loopt = false; v.t = 0; v.wat = q[2]; v.modus = q[2].doe ? 'doet' : 'stil'; } } else if (s) { m.x += X / l * s; m.y += Y / l * s; }
      if (ik.loopt && !plat()) for (const h of stuk().herrie || []) if (Math.hypot(ik.x - h[0], ik.y - h[1]) < h[2] && a < 230) schrik(h[3], ik.x, ik.y, h[4]);
      if (a < BOTS) schrik(null); return;
    }
    v.t += dt;
    if (v.modus === 'doet') { const d = v.wat; if (d.r && v.t < .1) { m.r = d.r; m.links = !!d.links; } if (!v.zei && v.t > .5) { v.zei = 1; if (a < DICHT) { v.dichtbij[d.id] = 1; if (d.tekst) roep(mond, d.tekst, d.doe - .4); d.dichtbij?.(); } } if (d.beweeg) d.beweeg(Math.min(1, v.t / d.doe)); if (v.t > d.doe) { v.zei = 0; v.t = 0; v.modus = 'stil'; } return; }
    if (v.modus === 'stil') { if (v.t > STIL * (soepel() ? 1.45 : 1)) { v.t = 0; v.modus = 'kijkt'; kijk(m, ik.x - m.x, ik.y - m.y); v.rond = 0; } return; }
    if (v.modus === 'kijkt') { if (v.t > .22 && (a < BOTS || a < ZICHT * (soepel() > 1 ? .4 : soepel() ? .7 : 1) && !plat())) return gezien(); if (v.t > KIJK) { v.modus = 'loop'; v.t = 0; } return; }
    if (v.modus === 'betrapt' && v.t > 2) opnieuw();
  };
  const volgende = () => { const m = v.m; m.loopt = false; if (v.nr + 1 >= v.o.stukken.length) { const u = { keren: v.keren, dichtbij: { ...v.dichtbij } }, o = stop(); return o.klaar(u); }
    v.modus = 'wacht'; v.uit = true; M.overgang(() => { v.nr++; const f = stuk().vooraf; zet(); v.o.bewaar?.(v.nr); f?.(); }); };

  // ---- een plas: spatie ingedrukt houden. Een plas loopt niet
  addEventListener('keydown', e => { if (!v || e.key !== ' ' || S.fase !== 'spel' || D.praatNu()) return; e.preventDefault(); e.stopImmediatePropagation(); if (!spatie) klank.kwak?.(); spatie = true; }, true);
  addEventListener('keyup', e => { if (e.key === ' ') spatie = false; }, true); addEventListener('blur', () => { spatie = false; });
  addEventListener('keydown', e => { if (!v || e.repeat || S.fase !== 'spel' || D.praatNu() || S.zwart || !/^[qQ]$/.test(e.key)) return; e.preventDefault(); e.stopImmediatePropagation(); const o = v.o; M.praat([['gloop', 'Let the lamp go?', [['No. Keep following.', 1, null], ['Yes. Another night.', 1, null, () => { stop(); o.opgegeven?.(); }]]]]); }, true);
  { const oud = D.stap; D.stap = dt => { if (!v) return oud(dt); if (S.fase !== 'spel') { stop(); return oud(dt); }
    const stil = D.praatNu() || S.zwart; plas = Math.max(0, Math.min(1, plas + (spatie && !stil ? dt * 7 : -dt * 7))); /* niet per ongeluk van de kaart lopen */ if (S.oord === 'haven') ik.x = Math.max(30, ik.x); else if (!S.oord) ik.y = Math.min(998, ik.y); const x = ik.x, y = ik.y; oud(dt); if (!v) return; ik.weg = plas > .3; if (plas > .05) { ik.x = x; ik.y = y; ik.loopt = false; } if (S.oord !== (stuk().oord || null) && !S.zwart) R.aan(stuk().oord || null); hangop(); if (!stil && !S.zwart) loop(dt); }; }
  // plat: onder iedereen door getekend, zodat het licht er gewoon overheen valt
  { const oud = R.onder; R.onder = (g, cx, cy) => { oud(g, cx, cy); if (!v || plas <= .3) return; const X = Math.round(ik.x) - cx, Y = Math.round(ik.y) - cy, b = Math.round(9 + plas * 6), t = Math.sin(S.t * 2) > 0 ? 1 : 0; g.fillStyle = '#7a1f6e'; g.fillRect(X - b, Y - 4, b * 2, 7); g.fillRect(X - b + 3, Y - 6, b * 2 - 6, 11); g.fillStyle = '#e0509c'; g.fillRect(X - b + 1, Y - 3, b * 2 - 2, 5); g.fillRect(X - b + 4, Y - 5, b * 2 - 8, 9); g.fillStyle = '#ffbcd0'; g.fillRect(X - b + 5, Y - 4 + t, 6, 1); if (S.t % 3.4 > .14) { g.fillStyle = '#fffaf0'; g.fillRect(X - 5, Y - 3, 4, 3); g.fillRect(X + 2, Y - 3, 4, 3); g.fillStyle = '#2a1238'; const k = v.m.x > ik.x ? 1 : 0; g.fillRect(X - 4 + k, Y - 3, 2, 2); g.fillRect(X + 3 + k, Y - 3, 2, 2); } }; }
  // vlak voor ze omkijkt: een teken boven haar hoofd, dat in een tel volloopt
  { const oud = R.teken; R.teken = (g, cx, cy) => { oud(g, cx, cy); if (!v || !/^(stil|kijkt|betrapt)$/.test(v.modus)) return; const X = Math.round(v.m.x) - cx, Y = Math.round(v.m.y) - cy - 46, vol = v.modus === 'stil' ? Math.min(1, v.t / STIL) : 1, rood = v.modus !== 'stil'; g.fillStyle = '#2a1238'; g.fillRect(X - 5, Y - 1, 11, 14); g.fillStyle = '#5a4a6a'; g.fillRect(X - 4, Y, 9, 12); g.fillStyle = rood ? '#ff7a5a' : '#ffd772'; g.fillRect(X - 4, Y + 12 - Math.round(12 * vol), 9, Math.round(12 * vol)); g.fillStyle = '#2a1238'; if (rood) { g.fillRect(X - 1, Y + 2, 3, 5); g.fillRect(X - 1, Y + 8, 3, 2); } else { g.fillRect(X - 2, Y + 2, 5, 1); g.fillRect(X + 1, Y + 3, 2, 2); g.fillRect(X - 1, Y + 5, 3, 1); g.fillRect(X - 1, Y + 6, 2, 1); g.fillRect(X - 1, Y + 8, 2, 2); } }; }
  { const oud = D.buren.nu; D.buren.nu = () => { const l = oud(); return v && !v.uit && (v.m.kamer || null) === S.kamer ? [...l, v.m] : l; }; }
  D.volg = { waar: () => v && [v.m.x, v.m.y - 44], begin, stop, get aan() { return !!v; }, get staat() { return v; }, get plat() { return plat(); } };
})();
