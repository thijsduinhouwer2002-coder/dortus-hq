// De deken van dag 2 van dichtbij, met drie keer zo fijne pixels: even groot als die van het dorp. Dezelfde maat, dezelfde sporen op dezelfde plekken.
// Dit bestand vervangt alleen het plaatje in #dekenvak (functie toonblik). Het zoeken, de toetsen en de teksten blijven zoals ze zijn.
(() => {
  const vak = document.getElementById('dekenvak'); if (!vak) return;
  const B = 336, H = 198, R = D.hash, N = D.noise, K = D.kleur, klem = (v, a, b) => Math.max(a, Math.min(b, v)), TOUW = ['#8a5e38', '#c49a5c', '#e6c688', '#fbe8b8'].map(K);
  const ROOD = ['#5e1f38', '#8c3048', '#b03f50', '#cf5560', '#e6737a', '#f49a9c'].map(K), WIJN = ['#4a1a34', '#6a2440', '#84304a', '#9e3f56', '#b85868', '#cf7a82'].map(K), CREME = ['#8a6a58', '#b89a78', '#d6bf98', '#ecdcb8', '#f8eed2', '#fffaea'].map(K);
  const VLEK = [['meel', 13, 16, 24, 14], ['haren', 74, 12, 24, 14], ['knoop', 45, 2, 22, 15], ['hoek', 86, 44, 22, 18]].map(([k, ...m]) => [k, ...m.map(q => q * 3)]);
  let deken = null; const maak = () => { const p = new D.Doek(B, H), X0 = 12, X1 = 324;
    // stof: ruiten in de lengte, een weefsel van losse draden, en licht van boven
    const stof = (x, y, licht, fam) => { const q = (x - X0 + 66 - 24) % 66, licht2 = licht + (N(x / 26, y / 7, 5) - .5) * .16 + ((x + y) % 3 ? 0 : -.035) + ((x - y + 300) % 4 ? 0 : .03), ruit = q >= 0 && q < 30, naad = ruit && (q === 0 || q === 29), kl = ruit ? CREME : fam; return kl[klem(Math.round((licht2 - (naad ? .16 : 0)) * 5), 0, 5)]; };
    // hoe de deken plooit: elke laag is een dikke rol, rond aan de zijkanten
    const laag = (y0, h, fam, in0, uit) => { for (let y = 0; y < h; y++) { const v = (y + .5) / h, rond = Math.round((1 - Math.sqrt(1 - (v * 2 - 1) ** 2 * .97)) * 11) + in0; for (let x = X0 + rond; x < X1 - rond - uit; x++) { const golf = Math.round(Math.sin(x / 37 + y0) * 1.4), rand = Math.min(x - X0 - rond, X1 - rond - uit - 1 - x); let l = .86 - v * .62 + (v < .14 ? .16 : 0) - (rand < 5 ? (5 - rand) * .05 : 0); if (v > .88) l -= .14; p.set(x, y0 + y + golf, stof(x, y, l, fam)); } }
      // stiksel langs de rand
      for (let x = X0 + 18; x < X1 - 18 - uit; x += 7) p.rect(x, y0 + Math.round(h * .76) + Math.round(Math.sin(x / 37 + y0) * 1.4), 4, 1, fam[5]); };
    laag(132, 47, ROOD, 0, 0); laag(87, 47, WIJN, 2, 2); laag(42, 47, ROOD, 1, 1); laag(26, 20, ROOD, 6, 6);
    // de punt rechtsonder: nat, en er is een stuk af
    for (let y = 128; y < H; y++) for (let x = 215; x < B; x++) { const s = x + y * 1.05, rafel = Math.round(R(x >> 2, y >> 2, 95) * 9 + Math.sin(x * .5) * 3), c = p.get(x, y); if (!c) continue; if (s > 470 + rafel) p.wis ? p.wis(x, y) : p.d.fill(0, (y * p.w + x) * 4, (y * p.w + x) * 4 + 4); else if (s > 424 + (N(x / 9, y / 9, 4) - .5) * 22) p.set(x, y, D.mix(c, [44, 36, 92], s > 462 + rafel ? .3 : .48)); }
    for (const [x, y, l, h] of [[288, 175, 7, 1], [297, 167, 9, -1], [304, 160, 7, 1], [310, 153, 8, -1], [280, 180, 6, 1]]) for (let i = 0; i < l; i++) p.rect(x + i, y + Math.round(Math.sin(i / 2.2) * 1.4 * h) + (i >> 2), 1, 1, i > l - 3 ? '#f4b8a4' : '#cf5560');
    for (const [x, y] of [[276, 158], [287, 147], [269, 170]]) p.rect(x, y, 2, 3, '#8fc4e0').rect(x, y, 1, 1, '#f0fbff');
    // grof meel, in de plooi gewaaid
    for (let i = 0; i < 230; i++) { const a = R(i, 1, 94) * 6.283, r = Math.sqrt(R(i, 2, 94)), x = 75 + Math.cos(a) * r * 33, y = 70 + Math.sin(a) * r * 15, g = i % 7 === 0 ? 3 : i % 3 ? 1 : 2; p.rect(x + 1, y + 1, g, 1, '#a88c84').rect(x, y, g, g > 2 ? 2 : 1, i % 5 ? '#fffaf0' : '#e8d8c0'); }
    // rode kattenharen
    [[226, 48, .2, 1], [236, 58, -.3, -1], [252, 44, .5, 1], [262, 62, -.1, -1], [246, 70, .1, 1], [272, 50, .8, 1], [233, 73, -.4, -1], [258, 53, 1.2, 1]].forEach(([x, y, a, s], i) => { for (let q = 0; q < 24; q++) { const h = a + s * q * .055; x += Math.cos(h); y += Math.sin(h) * .8; p.rect(x, y + 2, 1, 1, '#7a3038').rect(x, y, 1, q > 19 ? 1 : 2, q > 19 ? '#ffd8a0' : i & 1 ? '#f0903c' : '#ffac58'); } });
    // het touw: gedraaid, met schaduw op de stof eronder
    const touw = (x, y, d, u) => { for (let j = 0; j < d; j++) { const a = j / (d - 1), tw = ((u + j * 1.6) % 7 + 7) % 7; p.set(x + j, y, TOUW[klem(tw < 1.6 ? 0 : a < .3 ? 3 : a < .7 ? 2 : 1, 0, 3)]); } }, dwars = (x, y, d, u) => { for (let j = 0; j < d; j++) { const a = j / (d - 1), tw = ((u + j * 1.6) % 7 + 7) % 7; p.set(x, y + j, TOUW[tw < 1.6 ? 0 : a < .3 ? 3 : a < .7 ? 2 : 1]); } };
    for (let y = 26; y < 182; y++) { const w = Math.round(Math.sin(y / 14) * .8) + (y > 84 && y < 90 || y > 129 && y < 135 ? 0 : 0); for (let q = 0; q < 4; q++) { const c = p.get(175 + w + q, y); if (c) p.set(175 + w + q, y, D.mix(c, [40, 16, 44], .42 - q * .08)); } touw(164 + w, y, 11, y); }
    // drie keer rond, en dan de lus en het losse eind
    const boog = (x0, y0, x1, y1, bol, d) => { const n = 60; for (let i = 0; i <= n; i++) { const u = i / n, x = x0 + (x1 - x0) * u, y = y0 + (y1 - y0) * u - Math.sin(u * Math.PI) * bol; for (let a = 0; a < d; a++) for (let b = 0; b < d; b++) if (Math.hypot(a - d / 2 + .5, b - d / 2 + .5) < d / 2) p.set(x + a, y + b, TOUW[(i % 5) < 1 ? 0 : b < d * .35 ? 3 : b < d * .7 ? 2 : 1]); } };
    boog(178, 22, 199, 20, 14, 6); boog(199, 20, 180, 30, -5, 6); boog(160, 26, 138, 37, 5, 6); for (let i = 0; i < 5; i++) p.rect(134 - (i & 1) * 3, 36 + i, 5, 1, TOUW[3 - (i & 1)]);
    for (let i = 0; i < 3; i++) for (let x = 0; x < 34; x++) { const b = Math.round((Math.abs(x - 16.5) / 17) ** 3 * 3); dwars(153 + x, 9 + i * 9 + b, 8 - (b >> 1), x + i * 3); }
    return deken = p.rand(.3).klaar(); };
  const teken = oud => { const S = D.S, zeil = S.vrij?.twee?.zeil || {}, og = oud.getContext('2d'), i = VLEK.findIndex(([, x, y]) => { const q = og.getImageData(x / 3 + 2, y / 3, 1, 1).data; return q[0] === 255 && q[1] === 226 && q[2] === 122; }), c = document.createElement('canvas'); c.width = B; c.height = H; const g = c.getContext('2d'); g.drawImage(deken || maak(), 0, 0);
    if (i >= 0) { const [, x, y, b, h] = VLEK[i], l = 11; for (const [k, d, s] of [['#4a2434', 4, 1], ['#ffe27a', 2, 0]]) { g.fillStyle = k; for (const [X, Y, a, e] of [[x, y, 1, 1], [x + b, y, -1, 1], [x, y + h, 1, -1], [x + b, y + h, -1, -1]]) { g.fillRect(a > 0 ? X - s : X - l - s, e > 0 ? Y - s : Y - 2 - s, l + s * 2, d); g.fillRect(a > 0 ? X - s : X - 2 - s, e > 0 ? Y - s : Y - l - s, d, l + s * 2); } } }
    // een vinkje bij wat je al bekeken hebt
    for (const [k, x, y, b] of VLEK) if (zeil[k]) for (const [kl, o] of [['#2c4a2a', 1], ['#8fd860', 0]]) { g.fillStyle = kl; for (let q = 0; q < 4; q++) g.fillRect(x + b - 14 + q - o, y - 6 + q - o, 2 + o * 2, 2 + o * 2); for (let q = 0; q < 8; q++) g.fillRect(x + b - 11 + q - o, y - 3 - q - o, 2 + o * 2, 2 + o * 2); }
    c.dataset.fijn = 1; oud.replaceWith(c); };
  const kijk = () => { const c = vak.querySelector('canvas'); if (c && !c.dataset.fijn && c.width === 112) teken(c); };
  new MutationObserver(kijk).observe(vak, { childList: true }); kijk();
})();
