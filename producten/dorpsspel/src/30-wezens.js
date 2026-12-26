// Gloop, de bewoners en de dieren. Vier kijkrichtingen: onder, boven, rechts (links is gespiegeld).
// Het spel vraagt per persoon om beeld[richting][stap]. Welk plaatje dat wordt (lopen, ademen, knipperen, iets kleins doen) kiezen we hier.
// D.tekent staat aan zolang het dorp getekend wordt (zie 45-film.js). Staat het uit, dan gaat het om een portret of een pictogram.
D.keus = (o, r, f) => Object.defineProperty(o, r, { get: f, enumerable: true, configurable: true });

// Een regel in een gesprek mag als vierde veld een stemming hebben ('blij' of 'bezorgd'). Wie nu aan het woord is, laat dat zien.
D.stemming = id => { const p = D.praatNu?.(), q = p?.regels[p.i]; return q?.[0] === id && D.STEMMING.includes(q[3]) ? q[3] : null; };
D.STEMMING = ['blij', 'bezorgd'];

D.gloop = (() => {
  const K = D.kleur, t = ['#7a1f6e', '#ad2f86', '#e0509c', '#ff80b4', '#ffbcd0'].map(K), C = {}, N = 18;
  // f is de golf door zijn lijf (0 tot 6, ook tussenstappen), loop: hij schuift, oog: 0 gewoon, 1 dicht, 2 naar links, 3 naar rechts, 4 half dicht, 5 blij, 6 bezorgd
  const maak = (r, f, loop, oog) => { const p = new D.Doek(38, 34), s = Math.sin(f / 6 * Math.PI * 2), c = Math.cos(f / 6 * Math.PI * 2), hh = 16 - s * 1.8, bw = 9 + s, cx = 18, bot = 31, zij = r === 'rechts';
    const scheef = y => { const u = y / hh; return zij ? loop ? (1 - u) * (2.2 + c * 1.2) - (u > .75 ? 1 : 0) : (1 - u) * 1.2 : loop ? Math.sin(f / 6 * Math.PI * 2 + 1) * (1 - u) * 1.4 : 0; };
    for (let y = 0; y <= hh; y++) { const u = y / hh, b = u < .55 ? Math.sqrt(1 - (1 - u / .55) ** 2) * bw * .88 : bw * (.88 + (u - .55) * .3), o = scheef(y), L = Math.round(b) + (zij && loop && u > .8 ? Math.round((u - .8) * 7) : 0), RR = Math.round(b);
      for (let x = -L; x <= RR; x++) { const a = x / bw, li = .82 - u * .55 - a * .38 + (r === 'boven' ? -.04 : 0); let k = li > .92 ? 4 : li > .66 ? 3 : li > .38 ? 2 : li > .14 ? 1 : 0; if (u > .93) k = Math.max(0, k - 1); p.set(cx + Math.round(x + o), bot - hh + y, t[k]); } }
    // de rand onderaan druipt en trekt mee
    [-8, -4, 1, 5].forEach((x, i) => p.rect(cx + x - (zij && loop ? 1 : 0), bot, 2 + (i & 1), 1 + ((f + i * 2) % 6 < 2 ? 1 : 0), t[1]));
    const top = Math.round(bot - hh), ox = Math.round(scheef(4)); p.rect(cx - 5 + ox, top + 2, 3, 1, '#fff0f4').rect(cx - 6 + ox, top + 3, 1, 2, '#fff0f4');
    // belletjes die langzaam opstijgen
    const bel = (x, i) => { const y = bot - 3 - (f + i * 3) % 6 * 1.2 | 0; p.set(cx + x, y, t[4]); p.set(cx + x, y + 1, t[3]); }; if (r !== 'rechts') bel(6, 0); bel(-6, 1); if (r === 'boven') { bel(-2, 2); bel(3, 1); }
    const dx = oog === 2 ? -1 : oog === 3 ? 1 : 0, kijker = (x, d) => { if (oog === 1) { p.rect(x, top + 5, 5, 4, t[2]).rect(x, top + 8, 5, 1, t[0]); return; } p.rect(x, top + 5, 5, 5, '#fffdf0').rect(x + 1, top + 4, 3, 7, '#fffdf0').rect(x + 1 + d + dx, top + 6, 3, 3, '#1c2440').set(x + 1 + d + dx, top + 6, '#ffffff'); if (oog === 4) p.rect(x, top + 4, 5, 3, t[2]).rect(x, top + 7, 5, 1, t[1]);
      if (oog === 5) p.rect(x, top + 9, 5, 2, t[2]).rect(x + 1, top + 9, 3, 1, t[1]); if (oog === 6) { const b = x < cx + ox ? 0 : 1; p.rect(x, top + 4, 5, 1, t[2]).rect(x + b * 3, top + 5, 2, 1, t[2]).rect(x + (b ? 4 : 0), top + 6, 1, 1, t[2]).rect(x + 1, top + 6, 3, 2, '#fffdf0').rect(x + 1 + b, top + 8, 2, 2, '#1c2440').set(x + 1 + b, top + 8, '#ffffff'); if (b) p.rect(x, top + 2, 2, 1, t[0]).rect(x + 2, top + 3, 2, 1, t[0]); else p.rect(x + 3, top + 2, 2, 1, t[0]).rect(x + 1, top + 3, 2, 1, t[0]); } };
    if (r === 'onder') { kijker(cx - 6 + ox, 1); kijker(cx + 1 + ox, 0); if (oog === 5) p.rect(cx - 3 + ox, top + 11, 1, 1, '#5a1454').rect(cx + 2 + ox, top + 11, 1, 1, '#5a1454').rect(cx - 3 + ox, top + 12, 6, 1, '#5a1454').rect(cx - 2 + ox, top + 13, 4, 1, '#5a1454').rect(cx - 1 + ox, top + 13, 1, 1, '#ffffff'); else if (oog === 6) p.rect(cx - 1 + ox, top + 12, 2, 1, '#5a1454').rect(cx - 2 + ox, top + 13, 1, 1, '#5a1454').set(cx + 1 + ox, top + 13, '#5a1454'); else p.rect(cx - 2 + ox, top + 12, 4, 1, '#5a1454').set(cx - 1 + ox, top + 13, '#ffffff'); }
    if (zij) { const q = Math.round(scheef(8)); kijker(cx - 3 + q, 1); kijker(cx + 3 + q, 1); p.rect(cx + 2 + q, top + 12, 3, 1, '#5a1454'); }
    return p.rand(.3).klaar(); };
  for (const r of ['onder', 'boven', 'rechts']) { const rij = (l, o) => { const a = []; for (let i = 0; i < N; i++) { let c; Object.defineProperty(a, i, { get: () => c ||= maak(r, i * 6 / N, l, o), enumerable: true }); } return a; }, loop = rij(1, 0), stil = [0, 1, 2, 3, 4, 5, 6].map(o => rij(0, o));
    D.keus(C, r, () => { const S = D.S; if (!D.tekent || !S) return stil[0]; if (S.ik.oog != null) return stil[S.ik.oog]; if (S.ik.loopt) return loop; const q = S.t % 7.3, sf = D.stemming('gloop'); if (sf && q > .14) return stil[sf === 'blij' ? 5 : 6]; return q < .14 || (q > 3.9 && q < 4.04) || (q > 4.2 && q < 4.34) ? stil[1] : S.fase !== 'film' && !D.praatNu?.() && q > 5 && q < 6.6 ? stil[q < 5.8 ? 2 : 3] : stil[0]; }); }
  const gz = {}; C.gezicht = (o, f) => { const i = Math.floor((f || 0) * N / 6) % N; return gz[o + ',' + i] ||= maak('onder', i * 6 / N, 0, o); };   // voor portretten, zie D.portret
  // waar zijn kruin zit bij golf f: [hoeveel opzij, welke rij]. Precies wat maak ook doet, zodat een hoed nooit los komt.
  C.kruin = (r, f, loop) => { const i = Math.floor((f || 0) * N / 6) % N, w = i / N * Math.PI * 2, s = Math.sin(w), hh = 16 - s * 1.8, u = 3 / hh, o = r === 'rechts' ? loop ? (1 - u) * (2.2 + Math.cos(w) * 1.2) : (1 - u) * 1.2 : loop ? Math.sin(w + 1) * (1 - u) * 1.4 : 0; return [Math.round(o), Math.round(31 - hh)]; };
  // het plaatje bij golf f
  C.nu = (r, f) => C[r][Math.floor((f || 0) * N / 6) % N];
  return C;
})();

// Bouw per persoon. kop: hoeveel pixels het hoofd lager zit. v: halve breedte van romp en rok, rij voor rij. z: van opzij, [rug, buik].
D.BOUW = {
  bol: { kop: 1, v: [5, 6, 7, 8, 8, 8, 8, 8, 7, 6], z: [[4, 3], [4, 4], [4, 5], [4, 6], [4, 7], [4, 7], [4, 7], [4, 6], [4, 5], [3, 4]], been: [-5, 2, 3], stand: 'los', doet: 'buik' },
  prul: { kop: -2, v: [4, 5, 5, 5, 4, 4, 5, 5, 5, 6, 6, 6], z: [[3, 3], [3, 4], [3, 4], [3, 4], [3, 3], [3, 3], [3, 3], [4, 3], [4, 2], [5, 2], [5, 2], [5, 1]], been: [-3, 1, 2], stand: 'rug', doet: 'ketting' },
  truus: { kop: 0, v: [5, 8, 8, 7, 6, 6, 6, 6, 6, 6, 5], z: [[4, 3], [5, 5], [5, 5], [4, 5], [4, 4], [4, 4], [4, 4], [4, 4], [3, 4], [3, 4], [3, 4]], been: [-6, 2, 4], stand: 'over', doet: 'nek' },
  kaat: { kop: 1, v: [4, 5, 5, 4, 5, 6, 6, 7, 7, 8, 8, 8], z: [[3, 3], [3, 4], [3, 4], [3, 3], [4, 3], [4, 4], [5, 4], [5, 5], [6, 5], [6, 5], [6, 6], [6, 6]], been: [-4, 1, 3], stand: 'los', doet: 'hoed' },
  mina: { kop: 7, v: [3, 4, 4, 5, 6], z: [[2, 2], [3, 3], [3, 3], [4, 3], [4, 4]], been: [-3, 1, 2], stand: 'los', doet: 'hurk' },
  sjaan: { kop: 0, v: [4, 6, 6, 5, 4, 4, 6, 7, 7, 7, 7, 7, 6], z: [[3, 3], [3, 5], [3, 5], [3, 4], [3, 3], [4, 3], [5, 3], [5, 4], [5, 4], [5, 4], [5, 4], [5, 4], [4, 4]], been: [-4, 1, 3], stand: 'heup', doet: 'doek' },
  schim: { kop: 0, v: [5, 7, 7, 7, 7, 7, 7, 7, 7, 8, 8, 8, 8], z: [[4, 3], [5, 4], [5, 4], [5, 4], [5, 4], [5, 4], [5, 4], [5, 4], [5, 4], [6, 4], [6, 4], [6, 4], [6, 4]], been: [-5, 1, 4], stand: 'geen', doet: 'geen' },
  teun: { kop: -1, v: [4, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5], z: [[3, 3], [4, 4], [4, 4], [4, 4], [4, 4], [4, 4], [4, 4], [4, 4], [4, 3], [4, 3], [4, 3], [4, 3]], been: [-5, 1, 3], stand: 'los', doet: 'nek' } };
// Joop, Fenna, Wim, Ada en Riek staan in 31-mensen-2.js. Zij geven u.wie mee en hangen hun eigen tekenwerk aan hun bouw:
// voet, armen, draagt, oog, gezicht, hoofd en na (na de donkere rand, voor rook en stof), plus pas (lopen) en rust (stilstaan).
// Molenaar Teun. Hij slaapt staand, tenzij je hem wakker zet: m.wakker = true. Hij leunt in beeld naar links, tegen de achterkant van de kar (D.T.kar): zijn x is kar.x + 86, zijn y is kar.y + 48.
D.TEUN = { wie: 'teun', huid: '#e8b896', haar: '#b9a48c', shirt: '#8a9cb4', broek: '#6b5a5c', schort: '#efe6d6', hoed: 'pet' };

// Doek met ruimte eromheen, voor wie iets vasthoudt dat boven of naast hem uitsteekt. De voeten staan op dezelfde plek.
D.Ruimdoek = class extends D.Doek { constructor(w, h, mx, my) { super(w + mx * 2, h + my); this.mx = mx; this.my = my; } set(x, y, c, a) { super.set((x | 0) + this.mx, (y | 0) + this.my, c, a); } };

D.mens = u => {
  const K = D.kleur, meng = (k, m, a) => D.mix(typeof k === 'string' ? K(k) : k, m, a), don = (k, a = .3) => meng(k, [40, 24, 80], a), lic = (k, a = .3) => meng(k, [255, 246, 214], a);
  const wie = u.wie && D.BOUW[u.wie] ? u.wie : { bakker: 'bol', hoog: 'prul', doek: 'truus', stro: 'kaat', strik: 'mina', pet: 'teun' }[u.hoed] || (u.schort ? 'sjaan' : 'schim'), B = D.BOUW[wie], OOG = '#2a2140', cx = 12, C = {};
  // q: st pas (-1, 0, 1), x en y verschuiving van romp en hoofd, arm houding, adem, dicht (ogen), kijk (-1, 0, 1), lamp, kop (portret), mood (blij of bezorgd), mond (open)
  const maak = (r, q) => { const p = B.marge && q.kop == null ? new D.Ruimdoek(24, 34, ...B.marge) : new D.Doek(24, 34), zij = r === 'rechts', rug = r === 'boven', st = q.st || 0, kop = q.kop ?? B.kop, uy = q.y || 0, knik = (q.knik || 0) + (B.knik || 0), h0 = 6 + kop + uy + knik, t0 = h0 + 10 - knik, n = B.v.length, zoom = t0 + n; let ux = cx + (q.x || 0); const alles = { p, r, zij, rug, q, u, B, st, cx, ux, h0, t0, n, zoom, don, lic, meng };
    // benen lopen door tot onder de rok of jas
    const laars = B.laars || (wie === 'schim' ? '#6a4632' : wie === 'truus' ? '#3a2a38' : '#4a3040'), been = (x, op, w, voor) => { p.rect(x, zoom - 2, w, Math.max(1, 32 - zoom - op), voor ? u.broek : don(u.broek, .25)).rect(x, 30 - op - (wie === 'truus' || wie === 'schim' ? 1 : 0), w + (zij ? 1 : 0), wie === 'truus' || wie === 'schim' ? 3 : 2, voor ? laars : don(laars, .2)); B.voet?.(alles, x, op, w, voor); };
    const [bl, br, bw] = B.been; if (zij) { const g = q.kort ? 1 : B.pasmaat || (wie === 'prul' || wie === 'sjaan' ? 2 : 3); been(cx - 2 - st * g, st > 0 ? 1 : 0, bw, 0); been(cx - 1 + st * g, st < 0 ? 1 : 0, bw, 1); } else { been(cx + bl, st > 0 ? 2 : 0, bw, 1); been(cx + br, st < 0 ? 2 : 0, bw, 1); }
    // armen: van schouder naar hand, twee pixels dik
    const huid = u.huid, mouw = wie === 'truus' ? lic(u.shirt, .05) : don(u.shirt, .14), arm = (x0, y0, x1, y1, x2, y2, half) => { const lijn = (a, b, c, d, k) => { const m = Math.max(Math.abs(c - a), Math.abs(d - b), 1); for (let i = 0; i <= m; i++) p.rect(Math.round(a + (c - a) * i / m), Math.round(b + (d - b) * i / m), B.dik || 2, 2, k); }; lijn(x0, y0, x1, y1, mouw); lijn(x1, y1, x2, y2, half ? huid : mouw); p.rect(x2, y2, B.dik || 2, 2, u.hand || huid); };
    const a0 = t0 + 1 + (q.adem ? 1 : 0), w1 = B.v[1], kort = wie === 'mina', blote = wie === 'truus' || wie === 'kaat' || B.blote, al = kort ? 3 : 6, houding = q.arm || (st ? wie === 'prul' ? 'rug' : 'los' : B.stand);
    Object.assign(alles, { arm, mouw, huid, a0, w1, houding });
    const armen = voor => { if (B.stand === 'geen' || B.armen?.(alles, voor)) return; if (zij) { if (!voor) return; const z = st * (wie === 'kaat' || wie === 'truus' ? 4 : 3), sx = ux - 1;
        if (q.lamp) { arm(sx, a0, sx + 2, a0 + 3, sx + 6, a0 + 3); return; }
        if (houding === 'rug') return arm(sx - 1, a0, sx - 3, a0 + 3, sx - 3, a0 + 5); if (houding === 'hoed') return arm(sx, a0, sx + 4, a0 - 1, sx + 5, h0 + 1, 1); if (houding === 'nek') return arm(sx, a0, sx + 1, a0 - 3, sx - 3, h0 + 7, 1); if (houding === 'heup') return arm(sx, a0, sx - 3, a0 + 3, sx, a0 + 5, 0); if (houding === 'over' || houding === 'buik' || houding === 'ketting' || houding === 'doek') return arm(sx, a0, sx, a0 + 3, sx + 4, a0 + 3 + (houding === 'buik' ? 2 : 0), blote);
        return arm(sx, a0, sx + Math.sign(z), a0 + (al >> 1), sx + z, a0 + al - (z ? 1 : 0), blote); }
      const L = ux - w1 - 1, Rr = ux + w1 - 1, y = a0;
      if (houding === 'rug') { if (rug) { arm(L, y, L, y + 4, ux - 2, y + 7); arm(Rr, y, Rr, y + 4, ux, y + 7); } else { p.rect(L, y, 2, 5, mouw).rect(Rr, y, 2, 5, don(mouw, .15)); } if (q.lamp && !rug) arm(Rr, y, Rr + 1, y + 3, Rr + 1, y + 5); return; }
      if (rug || houding === 'los' || houding === 'hurk') { const uit = wie === 'bol' ? 1 : 0; arm(L, y, L - uit, y + (al >> 1), L - uit, y + al - (st > 0 ? 2 : 0), blote); arm(Rr, y, Rr + uit, y + (al >> 1), Rr + uit, y + al - (st < 0 ? 2 : 0), blote); return; }
      if (houding === 'heup') { arm(L, y, L - 2, y + 3, L + 2, y + 5, 0); arm(Rr, y, Rr + 2, y + 3, Rr - 2, y + 5, 0); return; }
      if (houding === 'over') { p.rect(L, y, 2, 4, mouw).rect(Rr, y, 2, 4, don(mouw, .15)).rect(L + 1, y + 3, w1 * 2 - 1, 2, huid).rect(L + 2, y + 5, w1 * 2 - 3, 1, don(huid, .3)).rect(ux - 1, y + 3, 1, 2, don(huid, .3)); return; }
      if (houding === 'buik') { arm(L, y, L - 1, y + 4, ux - 4, y + 5); arm(Rr, y, Rr + 1, y + 4, ux + 2, y + 5); return; }
      arm(L, y, L, y + 3, L, y + al, blote);
      if (houding === 'ketting' || houding === 'doek') arm(Rr, y, Rr, y + 3, ux + 1, y + 2 + (houding === 'doek' ? q.stap || 0 : 0)); if (houding === 'hoed') arm(Rr, y, Rr + 1, y - 2, ux + 6, h0 + 1, 1); if (houding === 'nek') arm(Rr, y, Rr + 1, y - 3, ux + 5, h0 + 8, 1); };
    if (rug && houding !== 'rug' || !zij && wie === 'bol') armen(0);
    // romp en rok
    const rok = u.jurk || wie === 'sjaan', mid = B.mid ?? (wie === 'mina' ? 2 : 5); for (let j = 0; j < n; j++) { const [a, b] = zij ? B.z[j] : [B.v[j], B.v[j]], sw = j > n * .6 && (rok || wie === 'schim' || wie === 'prul' || B.wapper) ? st : 0; if (q.adem && j === 0) p.rect(ux - 2, t0, 4, 1, don(huid, .3)); for (let i = -a; i < b; i++) { let k = u.shirt; if ((wie === 'sjaan' || B.mid) && j > mid) k = u.broek; k = i < -a + 2 ? lic(k, .24) : i > b - 3 ? don(k) : k; if (rok && j > mid && (i + 20) % 4 === 0) k = don(k, .2); if (j === n - 1) k = don(k, .25); if (q.adem && j === 0 && Math.abs(i) > 2) continue; p.set(ux + i + (j === n - 1 ? sw : sw && j > n * .8 ? sw : 0), t0 + j, k); } }
    // wat iemand draagt
    if (wie === 'prul') { if (!rug) { p.rect(zij ? ux + 2 : ux - 1, t0, 2, 6, '#e8dcc8'); if (!zij) p.rect(ux - 1, t0 + 7, 1, 5, don(u.shirt, .5)); [[-3, 1], [-3, 2], [-2, 3], [-1, 4], [0, 4], [1, 3], [2, 2], [2, 1]].forEach(([a, b]) => p.set(ux + a + (zij ? 1 : 0), t0 + b + 1, '#f0b840')); p.rect(ux - 1 + (zij ? 2 : 0), t0 + 6, 2, 2, '#ffe08a'); } else p.rect(ux - 1, t0 + 7, 1, 5, don(u.shirt, .5)); }
    else if (u.schort && !rug) { const lang = wie === 'bol' ? 8 : wie === 'truus' ? 10 : wie === 'teun' ? 10 : 11, v = zij ? 4 : wie === 'bol' ? 5 : 4; for (let j = 1; j < lang; j++) { const rand = zij ? B.z[j][1] : 0, w = j < 3 ? v - 1 : v; for (let i = zij ? rand - w : -w; i < (zij ? rand : w); i++) p.set(ux + i, t0 + j, i > (zij ? rand - 2 : w - 2) ? don(u.schort, .2) : u.schort); } if (!zij) p.rect(ux - 2, t0 + lang - 4, 4, 1, don(u.schort, .3)); }
    else if (u.schort) p.rect(ux - B.v[4], t0 + 4, B.v[4] * 2, 1, u.schort).rect(ux - 1, t0 + 5, 2, 2, u.schort);
    if (wie === 'kaat') p.rect(ux - B.v[3] + (zij ? 1 : 0), t0 + 4, zij ? 6 : B.v[3] * 2, 1, '#e8d4a8');
    if (wie === 'bol' && rug) p.rect(ux - 1, t0 + 5, 2, 3, u.schort);
    B.draagt?.(alles);
    if (!(rug && houding !== 'rug' || !zij && wie === 'bol') || houding === 'buik') armen(1);
    // hoofd (wie krom loopt, heeft het van opzij verder naar voren)
    if (zij && B.krom) alles.ux = ux += B.krom;
    const h = u.haar, hl = lic(h, .25), hd = don(h, .35), wang = wie === 'bol' ? 1 : 0;
    if (wie === 'schim') { for (let j = -2; j < 11; j++) { const b = j < -1 ? 2 : j < 0 ? 4 : j < 2 ? 5 : 6; for (let i = -b; i < b; i++) { const gw = [0, 0, 2, 3, 4, 4, 4, 3, 2][j] || 0, gat = !rug && (zij ? i > 5 - gw && i < 5 : i >= -gw && i < gw); p.set(ux + i, h0 + j, gat ? '#0c0814' : i < -b + 1 ? lic(u.shirt, .12) : i > b - 3 ? don(u.shirt, .4) : u.shirt); } } return p.rand(.3).klaar(); }
    for (let j = 0; j < 10; j++) { const b = j === 0 || j === 9 ? 4 : j > 5 ? 5 + wang : 5; for (let i = -b; i < b; i++) p.set(ux + i, h0 + j, i < -b + 1 ? lic(huid, .2) : i > b - 3 ? don(huid, .16) : huid); }
    if (rug) { const l = B.achterhaar || (wie === 'kaat' ? 10 : wie === 'sjaan' || wie === 'prul' ? 8 : wie === 'mina' ? 11 : 7); for (let j = 0; j < l; j++) { const b = j === 0 ? 5 : j === l - 1 ? 5 : 6; for (let i = -b; i < b; i++) p.set(ux + i, h0 - 1 + j, j === 1 && i > -5 && i < 0 ? hl : i > 3 || (j > 3 && (i + 20) % 4 === 1) ? hd : h); }
      if (wie === 'bol') p.rect(ux - 5, h0 + 6, 10, 1, huid); }
    else { // pony of kuif, slapen, dan het gezicht
      for (let j = 0; j < 4; j++) for (let i = j ? -6 : -5; i < (j ? 6 : 5); i++) { if (zij && i > 3 - (j > 1 ? 1 : 0) && j > 0) continue; if (j === 3 && !(zij ? i < -1 : i < -4 || i > 3)) continue; if (j === 2 && wie !== 'mina' && (wie === 'kaat' ? Math.abs(i + .5) < 2 : (i + 9) % 5 < 2 && i > -5 && i < 4)) continue; p.set(ux + i, h0 - 1 + j, j === 1 && i > -4 && i < 0 ? hl : i > 3 ? hd : h); }
      const l = wie === 'mina' ? 9 : u.lang ? 5 : wie === 'prul' ? 5 : 3; if (zij) { for (let j = 0; j < l + 2; j++) p.rect(ux - 6, h0 + 2 + j, j > l ? 3 : 5 - (j > 3 ? 1 : 0), 1, j > l - 1 ? hd : h); } else p.rect(ux - 6, h0 + 2, wie === 'mina' ? 2 : 1, l, h).rect(ux + (wie === 'mina' ? 4 : 5), h0 + 2, wie === 'mina' ? 2 : 1, l, hd);
      const oy = h0 + 4, k = q.kijk || 0, hoog = wie === 'mina' ? 3 : 2, wb = B.brauw || (wie === 'prul' ? '#f4efe6' : hd), md = q.mood, og = x => { if (B.oog?.(alles, x, oy)) return; if (q.dicht) { p.rect(x, oy + 1, 2, 1, don(huid, .55)); return; } p.rect(x, oy, 2, hoog, OOG); if (wie === 'mina' || k <= 0) p.set(x, oy, '#f4f0ff'); else p.set(x + 1, oy, '#f4f0ff'); },
        // blij: brauwen omhoog. bezorgd: de binnenkant omhoog, de buitenkant zakt
        br = (x, w) => { if (md === 'blij') { p.rect(x, oy - 1, w, 1, huid).rect(x, oy - 2, w, 1, wb); return; } if (md !== 'bezorgd') { p.rect(x, oy - 1, w, 1, wb); return; } p.rect(x, oy - 1, w, 1, huid); if (zij) p.rect(x, oy - 1, 1, 1, wb).rect(x + 1, oy - 1, 1, 1, wb).set(x + 2, oy - 2, wb); else { const l = x < ux; p.rect(l ? x + 1 : x - 1, oy - 2, 2, 1, wb).set(l ? x - 1 : x + 2, oy - 1, wb); p.set(l ? x : x + 1, oy - 1, wb); } };
      if (zij) { og(ux + 2); if (wie !== 'mina') br(ux + 2, 3); p.rect(ux + 5 + wang, oy + 2, 1, 2, huid); p.rect(ux + 3, h0 + 8, 2, 1, don(huid, .5)); }
      else { og(ux - 4 + (k > 0 ? 1 : 0)); og(ux + 2 - (k < 0 ? 1 : 0)); if (wie !== 'mina') { br(ux - 4, 2); br(ux + 2, 2); } p.rect(ux - 1, oy + 2, 2, 1, don(huid, .22)); { const m = wie === 'sjaan' ? '#b03048' : don(huid, .5), wang = meng(huid, [240, 96, 96], .42); if (md === 'blij') { if (wie !== 'bol' && wie !== 'mina') p.rect(ux - 5, oy + 2, 2, 1, wang).rect(ux + 3, oy + 2, 2, 1, wang); p.rect(ux - 2, h0 + 8, 4, 1, m).set(ux - 3, h0 + 7, m); p.set(ux + 2, h0 + 7, m); p.rect(ux - 1, h0 + 8, 2, 1, q.mond ? don(huid, .75) : '#fff4ea'); } else if (md === 'bezorgd') { p.rect(ux - 1, h0 + 7, 2, 1, m).set(ux - 2, h0 + 8, m); p.set(ux + 1, h0 + 8, m); if (q.mond) p.rect(ux - 1, h0 + 8, 2, 1, don(huid, .75)); } else { if (q.mond) p.rect(ux - 1, h0 + 8, 2, 2, don(huid, .7)); p.rect(ux - 1, h0 + 8, 2, 1, m); if (wie !== 'truus' && wie !== 'prul') { p.set(ux - 2, h0 + 7, m); p.set(ux + 1, h0 + 7, m); } } } }
      B.gezicht?.(alles);
      if (wie === 'mina') { p.set(ux + (zij ? 1 : -5), oy + 3, '#ee9a8c'); p.set(ux + 4, oy + 3, '#ee9a8c'); }
      if (wie === 'bol') { const sn = md === 'blij' ? -1 : md === 'bezorgd' ? 1 : 0; if (md && !zij) p.rect(ux - 2, h0 + 8, 4, 1, huid).rect(ux - 1, h0 + 9, 2, 1, sn < 0 || q.mond ? '#7a3038' : don(huid, .45)); p.rect(zij ? ux + 1 : ux - 4, h0 + 7, zij ? 5 : 8, 1, h).rect(zij ? ux : ux - 5, h0 + 8 + (sn < 0 ? -2 : 0), 2, 1, h); if (sn > 0) p.rect(ux - 5, h0 + 9, 1, 1, h).rect(ux + 4, h0 + 9, 1, 1, hd); if (sn < 0 && !zij) p.rect(ux - 5, oy + 1, 2, 1, meng(huid, [240, 96, 96], .4)).rect(ux + 3, oy + 1, 2, 1, meng(huid, [240, 96, 96], .4)); if (!zij) p.rect(ux + 3, h0 + 8 + (sn < 0 ? -2 : 0), 2, 1, hd); p.rect(zij ? ux + 5 : ux - 1, oy + 2, 2, 1, '#e88a70'); }
      if (wie === 'kaat' && !zij) [[-4, 3], [-2, 3], [3, 3]].forEach(([a, b]) => p.set(ux + a, oy + b, don(huid, .3)));
      if (wie === 'truus') p.rect(ux + (zij ? 0 : 2), oy + 3, 2, 1, don(huid, .4));
      if (wie === 'sjaan') p.set(ux + (zij ? -1 : -6), h0 + 7, '#ffd860');
      if (u.baard) for (let j = 0; j < 8; j++) { const b = j < 3 ? 5 : j < 5 ? 4 : j < 7 ? 3 : 1; for (let i = -b; i < b; i++) if ((j > 0 || Math.abs(i + .5) > 1) && (!zij || i > -2)) p.set(ux + i + (zij ? 1 : 0), h0 + 7 + j, i > b - 3 ? don(u.baard, .16) : j === 1 ? '#f4efe6' : u.baard); if (j === 1) p.rect(ux - 1 + (zij ? 3 : 0), h0 + 8, 2, 1, '#8a4a48'); if (j === 2 && md === 'blij' && !zij) p.rect(ux - 2, h0 + 8, 4, 1, '#8a4a48').rect(ux - 3, h0 + 7, 1, 1, '#f4efe6').rect(ux + 2, h0 + 7, 1, 1, '#f4efe6'); if (j === 2 && q.mond) p.rect(ux - 1, h0 + 9, 2, 1, '#5a2430'); if (j === 3 && md === 'bezorgd' && !zij) p.rect(ux - 2, h0 + 9, 1, 1, '#8a4a48').rect(ux + 1, h0 + 9, 1, 1, '#8a4a48'); } }
    // vlechten van Kaat en de knot van Sjaan
    if (wie === 'kaat') { const v = (x, s) => { for (let j = 0; j < 9; j++) p.rect(x + (j > 5 ? s : 0), h0 + 6 + j, 2, 1, j === 6 ? '#cb5f4f' : j % 3 === 2 ? hd : h); }; if (zij) v(ux - 5, -1); else { v(ux - 7 + (rug ? 1 : 0), 0); v(ux + 5 - (rug ? 1 : 0), 0); } }
    if (wie === 'sjaan') { const x = zij ? ux - 6 : ux - 3; p.rect(x + 1, h0 - 5, 4, 1, h).rect(x, h0 - 4, 6, 3, h).rect(x + 1, h0 - 4, 2, 1, hl).rect(x + 4, h0 - 4, 2, 3, hd); }
    B.hoofd?.(alles);
    // Prul loopt 's nachts met een lamp
    if (q.lamp && !rug) { const x = zij ? ux + 5 : ux + w1, y = a0 + 5; p.rect(x, y, 4, 1, '#3d3752').rect(x, y + 1, 4, 4, '#ffd772').rect(x + 1, y + 2, 2, 2, '#fff6cf').rect(x, y + 5, 4, 1, '#3d3752'); }
    p.rand(.3); B.na?.(alles); return p.klaar(); };

  // de pas past bij de persoon: Bol waggelt, Prul loopt mank (zie mank), Truus stampt, Kaat stapt door, Mina huppelt, Sjaan wiegt
  const PAS = { bol: st => ({ x: st, y: 0 }), truus: st => ({ y: st ? 1 : 0, x: 0 }), kaat: st => ({ y: st ? -1 : 0 }), mina: st => ({ y: st ? -3 : 0 }), sjaan: st => ({ x: -st, y: 0 }), schim: st => ({ y: st ? 1 : 0 }), teun: st => ({ x: st, y: 0 }) }[wie] || B.pas;
  const scheef = (c, n) => { const b = c.width, h = c.height, d = D.mk(b, h), g = d.getContext('2d'); for (let y = 0; y < h; y++) g.drawImage(c, 0, y, b, 1, -Math.round(Math.max(0, h - 6 - y) / 28 * n), y, b, 1); return d; };   // leunen: voeten blijven staan, de rest zakt opzij
  const seed = Object.keys(D.BOUW).indexOf(wie) * 2.63, mem = {}, beeld = (r, q) => mem[r + JSON.stringify(q)] ||= q.leun ? scheef(maak(r, q), q.leun) : maak(r, q);
  let ik = null; const zelf = () => ik ||= D.S && (D.S.mensen?.find(m => m.beeld === C) || (D.spel?.wie.schim?.beeld === C ? D.spel.wie.schim : Object.values(D.buren?.lijst || {}).find(m => m.beeld === C) || null));
  const licht = () => wie === 'prul' && D.S.stap?.[0] === 'n' && D.S.fase === 'spel' ? { lamp: 1 } : {};
  const loopt = m => { if (m.loopt && D.praatNu?.() && D.S.stap !== 'herberg') m.loopt = false; return m.loopt; };   // wie aangesproken wordt, blijft niet halverwege een stap hangen
  // Prul loopt een beetje mank: op zijn linkerbeen zakt hij een pixel, en die pas is korter en sneller voorbij
  const mank = m => { const f = m.f % 4, links = (m.r === 'boven' || m.r === 'rechts' && !m.links) ? 3 : 1, op = Math.floor(f) === links; return op && f % 1 > .65 ? { st: 0 } : op ? { st: links === 1 ? 1 : -1, y: 1, kort: 1 } : { st: [0, 1, 0, -1][f & 3] }; };
  const stap = (m, f) => { if (wie === 'prul') return { arm: 'rug', ...mank(m), ...licht() }; const st = [0, 1, 0, -1][f & 3]; return { st, arm: B.looparm || 'los', ...PAS(st), ...(B.loop?.(m, D.S.t + seed)), ...licht() }; };
  const stil = m => { const t = D.S.t + seed, q = { adem: Math.sin(t * 1.9) > .35 ? 1 : 0, ...licht() }; if (wie === 'truus' && D.S.kamer === 'truus') return { slaap: 1, dicht: 1 }; if (wie === 'schim') return q; if (wie === 'teun' && !m.wakker) return { dicht: 1, arm: 'over', leun: 4, knik: Math.sin(t * .8) > -.2 ? 2 : 1 }; const k = t % 4.3, d = t % 11; if (k < .13) q.dicht = 1;
    // in een gesprek: wie praat beweegt mee met zijn zinnen, de rest luistert, knippert en kijkt weleens opzij
    if (D.gebaar?.(m, q, t)) return q; const gs = D.praatNu?.(); if (gs) { const sf = D.stemming(m.id); if (sf) q.mood = sf; B.luister?.(q, t); if (gs.regels[gs.i][0] === m.id && gs.n < gs.tekst.length) q.adem = (t * 6 | 0) & 1; else if (m.r === 'onder' && d > 2 && d < 3.4) q.kijk = 1; else if (m.r === 'onder' && d > 6 && d < 7.2) q.kijk = -1; return q; }
    if (B.rust) { B.rust(q, t, m); return q; } if (m.arm) q.arm = m.arm; if (d > 2 && d < 3.6) q.kijk = 1; else if (d > 3.6 && d < 5) q.kijk = -1; if (d > 7.5 && d < 9.6 && !q.lamp && !(m.rent)) { q.arm = B.doet; if (B.doet === 'doek') q.stap = (t * 4 | 0) & 1; if (B.doet === 'hurk') { q.y = (t * 3 | 0) & 1; } } return q; };
  const nu = () => { const m = zelf(); return !m || !D.tekent ? null : loopt(m) ? stap(m, Math.floor(m.f)) : stil(m); }, PORTRET = { kop: wie === 'prul' ? 0 : B.portretkop ?? 1, arm: 'los' };
  // hetzelfde plaatje als in een gesprek, met een andere uitdrukking: q is { mood, dicht, mond }
  Object.defineProperty(C, 'gezicht', { value: q => beeld('onder', { ...PORTRET, ...q }) });
  for (const r of ['onder', 'boven', 'rechts']) D.keus(C, r, () => { const q = nu(); if (!q) return [beeld(r, PORTRET)]; if (q.slaap) return [beeld('onder', { dicht: 1, y: 1, arm: 'los' })]; const c = beeld(r, q); return [c, c, c, c]; });
  // iedere bewoner heeft een eigen hoed die met zijn hoofd meebeweegt
  if (u.hoed && D.hoeden[u.hoed]) { const bron = u.hoed, naam = `${bron} van ${wie}`, hm = {}; /* elk poppetje een eigen hoed: een tweede tekening van dezelfde persoon (een portret in het dagboek) pakte anders de hoed van de eerste af, en dan keek die hoed altijd naar voren */ let id = naam, nr = 1; while (id in D.hoeden) id = `${naam} ${++nr}`; D.keus(D.hoeden, id, () => { const q = nu(), m = zelf(), dx = q ? (q.x || 0) - (q.leun ? q.leun - 1 : 0) : 0, r = q ? m.r : 'onder', dk = (q && r === 'rechts' && B.krom || 0) + dx, dy = q ? B.kop + (q.y || 0) + (q.knik || 0) + (m.loopt && Math.floor(m.f) & 1 ? 1 : 0) : PORTRET.kop; return hm[r + dk + ',' + dy] ||= D.hoedop(wie === 'mina' ? D.strikje : D.HOEDZIJ[B.hoedbeeld || bron]?.[r] || D.HOEDLOS[bron] || D.hoeden[bron], dk, dy + (B.knik || 0) + (bron === 'doek' || bron === 'stro' ? 1 : B.hoedy || 0)); }); u.hoed = id; }
  return C;
};
// Hoeden die er van achteren of van opzij anders uitzien: D.HOEDZIJ[hoed][richting]. Wat er niet in staat, is van alle kanten gelijk.
D.HOEDZIJ = {};
D.hoedop = (c, dx, dy) => { const d = D.mk(24, c.height + Math.max(0, dy)); d.getContext('2d').drawImage(c, dx, dy); return d; };

// Hoeden zijn losse tekeningen, zodat iedereen elke hoed kan dragen. Onderrand staat op y 12, midden op x 12.
D.hoeden = (() => {
  const K = D.kleur, cx = 12, y = 6, H = {}, doe = f => { const p = new D.Doek(24, 16); f(p); return p.rand(.3).klaar(); };
  H.bakker = doe(p => { p.schaduwbol(cx - .5, y, 7, 4.4, ['#b9a9c0', '#dcd2dc', '#fff8ec', '#ffffff'].map(K), 1, 0); p.rect(cx - 5, y + 3, 10, 3, '#fff8ec').rect(cx - 5, y + 5, 10, 1, '#c7b8cc').rect(cx + 3, y + 3, 2, 3, '#dcd2dc'); });
  H.stro = doe(p => { for (let i = -9; i < 9; i++) { p.set(cx + i, y + 5, i < 4 ? '#f4cd62' : '#dca544'); p.set(cx + i, y + 6, '#c08a36'); } p.rect(cx - 5, y, 10, 5, '#f4cd62').rect(cx - 5, y, 10, 1, '#ffe99a').rect(cx + 3, y + 1, 2, 2, '#dca544').rect(cx - 5, y + 3, 10, 2, '#cb5f4f'); });
  H.hoog = doe(p => { p.rect(cx - 5, y - 3, 10, 9, '#3c3560').rect(cx - 5, y - 3, 2, 9, '#665c94').rect(cx - 5, y - 3, 10, 1, '#665c94').rect(cx - 5, y + 3, 10, 2, '#e2a23c').rect(cx - 8, y + 5, 16, 2, '#3c3560').rect(cx - 8, y + 5, 16, 1, '#665c94'); });
  H.doek = doe(p => { p.rect(cx - 6, y + 2, 12, 4, '#cb5f4f').rect(cx - 5, y + 1, 10, 1, '#e58a5e').rect(cx + 6, y + 4, 2, 4, '#a8434a').rect(cx + 3, y + 2, 3, 4, '#a8434a'); [[-4, 3], [-1, 4], [2, 3]].forEach(([a, b]) => p.set(cx + a, y + b, '#fff4d8')); });
  H.strik = doe(p => { p.tekst(cx - 8, y - 2, ['.ll..........dd.', 'lrrr........rrdd', 'lrrrrr.ww.rrrrdd', 'lrrrrrddddrrrrdd', 'lrrrrrddddrrrrd.', 'lrrr..dddd..rrd.', '.rr...r..d...dd.', '.....rr..dd.....'], { l: '#ffb8b4', r: '#f27a86', d: '#c4638f', w: '#ffb8b4' }); });
  H.eigen = doe(p => { p.schaduwbol(cx - .5, y + 3, 6, 4.5, ['#a8434a', '#e2553f', '#f4c752', '#ffe58a'].map(K), 1, 0); p.rect(cx - 6, y + 5, 11, 1, '#a8434a').rect(cx - 1, y - 4, 1, 3, '#6b4038').rect(cx - 6, y - 5, 5, 1, '#5f8fb8').rect(cx, y - 5, 5, 1, '#9cc8dc'); });
  H.pet = doe(p => { p.rect(cx - 6, y + 1, 12, 4, '#d8cdbd').rect(cx - 5, y, 9, 1, '#f3ead9').rect(cx - 6, y + 1, 2, 3, '#f3ead9').rect(cx + 3, y + 1, 3, 4, '#ab9c98').rect(cx - 6, y + 4, 12, 1, '#8f7f86').rect(cx - 7, y + 5, 14, 2, '#b8a9a2').rect(cx - 7, y + 5, 14, 1, '#e6dccb').set(cx - 1, y, '#ffffff'); });
  H.pad = doe(p => { p.schaduwbol(cx - .5, y + 1, 9, 5.5, ['#26406e', '#3a66a0', '#58a0d0', '#8ee0ec', '#d6fff6'].map(K), 1, 0); p.rect(cx - 9, y + 5, 18, 1, '#cdb8c8'); [[-5, -1], [1, -3], [4, 1]].forEach(([a, b]) => p.rect(cx + a, y + b, 2, 2, '#d6fff6')); });
  return H;
})();
D.strikje = (() => { const p = new D.Doek(24, 16); p.tekst(6, 6, ['.ll......dd.', 'lrrr....rrrd', 'lrrrrddrrrrd', '.rrr.dd.rrd.', '..r......d..'], { l: '#ffb8b4', r: '#e0606e', d: '#a8486a' }); return p.rand(.3).klaar(); })();
// Een geleende hoed volgt Gloops kruin: opzij als hij schuift, omlaag als hij zakt of slikt. Zijn ogen beginnen vier rijen onder zijn kruin, daar blijft alles boven.
// Hangt de hoed nog aan de haak, dan is het gewoon de hoed. OPGLOOP: [hoeveel rijen de onderrand onder de kruin zit, opzij als hij naar rechts kijkt].
D.OPGLOOP = { bakker: [2, 0], doek: [2, 0], stro: [2, 0], hoog: [2, 0], strik: [2, 0], pet: [2, 0] };
D.HOEDLOS = {};   // de hoed zoals hij is, ook als Gloop hem net op heeft
D.leenhoed = id => { const los = D.HOEDLOS[id] = D.hoeden[id], mem = {}; D.keus(D.hoeden, id, () => { const m = D.tekent && D.S?.ik; if (!m || m.hoed !== id) return los;
  const [diep, zij] = D.OPGLOOP[id], [ox, top] = D.gloop.kruin(m.r, m.f, m.loopt), b = m.bol > 0 ? Math.round(Math.sin(m.bol * Math.PI) * 3) : 0, dx = ox + (m.r === 'rechts' ? zij : 0), dy = Math.round(top + b * (1 - top / 34)) + diep - 14 - Math.round(Math.sin(m.f / 6 * Math.PI * 2) * 2);
  return mem[m.r + dx + ',' + dy] ||= D.hoedop(D.HOEDZIJ[D.GLOOPHOED[id] || id]?.[m.r] || los, dx, dy); }); };
D.GLOOPHOED = {};
for (const id of Object.keys(D.OPGLOOP)) D.leenhoed(id);

// De hond: vier poten die om de beurt gaan, gaan zitten als hij wacht, en ook van voren en van achteren.
D.hond = (() => {
  const pal = { b: '#c88a52', d: '#8f5a34', l: '#f3cc92', k: '#2a2140', r: '#c83c50' }, maak = t => { const p = new D.Doek(20, 14); p.tekst(1, 1, t, pal); return p.rand().klaar(); };
  const kop = ['...........dd.....', '...........dbbb...', '...........dbkbb..', '...........ddbllk.', '..........bdbll...'], romp = ['..bbbbbbbbbrrr....', '..bbbbbbbbbbll....', '..dbbbbbbbbbl.....', '..ddbdddddbbl.....'];
  const staart = [['b.................', 'b.................', 'bb................', '.bb...............'], ['..................', '.b................', '.bb...............', '..bb..............']], over = (a, b) => a.map((r, i) => [...r].map((q, x) => b[i]?.[x] && b[i][x] !== '.' ? b[i][x] : q).join(''));
  const poten = [['..dd.db...bb.bl...', '..d..b....b..b....', '..d..b....b..b....'], ['.dd..bb..dd..bbl..', '.d....b..d.....b..', 'd.....b.d......b..'], ['..dbbd....dbbl....', '...bd......bd.....', '...bd......bd.....'], ['..bb.dd..bb..ddd..', '.b....d..b.....d..', 'b.....d.b......d..']];
  const sta = (i, s, neer) => { const k = neer ? ['..................', ...kop.slice(0, 4)] : kop; return maak([...over([...k.slice(0, 1), ...k.slice(1)], ['', ...staart[s]].map(r => r || '..................')), ...romp, ...poten[i]].slice(0, 12)); };
  const zit = s => maak(['...........dd.....', '...........dbbb...', '...........dbkbb..', '...........ddbllk.', '..........bdbll...', '.........bbrrrl...', '.......bbbbbbll...', '......dbbbbbbll...', '.....ddbbbbb.bl...', `${s ? 'b' : '.'}...ddbbbbdb.bl...`, `${s ? 'bb' : 'b.'}.dddbbbdb..bl...`, '.bbbddddbbb.bbl...']);
  const voor = (i, s) => maak(['......bbbbbb......', '....ddbbbbbbdd....', '...ddbbbbbbbbdd...', '...ddbkbbbbkbdd...', '...d.bbbllbbb.d...', '......blkklb......', '......rrrrrr......', '.....bblllldb.....', '.....bblllldb.....', `${s ? '..b' : '...'}..bbblldbb.....`, i ? '.....bb....dd.....' : '.....bb....bb.....', i === 1 ? '.....ll...........' : i === 2 ? '...........ll.....' : '.....ll....ll.....']);
  const achter = (i, s) => maak(['......bbbbbb......', '....ddbbbbbbdd....', '...ddbbbbbbbbdd...', '...d.bbbbbbbb.d...', s ? '......rrrrbb......' : '......bbrrrr......', s ? '.....bbblbbbb.....' : '.....bbbblbbb.....', s ? '.....bbblbbbb.....' : '.....bbbblbbb.....', '.....bbbddbbb.....', '.....dbbbbbbd.....', '.....ddbbbbdd.....', '.....dd....dd.....', i === 1 ? '.....dd...........' : i === 2 ? '...........dd.....' : '.....dd....dd.....']);
  const S4 = [0, 1, 2, 3], lo = { rechts: S4.map(i => sta(i, i & 1)), onder: [0, 1, 0, 2].map((i, k) => voor(i, k & 1)), boven: [0, 1, 0, 2].map((i, k) => achter(i, k & 1)) }, st = { rechts: [sta(0, 0), sta(0, 1)], onder: [voor(0, 0), voor(0, 1)], boven: [achter(0, 0), achter(0, 1)] }, zi = [zit(0), zit(1)], uit = [];
  let laatst = 0; const kies = () => { const h = D.S?.hond, t = D.S?.t || 0; if (!h) return zi[0]; if (h.loopt) { laatst = t; return lo[h.r][Math.floor(h.f) & 3]; } const w = (t * 5 | 0) & 1 && t % 6 < 3.4 ? 1 : 0; if (t < laatst) laatst = t; return h.r === 'rechts' && t - laatst > 1.6 ? zi[w] : st[h.r][w]; };
  for (const i of [0, 1, 2]) D.keus(uit, i, kies); return uit; })();

// Kip en eend. In het dorp krijgt elk dier zijn eigen stap: de film zet voor elk beeld in D.dieren klaar wie er aan de beurt is.
(() => {
  const pal = { w: '#fffaf0', s: '#d8ccd0', l: '#e8c8a0', k: '#2a2140', o: '#e08a2c', r: '#d03c50', g: '#2f7a5c', G: '#58a878', c: '#fff6e0', b: '#8a6a58', B: '#b08e74', d: '#5a4048', t: '#c9bcae' }, maak = t => { const p = new D.Doek(14, 13); p.tekst(1, 1, t, pal); return p.rand().klaar(); };
  const lijf = ['ww..wwwww...', 'wwwwwwwwww..', '.wwsssswww..', '.wwwssswws..', '..wwwwwss...'], P = { sta: ['....o.o.....', '....oooo....'], a: ['...o...o....', '..oo...oo...'], b: ['.....oo.....', '.....ooo....'] };
  const kop = { hoog: ['......rrr...', '......www...', 's.....wkwoo.', 'sw...wwwrr..'], voor: ['.......rrr..', '.......www..', 's......wkwoo', 'sw....wwwrr.'] };
  const kip = { sta: maak([...kop.hoog, ...lijf, ...P.sta]), loop: [maak([...kop.voor, ...lijf, ...P.a]), maak([...kop.hoog, ...lijf, ...P.b]), maak([...kop.voor, ...lijf, ...P.a]), maak([...kop.hoog, ...lijf, ...P.b])],
    pik: [maak(['............', '............', '............', 's...........', 'sw..wwwww...', 'wwwwwwwwww..', '.wwsssswwwr.', '.wwwssswwwwr', '..wwwwwswkw.', '....o.o..roo', '....oooo....']), maak(['............', '............', '............', 's.......rr..', 'sw..wwwwwww.', 'wwwwwwwwwkwo', '.wwsssswwrr.', '.wwwssswws..', '..wwwwwss...', '....o.o.....', '....oooo....'])] };
  const eendkop = ['......gGg...', '......gkgoo.', '......gggo..', '......ccc...'], elijf = ['d...tttbb...', 'dbbBBBBBbb..', '.bBBttBBbb..', '.btttttbbt..', '..tttttttt..'];
  const eend = { sta: maak([...eendkop, ...elijf, '....o..o....', '....oo.oo...']), om: maak(['............', '............', '....gGgccc..', '..oogkgbbb..', ...elijf, '....o..o....', '....oo.oo...']), duik: maak(['............', '.......gGg..', '.......gkgoo', '......cggg..', ...elijf, '....o..o....', '....oo.oo...']) };
  const beeld = d => { const f = d.f + (d.wissel ??= Math.random() * 9); if (d.id === 'eend') { const q = f % 7; return q > 4.6 && q < 6.2 ? eend.om : q > 2 && q < 2.8 ? eend.duik : eend.sta; } if (d.loopt) return kip.loop[Math.floor(d.f * 9) & 3]; const q = f % 4.4; return q > 1.2 && q < 2.6 ? kip.pik[(q * 5 | 0) & 1] : kip.sta; };
  D.dierbeeld = beeld; D.dieren = { kip: [], eend: [] };
  for (const [id, c] of [['kip', kip.sta], ['eend', eend.sta]]) D.keus(D.SPUL[id], 'c', () => { const d = D.tekent && D.dieren[id].shift(); return d ? beeld(d) : c; });
})();
