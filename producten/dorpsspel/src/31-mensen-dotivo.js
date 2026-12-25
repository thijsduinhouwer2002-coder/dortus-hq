// Twee bewoners erbij: Dot van de winkel en Ivo van de schroothoop. Zelfde opzet als 31-mensen-2.js.
// Neerzetten: D.BUREN.dot = { x, y, r: 'onder', zegt: [...] } of M.mens('dot', D.NAAM2.dot, D.UIT.dot(), [x, y], [[x, y]], 0).
// m.bezig op de persoon kiest wat iemand doet als hij stilstaat. Dot: 'schik' (gewoon) of 'stil'. Ivo: 'schop' (gewoon), 'buig', 'veeg' of 'stil'.
(() => {
  const K = D.kleur, H = D.hoeden, Z = D.HOEDZIJ, cx = 12, y = 6, golf = (t, a, b) => t > a && t < b;
  const kijkrond = (q, d) => { if (golf(d, 2, 3.6)) q.kijk = 1; else if (golf(d, 3.6, 5)) q.kijk = -1; };

  // ---- hoeden. Onderrand op y 12, midden op x 12
  // Dot: stijve strohoed, plat van boven en plat van rand, met een vilten band. Het prijskaartje hangt aan de rand.
  const kaartje = (p, x, Y) => p.rect(x, Y, 1, 2, '#8a6a4a').rect(x - 1, Y + 2, 3, 5, '#fffaf0').rect(x + 1, Y + 3, 1, 4, '#dccfc4').rect(x, Y + 2, 1, 1, '#a8434a').rect(x - 1, Y + 5, 2, 1, '#a8434a');
  const plat = (r, kaart) => { const p = new D.Doek(24, 22), w = r === 'rechts' ? 10 : 11, A = '#fffbe2', B = '#f8ecc0', C = '#dcc288', E = '#b8965c'; p.rect(cx - 7, y, 14, 4, B).rect(cx - 7, y, 14, 1, A).rect(cx - 7, y, 2, 4, A).rect(cx + 4, y + 1, 3, 3, C);
    for (let i = -4; i < 4; i += 3) p.set(cx + i, y + 1, C); p.rect(cx - 7, y + 2, 14, 3, '#b8503c').rect(cx - 7, y + 2, 10, 1, '#e07c54').rect(cx + 4, y + 2, 3, 3, '#8a3440');
    p.rect(cx - w, y + 5, w * 2, 1, A).rect(cx + 4, y + 5, w - 4, 1, B).rect(cx - w, y + 6, w * 2, 1, C).rect(cx + 5, y + 6, w - 5, 1, E); if (r === 'boven') p.rect(cx - 1, y + 2, 2, 3, '#e07c54').rect(cx - 3, y + 5, 2, 3, '#b8503c').rect(cx + 1, y + 5, 2, 3, '#8a3440');
    if (kaart) kaartje(p, r === 'onder' ? cx + w - 2 : cx - w + 1, y + 7); return p.rand(.3).klaar(); };
  H.prijs = plat('onder', 1); Z.prijs = { boven: plat('boven', 1), rechts: plat('rechts', 1) }; Z.dot = { onder: plat('onder'), boven: plat('boven'), rechts: plat('rechts') };   // op haar eigen hoofd wiebelt het kaartje, dat hoort dan bij haar lijf

  // Ivo: leren pet, twee maten te groot. Zakt scheef over zijn oren, met een grote klep
  const L4 = ['#5a3024', '#7c4630', '#a0623c', '#cc8c54'], leer = r => { const p = new D.Doek(24, 20), rug = r === 'boven', zij = r === 'rechts';
    const rijen = zij ? [[-6, 3], [-8, 5], [-9, 6], [-10, 7], [-10, 7], [-10, 7], [-9, 7], [-8, 6]] : [[-4, 5], [-7, 7], [-9, 8], [-10, 9], [-10, 9], [-10, 9], [-9, 9], [-8, 8]];
    rijen.forEach(([a, b], j) => { for (let i = a; i < b; i++) p.set(cx + i, y + j, L4[j === 0 || i < a + 2 && j < 5 || j === 1 && i < 0 ? 3 : i > b - 4 || j > 5 ? 1 : 2]); });
    for (let j = 1; j < 6; j++) { p.set(cx + (zij ? -2 : -1), y + j, L4[1]); if (!zij) { p.set(cx - 5 - (j > 2 ? 1 : 0), y + j, L4[1]); p.set(cx + 4 + (j > 2 ? 1 : 0), y + j, L4[0]); } else p.set(cx - 6, y + j, L4[1]); } p.rect(cx - (zij ? 3 : 2), y - 1, 3, 1, L4[3]).rect(cx - (zij ? 1 : 0), y - 1, 1, 1, L4[1]);
    if (rug) p.rect(cx - 8, y + 8, 16, 1, L4[0]).rect(cx - 2, y + 7, 4, 2, L4[1]).rect(cx - 1, y + 7, 2, 1, '#e8c060');
    else if (zij) p.rect(cx - 8, y + 8, 12, 1, L4[0]).rect(cx + 2, y + 7, 9, 1, L4[3]).rect(cx + 2, y + 8, 9, 1, L4[1]).rect(cx + 6, y + 9, 5, 1, L4[0]);
    else p.rect(cx - 8, y + 7, 16, 1, L4[3]).rect(cx - 8, y + 8, 16, 1, L4[2]).rect(cx + 4, y + 7, 4, 2, L4[1]).rect(cx - 7, y + 9, 14, 1, L4[0]);
    return p.rand(.3).klaar(); };
  H.leer = leer('onder'); Z.leer = { boven: leer('boven'), rechts: leer('rechts') };
  Object.assign(D.OPGLOOP, { prijs: [2, 0], leer: [1, 0] }); for (const id of ['prijs', 'leer']) D.leenhoed(id);

  // ---- hoe ze eruitzien
  const UIT = {
    dot: { wie: 'dot', huid: '#e6b08a', haar: '#8e4230', shirt: '#f2e2cc', broek: '#2f6f78', jurk: 1, hoed: 'prijs' },
    ivo: { wie: 'ivo', huid: '#f0bf98', haar: '#d8a850', shirt: '#7c8a4c', broek: '#56607c', hoed: 'leer' } };
  Object.assign(D.UIT, Object.fromEntries(Object.keys(UIT).map(id => [id, () => ({ ...UIT[id] })]))); Object.assign(D.NAAM2, { dot: 'Dot van de winkel', ivo: 'Ivo' });
  Object.assign(D.NAMEN_EN, { dot: 'Dot', ivo: 'Ivo' }); Object.assign(D.TALEN.en.zinnen, { Dot: 'Dot', Ivo: 'Ivo', 'Dot van de winkel': 'Dot from the shop' });

  // ---- Dot: stevig, brede heupen, krullen onder een platte hoed. Draagt haar waar op een blad aan een band om haar nek.
  // q.pot: het middelste potje staat scheef (0) of recht (1). q.stap: 1 is haar hand bij het potje
  const waar = (p, x, t, pot, zij) => { // drie dingen op een rij: geel potje, rood blik, wit kopje
    const a = zij ? [0, 3, 6] : [0, 9, 17], m = x + a[1] + (zij ? pot ? 0 : 1 : pot ? 0 : 2);
    p.rect(x + a[0], t - (zij ? 4 : 5), zij ? 2 : 4, zij ? 4 : 5, '#e8a430').rect(x + a[0], t - (zij ? 4 : 5), 1, zij ? 4 : 5, '#ffd36a').rect(x + a[0], t - (zij ? 5 : 6), zij ? 2 : 4, 1, '#7a4a34');
    const h = zij ? 3 : 4; p.rect(m, t - h, h - (zij ? 1 : 0), h, '#cb4f3c').rect(m, t - h, 1, h, '#f0846a').rect(m, t - h, h - (zij ? 1 : 0), 1, '#8a3440');
    if (!zij) p.rect(x + a[2], t - 3, 3, 3, '#7cb4dc').rect(x + a[2], t - 3, 1, 3, '#c4e4f4').set(x + a[2] + 3, t - 2, '#5c8cb8'); else p.rect(x + a[2] + 1, t - 3, 2, 3, '#7cb4dc').rect(x + a[2] + 1, t - 3, 1, 3, '#c4e4f4'); return m; };
  D.BOUW.dot = { kop: 1, v: [5, 6, 6, 6, 5, 5, 7, 8, 9, 9, 9], z: [[3, 3], [4, 4], [4, 4], [4, 4], [4, 3], [4, 3], [6, 4], [7, 4], [7, 4], [7, 5], [7, 5]], been: [-5, 2, 3], mid: 5, stand: 'blad', doet: 'schik', looparm: 'blad', marge: [8, 0], laars: '#5a3040', pasmaat: 1, hoedbeeld: 'dot', achterhaar: 9, portretkop: 1,
    pas: st => ({ x: 0, y: st ? -1 : 0 }),
    armen: (k, voor) => { const { p, zij, rug, ux, a0, t0, w1, arm, q, don, huid } = k; if (q.kop != null || k.houding !== 'blad' && k.houding !== 'schik') return 0; const t = t0 + 7, s = q.stap || 0, W = ['#f0c088', '#b87848', '#7c4a34'], L = ux - w1 - 1, R = ux + w1 - 1, schik = k.houding === 'schik';
      if (rug) { if (!voor) { p.rect(ux - 12, t, 24, 1, W[1]).rect(ux - 12, t + 1, 24, 2, W[2]).rect(ux - 12, t - 3, 3, 3, '#7cb4dc').rect(ux + 8, t - 5, 4, 5, '#c88828').rect(ux + 8, t - 6, 4, 1, '#7a4a34'); arm(L, a0, L - 1, a0 + 3, L - 1, a0 + 4, 0); arm(R, a0, R + 1, a0 + 3, R + 1, a0 + 4, 0); } return 1; } if (!voor) return 1;
      if (zij) { const x = ux + 4; p.rect(ux + 1, t0 + 2, 1, 2, W[2]).rect(ux + 2, t0 + 4, 1, 2, W[2]).rect(ux + 3, t0 + 6, 1, 1, W[2]); waar(p, x + 1, t, q.pot ? 1 : 0, 1); p.rect(x, t, 10, 1, W[0]).rect(x, t + 1, 10, 2, W[1]).rect(x, t + 2, 10, 1, W[2]); if (schik && s) arm(ux - 1, a0, ux, a0 + 3, ux + 7 - (q.pot ? 1 : 0), a0 + 2, 0); else arm(ux - 1, a0, ux - 1, a0 + 3, ux + 3, a0 + 6, 0); return 1; }
      arm(L, a0, L, a0 + 3, ux - 8, a0 + 5, 0); if (schik && s) arm(R, a0, R + 1, a0 + 2, ux + 5 - (q.pot ? 2 : 0), a0 + 3, 0); else arm(R, a0, R, a0 + 3, ux + 6, a0 + 5, 0);
      const m = waar(p, ux - 11, t, q.pot, 0); if (schik && s) p.rect(m + 4, t - 3, 2, 2, huid); p.rect(ux - 12, t, 24, 1, W[0]).rect(ux - 12, t + 1, 24, 1, W[1]).rect(ux - 12, t + 2, 24, 1, W[2]).rect(ux - 1, t + 1, 2, 1, '#fff4d8'); return 1; },
    draagt: ({ p, zij, rug, ux, t0, n, u, don, lic, B }) => { const b = '#7c4a34', sch = '#e08a4c', sd = '#b8643c'; // blouse, schort met een strik, leren band
      if (rug) { p.rect(ux - 5, t0 + 5, 10, 1, sch).rect(ux - 4, t0 + 5, 3, 3, sch).rect(ux + 1, t0 + 5, 3, 3, sd).rect(ux - 1, t0 + 5, 2, 2, '#8a4430').rect(ux - 2, t0 + 8, 1, 2, sch).rect(ux + 1, t0 + 8, 1, 2, sd); for (let i = 0; i < 4; i++) p.set(ux - 4 + i, t0 + 3 - i, b), p.set(ux + 3 - i, t0 + 3 - i, b); return; }
      for (let j = 6; j < n - 1; j++) { const w = zij ? 3 : 5; for (let i = zij ? B.z[j][1] - w : -w; i < (zij ? B.z[j][1] : w); i++) p.set(ux + i, t0 + j, i > (zij ? B.z[j][1] - 2 : w - 3) ? sd : sch); } if (!zij) p.rect(ux - 3, t0 + n - 2, 6, 1, sd);
      if (zij) p.rect(ux - 6, t0 + 5, 2, 2, sch).rect(ux - 7, t0 + 6, 1, 3, sd).rect(ux - 1, t0, 1, 1, b).rect(ux, t0, 3, 1, '#fff8ea'); else p.rect(ux - 3, t0, 6, 1, '#fff8ea').rect(ux - 1, t0 + 1, 2, 1, '#2f6f78').rect(ux - 5, t0, 1, 6, b).rect(ux + 4, t0, 1, 6, b); },
    gezicht: ({ p, zij, ux, h0, don, u, meng, huid }) => { const w = meng(u.huid, [236, 92, 72], .34); if (zij) p.rect(ux + 1, h0 + 6, 2, 1, w); else p.rect(ux - 5, h0 + 6, 2, 1, w).rect(ux + 3, h0 + 6, 2, 1, w); },
    hoofd: ({ p, zij, rug, ux, h0, u, lic, don, q }) => { const h = u.haar, l = lic(h, .3), d = don(h, .32), krul = (x, Y, r) => { p.rect(x, Y, 4, 4, h).rect(x + 1, Y - 1, 2, 6, h).rect(x + (r ? 1 : 0), Y, 2, 1, l).rect(x + 1, Y + 4, 2, 1, d); };
      if (zij) { krul(ux - 8, h0 + 6, 0); krul(ux - 5, h0 + 7, 1); krul(ux - 7, h0 + 2, 1); } else { krul(ux - 8, h0 + 3, 0); krul(ux + 4, h0 + 3, 1); krul(ux - 8, h0 + 6, 1); krul(ux + 4, h0 + 6, 0); if (rug) { krul(ux - 4, h0 + 7, 1); krul(ux, h0 + 7, 0); } }
      if (!rug) { const x = zij ? ux - 4 : ux - 9; p.rect(x, h0 + 3, zij ? 5 : 4, 1, '#f0b830').set(x + (zij ? 5 : 4), h0 + 3, '#3a2a38'); } // potlood achter haar oor
      kaartje(p, (rug ? ux - 10 : zij ? ux - 9 : ux + 9) + (q.zwaai || 0), h0 + 1); },
    loop: m => ({ zwaai: [0, 1, 0, -1][Math.floor(m.f) & 3] }),
    // twaalf tellen: kijkt, schuift het recht, kijkt tevreden, vindt het toch niks, schuift het terug
    rust: (q, t, m) => { const d = t % 12; if (m.bezig === 'stil') { q.pot = 1; return kijkrond(q, d); } q.pot = d > 3.6 && d < 9.4 ? 1 : 0; if (golf(d, 2.8, 4.4) || golf(d, 8.6, 10.2)) { q.arm = 'schik'; q.stap = 1; q.knik = 1; } else if (golf(d, 4.4, 5.8)) q.knik = 1; else if (golf(d, 6.2, 7.6)) q.kijk = 1; else if (golf(d, 10.8, 11.8)) q.kijk = -1; } };

  // ---- Ivo: slungel. Handen diep in zijn zakken, broek te kort, schoenen te groot. Schopt tegen een steentje
  const bezem = (p, x0, y0, x1, y1) => { const n = y1 - y0; for (let i = 0; i <= n; i++) { const x = Math.round(x0 + (x1 - x0) * i / n); p.set(x, y0 + i, '#e0a868'); p.set(x + 1, y0 + i, '#94603c'); } p.rect(x1 - 2, y1, 6, 1, '#a8434a').rect(x1 - 3, y1 + 1, 8, 3, '#e8c468').rect(x1 + 2, y1 + 1, 3, 3, '#b88a40').set(x1 - 1, y1 + 3, '#b88a40'); };
  D.BOUW.ivo = { kop: -3, knik: 1, krom: 1, v: [3, 5, 5, 4, 4, 4, 4, 4], z: [[3, 2], [4, 2], [4, 3], [4, 3], [3, 3], [3, 3], [3, 3], [3, 3]], been: [-4, 1, 3], stand: 'zak', doet: 'schop', looparm: 'zak', marge: [12, 0], laars: '#6a4034', pasmaat: 3, achterhaar: 9, hoedy: -1, portretkop: 0,
    pas: st => ({ x: 0, y: st ? 1 : 0 }),
    voet: ({ p, zij, rug, u, don }, x, op, w, voor) => { p.rect(x, 26 - op, w, 1, don(u.broek, voor ? .25 : .45)).rect(x, 27 - op, w, 2, voor ? '#e8d8b8' : '#a89890').rect(x, 28 - op, w, 1, voor ? '#c85a40' : '#8a4040'); const a = zij ? x : x < 12 ? x - 1 : x, b = w + 1 + (zij ? 1 : 0); p.rect(a, 29 - op, b, 3, voor ? '#8a5440' : '#5c3834').rect(a, 29 - op, 1, 2, voor ? '#c08458' : '#5c3834').rect(a, 31 - op, b, 1, '#3a2428'); if (voor && !rug) p.set(zij ? x + 2 : x + 1, 29 - op, '#f4e8d0'); },
    armen: (k, voor) => { const { p, zij, rug, ux, a0, t0, w1, arm, q, houding: hd, mouw, huid, don } = k; if (q.kop != null || !['zak', 'buig', 'veeg'].includes(hd)) return 0; const L = ux - w1 - 1, R = ux + w1 - 1, s = q.stap || 0, y9 = t0 + 8;
      if (hd === 'veeg') { if (zij) { if (voor) { const v = s * 3; bezem(p, ux + 3, a0 - 2, ux + 8 + v, 28); arm(ux - 1, a0, ux + 1, a0 + 3, ux + 4, a0 + 2, 0); p.rect(ux + 5 + (s > 0 ? 1 : 0), a0 + 6, 2, 2, huid).rect(ux + 1, a0 + 5, 4, 2, don(mouw, .15)); } return 1; } if (rug ? voor : !voor) return 1; const v = s * 4, g = rug ? -1 : 1; bezem(p, ux + g * 3, a0 - 2, ux + g * 7 + v, 28); arm(L, a0, L, a0 + 3, ux + (rug ? -4 : 2), rug ? a0 + 4 : a0 + 1, 0); arm(R, a0, R + 1, a0 + 3, rug ? ux - 2 : ux + 5 + (s > 0 ? 1 : 0), a0 + (rug ? 1 : 5), 0); return 1; }
      if (hd === 'buig' && !(rug && voor)) { const c = ['#e4ecf0', '#8a90a8'], staaf = (x, Y, b) => { for (let i = -b; i < b; i++) { const z = s ? Math.round(s * (i + .5) * (i + .5) / 22) : 0; p.set(x + i, Y - z, c[0]); p.set(x + i, Y + 1 - z, c[1]); } }; // iets kroms wordt nog krommer
        if (rug) { arm(L, a0, L - 1, a0 + 3, L, a0 + 4, 0); arm(R, a0, R + 1, a0 + 3, R, a0 + 4, 0); return 1; } if (!voor) return 1; if (zij) { staaf(ux + 6, a0 + 4, 4); arm(ux - 1, a0, ux, a0 + 3, ux + 4, a0 + 3, 0); return 1; } staaf(ux, a0 + 4, 7); arm(L, a0, L - 1, a0 + 3, ux - 6, a0 + 4 - (s > 1 ? 2 : s), 0); arm(R, a0, R + 1, a0 + 3, ux + 4, a0 + 4 - (s > 1 ? 2 : s), 0); return 1; }
      if (zij) { if (voor) { arm(ux - 2, a0, ux - 3, a0 + 3, ux - 1, y9 - 1, 0); p.rect(ux - 1, y9 - 1, 3, 1, huid).rect(ux - 1, y9, 3, 2, don(k.u.broek, .35)); } return 1; }
      if (rug ? voor : !voor) return 1; // ellebogen naar buiten, handen weg in de broek
      p.rect(L, a0, 2, 2, mouw).rect(L - 1, a0 + 2, 2, 3, mouw).rect(L, a0 + 5, 2, 1, mouw).rect(R, a0, 2, 2, don(mouw, .15)).rect(R + 1, a0 + 2, 2, 3, don(mouw, .15)).rect(R, a0 + 5, 2, 1, don(mouw, .15)); if (!rug) p.rect(L + 1, y9 - 1, 2, 1, huid).rect(R - 1, y9 - 1, 2, 1, don(huid, .16)).rect(L + 2, y9, 2, 2, don(k.u.broek, .35)).rect(R - 2, y9, 2, 2, don(k.u.broek, .45)); return 1; },
    draagt: ({ p, zij, rug, ux, t0, u, don, lic, B }) => { const g = '#f0e0bc'; if (!rug) { if (zij) p.rect(ux, t0, 3, 6, g).rect(ux + 1, t0 + 2, 2, 1, '#c8684c').rect(ux + 1, t0 + 4, 2, 1, '#c8684c'); else p.rect(ux - 2, t0, 4, 7, g).rect(ux - 2, t0 + 2, 4, 1, '#c8684c').rect(ux - 2, t0 + 4, 4, 1, '#c8684c').rect(ux - 3, t0, 1, 7, lic(u.shirt, .3)).rect(ux + 2, t0, 1, 7, don(u.shirt, .3)); } else p.rect(ux - 5, t0 + 2, 10, 1, don(u.shirt, .22)).rect(ux - 1, t0 + 5, 2, 2, don(u.shirt, .4)); },
    gezicht: ({ p, zij, ux, h0, don, u }) => { const s = don(u.huid, .22); if (zij) { p.set(ux + 1, h0 + 6, s); p.set(ux + 3, h0 + 7, s); } else { for (const [a, b] of [[-4, 6], [-3, 7], [3, 7], [2, 6]]) p.set(ux + a, h0 + b, s); p.rect(ux + 2, h0 + 8, 2, 1, '#fff0dc').rect(ux + 3, h0 + 7, 1, 1, '#fff0dc'); } },
    hoofd: k => { const { p, zij, rug, ux, h0, u, lic, don, q } = k, h = u.haar, l = lic(h, .35), d = don(h, .3); // sprieten onder zijn pet uit
      if (zij) p.rect(ux - 8, h0 + 4, 3, 2, h).rect(ux - 9, h0 + 5, 2, 1, d).rect(ux - 7, h0 + 7, 2, 2, h).rect(ux - 8, h0 + 8, 1, 1, d).set(ux - 7, h0 + 4, l); else { p.rect(ux - 7, h0 + 4, 2, 2, h).rect(ux - 8, h0 + 5, 1, 2, h).rect(ux - 7, h0 + 7, 1, 1, h).rect(ux + 5, h0 + 4, 2, 2, d).rect(ux + 7, h0 + 5, 1, 2, d).set(ux - 7, h0 + 4, l); if (rug) p.rect(ux - 4, h0 + 8, 2, 2, h).rect(ux, h0 + 8, 2, 3, d).rect(ux + 3, h0 + 8, 1, 2, d); }
      if (q.steen) { const [a, b] = q.steen, x = 12 + a, Y = 31 - b; p.rect(x, Y - 2, 3, 3, '#b8b4c4').rect(x, Y - 2, 2, 1, '#f0ecf4').rect(x + 2, Y - 1, 1, 2, '#7c7890'); } },
    rust: (q, t, m) => { if (m.bezig === 'veeg') { q.arm = 'veeg'; q.stap = [-1, 0, 1, 0][(t * 2.6 | 0) & 3]; if (t % 9 > 7.4) { q.stap = 0; q.kijk = 1; } return; } if (m.bezig === 'buig') { const d = t % 8; if (d < 6) { q.arm = 'buig'; q.stap = d < 1.4 ? 0 : d < 2.6 ? 1 : d < 4 ? 2 : 3; if (golf(d, 1.4, 4)) q.knik = 1; } else q.kijk = 1; return; }
      const d = t % 10; if (m.bezig === 'stil') return kijkrond(q, d); // steentje: aanleggen, schop, rolt weg en rolt van de helling terug
      const z = m.r === 'onder' || m.r === 'boven' ? 6 : 8, R = z + 1; if (d < 5) { kijkrond(q, d); q.steen = [R, 0]; if (golf(d, 4, 5)) { q.knik = 1; delete q.kijk; } } else if (d < 5.35) { q.st = z === 6 ? 1 : -1; q.arm = 'zak'; q.steen = [R, 0]; } else if (d < 5.8) { q.st = z === 6 ? -1 : 1; q.arm = 'zak'; const f = Math.floor((d - 5.35) / .15); q.steen = [R + [1, 3, 5][f], [2, 4, 3][f]]; } else if (d < 6.1) q.steen = [R + 6, d < 5.95 ? 1 : 0]; else if (d < 7.8) { q.steen = [R + 6, 0]; if (z === 6) q.kijk = 1; } else { q.steen = [R + Math.max(0, 6 - Math.floor((d - 7.8) * 5)), 0]; } } };
  Object.assign(D.figuur, Object.fromEntries(Object.keys(UIT).map(id => [id, () => D.mens(D.UIT[id]())]))); Object.assign(D.HUID ||= {}, { dot: UIT.dot.huid, ivo: UIT.ivo.huid });
})();
