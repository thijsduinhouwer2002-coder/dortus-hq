// Het landschap van het grotere dorp: gereedschap om huizen, paden en dingen erbij te zetten zonder 20-wereld.js aan te raken.
// Een plek verschuiven doe je in D.land.PLEK, hieronder. De rest rekent zichzelf uit. Bomen die in de weg staan gaan vanzelf weg.
//   D.land.zet(naam, c, o)      tekening c (of functie die er een geeft) op PLEK[naam]. o: dx, dy (verschuiven), b [breedte, diepte] botsvak, plat (ligt op de grond), voet, ox, oy, schaduw: false, als: () => ja of nee, wieg
//   D.land.huis(naam, o)        huis met de huizenmaker, voordeur midden onder op PLEK[naam]
//   D.land.pad([[x, y], ...])   zandpad erbij, zelfde zand als de andere paden
//   D.land.ruim(x, y, b, h)     bomen, struiken en keien weg in dit vak
//   D.land.doe(naam, { t, f, r, dx, dy, als, voor })   wat E hier doet. t is de knoptekst (of functie), f krijgt (S, M)
//   D.land.tik(f)               elke tik als Gloop buiten in het dorp loopt: f(dt, S, M)
//   D.land.klaar()              als laatste, een keer (24-9-land-klaar.js)
D.land = (() => {
  const w = D.wereld, T = D.T, K = D.kleur, R = D.hash, n = D.fbm, S = () => D.S || {};
  const PLEK = {
    // huizen: midden van de gevel, op de grond
    dot: [636, 604], otis: [1010, 580], nell: [664, 226], cora: [1082, 888], schuur: [1392, 352],
    kerkhof: [816, 150],
  };
  const paden = [], kap = [], doen = [], tikken = [], vakken = [], nieuw = [];
  const plek = (naam, o = {}) => { const p = PLEK[naam]; if (!p) throw new Error('land: geen plek ' + naam); return [p[0] + (o.dx || 0), p[1] + (o.dy || 0)]; };
  const groen = d => d.wieg && !d.naam && !d.huis && d.c && (d.c.height > 60 && d.c.width > 34 || d.c.width > 20 && d.c.height < 34 && w.bots.some(b => b[2] === 20 && b[3] === 8 && b[1] + 8 === d.voet && Math.abs(b[0] + 10 - d.x - (d.c.width >> 1)) < 2));
  const kei = d => !d.wieg && !d.naam && !d.huis && d.c && w.bots.some(b => b[2] === 14 && b[3] === 7 && b[1] + 7 === d.voet && Math.abs(b[0] + 7 - d.x - (d.c.width >> 1)) < 2);
  // een boom of struik weg, met zijn botsvak
  const weg = d => { const x = d.x + (d.c.width >> 1), i = w.bots.findIndex(b => Math.abs(b[0] + b[2] / 2 - x) < 2 && Math.abs(b[1] + b[3] - d.voet) < 2 && b[2] <= 20 && b[3] <= 8); if (i >= 0) w.bots.splice(i, 1); const j = w.dingen.indexOf(d); if (j >= 0) w.dingen.splice(j, 1); kap.push(d); };
  // alles wat groen is en met zijn plaatje in dit vak komt (kroon telt mee als hij ervoor staat)
  const ruim = (x, y, b, h) => { for (const d of w.dingen.filter(d => groen(d) || kei(d))) { const X = d.x + 4, Y = d.y + 4, B = d.c.width - 8, H = d.c.height - 6; if (X < x + b && X + B > x && Y < y + h && d.voet > y && Y + H > y) weg(d); } };
  const pad = l => { paden.push(l); for (let i = 1; i < l.length; i++) { const [a, b] = [l[i - 1], l[i]], N = Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / 14); for (let k = 0; k <= N; k++) { const x = a[0] + (b[0] - a[0]) * k / N, y = a[1] + (b[1] - a[1]) * k / N; ruim(x - 15, y - 22, 30, 32); } } };
  const zet = (naam, c, o = {}) => { const [x, y] = plek(naam, o), h = typeof c === 'function' ? c() : c, ox = o.ox ?? h.width >> 1, oy = o.oy ?? h.height - 2, d = { naam: 'land-' + naam, x: x - ox, y: y - oy, voet: o.plat ? o.voet ?? 2.5 : o.voet ?? y, wieg: o.wieg || 0 };
    if (typeof c === 'function') Object.defineProperty(d, 'c', { get: c, enumerable: true }); else d.c = c;
    Object.defineProperty(d, 'weg', { get: () => !!o.als && !o.als(S()), set: () => { }, enumerable: true });
    w.dingen.push(d); if (o.b) { const v = [x - o.b[0] / 2, y - o.b[1], o.b[0], o.b[1]]; w.bots.push(v); vakken.push(v); } if (!o.plat && o.schaduw !== false) nieuw.push([h, x, y, ox, oy]); return d; };
  const huizen = [], huis = (naam, o) => { const [x, y] = plek(naam), h = T.huis(o), d = { c: h.c, x: x - h.ox, y: y - h.oy, voet: y, huis: 1, wieg: 0, naam: 'land-' + naam, get weg() { return false; } }, diep = o.dak + o.muur; ruim(x - o.w / 2 - 14, y - diep - 16, o.w + 28, diep + 34); w.dingen.push(d); w.bots.push([x - o.w / 2, y - diep + 8, o.w, diep - 6]);
    h.lichten.forEach(l => { if (!o.leeg) w.lampen.push({ x: x + l[0], y: y + l[1], r: 34, raam: 1 }); }); if (h.rook && !o.leeg) D.rook.push([x + h.rook[0], y + h.rook[1]]); huizen.push([x, y, o.w, diep]); return d; };
  const doe = (naam, o) => { const [x, y] = plek(naam, o); const q = { ...o, x, y, id: 'land-' + naam }; doen.push(q); return q; };

  // ---- de grond opnieuw waar iets veranderde: eerst gras, dan pad, dan schaduw. Zelfde regels als 20-wereld.js en 21-trap.js
  const seg = (px, py, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], t = Math.max(0, Math.min(1, ((px - a[0]) * dx + (py - a[1]) * dy) / (dx * dx + dy * dy || 1))); return Math.hypot(px - a[0] - t * dx, py - a[1] - t * dy); };
  const silhouet = (g, c, x, y, ox, oy) => { const s = D.mk(c.width, c.height), q = s.getContext('2d'); q.drawImage(c, 0, 0); q.globalCompositeOperation = 'source-in'; q.fillStyle = '#000'; q.fillRect(0, 0, s.width, s.height); g.save(); g.transform(1, 0, -.62, .42, x, y - 1); g.drawImage(s, -ox, -oy); g.restore(); };
  const grond = () => {
    const vak = []; for (const d of kap) vak.push([d.x - 8, d.voet - d.c.height * .5 - 6, d.c.width + d.c.height * .7 + 16, d.c.height * .5 + 16]); for (const l of paden) for (let i = 1; i < l.length; i++) { const [a, b] = [l[i - 1], l[i]]; vak.push([Math.min(a[0], b[0]) - 20, Math.min(a[1], b[1]) - 20, Math.abs(a[0] - b[0]) + 40, Math.abs(a[1] - b[1]) + 40]); }
    if (!vak.length) return; const W = w.W, H = w.H, moet = new Uint8Array(W * H); let x0 = W, y0 = H, x1 = 0, y1 = 0;
    for (const [x, y, b, h] of vak) for (let j = Math.max(0, y | 0); j < Math.min(H, y + h); j++) for (let i = Math.max(0, x | 0); i < Math.min(W, x + b); i++) { moet[j * W + i] = 1; if (i < x0) x0 = i; if (i > x1) x1 = i; if (j < y0) y0 = j; if (j > y1) y1 = j; }
    const B = x1 - x0 + 1, HH = y1 - y0 + 1, laag = l => { const c = D.mk(B, HH), g = c.getContext('2d', { willReadFrequently: true }); g.translate(-x0, -y0); for (const q of l) silhouet(g, ...q); return g.getImageData(0, 0, B, HH).data; }, van = d => [d.c, d.x + (d.c.width >> 1), d.voet, d.c.width >> 1, d.c.height > 60 ? d.c.height - 5 : d.c.height - 2];
    const oud = laag(kap.map(van)), blijft = laag(w.dingen.filter(d => groen(d) || kei(d)).map(van)), blauw = K('#1b2a63'), gr = ['#4b9552', '#58a453', '#68b256', '#7dc05c'].map(K), zd = ['#b98a5c', '#cfa06a', '#dfb67c', '#eecb94'].map(K);
    const padAf = (x, y) => { let m = 1e9; for (const l of paden) for (let i = 1; i < l.length; i++) { const a = l[i - 1], b = l[i]; if (x < Math.min(a[0], b[0]) - 24 || x > Math.max(a[0], b[0]) + 24 || y < Math.min(a[1], b[1]) - 24 || y > Math.max(a[1], b[1]) + 24) continue; m = Math.min(m, seg(x, y, a, b)); } return m; };
    const nu = w.schoon.getContext('2d').getImageData(x0, y0, B, HH).data, p = new D.Doek(B, HH), isGras = k => k[1] > k[0] + 14 && k[1] > k[2] + 14;
    for (let j = 0; j < HH; j++) for (let i = 0; i < B; i++) { const q = j * B + i, x = x0 + i, y = y0 + j; if (!moet[y * W + x]) continue; const af = padAf(x, y), a0 = oud[q * 4 + 3] > 127, a1 = blijft[q * 4 + 3] > 127; if (af > 20 && !a0) continue;
      const had = [nu[q * 4], nu[q * 4 + 1], nu[q * 4 + 2]], v = n(x / 46, y / 46, 1) + (R(x >> 1, y, 2) - .5) * .07; let b = gr[v > .62 ? 3 : v > .5 ? 2 : v > .36 ? 1 : 0]; if (R(x, y, 3) > .985) b = gr[0]; else if (R(x, y, 4) > .99) b = K('#9ad568');
      // hoeveel schaduw ligt hier nu, gerekend vanaf wat er zonder schaduw zou liggen
      let t = 0, m = 0; for (let k = 0; k < 3; k++) { const e = blauw[k] - b[k]; t += (had[k] - b[k]) * e; m += e * e; } const donker = t / m > .2;
      const pd = af + (n(x / 9, y / 9, 11) - .5) * 9 - 11;
      if (af <= 20 && pd < 1.4) { const kaal = D.mix(had, blauw, 0), zand = had[0] > had[1] + 6; if (zand && pd >= -2.2) continue; if (zand || !isGras(kaal) && !donker && had[1] < 90) { if (zand && pd < -2.2) { /* oud pad onder nieuw pad: gewoon doorlopen */ } else continue; }
        const z = n(x / 14, y / 14, 12); let c = pd < 0 ? zd[pd > -2.2 ? 0 : z > .58 ? 3 : z > .38 ? 2 : 1] : gr[0]; if (pd < 0 && R(x >> 1, y >> 1, 13) > .985) c = K('#a9785a'); p.set(i, j, D.mix(c, blauw, a1 || (donker && !a0) ? .3 : 0)); continue; }
      if (!a0 || a1 || !donker) continue;
      // onder een gekapte boom: de schaduw eraf, wat eronder lag (gras, bloemen of pad) blijft
      const s = .3; p.set(i, j, had.map((c, k) => Math.max(0, Math.min(255, Math.round((c - blauw[k] * s) / (1 - s)))))); }
    // op de oude paden en stenen werkt het ook, want terugrekenen is overal hetzelfde
    const c = p.klaar(); for (const d of [w.schoon, w.grond]) { const g = d.getContext('2d'); g.drawImage(c, x0, y0); } };
  // schaduw van de nieuwe huizen en dingen
  const schaduwen = () => { const c = D.mk(w.W, w.H), g = c.getContext('2d'); for (const q of nieuw) silhouet(g, ...q); g.fillStyle = '#000'; for (const [x, y, b, d] of huizen) { const r = x + b / 2; g.beginPath(); g.moveTo(r - 4, y); g.lineTo(r + 30, y - 12); g.lineTo(r + 34, y - d * .62); g.lineTo(r, y - d * .7); g.fill(); g.fillRect(x - b / 2, y, b - 2, 3); }
    g.globalCompositeOperation = 'source-in'; g.fillStyle = '#1b2a63'; g.fillRect(0, 0, w.W, w.H); for (const d of [w.schoon, w.grond]) { const q = d.getContext('2d'); q.globalAlpha = .3; q.drawImage(c, 0, 0); q.globalAlpha = 1; } };
  let af = false; const klaar = () => { if (af) return; af = true; grond(); schaduwen(); w.dingen.sort((a, b) => a.voet - b.voet); };
  // ---- E en de klok. 25-reizen.js en 40-spel.js roepen dit aan via D.reis.kansen en D.reis.stap (zie 25-z-land-haak.js)
  // loopt er iemand met je mee, dan is er niets om in te springen: anders blijft diegene staan wachten
  const SAMEN = /^(w1(grot|dorp|plein|kring|mee|vuur|haak)|w2(mee|thuis)|w3plek)$/;
  const kansen = k => { const s = S(); if (s.kamer || s.nieuwbegin && SAMEN.test(s.stap)) return; for (const q of doen) if (!q.als || q.als(s, D.motor)) k(q, q.r || 24, typeof q.t === 'function' ? q.t(s, D.motor) : q.t, () => q.f(s, D.motor), q.voor || 0); };
  const stap = dt => { const s = S(); if (s.kamer || s.zwart || s.fase !== 'spel') return; for (const f of tikken) f(dt, s, D.motor); };
  // wat het landschap onthoudt, komt vanzelf in het bewaarde spel
  const geheugen = () => { const s = S(); s.gebied = s.gebied || {}; return s.gebied.land = s.gebied.land || {}; };
  return { PLEK, plek, zet, huis, pad, ruim, doe, tik: f => tikken.push(f), klaar, kansen, stap, geheugen, doen };
})();
