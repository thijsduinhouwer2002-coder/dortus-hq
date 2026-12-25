// Drie bewoners erbij: Cora (kaasmaakster van de akkers), Hank (beheerder van het pakhuis) en Vera (houdt op de heuvel het weer bij).
// Zelfde opzet als 31-mensen-dotivo.js en 31-mensen-oln.js. Neerzetten: D.BUREN.cora = { x, y, r: 'onder', zegt: [...] }.
// m.bezig op de persoon (of bezig in zijn regel van D.BUREN) kiest wat iemand doet als hij stilstaat.
//   Cora: 'klop' (gewoon), 'wed' of 'stil'. Hank: 'zit' (gewoon), 'til' of 'stil'. Vera: 'vinger' (gewoon), 'schrijf' of 'stil'.
//   Hank heeft zijn kist altijd bij zich: hij zit erop, tilt hem, of loopt ermee op zijn schouder. Er hoeft dus geen kist in het dorp bij.
(() => {
  const K = D.kleur, H = D.hoeden, Z = D.HOEDZIJ, cx = 12, y = 6, golf = (t, a, b) => t > a && t < b;
  const wis = p => p.d.fill(0), zoek = id => D.S?.mensen?.find(m => m.id === id) || D.buren?.lijst?.[id], doet = (m, gewoon) => m?.bezig ?? m?.buur?.bezig ?? gewoon;
  const kijkrond = (q, d) => { if (golf(d, 2, 3.6)) q.kijk = 1; else if (golf(d, 3.6, 5)) q.kijk = -1; };
  const doek = (h, f) => { const p = new D.Doek(24, h); f(p); return p.rand(.3).klaar(); };

  // ---- hoeden. Onderrand op y 12, midden op x 12
  // Cora: witte hoofddoek. Op haar eigen hoofd valt hij wijd uit bij haar kaken, van achteren een punt. Los en op Gloop: strak met een knoop opzij
  const W4 = ['#a99fbc', '#d6cedc', '#f6f0ea', '#ffffff'], bol = (p, rij, r) => rij.forEach((w, j) => { for (let i = -w; i < w; i++) p.set(cx + i, y + 1 + j, W4[j === 0 || i < -w + 3 ? 3 : i > w - 3 ? 1 : 2]); });
  const ZOOM = '#7ca4d8', doekje = r => doek(28, p => { const zet = (i, Y, k) => p.set(cx + i, y + Y, k), rij = (Y, a, b, zoomL, zoomR) => { for (let i = a; i < b; i++) zet(i, Y, W4[Y < 2 || i < a + 3 ? 3 : i > b - 3 ? 1 : 2]); if (zoomL != null) zet(zoomL, Y, ZOOM); if (zoomR != null) zet(zoomR, Y, '#5c80b8'); };
    if (r === 'boven') { [3, 5, 6, 7, 7, 7, 7, 7, 7, 7, 8, 7, 6, 5, 4, 3, 1].forEach((w, j) => rij(j, -w, w, j > 9 ? -w : null, j > 9 ? w - 1 : null)); for (const [a, b, h] of [[-4, 8, 3], [3, 8, 3], [-2, 11, 2], [1, 11, 2]]) p.rect(cx + a, y + b, 1, h, W4[1]); return; }
    if (r === 'rechts') { [[-3, 3], [-5, 5], [-6, 6], [-7, 6], [-7, 6], [-7, 5], [-7, 3], [-7, 1], [-7, 0], [-7, -1], [-8, -1], [-8, -2], [-9, -2], [-10, -3], [-10, -6]].forEach(([a, b], j) => rij(j, a, b, null, j > 3 && j < 13 ? b - 1 : null)); for (const [a, b] of [[-6, 9], [-5, 10], [-4, 7], [-3, 6]]) p.rect(cx + a, y + b, 1, 2, W4[1]); p.rect(cx - 11, y + 11, 3, 1, W4[3]).rect(cx - 12, y + 12, 3, 1, W4[1]); return; }
    // van voren: een boog boven haar gezicht, langs haar wangen omlaag, met een blauw zoompje, en opzij de twee slippen van de knoop
    [3, 5, 6, 7, 7, 7, 7, 7, 7, 7, 7, 8, 8, 7].forEach((w, j) => { const gat = [0, 0, 0, 0, 0, 3, 4, 5, 5, 5, 5, 5, 5, 5][j]; for (let i = -w; i < w; i++) { const m = Math.abs(i + .5); if (m < gat) continue; zet(i, j, gat && m < gat + 1 || j === 4 && m < 3 ? (i < 0 ? ZOOM : '#5c80b8') : W4[j < 2 || i < -w + 3 ? 3 : i > w - 3 ? 1 : 2]); } }); p.rect(cx + 7, y + 11, 3, 2, W4[2]).rect(cx + 9, y + 10, 2, 2, W4[3]).rect(cx + 8, y + 13, 2, 2, W4[1]); });
  Z.cora = { onder: doekje('onder'), boven: doekje('boven'), rechts: doekje('rechts') };
  const strak = r => doek(20, p => { bol(p, [4, 6, 7, 7, 7]); p.rect(cx - 7, y + 5, 14, 1, W4[3]).rect(cx - 7, y + 6, 14, 1, W4[1]); const s = r === 'rechts' ? -1 : 1, X = (a, b) => s > 0 ? cx + a : cx - a - b;
    if (r === 'boven') p.rect(cx - 1, y + 5, 3, 2, W4[1]).rect(cx - 4, y + 7, 3, 3, W4[3]).rect(cx + 1, y + 7, 3, 3, W4[1]); else p.rect(X(6, 2), y + 4, 2, 2, W4[1]).rect(X(8, 3), y + 2, 3, 2, W4[3]).rect(X(8, 2), y + 6, 2, 3, W4[1]); });
  H.kaasdoek = strak('onder'); Z.kaasdoek = { boven: strak('boven'), rechts: strak('rechts') };
  // Hank: rode wollen muts, laag en vierkant, met een dikke omslag en een bolletje
  const wol = doek(16, p => { const R = ['#7c2434', '#b43434', '#d8503c', '#f4866a']; p.rect(cx - 1, y - 4, 3, 1, R[3]).rect(cx - 2, y - 3, 5, 2, R[2]).rect(cx - 2, y - 3, 2, 1, R[3]).rect(cx + 1, y - 2, 2, 1, R[1]).rect(cx - 1, y - 1, 3, 1, R[1]);
    [5, 6, 7].forEach((w, j) => { for (let i = -w; i < w; i++) p.set(cx + i, y + j, R[i < -w + 2 || !j && i < 2 ? 3 : i > w - 4 ? 1 : (i + 20) % 3 ? 2 : 1]); });
    for (let j = 0; j < 4; j++) for (let i = -7; i < 7; i++) p.set(cx + i, y + 3 + j, j === 3 ? R[0] : i > 4 ? (i & 1 ? R[1] : R[0]) : i & 1 ? (j ? R[2] : R[3]) : j ? R[1] : R[2]); });
  H.wol = wol;
  // Vera: gele regenhoed. Hoge bol met naden, een brede rand die afloopt, van achteren langer dan van voren
  const G = ['#a8782c', '#dcae34', '#f8dc4c', '#fff6a4'], regen = r => doek(22, p => { [1, 3, 4, 5, 5, 6, 6].forEach((w, j) => { for (let i = -w; i < w; i++) p.set(cx + i, y - 3 + j, G[j === 0 || i < -w + 2 ? 3 : i > w - 3 ? 1 : 2]); });
    p.rect(cx + (r === 'rechts' ? 1 : 0), y - 2, 1, 5, G[1]).rect(cx - 4, y + 2, 2, 1, G[1]); p.rect(cx - 6, y + 3, 12, 1, G[1]);
    for (let i = -10; i < (r === 'rechts' ? 9 : 10); i++) { const m = Math.abs(i + .5), z = r === 'rechts' ? (i < -8 ? 5 : i < -7 ? 4 : i < -5 ? 2 : i < -3 ? 1 : i > 6 ? -1 : 0) : m > 8.5 ? 4 : m > 7.5 ? 3 : m > 6.5 ? 2 : m > 4.5 ? 1 : 0, l = r === 'rechts' ? i < 3 : i < 2; p.set(cx + i, y + 4 + z, G[l ? 3 : 2]); p.set(cx + i, y + 5 + z, G[l ? 2 : 1]); if (m < 9) p.set(cx + i, y + 6 + z, G[r === 'boven' && m < 6 ? 1 : 0]); }
    if (r === 'boven') for (let i = -7; i < 7; i++) { p.set(cx + i, y + 7 + (Math.abs(i + .5) > 5 ? 1 : 0), G[i < 1 ? 2 : 1]); if (Math.abs(i + .5) < 6) p.set(cx + i, y + 8, G[0]); } });
  H.regen = regen('onder'); Z.regen = { boven: regen('boven'), rechts: regen('rechts') };
  Object.assign(D.OPGLOOP, { kaasdoek: [2, 0], wol: [2, 0], regen: [2, 0] }); for (const id of ['kaasdoek', 'wol', 'regen']) D.leenhoed(id);

  // ---- hoe ze eruitzien. Cora heeft het haar van Ivo, Vera het haar en de huid van Ada
  const UIT = {
    cora: { wie: 'cora', huid: '#f0b48e', haar: '#d8a850', shirt: '#5484bc', broek: '#3e5e96', jurk: 1, hoed: 'kaasdoek' },
    hank: { wie: 'hank', huid: '#d8986e', haar: '#54383a', shirt: '#dcc8a0', broek: '#6a7494', hoed: 'wol' },
    vera: { wie: 'vera', huid: '#f2c6a4', haar: '#7a5a50', shirt: '#f0d048', broek: '#4a5878', hoed: 'regen' } };
  Object.assign(D.UIT, Object.fromEntries(Object.keys(UIT).map(id => [id, () => ({ ...UIT[id] })])));
  Object.assign(D.NAAM2, { cora: 'Kaasmaakster Cora', hank: 'Hank van het pakhuis', vera: 'Vera van het weer' });
  Object.assign(D.NAMEN_EN, { cora: 'Cora', hank: 'Hank', vera: 'Vera' });
  Object.assign(D.TALEN.en.zinnen, { Cora: 'Cora', Hank: 'Hank', Vera: 'Vera', 'Kaasmaakster Cora': 'Cora the cheesemaker', 'Hank van het pakhuis': 'Hank from the warehouse', 'Vera van het weer': 'Vera, who minds the weather' });

  // ---- Cora: breed en stevig, blote onderarmen, klompen. De kaas gaat overal mee naartoe
  const kaas = (p, x, Y) => { [2, 3, 4, 4, 4, 4, 4, 3, 2].forEach((w, j) => { for (let i = -w; i <= w; i++) p.set(x + i, Y - 4 + j, i + j < 2 - 0 && j < 6 || j === 0 ? '#fff0a0' : i + j > 9 || j === 8 ? '#d08c28' : '#f8c83c'); }); p.rect(x - 2, Y - 1, 2, 2, '#d08c28').rect(x + 1, Y + 1, 2, 1, '#d08c28').rect(x + 1, Y - 3, 1, 1, '#d08c28'); };
  D.BOUW.cora = { kop: 1, v: [6, 8, 8, 8, 8, 8, 9, 10, 10, 10], z: [[4, 3], [5, 5], [5, 6], [5, 6], [5, 5], [6, 5], [7, 6], [7, 6], [8, 6], [8, 6]], been: [-6, 2, 4], mid: 5, stand: 'kaas', doet: 'klop', looparm: 'kaas', marge: [8, 2], blote: 1, dik: 3, laars: '#e0ac58', pasmaat: 1, hoedbeeld: 'cora', achterhaar: 7, portretkop: 1,
    pas: st => ({ x: -st, y: 0 }),
    voet: ({ p, zij, rug }, x, op, w, voor) => { const k = voor ? '#e8b45c' : '#b08040', a = zij ? x : x < 12 ? x - 1 : x, b = w + (zij ? 2 : 1); p.rect(a, 29 - op, b, 3, k).rect(a, 29 - op, b, 1, voor ? '#ffe098' : k).rect(a, 31 - op, b, 1, '#8a5a34'); if (zij) p.rect(a + b, 29 - op, 1, 2, k); else if (!rug) p.rect(x + 1, 29 - op, 2, 1, '#8a5a34'); },
    armen: (k, voor) => { const { p, q, zij, rug, ux, a0, h0, w1, arm, houding: hd, huid, don, st } = k; if (q.kop != null) return 0; const s = q.stap || 0, L = ux - w1 - 1, R = ux + w1 - 2, rol = (x, Y) => p.rect(x, Y, 3, 1, '#a8c8e8');
      if (zij) { if (!voor) return 1; const S0 = ux - 2;
        if (hd === 'klop') { kaas(p, ux + 9, a0 + 4); arm(S0, a0, S0 + 1, a0 + 3, ux + 4 + (s ? 1 : 0), a0 + 1 - (s ? 0 : 3), 1); p.rect(ux + 6, a0 + 8, 4, 2, huid); rol(S0 + 1, a0 + 4); return 1; }
        if (hd === 'oor') { kaas(p, ux + 7, h0 + 13); arm(S0, a0, S0 + 1, a0 + 4, ux + 4, h0 + 17, 1); rol(S0 + 1, a0 + 4); return 1; }
        if (hd === 'wed') { kaas(p, ux - 7, a0 + 6); arm(S0, a0, ux + 2, a0 + 2, ux + 9, a0 + 2 - s, 1); rol(ux + 1, a0 + 3); return 1; }
        kaas(p, ux + 3 + st, a0 + 5); arm(S0 - 1, a0 + 5, S0, a0 + 8, ux + 1 + st, a0 + 8, 1); arm(S0, a0, S0 - 1, a0 + 3, S0 - 1, a0 + 3, 0); p.rect(S0 - 1, a0 + 3, 3, 1, don(k.mouw, .1)).rect(S0 - 1, a0 + 4, 3, 1, '#a8c8e8').rect(S0 - 1, a0 + 5, 3, 4, huid); return 1; }
      if (rug) { if (voor) return 1; if (hd === 'oor') { kaas(p, ux - 11, h0 + 6); arm(L, a0, L - 1, a0 + 1, L - 1, a0 - 1, 1); } else if (hd === 'wed') { kaas(p, ux + 10, a0 + 6); arm(R, a0, R + 2, a0 + 3, R + 1, a0 + 6, 1); arm(L, a0, L - 1, a0 + 3, L - 4, a0 + 2, 1); return 1; } else if (hd === 'klop') arm(L, a0, L - 1, a0 + 3, L, a0 + 5, 1); else { kaas(p, ux - 11, a0 + 6); arm(L, a0, L - 2, a0 + 2, L - 2, a0 + 4, 1); } arm(R, a0, R + 1, a0 + 3, R + 1, a0 + 6 - (st ? 1 : 0), 1); rol(R + 1, a0 + 4); return 1; }
      if (!voor) return 1; const heup = () => { arm(L, a0, L - 2, a0 + 3, L + 2, a0 + 6, 1); rol(L - 2, a0 + 4); };
      if (hd === 'klop') { kaas(p, ux, a0 + 5); arm(L, a0, L - 1, a0 + 4, ux - 5, a0 + 8, 1); rol(L - 1, a0 + 5); p.rect(ux - 3, a0 + 9, 3, 1, don(huid, .2)); arm(R, a0, R + 1, a0 + 2, ux + 4, a0 + (s ? 2 : -1), 1); rol(R + 1, a0 + 3); return 1; }
      if (hd === 'oor') { kaas(p, ux + 12, h0 + 6); arm(R, a0, R + 2, a0 + 2, ux + 11, h0 + 10, 1); rol(R + 1, a0 + 1); heup(); return 1; }
      if (hd === 'wed') { kaas(p, ux - 11, a0 + 6); arm(L, a0, L - 2, a0 + 2, L - 2, a0 + 3, 0); p.rect(ux - 12, a0 + 9, 4, 2, huid); arm(R, a0, R + 1, a0 + 3, ux + 12, a0 + 3 - s, 1); rol(R + 1, a0 + 3); p.rect(ux + 14, a0 + 2 - s, 1, 1, huid); return 1; }
      arm(R, a0, R + 3, a0 + 2, R + 3, a0 + 3, 0); kaas(p, ux + 11, a0 + 6); p.rect(ux + 9, a0 + 9, 4, 2, huid).rect(ux + 9, a0 + 10, 4, 1, don(huid, .2)); if (st) { arm(L, a0, L - 1, a0 + 3, L - 1, a0 + 6 - (st > 0 ? 1 : 0), 1); rol(L - 1, a0 + 4); } else heup(); return 1; },
    draagt: ({ p, zij, rug, ux, t0, n, B, u, lic, don }) => { const s = '#fbf0d8', l = '#ffffff', d = '#d4c4bc'; // wit kraagje, korte schort met een blauwe streep
      if (rug) { p.rect(ux - 8, t0 + 5, 16, 1, s).rect(ux - 4, t0 + 5, 3, 3, l).rect(ux + 1, t0 + 5, 3, 3, d).rect(ux - 1, t0 + 5, 2, 2, d).rect(ux - 2, t0 + 8, 1, 2, l).rect(ux + 1, t0 + 8, 1, 2, d); return; }
      for (let j = 5; j < n - 1; j++) { const r = zij ? B.z[j][1] : 6, w = zij ? 5 : 6; for (let i = r - (zij ? w : 12); i < r; i++) p.set(ux + i, t0 + j, j === 5 ? d : i > r - 3 ? d : s); }
      if (zij) p.rect(ux - 6, t0 + 5, 7, 1, s).rect(ux - 8, t0 + 5, 2, 3, d).rect(ux, t0, 4, 1, l).rect(ux + 2, t0 + 1, 2, 1, l); else { p.rect(ux - 4, t0, 8, 1, l).rect(ux - 3, t0 + 1, 2, 1, l).rect(ux + 1, t0 + 1, 2, 1, d); for (const j of [2, 4]) p.rect(ux - 1, t0 + j, 1, 1, '#ffe8a0'); for (const i of [-6, -4, 3, 5]) p.rect(ux + i, t0 + 1, 1, 4, lic(u.shirt, .22)); } },
    gezicht: ({ p, q, zij, ux, h0, u, don, meng, lic }) => { const w = meng(K(u.huid), [236, 84, 72], .5), h = u.haar; if (zij) { p.rect(ux + 1, h0 + 6, 3, 2, w).rect(ux, h0 + 1, 4, 1, h).rect(ux + 2, h0 + 2, 1, 1, h); return; } p.rect(ux - 5, h0 + 6, 2, 2, w).rect(ux + 3, h0 + 6, 2, 2, w).rect(ux - 4, h0 + 1, 8, 1, h).rect(ux - 5, h0 + 2, 3, 1, h).rect(ux - 5, h0 + 2, 1, 1, lic(h, .3)); if (!q.mood) { const m = don(u.huid, .5); p.rect(ux - 1, h0 + 8, 2, 1, m).rect(ux - 2, h0 + 7, 1, 1, m).rect(ux + 1, h0 + 7, 1, 1, m); if (q.mond) p.rect(ux - 1, h0 + 8, 2, 2, '#7a3038'); } },
    na: ({ p, q, zij, rug, ux, a0, houding }) => { if (houding !== 'klop' || !q.stap || rug || q.kop != null) return; for (const [a, b] of zij ? [[12, -3], [14, -1], [14, -2], [11, -2]] : [[-4, -1], [-5, -2], [-6, 1], [-7, 1]]) p.rect(ux + a, a0 + b, 1, 1, '#fffbe6'); },
    luister: q => { delete q.kijk; },
    // zestien tellen: kijkt rond, klopt drie keer, luistert, klopt nog eens, luistert, en is dan tevreden
    rust: (q, t, m) => { const b = doet(m, 'klop'), d = t % 16; if (b === 'stil') return kijkrond(q, t % 11);
      if (b === 'wed') { const e = t % 11; if (golf(e, 4, 9)) { q.arm = 'wed'; q.mood = 'blij'; if (golf(e, 5, 5.3) || golf(e, 5.6, 5.9)) q.stap = 1; } else kijkrond(q, e); return; }
      const klop = a => { q.arm = 'klop'; q.knik = 1; q.stap = golf((d - a) % .8, .4, .62) ? 1 : 0; delete q.adem; }, oor = () => { q.arm = 'oor'; q.dicht = 1; q.x = 1; q.knik = 1; delete q.adem; };
      if (d < 3.4) { if (golf(d, .8, 2)) q.kijk = 1; else if (golf(d, 2, 3)) q.kijk = -1; } else if (d < 5.8) klop(3.4); else if (d < 8.4) oor(); else if (d < 10) klop(8.4); else if (d < 12.4) oor(); else if (d < 14.8) q.mood = 'blij'; } };

  // ---- Hank: groot en vierkant, dikke trui met kabels. Hij kijkt eerst over zijn schouder, en dan pas doet hij iets
  const kist = (p, x, Y, b, h) => { p.rect(x, Y, b, h, '#b8804c').rect(x, Y, b, 1, '#f0c888'); for (let j = 3; j < h; j += 3) p.rect(x, Y + j, b, 1, '#6e4434'); for (let i = 5; i < b - 3; i += 5) p.rect(x + i, Y + 1 + (i % 3 ? 0 : 3), 1, 2, '#94623f'); p.rect(x, Y, 3, h, '#d8a468').rect(x, Y, 3, 1, '#ffe0a4').rect(x + b - 3, Y, 3, h, '#94603c').rect(x + b - 3, Y, 3, 1, '#d8a468').rect(x + 2, Y + 1, 1, h - 1, '#8a5a40').rect(x + b - 3, Y + 1, 1, h - 1, '#6e4434').rect(x, Y + h - 1, b, 1, '#6e4434'); for (const X of [x + 1, x + b - 2]) p.rect(X, Y + 2, 1, 1, '#4c3038').rect(X, Y + h - 3, 1, 1, '#4c3038'); };
  // zijn hoofd gedraaid, e is 1 of -1: de kant waar hij heen kijkt
  const omkijk = ({ p, q, rug, ux, h0, u, don, lic, meng }, e) => { const X = (i, b, j, h, k) => p.rect(e > 0 ? ux + i : ux - i - b, h0 + j, b, h, k), v = u.huid, d = don(v, .2), s = meng(K(v), [84, 60, 72], .34);
    if (rug) { X(2, 4, 2, 7, v); X(1, 1, 4, 4, d); X(6, 1, 5, 2, v); X(5, 1, 8, 1, s); X(3, 3, 7, 2, s); X(4, 1, 4, 2, q.dicht ? d : '#2a2140'); X(3, 3, 3, 1, u.haar); return; }
    X(-6, 12, 2, 8, v); X(-6, 3, 1, 5, u.haar); X(-6, 2, 6, 2, u.haar); X(-4, 2, 4, 3, d); X(-4, 1, 4, 2, lic(v, .2)); X(-3, 9, 7, 3, s); X(-5, 2, 8, 2, s); X(5, 3, 5, 1, lic(v, .25)); X(5, 3, 6, 1, d); X(0, 2, 3, 1, u.haar); X(4, 2, 3, 1, u.haar);
    if (q.dicht) { X(0, 2, 5, 1, don(v, .55)); X(4, 1, 5, 1, don(v, .55)); } else { X(0, 2, 4, 2, '#2a2140'); X(4, 1, 4, 2, '#2a2140'); X(1, 1, 4, 1, '#f4f0ff'); } X(2, 3, 8, 1, don(v, .55)); };
  D.BOUW.hank = { kop: -2, hoedy: 1, v: [7, 9, 9, 9, 9, 9, 9, 9, 9, 8], z: [[4, 4], [5, 5], [6, 6], [6, 6], [6, 6], [6, 6], [6, 6], [6, 6], [6, 6], [5, 5]], been: [-7, 2, 5], stand: 'heup', doet: 'til', looparm: 'schouder', marge: [12, 6], dik: 3, laars: '#46405a', pasmaat: 2, achterhaar: 7, portretkop: 1,
    pas: st => ({ x: 0, y: st ? 1 : 0 }),
    voet: ({ p, q, zij, rug, u }, x, op, w, voor) => { if (q.zit && voor && (zij || x > 12)) { wis(p); return; } const k = voor ? '#46405a' : '#34344c'; p.rect(x, 28 - op, w + (zij ? 1 : 0), 4, k).rect(x, 28 - op, w, 1, voor ? '#8286a8' : k).rect(x, 31 - op, w + (zij ? 2 : 0), 1, '#28243a'); if (zij) p.rect(x + w + 1, 30 - op, 1, 1, k); if (q.kist && rug && x < 12) { kist(p, 12 - 9, 23, 18, 8); p.rect(x, 22, w, 7, u.broek).rect(x, 28, w, 3, k).rect(x, 28, w, 1, '#8286a8').rect(x, 31, w, 1, '#28243a'); } },
    armen: (k, voor) => { const { p, q, zij, rug, ux, a0, t0, h0, w1, arm, houding: hd, mouw, huid, don, st } = k; if (q.kop != null) return 0; const L = ux - w1 - 1, R = ux + w1 - 2, s = q.stap || 0, bf = (x, Y) => p.rect(x, Y, 3, 1, '#b09870');
      if (zij) { const S0 = ux - 2, kx = ux + 6; if (!voor) { return 1; }
        if (q.kist) kist(p, kx, 24, 14, 8); if (hd === 'buk') { arm(S0, a0, ux + 1, a0 + 4, kx, 25, 0); return 1; }
        if (hd === 'buik') { kist(p, ux + 5, a0 + 2, 14, 8); arm(S0, a0, S0 + 1, a0 + 4, ux + 6, a0 + 8, 0); bf(ux + 3, a0 + 7); return 1; }
        if (hd === 'schouder') { arm(S0, a0 + 1, S0 - 5, a0 + 3, ux - 11, a0, 0); return 1; }
        if (hd === 'knie') { arm(S0, a0, S0, a0 + 4, ux + 5, a0 + 7, 0); return 1; } if (hd === 'klopkist') { arm(S0, a0, S0 - 2, a0 + 4, ux - 6, a0 + (s ? 8 : 6), 0); return 1; } arm(S0, a0, S0 - 3, a0 + 4, S0 + 1, a0 + 7, 0); return 1; }
      if (rug ? voor : !voor) return 1; const e = rug ? -1 : 1, X = rug ? L : R, O = rug ? R : L;
      if (hd === 'schouder') { const kx = rug ? ux - 21 : ux + 8; arm(O, a0, O - e, a0 + 4, O - e, a0 + 7 - (st ? 1 : 0), 0); kist(p, kx, t0 - 7, 13, 8); arm(X, a0, X + e * 3, a0 + 2, X + e * 4, a0 - 1, 0); return 1; }
      if (rug) { const uit = hd === 'knie' || hd === 'klopkist' ? 1 : hd === 'heup' ? 2 : 0; arm(L, a0, L - uit, a0 + 4, L + (hd === 'heup' ? 1 : 0), a0 + 7, 0); arm(R, a0, R + uit, a0 + 4, hd === 'klopkist' ? R + 1 : R - (hd === 'heup' ? 1 : 0), a0 + (hd === 'klopkist' && s ? 8 : 7), 0); return 1; }
      if (q.kist) kist(p, ux - 9, 24, 18, 8); if (hd === 'buk') { arm(L, a0, L - 1, a0 + 4, ux - 11, 27, 0); arm(R, a0, R + 1, a0 + 4, ux + 8, 27, 0); return 1; }
      if (hd === 'buik') { kist(p, ux - 9, a0 + 2, 18, 8); arm(L, a0, L - 1, a0 + 4, ux - 10, a0 + 8, 0); arm(R, a0, R + 1, a0 + 4, ux + 7, a0 + 8, 0); return 1; }
      if (hd === 'knie' || hd === 'klopkist') { arm(L, a0, L - 1, a0 + 4, ux - 7, a0 + 8, 0); if (hd === 'knie') arm(R, a0, R + 1, a0 + 4, ux + 4, a0 + 8, 0); else arm(R, a0, R + 2, a0 + 4, ux + 9, a0 + (s ? 9 : 7), 0); return 1; }
      arm(L, a0, L - 2, a0 + 4, L + 2, a0 + 7, 0); arm(R, a0, R + 2, a0 + 4, R - 2, a0 + 7, 0); return 1; },
    draagt: ({ p, q, zij, rug, ux, t0, n, B, u, lic, don, houding }) => { const l = lic(u.shirt, .5), d = don(u.shirt, .3), b = u.broek, lb = B.laars; // kabels, boord en een dikke col
      for (let j = 1; j < n - 2; j++) for (const x of zij ? [-3, 2] : [-6, -1, 4]) { p.rect(ux + x + (j & 1), t0 + j, 1, 1, l).rect(ux + x + 1 - (j & 1), t0 + j, 1, 1, d); } const w = zij ? B.z[n - 1][0] : B.v[n - 1]; for (let i = -w; i < w; i++) p.rect(ux + i, t0 + n - 2, 1, 2, i & 1 ? d : u.shirt); const c = zij ? 5 : 6; for (let i = -c; i < c; i++) p.rect(ux + i, t0, 1, 2, i & 1 ? d : l);
      if (zij && houding === 'schouder') kist(p, ux - 17, t0 - 7, 16, 8);
      if (!q.zit) return; if (rug) { kist(p, ux - 11, 24, 22, 8); return; }
      if (zij) { kist(p, ux - 10, 24, 16, 8); p.rect(ux - 1, 22, 10, 4, b).rect(ux - 1, 22, 9, 1, lic(b, .25)).rect(ux + 5, 26, 4, 3, b).rect(ux + 5, 28, 4, 4, '#46405a').rect(ux + 5, 28, 4, 1, '#8286a8').rect(ux + 9, 30, 2, 2, '#46405a').rect(ux + 5, 31, 6, 1, '#28243a'); return; }
      kist(p, ux - 12, 24, 24, 8); for (const [x, z] of [[-8, 0], [2, 1]]) p.rect(ux + x, 23, 6, 4, z ? don(b, .1) : b).rect(ux + x, 23, 6, 1, lic(b, .22)).rect(ux + x + (z ? 1 : 0), 27, 5, 1, don(b, .25)).rect(ux + x + (z ? 1 : 0), 28, 5, 4, z ? '#3e3e58' : '#46405a').rect(ux + x + (z ? 1 : 0), 28, 5, 1, '#8286a8').rect(ux + x + (z ? 1 : 0), 31, 5, 1, '#28243a'); },
    gezicht: k => { const { p, q, zij, ux, h0, u, don, lic, meng } = k, v = u.huid, s = meng(K(v), [84, 60, 72], .34), d = don(v, .24); if (q.om) return omkijk(k, zij ? -1 : q.om);   // brede kaak met stoppels, grote neus, zware wenkbrauwen
      if (zij) { p.rect(ux - 1, h0 + 7, 7, 3, s).rect(ux - 3, h0 + 8, 2, 2, s).rect(ux + 5, h0 + 5, 3, 2, v).rect(ux + 5, h0 + 6, 2, 1, d).rect(ux - 3, h0 + 4, 2, 3, d).rect(ux - 3, h0 + 4, 1, 2, lic(v, .2)).rect(ux + 1, h0 + 3, 4, 1, u.haar).rect(ux + 3, h0 + 8, 3, 1, don(v, .6)); return; }
      p.rect(ux - 6, h0 + 5, 1, 5, v).rect(ux + 5, h0 + 5, 1, 5, d).rect(ux - 6, h0 + 7, 12, 3, s).rect(ux - 2, h0 + 5, 4, 2, v).rect(ux - 2, h0 + 5, 1, 1, lic(v, .3)).rect(ux - 1, h0 + 6, 3, 1, d); if (!q.mood) p.rect(ux - 5, h0 + 3, 4, 1, u.haar).rect(ux + 1, h0 + 3, 4, 1, u.haar);
      const m = don(v, .62); if (q.mood === 'blij') p.rect(ux - 3, h0 + 7, 1, 1, m).rect(ux + 2, h0 + 7, 1, 1, m).rect(ux - 2, h0 + 8, 4, 1, '#fff4ea'); else if (q.mood) p.rect(ux - 2, h0 + 8, 4, 1, m).rect(ux - 3, h0 + 9, 1, 1, m).rect(ux + 2, h0 + 9, 1, 1, m); else p.rect(ux - 2, h0 + 8, 4, 1, m).rect(ux + 2, h0 + 7, 1, 1, m); if (q.mond) p.rect(ux - 1, h0 + 8, 2, 1, '#4a2030'); },
    hoofd: k => { const { p, q, zij, rug, ux, h0, u, don, lic } = k; if (rug) p.rect(ux - 5, h0 + 6, 10, 3, don(u.huid, .1)); if (rug && q.om) return omkijk(k, q.om); if (!zij) p.rect(ux - 8, h0 + 4, 2, 3, lic(u.huid, .15)).rect(ux + 6, h0 + 4, 2, 3, don(u.huid, .2)); },
    luister: q => { delete q.kijk; const b = doet(zoek('hank'), 'zit'); if (b === 'til') q.kist = 1; else Object.assign(q, { zit: 1, y: 1, arm: 'knie' }); },
    rust: (q, t, m) => { const b = doet(m, 'zit'); if (b === 'til') { const d = t % 17, buik = () => { q.arm = 'buik'; delete q.adem; }, buk = () => { q.kist = 1; q.arm = 'buk'; q.y = 4; q.knik = 1; delete q.adem; };
        if (d < 4.2) { q.kist = 1; if (golf(d, .8, 2.4)) q.om = -1; else if (golf(d, 2.6, 3.8)) q.om = 1; } else if (d < 5.2) buk(); else if (d < 6.4) { buik(); q.dicht = d < 5.9 ? 1 : 0; if (!q.dicht) delete q.dicht; if (d < 5.6) q.y = 2; } else if (d < 11) { q.arm = 'schouder'; if (golf(d, 7.4, 8.8)) q.kijk = -1; else if (golf(d, 9, 10.4)) q.mood = 'blij'; } else if (d < 12) buik(); else if (d < 13) buk(); else { q.kist = 1; if (golf(d, 13.4, 14.6)) q.mood = 'blij'; } return; }
      const d = t % 15; q.zit = 1; q.y = 1; q.arm = 'knie'; if (b === 'stil') return kijkrond(q, d); if (golf(d, 2, 4.4)) q.om = -1; else if (golf(d, 4.8, 6)) q.om = 1; else if (golf(d, 7, 10)) { q.arm = 'klopkist'; q.stap = golf((d - 7) % 1, .5, .75) ? 1 : 0; delete q.adem; } else if (golf(d, 10.4, 12)) q.mood = 'blij'; } };

  // ---- Vera: smal, lange regenjas, blauwe laarzen. Haar haar in een lage knot met een potlood erdoor, net als Ada
  const boekje = (p, x, Y, b = 5) => p.rect(x, Y, b, 6, '#b8503c').rect(x, Y, 1, 6, '#e08058').rect(x + 1, Y - 1, b - 1, 1, '#fffaf0').rect(x + b - 1, Y, 1, 5, '#e4d8d4').rect(x + 2, Y + 2, b - 3, 1, '#ffe49a');
  const potlood = (p, x, Y) => p.rect(x, Y + 1, 1, 1, '#4a3040').rect(x + 1, Y, 1, 1, '#d8602c').rect(x + 2, Y - 1, 1, 1, '#d8602c').rect(x + 3, Y - 2, 1, 1, '#a83c50');
  D.BOUW.vera = { kop: 0, v: [3, 5, 5, 5, 5, 5, 5, 6, 6, 6, 7, 7], z: [[3, 2], [3, 3], [4, 3], [4, 3], [4, 3], [4, 3], [4, 4], [5, 4], [5, 4], [5, 4], [6, 5], [6, 5]], been: [-4, 1, 3], stand: 'boek', doet: 'vinger', looparm: 'boek', marge: [6, 10], laars: '#3c6c94', brauw: '#a07c6a', pasmaat: 2, achterhaar: 7, wapper: 1, portretkop: 1,
    pas: st => ({ x: 0, y: st ? -1 : 0 }),
    voet: ({ p, zij }, x, op, w, voor) => { const k = voor ? '#4478a4' : '#2f5478'; p.rect(x, 27 - op, w, 5, k).rect(x, 27 - op, 1, 4, voor ? '#88b8d8' : k).rect(x, 31 - op, w + (zij ? 1 : 0), 1, '#243450'); if (zij) p.rect(x + w, 30 - op, 1, 1, k); },
    armen: (k, voor) => { const { p, q, zij, rug, ux, a0, h0, w1, arm, houding: hd, huid, don, st } = k; if (q.kop != null) return 0; const s = q.stap || 0, L = ux - w1 - 1, R = ux + w1 - 1, op = x => p.rect(x, h0 - 6, 2, 3, huid).rect(x, h0 - 9, 1, 3, huid);   // haar vinger steekt boven de rand van haar hoed uit
      if (zij) { if (!voor) return 1; const S0 = ux - 1;
        if (hd === 'vinger') { const x = ux + 11; arm(S0, a0, ux + 5, a0 + 1, x, h0 - 3, 0); op(x); return 1; } if (hd === 'lik') { arm(S0, a0, ux + 2, a0 + 3, ux + 6, h0 + 9, 0); p.rect(ux + 6, h0 + 8, 1, 1, huid); return 1; }
        if (hd === 'schrijf') { boekje(p, ux + 6, a0 + 1, 3); p.rect(ux + 5, a0 + 5, 2, 2, huid); arm(S0, a0, S0, a0 + 4, ux + 4 + (s & 1), a0 + 2 + (s >> 1), 0); potlood(p, ux + 5 + (s & 1), a0 + 1 + (s >> 1)); return 1; }
        arm(S0, a0, S0, a0 + 3, ux + 2 + st, a0 + 5, 0); boekje(p, ux + 3 + st, a0 + 2, 4); p.rect(ux + 2 + st, a0 + 5, 3, 2, huid); return 1; }
      if (rug) { if (voor) return 1; arm(R, a0, R + 1, a0 + 3, R, a0 + 5, 0); if (hd === 'vinger') { arm(L, a0, L - 3, a0 + 1, ux - 13, h0 - 3, 0); op(ux - 13); } else arm(L, a0, L - 1, a0 + 3, L, a0 + 5 - (st ? 1 : 0), 0); return 1; }
      if (!voor) return 1; const vast = () => { arm(L, a0, L - 1, a0 + 4, ux - 5, a0 + 5, 0); boekje(p, ux - 5, a0 + 2); p.rect(ux - 5, a0 + 6, 3, 2, huid); };
      if (hd === 'schrijf') { arm(L, a0, L - 1, a0 + 4, ux - 4, a0 + 6, 0); p.rect(ux - 4, a0 + 2, 8, 3, '#fffaf0').rect(ux + 3, a0 + 2, 1, 3, '#e4d8d4').rect(ux - 3, a0 + 3, 1 + s, 1, '#8a90b0').rect(ux - 4, a0 + 5, 8, 2, '#b8503c').rect(ux - 4, a0 + 5, 8, 1, '#e08058').rect(ux - 5, a0 + 5, 2, 2, huid); arm(R, a0, R + 1, a0 + 4, ux + 2 + (s & 1), a0 + 2 + (s >> 1), 0); potlood(p, ux + (s & 1), a0 + 2 + (s >> 1)); return 1; }
      vast(); if (hd === 'vinger') { arm(R, a0, R + 3, a0 + 1, ux + 11, h0 - 3, 0); op(ux + 11); } else if (hd === 'lik') { arm(R, a0, R + 1, a0 + 2, ux + 1, h0 + 10, 0); p.rect(ux, h0 + 8, 1, 2, huid); } else arm(R, a0, R + 1, a0 + 3, R + (st ? 1 : 0), a0 + 5 - (st < 0 ? 1 : 0), 0); return 1; },
    draagt: ({ p, zij, rug, ux, t0, n, u, lic, don }) => { const l = lic(u.shirt, .5), d = don(u.shirt, .32); if (rug) { p.rect(ux - 4, t0, 8, 1, l).rect(ux - 5, t0 + 3, 10, 1, d).rect(ux, t0 + 7, 1, n - 8, d); return; }   // cape over haar schouders, drukknopen, zakken
      if (zij) { p.rect(ux - 3, t0, 5, 1, l).rect(ux - 4, t0 + 3, 7, 1, d).rect(ux + 2, t0 + 5, 1, 1, '#fffaf0').rect(ux + 2, t0 + 8, 1, 1, '#fffaf0').rect(ux - 2, t0 + 8, 3, 1, d); return; }
      p.rect(ux - 4, t0, 3, 2, l).rect(ux + 1, t0, 3, 2, l).rect(ux - 1, t0, 2, 2, '#5c7ca8').rect(ux, t0 + 2, 1, n - 3, d); for (const j of [3, 6, 9]) p.rect(ux - 1, t0 + j, 1, 1, '#fffaf0'); p.rect(ux - 5, t0 + 8, 3, 1, d).rect(ux + 3, t0 + 8, 2, 1, d); },
    gezicht: ({ p, zij, ux, h0, u, don, meng }) => { const n = meng(K(u.huid), [226, 100, 88], .38); if (zij) p.rect(ux + 5, h0 + 6, 2, 1, n); else p.rect(ux - 1, h0 + 6, 2, 1, n); },
    hoofd: ({ p, q, zij, rug, ux, h0, u, lic, don, houding }) => { const h = u.haar, l = lic(h, .28), d = don(h, .35), los = houding !== 'schrijf' || q.kop != null, knot = (x, Y) => p.rect(x + 1, Y, 3, 1, h).rect(x, Y + 1, 5, 3, h).rect(x + 1, Y + 4, 3, 1, d).rect(x + 1, Y + 1, 2, 1, l).rect(x + 3, Y + 2, 2, 2, d), pen = (x, Y, e) => { if (los) [[0, 0], [1, 1], [5, 3], [6, 4]].forEach(([a, b], i) => p.rect(x + e * a, Y + b, 1, 1, i ? i > 2 ? '#4a3040' : '#f49a3c' : '#e87a8a')); };
      if (rug) { knot(ux - 3, h0 + 6); pen(ux - 4, h0 + 6, 1); } else if (zij) { knot(ux - 10, h0 + 5); pen(ux - 5, h0 + 5, -1); p.rect(ux - 2, h0 + 5, 1, 3, d); } else { p.rect(ux - 7, h0 + 3, 2, 5, h).rect(ux - 7, h0 + 3, 1, 3, l).rect(ux - 6, h0 + 8, 1, 1, d).rect(ux + 5, h0 + 3, 2, 5, d).rect(ux + 5, h0 + 8, 1, 1, d); } },
    luister: q => { delete q.kijk; },
    // zestien tellen: kijkt rond, likt aan haar vinger, steekt hem op en wacht, knikt, en schrijft het op
    rust: (q, t, m) => { const b = doet(m, 'vinger'), d = t % 16, schrijf = () => { q.arm = 'schrijf'; q.knik = 1; q.stap = [0, 1, 2, 3, 0, 1, 0, 0][(t * 4 | 0) % 8]; delete q.adem; }; if (b === 'stil') return kijkrond(q, t % 11);
      if (b === 'schrijf') { const e = t % 10; if (e < 6.6) schrijf(); else if (golf(e, 7, 8.2)) q.kijk = 1; else if (golf(e, 8.2, 9.4)) q.kijk = -1; return; }
      if (d < 2.4) { if (golf(d, .6, 1.8)) q.kijk = -1; } else if (d < 3.4) { q.arm = 'lik'; delete q.adem; } else if (d < 8.8) { q.arm = 'vinger'; delete q.adem; if (golf(d, 4.2, 5.8)) q.kijk = 1; else if (golf(d, 6.4, 8)) q.dicht = 1; } else if (d < 9.4) q.knik = 1; else if (d < 14.4) schrijf(); else if (d > 14.8) q.kijk = 1; } };

  for (const id of Object.keys(UIT)) { D.figuur[id] = () => D.mens(D.UIT[id]()); (D.HUID ||= {})[id] = UIT[id].huid; }
})();
