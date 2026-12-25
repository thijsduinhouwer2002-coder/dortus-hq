// Drie bewoners erbij: Otis (oud-burgemeester, damt tegen zichzelf), Lou (muzikant met zijn koffer) en Nell (tuinvrouw van het kerkhof).
// Zelfde afspraak als 31-mensen-2.js: D.figuur.otis() geeft het beeld, D.UIT.otis() de gegevens voor M.mens(...). Hun bouw, spullen en gewoontes staan hier.
//   Otis zit te dammen als m.damt = 1 (of damt: 1 in zijn regel van D.BUREN). Zet zijn tafel erbij met D.damtafel.zet(x, y): hij zit dan op [x - 20, y] en kijkt naar rechts.
//   Lou zet zijn koffer naast zich neer zodra hij stilstaat en neemt hem mee als hij loopt. Nell doet hetzelfde met haar gieter.
(() => {
  D.Doek.prototype.punt ||= function (x, y, k) { this.set(x, y, k); return this; };   // een puntje dat in een rijtje mag
  const K = D.kleur, doe = f => { const p = new D.Doek(24, 18); f(p); return p.rand(.3).klaar(); }, golf = (t, a, b) => t > a && t < b;
  const wis = p => p.d.fill(0), zoek = id => D.S?.mensen?.find(m => m.id === id) || D.buren?.lijst?.[id], zit = m => !!(m && (m.damt ?? m.buur?.damt));
  const stip = (p, x, y, k, a) => { x += p.mx || 0; y += p.my || 0; if (x < 0 || y < 0 || x >= p.w || y >= p.h) return; const n = (y * p.w + x) * 4, c = K(k), o = p.d[n + 3], v = a / 255; for (let q = 0; q < 3; q++) p.d[n + q] = o ? p.d[n + q] + (c[q] - p.d[n + q]) * v : c[q]; p.d[n + 3] = o ? 255 : a; };   // stof en muzieknoten: over het poppetje heen, zonder rand

  // ---- hoeden. Onderrand op y 12, midden op x 12, net als in 30-wezens.js
  const H = D.hoeden, Z = D.HOEDZIJ, cx = 12, y = 6;
  // Otis: platte pet van vilt, breder dan zijn hoofd, met een korte klep
  const plat = r => doe(p => { const a = '#4a5140', b = '#6f7a58', c = '#8f9a6e', d = '#b9c08e';
    if (r === 'rechts') { p.rect(cx - 6, y + 1, 9, 1, d).rect(cx - 7, y + 2, 14, 2, c).rect(cx - 7, y + 2, 3, 2, d).rect(cx - 7, y + 4, 15, 1, b).rect(cx + 4, y + 3, 4, 1, b).rect(cx - 6, y + 5, 11, 1, a).rect(cx + 3, y + 5, 7, 1, c).rect(cx + 4, y + 6, 6, 1, a); }
    else { p.rect(cx - 6, y + 1, 11, 1, d).rect(cx - 8, y + 2, 16, 3, c).rect(cx - 8, y + 2, 3, 2, d).rect(cx + 4, y + 2, 4, 3, b).rect(cx - 7, y + 4, 14, 1, b); if (r === 'boven') p.rect(cx - 6, y + 5, 12, 1, a).rect(cx - 1, y + 2, 1, 3, b); else p.rect(cx - 6, y + 5, 12, 1, d).rect(cx + 2, y + 5, 4, 1, c).rect(cx - 6, y + 6, 12, 1, a); }
    for (const [i, j] of [[-5, 3], [-2, 2], [1, 3], [3, 2]]) p.punt(cx + i, y + j, b); p.rect(cx - 1, y, 2, 1, b); });
  H.platpet = plat('onder'); Z.platpet = { boven: plat('boven'), rechts: plat('rechts') };
  // Lou: gebreide baret, scheef over zijn ene oor, met een steeltje
  const baret = r => doe(p => { const a = '#26365e', b = '#3a5288', c = '#5474ae', d = '#88a8d4', s = r === 'boven' ? -1 : 1, R = (i, j, w, k) => p.rect(s > 0 ? cx + i : cx - i - w, y + j, w, 1, k);
    if (r === 'rechts') { p.rect(cx - 5, y, 8, 1, d).rect(cx - 8, y + 1, 12, 1, c).rect(cx - 9, y + 2, 14, 2, c).rect(cx - 9, y + 2, 3, 1, d).rect(cx - 9, y + 4, 13, 1, b).rect(cx - 8, y + 5, 6, 1, b).rect(cx - 6, y + 5, 11, 1, a).rect(cx - 2, y - 2, 1, 2, a); for (const i of [-6, -2, 2]) p.rect(cx + i, y + 1, 1, 3, b); return; }
    R(-3, -1, 8, s > 0 ? d : c); R(-6, 0, 14, c); R(-7, 1, 17, c); R(-7, 2, 18, c); R(-7, 3, 18, b); R(-6, 4, 17, b); R(-6, 5, 12, a); R(6, 5, 4, a); for (const i of [-4, 0, 4, 8]) { R(i, 1, 1, b); R(i, 2, 1, b); }
    p.rect(cx - (s > 0 ? 6 : 9), y + 1, 3, 1, d).rect(s > 0 ? cx : cx - 1, y - 3, 1, 2, a); });
  H.baret = baret('onder'); Z.baret = { boven: baret('boven'), rechts: baret('rechts') };
  // Nell: groene zonnehoed van stro, slappe rand, en een gat. Op haar eigen hoofd piept daar een krul uit
  const zon = (r, krul) => doe(p => { const a = '#2f6a4a', b = '#4a9460', c = '#74b86c', d = '#b0dc88', l = '#f4e4b0';
    for (let j = 0; j < 5; j++) { const w = [3, 5, 6, 6, 6][j]; for (let i = -w; i < w; i++) p.punt(cx + i, y - 1 + j, i < -w + 2 || !j ? d : i > w - 3 ? b : (i + j) & 1 ? c : '#68ac64'); } p.rect(cx - 6, y + 3, 12, 1, l).rect(cx + 3, y + 3, 3, 1, '#c8b480');
    for (let i = -10; i < 10; i++) { const m = Math.abs(i + .5), z = m > 8.5 ? 2 : m > 6.5 ? 1 : 0; p.punt(cx + i, y + 4 + z, i < 2 ? d : c); p.punt(cx + i, y + 5 + z, (i + 20) % 3 ? c : b); if (m < 9) p.punt(cx + i, y + 6 + (z ? 1 : 0), a); }
    const gx = r === 'onder' ? cx + 1 : cx - 4; p.rect(gx, y, 3, 2, '#1e3a34').punt(gx + 1, y + 2, '#1e3a34').punt(gx - 1, y, l).punt(gx, y - 1, d).punt(gx + 2, y - 1, l).punt(gx + 3, y + 1, l).punt(gx, y + 2, l);   // het gat, met losse sprietjes stro eromheen
    if (krul) p.rect(gx + 1, y, 2, 2, '#5a3434').punt(gx + 1, y, '#a87058').punt(gx + 3, y, '#5a3434').punt(gx + 3, y - 1, '#7a4a44'); });
  H.zonnehoed = zon('onder'); Z.zonnehoed = { boven: zon('boven'), rechts: zon('rechts') }; Z.nell = { onder: zon('onder', 1), boven: zon('boven', 1), rechts: zon('rechts', 1) };
  Object.assign(D.OPGLOOP, { platpet: [2, 0], baret: [2, 0], zonnehoed: [2, 0] }); for (const id of ['platpet', 'baret', 'zonnehoed']) D.leenhoed(id);

  // ---- hoe ze eruitzien
  const UIT = {
    otis: { wie: 'otis', huid: '#e8b090', haar: '#e6e2de', shirt: '#8c5038', broek: '#66688a', hoed: 'platpet' },
    lou: { wie: 'lou', huid: '#dca47c', haar: '#33283a', shirt: '#f0e4cc', broek: '#5e4a5c', hoed: 'baret' },
    nell: { wie: 'nell', huid: '#a86c4c', haar: '#4a2c34', shirt: '#e08848', broek: '#5a7ca4', hoed: 'zonnehoed', hand: '#f0d490' } };
  Object.assign(D.UIT, Object.fromEntries(Object.keys(UIT).map(id => [id, () => ({ ...UIT[id] })])));
  Object.assign(D.NAAM2, { otis: 'Oud-burgemeester Otis', lou: 'Muzikant Lou', nell: 'Tuinvrouw Nell' });
  Object.assign(D.NAMEN_EN, { otis: 'Otis', lou: 'Lou', nell: 'Nell' });
  Object.assign(D.TALEN.en.zinnen, { Otis: 'Otis', Lou: 'Lou', Nell: 'Nell', 'Oud-burgemeester Otis': 'Otis, the old mayor', 'Muzikant Lou': 'Lou the musician', 'Tuinvrouw Nell': 'Nell the gardener' });

  // ---- Otis: klein en zwaar, lange jas open over zijn vest, witte bakkebaarden die onder zijn pet uit staan. Op zijn vest zie je nog waar de ketting hing
  const stok = (p, x, y0, y1) => p.rect(x, y0 - 2, 2, y1 - y0 + 3, '#b8763e').rect(x + 1, y0, 1, y1 - y0 + 1, '#7a4a30').rect(x, y0 - 4, 2, 2, '#ffe49a').rect(x + 1, y0 - 3, 1, 1, '#c89a40').rect(x, y1, 2, 1, '#3a3040');
  const kist = (p, x, w) => { p.rect(x, 27, w, 5, '#cc9a5e').rect(x, 27, w, 1, '#f4d08c').rect(x, 29, w, 1, '#7a4c38').rect(x + w - 2, 28, 2, 4, '#a06c44'); };
  // wat hij aan zijn tafel doet: 9 tellen per beurt. Denken, zetten, schrikken, tikken, bord omdraaien
  const BEURT = 9, damfase = t => { const n = Math.floor(t / BEURT), d = t - n * BEURT; return { n, d, f: d < 3.2 ? 'denk' : d < 4.8 ? 'zet' : d < 6 ? 'oei' : d < 7.4 ? 'tik' : d < 8.6 ? 'draai' : 'denk' }; };
  D.BOUW.otis = { kop: 3, v: [5, 6, 7, 7, 8, 8, 8, 8, 7], z: [[4, 3], [5, 4], [5, 5], [5, 6], [5, 6], [5, 6], [5, 6], [5, 5], [5, 4]], been: [-5, 1, 4], stand: 'stok', doet: 'stok', marge: [8, 2], laars: '#4a3040', achterhaar: 7, looparm: 'stok', pasmaat: 1, brauw: '#fffaf2', portretkop: 1, wapper: 1,
    pas: st => ({ x: st, y: st ? 1 : 0 }),
    voet: ({ p, q, zij, rug, ux }, x, op, w, voor) => { if (q.zit && voor && (zij || x > 12)) wis(p); },
    armen: (k, voor) => { const { p, q, zij, rug, ux, a0, w1, arm, houding, h0, huid, mouw, don, st } = k; if (q.kop != null) return 0; const s = q.stap || 0;
      if (zij) { if (!voor) return 1; const S0 = ux - 1;
        if (houding === 'denk') { arm(S0, a0 + 1, ux + 4, a0 + 5, ux + 4, h0 + 9, 0); return 1; }
        if (houding === 'zet') { arm(S0, a0 + 1, ux + 4, a0 + 3, ux + 11, a0 + (s ? 3 : 0), 0); if (!s) p.rect(ux + 12, a0 + 2, 3, 2, q.wit ? '#fff4d8' : '#5a2c38'); return 1; }
        if (houding === 'draai') { arm(S0 + 2, a0 + 1, ux + 5, a0 + 2, ux + 12, a0 + 1, 0); arm(S0, a0 + 1, ux + 3, a0 + 4, ux + 9, a0 + 4, 0); return 1; }
        const x = ux + (q.zit ? 7 : 10), o = s ? 2 : 0; stok(p, x, a0 + 4 - o, 31 - o); arm(S0, a0, ux + 2, a0 + 4, x - 1, a0 + 3 - o, 0); return 1; }
      if (rug ? voor : !voor) return 1; const L = ux - w1 - 1, R = ux + w1 - 1, o = s ? 2 : 0;
      if (q.zit && !rug) { stok(p, ux - 1, a0 + 4 - o, 31 - o); arm(L, a0, L - 1, a0 + 3, ux - 3, a0 + 4 - o, 0); arm(R, a0, R + 1, a0 + 3, ux + 1, a0 + 4 - o, 0); return 1; }
      if (q.zit) { arm(L, a0, L - 1, a0 + 3, L, a0 + 5, 0); arm(R, a0, R + 1, a0 + 3, R, a0 + 5, 0); return 1; }
      const X = rug ? L : R, O = rug ? R : L, e = rug ? -1 : 1, hx = ux + e * 11 - (rug ? 1 : 0); stok(p, hx, a0 + 4 - o, 31 - o); arm(X, a0, X + e, a0 + 4, hx - (rug ? -1 : 1), a0 + 3 - o, 0);
      if (rug) arm(O, a0, O + 1, a0 + 3, O, a0 + 5, 0); else { arm(O, a0, O - 2, a0 + 3, O + 1, a0 + 5, 0); } return 1; },
    draagt: ({ p, q, zij, rug, ux, t0, n, u, B, lic, don }) => { const j = u.shirt, l = lic(j, .22), d = don(j, .4), v = '#d8b878', vl = '#f0dcA4', vd = '#a8845c';
      if (rug) { p.rect(ux - 5, t0, 10, 1, '#5a3438').rect(ux, t0 + 5, 1, n - 5, d).rect(ux - 3, t0 + 4, 6, 1, d).punt(ux - 3, t0 + 4, '#f0d080'); p.punt(ux + 2, t0 + 4, '#f0d080'); if (q.zit) kist(p, ux - 8, 16); }
      else if (zij) { for (let i = 1; i < n - 1; i++) p.rect(ux + B.z[i][1] - 3, t0 + i, 3, 1, i === 1 ? '#fff8ec' : i > 4 ? vd : v); for (let i = 1; i < n; i++) p.punt(ux + B.z[i][1] - 4, t0 + i, i < 4 ? l : d); p.rect(ux - 1, t0, 4, 1, '#5a3438'); for (const [a, b] of [[2, 2], [3, 3], [4, 4]]) p.punt(ux + a, t0 + b, vl);
        if (q.zit) { for (let y = 27; y < 32; y++) for (let x = ux; x < ux + 8; x++) p.set(x, y, '#000', 0); kist(p, ux - 7, 11); p.rect(ux - 1, 24, 9, 3, u.broek).rect(ux - 1, 24, 8, 1, lic(u.broek, .25)).rect(ux + 5, 27, 3, 3, u.broek).rect(ux + 5, 30, 5, 2, B.laars).rect(ux - 5, 26, 5, 1, d); } }
      else { for (let i = 0; i < n - 1; i++) { const w = i < 2 ? 2 : i < 4 ? 3 : 4; p.rect(ux - w, t0 + i, w * 2, 1, i > 6 ? vd : v); p.punt(ux - w - 1, t0 + i, l); p.punt(ux + w, t0 + i, d); } p.rect(ux - 2, t0, 4, 1, '#fff8ec').rect(ux - 5, t0, 2, 2, '#5a3438').rect(ux + 3, t0, 2, 2, '#5a3438').rect(ux - 1, t0 + 1, 2, 1, '#5c7f78');
        for (const [a, b] of [[-2, 2], [-2, 3], [-1, 4], [0, 4], [1, 3], [1, 2]]) p.punt(ux + a, t0 + b, '#fbeec4'); p.rect(ux - 1, t0 + 5, 2, 1, '#fbeec4'); // lichte plek van de ketting
        if (q.zit) { kist(p, ux - 9, 18); p.rect(ux - 6, 26, 5, 3, u.broek).rect(ux + 1, 26, 5, 3, don(u.broek, .1)).rect(ux - 6, 26, 5, 1, lic(u.broek, .2)).rect(ux + 1, 26, 5, 1, lic(u.broek, .15)).rect(ux - 5, 29, 4, 1, u.broek).rect(ux + 1, 29, 4, 1, don(u.broek, .2)).rect(ux - 6, 30, 5, 2, B.laars).rect(ux + 1, 30, 5, 2, don(B.laars, .2)); } } },
    gezicht: ({ p, q, zij, ux, h0, don, u, meng }) => { const n = meng(K(u.huid), [214, 92, 84], .42); if (zij) p.rect(ux + 5, h0 + 5, 2, 2, n); else p.rect(ux - 1, h0 + 5, 2, 2, n).rect(ux - 2, h0 + 9, 4, 1, don(u.huid, .2)); },
    hoofd: ({ p, zij, rug, ux, h0 }) => { const w = '#fffaf2', s = '#cfc8d4', g = '#e8e2e4'; if (zij) { p.rect(ux - 4, h0 + 2, 4, 3, w).rect(ux - 4, h0 + 5, 5, 3, w).rect(ux - 3, h0 + 8, 5, 1, g).rect(ux - 4, h0 + 7, 1, 2, s).rect(ux - 1, h0 + 6, 1, 2, g).rect(ux - 2, h0 + 9, 3, 1, s); return; }
      for (const e of [-1, 1]) { const x = (i, b) => e < 0 ? ux - i - b : ux + i, k = e < 0 ? w : g; p.rect(x(5, 2), h0 + 3, 2, 1, k).rect(x(rug ? 5 : 4, rug ? 3 : 4), h0 + 4, rug ? 3 : 4, 3, k).rect(x(rug ? 5 : 4, rug ? 3 : 4), h0 + 7, rug ? 3 : 4, 1, e < 0 ? g : s).rect(x(rug ? 5 : 4, 2), h0 + 8, 2, 1, s); p.punt(e < 0 ? ux - 6 : ux + 5, h0 + 6, s); } },
    luister: q => { delete q.kijk; if (zit(zoek('otis'))) Object.assign(q, { zit: 1, y: 1, arm: 'stok' }); },
    rust: (q, t, m) => { if (!zit(m)) { const d = t % 10; if (golf(d, 5, 7.2)) q.stap = (d - 5) % .55 < .22 ? 1 : 0; else kijkrond(q, d); return; }
      q.zit = 1; q.y = 1; if (m.r !== 'rechts') { const d = t % 10; q.arm = 'stok'; if (golf(d, 5, 7.2)) q.stap = (d - 5) % .55 < .22 ? 1 : 0; else kijkrond(q, d); return; }
      delete q.adem; const { n, d, f } = damfase(t); q.arm = { denk: 'denk', zet: 'zet', oei: 'stok', tik: 'stok', draai: 'draai' }[f]; if (f === 'zet') { q.stap = d > 4 ? 1 : 0; q.wit = n & 1 ? 0 : 1; if (q.stap) delete q.wit; } if (f === 'oei') { q.knik = 1; q.dicht = d > 5.1 ? 1 : 0; q.mood = 'bezorgd'; if (!q.dicht) delete q.dicht; } if (f === 'tik') { q.mood = 'bezorgd'; q.stap = (d - 6) % .6 < .24 ? 1 : 0; } } };
  const kijkrond = (q, d) => { if (golf(d, 2, 3.2)) q.kijk = 1; else if (golf(d, 3.2, 4.4)) q.kijk = -1; };

  // ---- de tafel van Otis: een ton met een dambord en aan de overkant een lege kruk. Hij speelt beide kanten, dus na elke zet draait hij het bord
  D.damtafel = (() => {
    // vakjes van 3 bij 2, zes naast elkaar en vier diep. Per stand: eerst wit, dan zwart. Wit wint
    const mem = {}, SPEL = [[[[0, 0], [2, 0], [4, 0], [1, 1]], [[1, 3], [3, 3], [5, 3], [4, 2]]], [[[0, 0], [2, 0], [4, 0], [2, 2]], [[1, 3], [3, 3], [5, 3], [4, 2]]], [[[0, 0], [4, 0], [2, 2]], [[1, 3], [5, 3], [3, 1]]], [[[0, 0], [2, 2], [4, 2]], [[1, 3], [5, 3]]], [[[0, 0], [0, 2], [4, 2]], [[5, 3]]], [[[0, 0], [0, 2], [3, 3]], []]];
    const maak = (n, om, half) => { const p = new D.Doek(46, 24), X = 17, Y = 5; // midden van de ton op x 17, voet op rij 21
      // lege kruk aan de overkant
      p.rect(34, 13, 10, 3, '#c08a58').rect(34, 13, 10, 1, '#f0c48c').rect(35, 16, 2, 6, '#8f5e44').rect(41, 16, 2, 6, '#6b4038').rect(37, 18, 4, 1, '#6b4038');
      for (let j = 0; j < 7; j++) { const w = [6, 7, 7, 7, 7, 7, 6][j]; for (let i = -w; i < w; i++) p.set(X + i, 15 + j, j === 1 || j === 5 ? (i < -2 ? '#9aa0b4' : '#5d6480') : i < -w + 3 ? '#b07a4c' : i > w - 4 ? '#6b4038' : (i + 20) % 4 === 0 ? '#7a4c38' : '#94623f'); }
      for (let j = 0; j < 10; j++) { const w = j < 1 ? 10 : 11; p.rect(X - w, Y + j, w * 2, 1, j > 8 ? '#5a3434' : j > 7 ? '#a06c44' : '#8a5a40'); } p.rect(X - 11, Y + 8, 22, 1, '#c89058');   // blad
      if (half) { for (let j = 0; j < 7; j++) { const w = 4 + Math.min(j, 6 - j) * 2; p.rect(X - w, Y + 1 + j, w * 2, 1, j & 1 ? '#c89868' : '#f6dca4'); } return p.rand(.3).klaar(); }
      for (let j = 0; j < 4; j++) for (let i = 0; i < 6; i++) p.rect(X - 9 + i * 3, Y + j * 2, 3, 2, i + j & 1 ? '#f6dca4' : '#c08c5c');
      SPEL[n].forEach((l, zwart) => { for (const [a, b] of l) { const x = X - 9 + (om ? 5 - a : a) * 3, z = Y + (om ? 3 - b : b) * 2; p.rect(x, z, 3, 1, zwart ? '#7a3450' : '#ffffff').rect(x, z + 1, 3, 1, zwart ? '#38183a' : '#a8a0b8'); } }); return p.rand(.3).klaar(); };
    const beeld = () => { const m = zoek('otis'), t = m && zit(m) ? (D.S?.t || 0) + Object.keys(D.BOUW).indexOf('otis') * 2.63 : 0, { n, d } = damfase(t), k = (n % 5 + (d > 4 ? 1 : 0)), om = (n + (d > 8.1 ? 1 : 0)) & 1, half = d > 7.6 && d < 8.1 ? 1 : 0; return mem[k + ',' + om + half] ||= maak(k, om, half); };
    // de tafel in het dorp: midden van de ton op [x, y]. Geeft het ding terug, d.weg = true haalt hem uit beeld
    const zet = (x, y) => { const w = D.wereld, d = { naam: 'dambord', x: x - 17, y: y - 21, voet: y - 1, wieg: 0 }; Object.defineProperty(d, 'c', { get: beeld, enumerable: true }); w.dingen.push(d); w.dingen.sort((a, b) => a.voet - b.voet); w.bots.push([x - 7, y - 6, 14, 7], [x + 17, y - 5, 10, 6]); return d; };
    return { zet, beeld };
  })();

  // ---- Lou: lang en dun, das om, accordeon op zijn borst. Zijn koffer staat ingepakt naast hem en zijn voet staat erop
  const koffer = (p, x, y, b = 11) => { const h = 7; p.rect(x + (b >> 1) - 2, y - 2, 4, 1, '#3a2838').rect(x + (b >> 1) - 2, y - 1, 1, 1, '#3a2838').rect(x + (b >> 1) + 1, y - 1, 1, 1, '#3a2838').rect(x, y, b, h, '#5f8a80').rect(x, y, b, 1, '#a4ccb4').rect(x, y, 1, h, '#8ab4a0').rect(x + b - 2, y + 1, 2, h - 1, '#41655f').rect(x, y + h - 1, b, 1, '#41655f').rect(x + 2, y, 1, h, '#7a4a34').rect(x + b - 4, y, 1, h, '#7a4a34').rect(x + 4, y + 2, 2, 2, '#f0d080').rect(x + 5, y + 4, 2, 1, '#e8efe0'); };
  // accordeon van voren: twee rode kasten met de balg ertussen. uit: hoe ver hij open staat (0 tot 3)
  const trek = (p, mid, y, uit, half) => { const R = '#c23c40', L = '#ee7a5c', Dk = '#7e2438', w = 2 + uit * 2, h = 7, x0 = mid - w - 3, x1 = mid + w;
    for (let i = -w; i < w; i++) { const k = (i + 40) % 2, z = uit && (i === -w || i === w - 1) ? 0 : uit > 1 ? 1 : 0; p.rect(mid + i, y + 1 + (k ? 0 : 0), 1, h - 2 + z, k ? '#fff0d0' : '#a8848c'); p.punt(mid + i, y + h - 1 + z, '#6a4a5c'); }
    for (const [x, k, l] of [[x0, R, L], [x1, R, R]]) p.rect(x, y, 3, h, k).rect(x, y, 3, 1, L).rect(x, y + h - 1, 3, 1, Dk); p.rect(x0, y + 1, 1, h - 2, '#fffaf0').punt(x0, y + 3, '#3a2838'); p.punt(x0, y + 5, '#3a2838'); for (const j of [1, 3, 5]) p.punt(x1 + 1, y + j, '#f8dc84'); };
  const noot = (p, x, y, a, soort) => { stip(p, x, y + 3, '#fff8dc', a); stip(p, x + 1, y + 3, '#fff8dc', a); stip(p, x, y + 4, '#fff8dc', a); stip(p, x + 1, y + 4, '#fff8dc', a); for (let j = 0; j < 4; j++) stip(p, x + 2, y + j, '#fff8dc', a); stip(p, x + 3, y + (soort ? 0 : 1), '#fff8dc', a); if (soort) stip(p, x + 4, y + 1, '#fff8dc', a); };
  D.BOUW.lou = { kop: -2, v: [4, 5, 5, 4, 4, 4, 4, 4], z: [[3, 2], [3, 3], [3, 3], [3, 3], [3, 3], [3, 3], [3, 3], [3, 3]], been: [-4, 1, 3], stand: 'rust', doet: 'speel', marge: [10, 8], laars: '#6a3a34', achterhaar: 8, looparm: 'reis', brauw: '#6e4c4c', portretkop: 1, pasmaat: 3,
    pas: st => ({ x: 0, y: st ? -1 : 0 }),
    voet: ({ p, q, zij, rug, u, ux, B, don, st, houding }, x, op, w, voor) => { p.rect(x, 28 - op, w, 1, '#e8d8c0'); if (st || q.kop != null || q.arm === 'reis') return;
      // het been dat op de koffer staat
      const op1 = q.tik ? 1 : 0; if (zij) { if (!voor) return; wis(p); p.rect(ux - 3, 21, 3, 9, don(u.broek, .15)).rect(ux - 3, 28, 3, 1, '#d8c8b4').rect(ux - 3, 29, 5, 3, B.laars); koffer(p, ux + 3, 25, 12); p.rect(ux - 1, 20, 6, 3, u.broek).rect(ux + 3, 20, 3, 3 - op1, u.broek).rect(ux + 3, 23 - op1, 5, 2, '#8a4e40').rect(ux + 3, 22 - op1, 3, 1, '#e8d8c0'); return; }
      const e = rug ? -1 : 1; if (rug ? x < 12 : x > 12) { p.d.forEach((_, i) => { if ((i >> 2) % p.w - p.mx >= x && (i >> 2) % p.w - p.mx < x + w) p.d[i] = 0; }); }
      if (x > 12) { const kx = e > 0 ? ux + 4 : ux - 15; koffer(p, kx, 25); const X = e > 0 ? ux + 1 : ux - 4; p.rect(X, 19, 3, 3, u.broek).rect(e > 0 ? ux + 3 : ux - 6, 20, 3, 3, u.broek).rect(e > 0 ? ux + 4 : ux - 7, 22, 3, 1, '#e8d8c0').rect(e > 0 ? ux + 4 : ux - 8, 23 - op1, 4, 2, '#8a4e40'); } },
    armen: (k, voor) => { const { p, q, zij, rug, ux, a0, w1, arm, houding, st } = k; if (q.kop != null) return 0; const reis = houding === 'reis', uit = reis ? 0 : q.stap || 0;
      if (zij) { if (!voor) return 1; const X = ux + 3; trek(p, X + 4 + Math.min(2, uit), a0, Math.min(2, uit)); arm(ux - 1, a0, ux, a0 + 4, ux + 3, a0 + 4, 0); if (reis) { koffer(p, ux - 6 + st, a0 + 10, 12); arm(ux - 1, a0, ux - 2, a0 + 4, ux - 1 + st, a0 + 8, 0); } return 1; }
      if (rug ? voor : !voor) return 1; const L = ux - w1 - 1, R = ux + w1 - 1, w = 5 + uit * 2;
      trek(p, ux, a0, uit); if (reis) { const e = rug ? -1 : 1, X = e > 0 ? R : L; koffer(p, e > 0 ? ux + 4 : ux - 15, a0 + 10 + (st ? 1 : 0)); arm(X, a0, X + e * 2, a0 + 4, X + e * 3, a0 + 8, 0); const O = e > 0 ? L : R; arm(O, a0, O - e * 2, a0 + 2, O - e, a0 + 5, 0); return 1; }
      arm(L, a0, ux - w - 1, a0 + 2, ux - w - 1, a0 + 3, 0); arm(R, a0, ux + w - 1, a0 + 2, ux + w - 1, a0 + 3, 0); return 1; },
    draagt: ({ p, zij, rug, ux, t0, n, B, u, don }) => { for (let j = 2; j < n; j += 2) { const [a, b] = zij ? B.z[j] : [B.v[j], B.v[j]]; p.rect(ux - a, t0 + j, a + b, 1, '#c8684c'); p.rect(ux + b - 2, t0 + j, 2, 1, '#96443c'); } p.rect(ux - (zij ? 3 : 4), t0 + n - 1, zij ? 6 : 8, 1, '#4a3040'); if (rug) p.rect(ux - 4, t0 + 1, 1, 5, '#6a3a34').rect(ux + 3, t0 + 1, 1, 5, '#6a3a34'); },
    gezicht: ({ p, q, zij, ux, h0, u, lic }) => { const b = u.haar, l = lic(b, .2); if (zij) { p.rect(ux + 5, h0 + 6, 2, 1, u.huid).rect(ux + 2, h0 + 9, 3, 1, b).rect(ux + 3, h0 + 10, 2, 1, b).rect(ux + 1, h0 + 1, 3, 1, b).punt(ux + 3, h0 + 2, b); } else { p.rect(ux - 1, h0 + 9, 2, 2, b).rect(ux - 1, h0 + 9, 1, 1, l); p.rect(ux - 5, h0 + 1, 3, 1, b).rect(ux - 6, h0 + 2, 2, 5, b).rect(ux - 5, h0 + 2, 1, 1, l); } },
    hoofd: ({ p, zij, rug, ux, h0, q, st }) => { const g = '#f0b440', d = '#c07a30', y0 = h0 + 9, w = st ? 1 : 0; if (rug) { p.rect(ux - 5, y0, 10, 2, g).rect(ux - 5, y0 + 1, 10, 1, d); return; } if (zij) { p.rect(ux - 4, y0 + 1, 7, 2, g).rect(ux - 4, y0 + 2, 7, 1, d).rect(ux - 7 - w, y0 + 2 - w, 4, 2, g).rect(ux - 8 - w, y0 + 3, 2, 2, d); return; } p.rect(ux - 5, y0, 3, 2, g).rect(ux + 2, y0, 3, 2, g).rect(ux - 4, y0 + 2, 8, 1, d).rect(ux - 5, y0, 1, 1, '#ffe08a'); },
    na: ({ p, q, zij, rug, ux, h0 }) => { if (q.noot == null) return; for (const [o, s, k] of [[0, 1, 0], [6, -1, 1]]) { const f = (q.noot + o) % 12, a = 255 * Math.min(1, (12 - f) / 5); if (a < 20) continue; noot(p, (zij ? ux + 9 : s > 0 ? ux + 10 : ux - 13) + Math.round(Math.sin(f * .8) * 1.4) + (zij ? s * 3 : 0), h0 + 6 - Math.round(f * 1.1), a, k); } },
    luister: q => { delete q.kijk; q.stap = 0; },
    rust: (q, t) => { const d = t % 14; if (d < 10) { const b = t * 2.4; q.arm = 'speel'; q.stap = [0, 1, 2, 3, 3, 2, 1, 0][(b | 0) % 8]; if (b % 2 < .5) q.tik = 1; q.noot = (t * 4 | 0) % 12; if (golf(d, 3, 7.6)) q.dicht = 1; delete q.adem; q.x = (b / 4 | 0) & 1; if (!q.x) delete q.x; } else { q.stap = 0; if (d < 11.6) q.kijk = 1; else if (d < 13) q.kijk = -1; } } };

  // ---- Nell: stevig, tuinbroek, gele laarzen, aarde op haar knieën. Ze trekt onkruid, gaat staan en veegt haar knieën af
  const gieter = (p, x, y, om) => { const X = (i, b, j, h, k) => p.rect(om ? x + 13 - i - b : x + i, y + j, b, h, k); X(0, 7, 2, 6, '#a0a8c0'); X(0, 7, 2, 1, '#e0e8f0'); X(0, 1, 2, 5, '#c8d0dc'); X(5, 2, 3, 5, '#6a7090'); X(1, 5, 0, 1, '#6a7090'); X(1, 1, 1, 1, '#6a7090'); X(5, 1, 1, 1, '#6a7090'); X(7, 2, 5, 1, '#a0a8c0'); X(8, 2, 4, 1, '#a0a8c0'); X(9, 2, 3, 1, '#a0a8c0'); X(10, 3, 1, 2, '#c8d0dc'); X(12, 1, 2, 1, '#6a7090'); };
  const sprietje = (p, x, y, wortel) => { p.rect(x, y - 3, 2, 4, '#6cb04c').rect(x - 2, y - 3, 2, 2, '#b4e070').rect(x + 2, y - 4, 2, 2, '#b4e070').punt(x, y - 4, '#fff0a0'); if (wortel) p.rect(x - 1, y + 1, 4, 1, '#9a6448').punt(x, y + 2, '#7a4c38'); };
  D.BOUW.nell = { kop: 1, v: [5, 6, 6, 6, 6, 7, 7, 7], z: [[4, 3], [4, 4], [4, 4], [4, 4], [4, 4], [5, 4], [5, 4], [5, 4]], been: [-6, 2, 4], mid: 1, stand: 'gieter', doet: 'knie', marge: [12, 2], laars: '#e0a83c', hoedbeeld: 'nell', hoedy: 1, achterhaar: 8, looparm: 'gieter', pasmaat: 3, portretkop: 1,
    pas: st => ({ x: st, y: st ? -1 : 0 }),
    voet: ({ p, q, zij, rug, u, ux, don }, x, op, w, voor) => { const k = voor ? '#e8b444' : '#b8843c'; p.rect(x, 27 - op, w, 5, k).rect(x, 27 - op, w + (zij ? 0 : 0), 1, voor ? '#ffe08a' : k).rect(x, 28 - op, 1, 3, voor ? '#ffd468' : k).rect(x, 31 - op, w + (zij ? 2 : 0), 1, '#7a4c38'); if (zij) p.rect(x + w, 30 - op, 1, 1, k); if (!rug) p.rect(x + (zij ? 2 : 1), 24 - op, 2, 2, '#6b4636');
      if (q.hurk && voor && (zij || x > 12)) { wis(p); if (zij) p.rect(ux - 5, 28, 9, 3, u.broek).rect(ux + 1, 29, 4, 3, u.broek).rect(ux + 2, 30, 3, 2, '#6b4636').rect(ux - 10, 28, 6, 4, '#e8b444').rect(ux - 10, 28, 1, 4, '#7a4c38').rect(ux - 5, 28, 1, 4, '#ffe08a'); else if (rug) p.rect(ux - 6, 28, 5, 4, '#e8b444').rect(ux + 1, 28, 5, 4, '#e8b444').rect(ux - 6, 31, 5, 1, '#7a4c38').rect(ux + 1, 31, 5, 1, '#7a4c38'); else p.rect(ux - 7, 28, 6, 4, u.broek).rect(ux + 1, 28, 6, 4, don(u.broek, .15)).rect(ux - 6, 30, 4, 2, '#6b4636').rect(ux + 2, 30, 4, 2, '#6b4636'); } },
    armen: (k, voor) => { const { p, q, zij, rug, ux, a0, w1, arm, houding, st, B } = k; if (q.kop != null) return 0; const s = q.stap || 0, L = ux - w1 - 1, R = ux + w1 - 1, grond = 23;
      if (zij) { if (!voor) return 1; if (houding === 'gieter') { arm(ux - 1, a0, ux + st, a0 + 3, ux + 1 + st * 2, a0 + 5, 0); gieter(p, ux - 1 + st * 2, a0 + 6); return 1; }
        gieter(p, ux - 21, 24, 1); if (houding === 'wied') { const y1 = [28, 26, 21, 24][s]; if (s === 0) sprietje(p, ux + 11, 29); if (s === 1) sprietje(p, ux + 11, 28); if (s === 2) sprietje(p, ux + 11, 20, 1); arm(ux - 1, a0, ux + 3, a0 + 3, ux + (s === 3 ? 6 : 9), y1, 0); return 1; }
        if (houding === 'knie') { arm(ux - 1, a0, ux + 2, a0 + 4, ux + (s ? 1 : 3), a0 + (s ? 7 : 5), 0); return 1; } arm(ux - 1, a0, ux - 4, a0 + 3, ux - 1, a0 + 4, 0); return 1; }
      if (rug ? voor : !voor) return 1; const e = rug ? -1 : 1, X = rug ? L : R, O = rug ? R : L;
      if (houding === 'gieter') { arm(X, a0, X + e, a0 + 3, X + e, a0 + 5, 0); gieter(p, rug ? X - 9 : X, a0 + 6 + (st ? 1 : 0), rug); arm(O, a0, O - e, a0 + 3, O - e, a0 + 5 - (st ? 1 : 0), 0); return 1; }
      gieter(p, rug ? ux + 9 : ux - 22, 24, !rug);
      if (houding === 'wied') { const y1 = [29, 27, 22, 25][s]; if (rug) { arm(L, a0, L - 1, a0 + 2, L + 1, a0 + 4, 0); arm(R, a0, R + 1, a0 + 2, R - 1, a0 + 4, 0); return 1; } if (s < 2) sprietje(p, ux + 11, 30 - s); if (s === 2) sprietje(p, ux + 11, 21, 1); arm(R, a0, R + 2, a0 + 2, ux + 9 - (s === 3 ? 2 : 0), y1, 0); arm(L, a0, L - 1, a0 + 3, ux - 5, 28, 0); return 1; }
      if (houding === 'knie') { arm(L, a0, L - 1, a0 + 4, ux - 5 + (s ? 1 : 0), a0 + (s ? 8 : 6), 0); arm(R, a0, R + 1, a0 + 4, ux + 3 - (s ? 0 : 1), a0 + (s ? 6 : 8), 0); return 1; }
      arm(L, a0, L - 3, a0 + 3, L + 1, a0 + 4, 0); arm(R, a0, R + 3, a0 + 3, R - 1, a0 + 4, 0); return 1; },
    draagt: ({ p, zij, rug, ux, t0, u, lic, don }) => { const b = u.broek, l = lic(b, .3), d = don(b, .35), s = u.shirt; if (rug) { for (let i = 0; i < 4; i++) p.rect(ux - 4 + i, t0 + i, 2, 1, b).rect(ux + 2 - i, t0 + i, 2, 1, b); p.rect(ux - 5, t0 + 2, 10, 1, s).rect(ux - 2, t0 + 2, 4, 1, b).rect(ux - 4, t0 + 5, 3, 2, d).rect(ux + 1, t0 + 5, 3, 2, d); return; }
      if (zij) { p.rect(ux - 4, t0 + 2, 5, 2, s).rect(ux - 1, t0, 2, 3, b).rect(ux + 1, t0 + 2, 3, 2, l).punt(ux + 1, t0 + 1, '#f8dc84'); return; }
      p.rect(ux - 6, t0 + 2, 2, 2, lic(s, .2)).rect(ux + 4, t0 + 2, 2, 2, don(s, .2)).rect(ux - 4, t0 + 1, 8, 1, l).rect(ux - 4, t0, 2, 1, b).rect(ux + 2, t0, 2, 1, b).punt(ux - 4, t0 + 1, '#f8dc84'); p.punt(ux + 3, t0 + 1, '#f8dc84'); p.rect(ux - 2, t0 + 3, 4, 2, d).rect(ux - 1, t0 + 2, 1, 1, '#8cc860').punt(ux, t0 + 2, '#58a453'); },
    gezicht: ({ p, q, zij, ux, h0, u, don, meng }) => { const w = meng(K(u.huid), [240, 110, 80], .45), h = u.haar; if (zij) { p.rect(ux + 1, h0 + 6, 2, 1, w).rect(ux + 3, h0 + 8, 2, 1, '#fff4ea').punt(ux + 2, h0 + 7, don(u.huid, .55)); } else { p.rect(ux - 5, h0 + 6, 2, 1, w).rect(ux + 3, h0 + 6, 2, 1, w); if (!q.mood) { const m = don(u.huid, .6); p.rect(ux - 2, h0 + 7, 4, 1, '#fff4ea').punt(ux - 3, h0 + 6, m); p.punt(ux + 2, h0 + 6, m); p.rect(ux - 2, h0 + 8, 4, 1, m); if (q.mond) p.rect(ux - 1, h0 + 8, 2, 1, '#5a2430'); } } },
    hoofd: ({ p, zij, rug, ux, h0, u, lic, don, st }) => { const h = u.haar, l = lic(h, .28), d = don(h, .4), bol = (x, y) => p.rect(x + 1, y, 2, 1, h).rect(x, y + 1, 4, 3, h).rect(x + 1, y + 4, 2, 1, d).punt(x + 1, y + 1, l).punt(x + 3, y + 3, d); // twee bollen krullen onder de rand
      if (zij) bol(ux - 8, h0 + 4); else { bol(ux - 9, h0 + 4); bol(ux + 5, h0 + 4); } },
    na: ({ p, q, zij, ux, r }) => { if (q.stof == null || r === 'boven') return; const f = q.stof; for (let i = 0; i < 6; i++) stip(p, ux + (zij ? 4 : (i & 1 ? 3 : -4)) + Math.round((i - 2.5) * (.5 + f * .35)), 25 + Math.round(f * (.7 + (i % 3) * .5)), i & 1 ? '#c89c74' : '#7a4c38', 255 * (1 - f / 6)); },
    luister: q => { delete q.kijk; },
    rust: (q, t) => { const d = t % 15; if (d < 2.6) { if (golf(d, .8, 2)) q.kijk = 1; } else if (d < 10.4) { const e = (d - 2.6) % 2.6; q.arm = 'wied'; q.hurk = 1; q.y = 5; q.stap = e < 1 ? 0 : e < 1.5 ? 1 : e < 2.1 ? 2 : 3; if (golf(e, .5, 1.5)) q.knik = 1; delete q.adem; } else if (d < 13.4) { const e = (d - 10.4) * 3 % 1; q.arm = 'knie'; q.knik = 1; q.y = 1; q.stap = ((d - 10.4) * 3 | 0) & 1; q.stof = e * 6 | 0; delete q.adem; } else { q.arm = 'heup'; if (d > 14) q.kijk = -1; } } };

  for (const id of Object.keys(UIT)) D.figuur[id] = () => D.mens(D.UIT[id]());
})();
