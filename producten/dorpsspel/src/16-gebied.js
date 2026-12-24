// Gereedschap om een nieuw gebied te maken. Levert dezelfde vorm als D.wereld: grond, dingen, lampen, bots, isWater, vast, pad.
// Een gebied wordt pas getekend als iemand erom vraagt: D.gebied.haven.grond tekent alles in een keer,
// D.gebied.haven.alvast(4) werkt er elk beeld 4 milliseconden aan en zegt true als het af is. Zo hapert er niets.
D.G = {}; D.gebied = D.gebied || {};
// Sneller, met precies dezelfde uitkomst: ruis en het pixeldoek uit 00-basis.js.
{ const hash = D.hash, traag = D.noise, vak = new Float64Array(4 * 1024 * 6).fill(NaN);
  // het laatste ruitje van elke soort ruis wordt onthouden: naast elkaar liggende pixels vallen bijna altijd in hetzelfde ruitje
  const laag = (x, y, s, n) => { const X = Math.floor(x), Y = Math.floor(y), f = x - X, g = y - Y, u = f * f * (3 - 2 * f), v = g * g * (3 - 2 * g);
    if (vak[n] !== X || vak[n + 1] !== Y) { if (vak[n] === X - 1 && vak[n + 1] === Y) { vak[n + 2] = vak[n + 3]; vak[n + 4] = vak[n + 5]; } else { vak[n + 2] = hash(X, Y, s); vak[n + 4] = hash(X, Y + 1, s); } vak[n + 3] = hash(X + 1, Y, s); vak[n + 5] = hash(X + 1, Y + 1, s); vak[n] = X; vak[n + 1] = Y; }
    return (vak[n + 2] * (1 - u) + vak[n + 3] * u) * (1 - v) + (vak[n + 4] * (1 - u) + vak[n + 5] * u) * v; };
  D.noise = (x, y, s = 0) => s >= 0 && s < 1024 && (s | 0) === s ? laag(x, y, s, 18432 + s * 6) : traag(x, y, s);
  D.fbm = (x, y, s = 0) => { if (!(s >= 0 && s < 1024 && (s | 0) === s)) return traag(x, y, s) * .6 + traag(x * 2.1, y * 2.1, s + 7) * .27 + traag(x * 4.3, y * 4.3, s + 13) * .13; const n = s * 18; return laag(x, y, s, n) * .6 + laag(x * 2.1, y * 2.1, s + 7, n + 6) * .27 + laag(x * 4.3, y * 4.3, s + 13, n + 12) * .13; };
  const mengel = D.mix; D.mix = (a, b, t) => Array.isArray(a) && a.length === 3 ? [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t] : mengel(a, b, t);
  const P = D.Doek.prototype, heel = Number.isInteger, set = P.set, bol = P.schaduwbol, een = new Uint8ClampedArray(4), een32 = new Uint32Array(een.buffer), blok = p => p.b32 && p.b32.buffer === p.d.buffer ? p.b32 : p.b32 = new Uint32Array(p.d.buffer);
  P.rect = function (x, y, w, h, c) { if (this.set !== set || !heel(x) || !heel(y) || !c) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.set(x + i, y + j, c); return this; }
    if (typeof c === 'string') c = D.kleur(c); een[0] = c[0]; een[1] = c[1]; een[2] = c[2]; een[3] = 255; const q = een32[0], b = blok(this), W = this.w, a = Math.max(0, x), z = Math.min(W, x + Math.ceil(w)), y1 = Math.min(this.h, y + Math.ceil(h)); if (z > a) for (let Y = Math.max(0, y); Y < y1; Y++) b.fill(q, Y * W + a, Y * W + z); return this; };
  P.rand = function (sterk = .34) { const o = this.d.slice(), d = this.d, w = this.w, h = this.h;
    for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i += 4) { if (o[i + 3]) continue; const j = y > 0 && o[i - w * 4 + 3] ? i - w * 4 : x > 0 && o[i - 1] ? i - 4 : x < w - 1 && o[i + 7] ? i + 4 : y < h - 1 && o[i + w * 4 + 3] ? i + w * 4 : -1; if (j >= 0) { d[i] = o[j] * sterk + 10; d[i + 1] = o[j + 1] * sterk + 6; d[i + 2] = o[j + 2] * sterk + 26; d[i + 3] = 255; } } return this; };
  P.schaduwbol = function (cx, cy, rx, ry, tinten, seed = 0, ruw = 0) { if (ruw) return bol.call(this, cx, cy, rx, ry, tinten, seed, ruw);
    for (let y = Math.floor(cy - ry - 2); y <= cy + ry + 2; y++) for (let x = Math.floor(cx - rx - 2); x <= cx + rx + 2; x++) { const a = (x - cx) / rx, b = (y - cy) / ry; if (a * a + b * b > 1.001) continue; const r = Math.hypot(a, b); if (r > 1) continue; const z = Math.sqrt(1 - r * r), l = (-a * .5 - b * .68 + z * .52); this.set(x, y, tinten[Math.max(0, Math.min(tinten.length - 1, Math.floor((l + 0 + .62) / 1.55 * tinten.length)))]); } return this; };
}
// Lang werk wordt in stukjes gedaan: `yield` zodra er 2,5 milliseconde om is. Op een trage computer zijn er dan gewoon meer stukjes.
D.G.beurt = () => { let t = performance.now(); return { om: () => performance.now() - t > 2.5, weer: () => { t = performance.now(); } }; };
D.G.lui = (id, vooraf, maker) => {
  const o = Object.assign(D.gebied[id] || (D.gebied[id] = {}), { id, keer: 0 }, vooraf); let loop = null, bezig = false, erbij = [], tekeningen = null, vers = [], oud = null;
  const VELD = ['grond', 'schoon', 'dingen', 'lampen', 'rook', 'bots', 'deuren', 'isWater', 'vast', 'pad', 'herken'];
  const PLAAT = ['c', 'stuk', 'beelden'], onthoud = l => { vers = l.map(d => [d, d.c, d.stuk, d.beelden]); };
  const klaar = v => { for (const k of VELD) delete o[k]; erbij = Object.keys(v).filter(k => !(k in o));
    // na vergeet: dezelfde dingen en lampen als eerst, met wat de makers eraan veranderden, alleen de plaatjes zijn nieuw
    if (oud && oud.leeg.length === v.dingen.length) { const nieuw = v.dingen; vers = nieuw.map((d, i) => { const [q, weg] = oud.leeg[i]; PLAAT.forEach((p, n) => { if (weg[n]) q[p] = d[p]; }); return [q, d.c, d.stuk, d.beelden]; }); v = { ...v, dingen: oud.dingen, lampen: oud.lampen }; } else { o.keer++; onthoud(v.dingen); }
    Object.assign(o, v, vooraf); o.af = true; loop = tekeningen = oud = null; };
  const stap = ms => { if (o.af) return true; if (bezig) return false; bezig = true; const T = D.T, begin = performance.now(); let q;   // yield 'zwaar': wat nu komt duurt lang, begin er niet meer aan als de beurt al bijna om is
     loop = loop || D.G.vooraf(id, maker); D.T = tekeningen = tekeningen || D.G.eenkeer(T); D.G.oud = oud; try { do q = loop.next(); while (!q.done && performance.now() < (q.value === 'zwaar' ? begin + ms * .4 : begin + ms)); } finally { bezig = false; D.T = T; D.G.oud = null; } if (q.done) klaar(q.value); return !!q.done; };
  const deur = () => { for (const k of VELD) Object.defineProperty(o, k, { configurable: true, enumerable: true, get: () => { stap(Infinity); return o[k]; }, set: v => { stap(Infinity); o[k] = v; } }); };
  deur(); o.alvast = stap;
  // weggooien om geheugen vrij te maken: doen, bewoners, tik, teken en onder blijven. Wie het gebied weer nodig heeft, laat het opnieuw tekenen.
  // De dingen, lampen en botsvlakken zelf blijven dezelfde (met d.weg, d.x en zo), alleen hun plaatjes gaan weg. Eigen plaatjes van een maker blijven.
  o.vergeet = () => { if (bezig) return false; loop = tekeningen = null; if (!o.af) return true; oud = { dingen: o.dingen, lampen: o.lampen, bots: o.bots, leeg: vers.map(([d, ...p]) => [d, PLAAT.map((k, n) => { const weg = p[n] !== undefined && d[k] === p[n]; if (weg) d[k] = null; return weg; })]) }; vers = [];
    for (const k of erbij) delete o[k]; o.af = false; erbij = []; deur(); return true; };
  return o;
};
// D.T, maar dezelfde tekening met dezelfde getallen wordt per gebied maar een keer gemaakt en daarna gedeeld.
// Wil je zelf nog iets bijtekenen op een plaatje, maak dan eerst een kopie.
// De zwaarste tekeningen krijgen elk een eigen beurt, voordat de rest begint. Staat er een niet (meer) in, dan wordt hij gewoon getekend als hij nodig is.
D.G.ZWAAR = { haven: [['vissershuis'], ['pakhuis'], ['veerhuis'], ['pont'], ['visboot'], ['den', 0], ['den', 1], ['den', 2]], akkers: [['kaathuis'], ['schuur'], ['minahuis'], ['molen', 0], ['molen', 1], ['molen', 2], ['molen', 3], ['hekwerk', 232, 134, { poort: 'onder' }], ['hekwerk', 116, 104, { poort: 'boven' }], ['hekwerk', 84, 88, { poort: 'onder' }]], bos: [['rotswand', 216, 1, 150], ['rotswand', 226, 2, 474], ['grot'], ['moeshuis'], ['brug', true], ['oudeboom', 0], ['oudeboom', 1], ['boskroon', 0], ['boskroon', 1], ['boskroon', 2], ['dodeboom']] };
// Een zware tekening die onderweg mag pauzeren: D.G.rustig('naam', function* (...) { ... yield; ... return canvas; }) maakt gewoon D.T.naam
D.G.rustig = (naam, maker) => { const f = D.T[naam] = (...a) => { const l = maker(...a); let q; do q = l.next(); while (!q.done); return q.value; }; f.rustig = maker; };
D.G.vooraf = function* (id, maker) { for (const [n, ...a] of D.G.ZWAAR[id] || []) if (D.T[n]) { if (D.T[n].stukjes) yield* D.T[n].stukjes(...a); else D.T[n](...a); yield 'zwaar'; } return yield* maker(); };
D.G.eenkeer = T => { const uit = Object.create(T), heb = new Map(), sleutel = (n, a) => n + a.map(b => b === undefined ? '?' : JSON.stringify(b)).join('|'), gewoon = (a, diep) => a === null || (typeof a === 'object' ? diep < 2 && (Array.isArray(a) || a.constructor === Object) && Object.values(a).every(b => gewoon(b, diep + 1)) : typeof a !== 'function');
  for (const n in T) if (typeof T[n] === 'function') uit[n] = (...a) => { if (!a.every(b => gewoon(b, 0))) return T[n](...a); const s = sleutel(n, a); if (!heb.has(s)) heb.set(s, T[n](...a)); return heb.get(s); };
  for (const n in T) if (T[n].rustig) uit[n].stukjes = function* (...a) { heb.set(sleutel(n, a), yield* T[n].rustig(...a)); };
  return uit; };
// afstand tot een rechthoek in pixels, binnen is negatief
D.G.vak = (x, y, x0, y0, x1, y1) => { const a = Math.max(x0 - x, x - x1), b = Math.max(y0 - y, y - y1); return a > 0 && b > 0 ? Math.hypot(a, b) : Math.max(a, b); };
D.G.lijnAf = (px, py, lijnen) => { let m = 1e9; for (const p of lijnen) for (let i = 1; i < p.length; i++) { const a = p[i - 1], b = p[i], dx = b[0] - a[0], dy = b[1] - a[1], t = Math.max(0, Math.min(1, ((px - a[0]) * dx + (py - a[1]) * dy) / (dx * dx + dy * dy))), d = Math.hypot(px - a[0] - t * dx, py - a[1] - t * dy); if (d < m) m = d; } return m; };

// Hetzelfde voor een heel vlak, blok voor blok: per blok van 16 bij 16 tellen alleen de lijnstukken mee die daar het dichtst bij kunnen zijn.
D.G.lijnVlak = function* (uit, W, H, lijnen, eraf) {
  const st = [], b = D.G.beurt(), B = 16, half = Math.hypot(B, B) / 2 + .01; for (const p of lijnen) for (let i = 1; i < p.length; i++) st.push([p[i - 1][0], p[i - 1][1], p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]]);
  if (!st.length) { uit.fill(1e9 - eraf); return; } const af = new Float64Array(st.length);
  const blok = (X, Y) => { const mx = X + B / 2, my = Y + B / 2; let m = 1e9; st.forEach(([ax, ay, dx, dy], n) => { const t = Math.max(0, Math.min(1, ((mx - ax) * dx + (my - ay) * dy) / (dx * dx + dy * dy))); af[n] = Math.hypot(mx - ax - t * dx, my - ay - t * dy); if (af[n] < m) m = af[n]; }); const mee = st.filter((q, n) => af[n] <= m + half * 2), x1 = Math.min(W, X + B), y1 = Math.min(H, Y + B);
    for (let y = Y; y < y1; y++) for (let x = X; x < x1; x++) { let k = Infinity, ka = 0, kb = 0; for (let n = 0; n < mee.length; n++) { const q = mee[n], dx = q[2], dy = q[3], t = Math.max(0, Math.min(1, ((x - q[0]) * dx + (y - q[1]) * dy) / (dx * dx + dy * dy))), a = x - q[0] - t * dx, c = y - q[1] - t * dy, d = a * a + c * c; if (d < k) { k = d; ka = a; kb = c; } } uit[y * W + x] = Math.hypot(ka, kb) - eraf; } };
  for (let Y = 0; Y < H; Y += B) for (let X = 0; X < W; X += B) { blok(X, Y); if (b.om()) { yield; b.weer(); } }
};

// o: w, h, water(x, y) en steen(x, y) in pixels afstand (onder nul is erin), paden, padBreed, gras (4 tinten), tint(x, y, kleur),
//    bloemen, bloemKans, seed, vul(k) zet de spullen neer, dicht(x, y) is extra ondoordringbaar, open(x, y) maakt water begaanbaar
D.G.maak = function* (o) {
  const W = o.w, H = o.h, T = D.T, n = D.fbm, s0 = o.seed || 0, ver = () => 999;
  const water = o.water || ver, steen = o.steen || ver, paden = o.paden || [], breed = o.padBreed || 11;
  const wat = new Float32Array(W * H), pad = new Float32Array(W * H), ste = new Float32Array(W * H);
  const tik = D.G.beurt(), vulrij = (a, f, y) => { for (let x = 0, i = y * W; x < W; x++, i++) a[i] = f(x, y); };
  if (!o.water) wat.fill(999); if (!o.steen) ste.fill(999); for (let y = 0; y < H; y++) { if (o.water) vulrij(wat, water, y); if (o.steen) vulrij(ste, steen, y); if (tik.om()) { yield; tik.weer(); } }
  yield* D.G.lijnVlak(pad, W, H, paden, breed); tik.weer();
  const op = (a, x, y) => a[Math.max(0, Math.min(H - 1, y | 0)) * W + Math.max(0, Math.min(W - 1, x | 0))];
  const dingen = [], bots = [], lampen = [], deuren = [], rook = [], schaduw = D.mk(W, H), sg0 = schaduw.getContext('2d', { willReadFrequently: true });
  // Schaduwen komen op een stapel en worden tussen twee stukjes door getekend, een zwart plaatje per tekening is genoeg. Wie sg vraagt, krijgt eerst de stapel leeg.
  const stapel = [], zwart = new Map(), silhouet = c => { let s = zwart.get(c); if (!s) { s = D.mk(c.width, c.height); const g = s.getContext('2d'); g.drawImage(c, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = '#000'; g.fillRect(0, 0, s.width, s.height); zwart.set(c, s); } return s; };
  const een = () => { const [c, x, y, ox, oy, laag] = stapel.shift(); sg0.save(); sg0.transform(1, 0, -.62, laag, x, y); sg0.drawImage(silhouet(c), -ox, -oy); sg0.restore(); }, sgNu = () => { while (stapel.length) een(); return sg0; };
  const leegmaken = function* () { tik.weer(); for (let n = 0; stapel.length;) { een(); if (++n % 8 === 0) { sg0.getImageData(0, 0, 1, 1); if (tik.om()) { yield; tik.weer(); } } } sg0.getImageData(0, 0, 1, 1); };
  const werp = (c, x, y, ox, oy, laag = .42) => { stapel.push([c, x, y, ox, oy, laag]); };
  const zet = (c, x, y, q = {}) => { const ox = q.ox ?? c.width >> 1, oy = q.oy ?? c.height - 2, ding = { c, x: x - ox, y: y - oy, voet: q.voet ?? y, wieg: q.wieg || 0, dobber: q.dobber || 0, naam: q.naam }; dingen.push(ding); if (q.schaduw !== false) werp(c, x, y - 1, ox, oy, q.laag); if (q.b) bots.push([x - q.b[0] / 2, y - q.b[1], q.b[0], q.b[1]]); return ding; };
  const lamp = (x, y, q = {}) => { const l = { x, y, r: 62, ...q }; lampen.push(l); return l; };
  const huis = (x, y, h, d = 80, naar) => { if (naar) deuren.push({ x: x + h.deur, y: y + 6, naar }); dingen.push({ c: h.c, x: x - h.ox, y: y - h.oy, voet: y, huis: 1, naam: h.naam }); const r = x + h.w / 2, sg = sgNu(); sg.fillStyle = '#000'; sg.beginPath(); sg.moveTo(r - 4, y); sg.lineTo(r + 30, y - 12); sg.lineTo(r + 34, y - d * .62); sg.lineTo(r, y - d * .7); sg.fill(); sg.fillRect(x - h.w / 2, y, h.w - 2, 3); bots.push([x - h.w / 2, y - 40, h.w, 42]); h.lichten.forEach(l => lampen.push({ x: x + l[0], y: y + l[1], r: 34, raam: 1 })); if (h.rook) rook.push([x + h.rook[0], y + h.rook[1]]); return h; };
  const vlak = (x, y, r) => { const i = Math.max(0, Math.min(H - 1, y | 0)) * W + Math.max(0, Math.min(W - 1, x | 0)); return pad[i] > r && wat[i] > r && ste[i] > r; };
  // vrij: is hier plek voor iets met straal r, ook niet voor of achter een huis
  const vrij = (x, y, r) => vlak(x, y, r + 3) && !(o.dicht && o.dicht(x, y)) && !naBots(x, y, r), naBots = (x, y, r) => { for (let i = 0; i < bots.length; i++) { const b = bots[i]; if (y > b[1] - r && x > b[0] - r - 8 && x < b[0] + b[2] + r + 8 && y < b[1] + b[3] + (b[2] > 60 ? 72 : r + 8)) return true; } return false; };
  // leeg: valt deze tekening nergens over een andere tekening heen? Ook niet erachter.
  const leeg = (c, x, y) => { const X = x - (c.width >> 1), Y = y - c.height + 2; const X1 = X + c.width, Y1 = Y + c.height; for (let i = 0; i < dingen.length; i++) { const d = dingen[i]; if (X1 > d.x && Y1 > d.y && X < d.x + d.c.width && Y < d.y + d.c.height) return false; } return true; };
  const p = new D.Doek(W, H), gr = (o.gras || ['#4b9552', '#58a453', '#68b256', '#7dc05c']).map(K), zd = ['#b98a5c', '#cfa06a', '#dfb67c', '#eecb94'].map(K), diep = (o.diep || ['#3b7fa8', '#4893b4', '#5fb0c2']).map(K);
  const isWater = new Uint8Array(W * H), k = { W, H, zet, lamp, huis, vrij, leeg, vlak, bots, dingen, lampen, p, op, wat, pad, ste, gr, zd, get sg() { return sgNu(); }, werp, isWater };
  { const v = o.vul(k); let t = performance.now(); const om = () => performance.now() - t > 1; while (!v.next().done) { if (om()) { yield 'zwaar'; t = performance.now(); } if (stapel.length > 24) { yield* leegmaken(); yield 'zwaar'; t = performance.now(); } } yield; yield* leegmaken(); zwart.clear(); }
  const muurH = 16;
  // Per pixel een kleur. Van achteren naar voren gedacht: water gaat over alles, dan steen, dan zand en oever, dan pad, en gras is wat overblijft.
  const d = p.d, L = Object.fromEntries('#a9785a #d4b27c #fff4d8 #f3dca4 #ecd096 #e4c488 #cfa872 #8a6a5a #e4c892 #8a7480 #ddd3c6 #d2c4b8 #c8bab2 #b9aba9 #aa9ca2 #9c8790 #5a5268 #f0e8da #d8cdc2 #3f6a5c #4a5a68 #4d4a63 #a3a2b0 #8d8ea0 #777a90 #4f7a62 #6a4d54 #7e5e5c #8f6e64 #a8e4e4'.split(' ').map(q => [q.slice(1), K(q)]));
  const mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t], fel = mix(gr[3], [220, 255, 150], .3), glans = diep.map(q => mix(q, [255, 255, 255], .14)), zand = o.zand, tint = o.tint, s1 = 1 + s0;
  const natte = (x, y, i, w) => { isWater[i] = 1; const opKade = y > muurH && wat[i - muurH * W] >= 0 && ste[i - muurH * W] < 0;
    if (opKade) { let hoog = 0; while (hoog < muurH && op(wat, x, y - hoog - 1) < 0) hoog++; isWater[i] = 2; const r = hoog >> 2, xx = x + (r & 1) * 6, u = xx % 12; if (hoog > 9 && R(x >> 1, y >> 1, 25) > .7) return L['4f7a62']; return hoog > 13 ? (R(x >> 2, y, 24) > .5 ? L['3f6a5c'] : L['4a5a68']) : hoog < 1 || hoog % 4 === 3 || u === 0 ? L['4d4a63'] : hoog % 4 === 0 ? L.a3a2b0 : R(xx / 12 | 0, r, 23) > .6 ? L['8d8ea0'] : L['777a90']; }
    if (op(wat, x, y - 7) >= 0) { isWater[i] = 2; return op(wat, x, y - 2) >= 0 ? L['6a4d54'] : R(x >> 2, y >> 1, 19) > .5 ? L['7e5e5c'] : L['8f6e64']; }
    if (y > muurH + 3 && (wat[i - 9 * W] >= 0 || (op(ste, x, y - muurH - 2) < 0 && op(wat, x, y - muurH - 2) >= 0)) && R(x >> 2, y, 26) > .35) return L.a8e4e4;
    const dw = w + (n(x / 18, y / 12, 29) - .5) * 22, q = dw < -34 ? 0 : dw < -13 ? 1 : 2; return R(x >> 3, y, 27) > .985 ? glans[q] : diep[q]; };
  const stenen = (x, y, w, pl) => { if (w >= 0 && w < 7) return w < 1 ? L['5a5268'] : w > 6 || ((op(wat, x, y + 8) < 0 || op(wat, x, y - 8) < 0 ? x : y) % 16 === 0) ? L['8a7480'] : w < 2.2 ? L.f0e8da : L.d8cdc2;          // dekstenen langs het water
    if (pl > -3) return L['9c8790']; const rij = Math.floor(y / 7), xx = x + (rij & 1) * 5 + Math.floor(R(0, rij, 15) * 4), col = Math.floor(xx / 11), u = xx - col * 11, t = y - rij * 7, q = R(col, rij, 16);
    if (u === 0 || t === 6 || ((u === 1 || u === 10) && (t === 0 || t === 5))) return q > .82 ? gr[1] : L['8a7480']; return t === 0 || u === 1 ? (q > .5 ? L.ddd3c6 : L.d2c4b8) : q > .75 ? L.c8bab2 : q > .3 ? L.b9aba9 : L.aa9ca2; };
  const droge = (x, y, i, w, pl) => { const zd0 = zand && pl > 0 ? zand(x, y) : 1e9, ruis = pad[i] < 6 || w < 14 || zd0 < 5 ? (n(x / 9, y / 9, 11) - .5) * 9 : 0, pd = pad[i] + ruis;   // ruis is hooguit 4,5: verder weg maakt hij niets uit
    if (pl < 1.5 && w > 0 && pd > 0) return gr[0];
    if (zd0 + ruis < 0) { if (w < 5) return L.cfa872; if (zd0 + ruis > -2) return L.d4b27c; if (R(x, y, 28) > .985) return L.fff4d8; const z = n(x / 14, y / 14, 12); return z > .55 ? L.f3dca4 : z > .4 ? L.ecd096 : L.e4c488; }
    if (pl > 0 && w + ruis * .7 < 10) return w < 2.5 ? L['8a6a5a'] : R(x >> 1, y >> 1, 18) > .8 ? L.e4c892 : L.d4b27c;
    if (pd < 0) { if (R(x >> 1, y >> 1, 13) > .985) return L.a9785a; if (pd > -2.2) return zd[0]; const z = n(x / 14, y / 14, 12); return zd[z > .58 ? 3 : z > .38 ? 2 : 1]; }
    let c; if (R(x, y, 3) > .985) c = gr[0]; else if (R(x, y, 4) > .99) c = fel; else { const v = n(x / 46, y / 46, s1) + (R(x >> 1, y, 2) - .5) * .07; c = gr[v > .62 ? 3 : v > .5 ? 2 : v > .36 ? 1 : 0]; }
    if (tint) c = tint(x, y, c); return pd < 1.4 ? mix(c, gr[0], .8) : c; };
  const verf = y => { for (let x = 0, i = y * W, j = i * 4; x < W; x++, i++, j += 4) { const w = wat[i], pl = ste[i], c = w < 0 ? natte(x, y, i, w) : pl < 0 ? stenen(x, y, w, pl) : droge(x, y, i, w, pl); d[j] = c[0]; d[j + 1] = c[1]; d[j + 2] = c[2]; d[j + 3] = 255; } };
  tik.weer(); for (let y = 0; y < H; y++) { verf(y); if (tik.om()) { yield; tik.weer(); } }
  const opGras = (x, y) => x > 2 && y > 2 && x < W - 6 && y < H - 5 && op(pad, x, y) > 6 && op(wat, x, y) > 12 && op(wat, x + 3, y + 3) > 12 && op(ste, x, y) > 4 && op(ste, x + 3, y + 3) > 4 && !(o.kaal && o.kaal(x, y)) && !(o.zand && o.zand(x, y) < 6);
  const pluk = o.pluk || ['#3f8650', '#94d066', '#4b9552'], maat = W * H / 896000;
  for (let i = 0; i < 5200 * maat; i++) { if (!(i & 63) && tik.om()) { yield; tik.weer(); } const x = R(i, 1, 70 + s0) * W | 0, y = R(i, 2, 70 + s0) * H | 0; if (!opGras(x, y)) continue; const d = R(i, 3, 70) > .5; [[0, 0], [1, 1], [2, 0], [3, 1], [1, 2], [2, 2]].forEach(([a, b]) => p.set(x + a, y + b, d ? pluk[0] : pluk[1])); if (!d) p.set(x + 1, y + 3, pluk[2]); }
  // geen bloem half onder een ding op de grond
  const onder = (x, y) => bots.some(b => x > b[0] - 4 && x < b[0] + b[2] + 4 && y > b[1] - 5 && y < b[1] + b[3] + 4) || dingen.some(d => d.c.height < 40 && d.voet > 2 && x > d.x - 3 && x < d.x + d.c.width + 3 && y > d.y - 4 && y < d.y + d.c.height + 3);
  const bk = o.bloemen || [['#fff4d8', '#f4b63c'], ['#f7a0b0', '#fff0c8'], ['#a9a4f0', '#fff0c8'], ['#ffd95e', '#d98a30'], ['#f4695c', '#ffe08a']];
  for (let i = 0; i < 2200 * maat; i++) { if (!(i & 31) && tik.om()) { yield; tik.weer(); } const x = R(i, 1, 71 + s0) * W | 0, y = R(i, 2, 71 + s0) * H | 0; if (!opGras(x, y) || n(x / 50, y / 50, 72 + s0) < (o.bloemKans ?? .56) || onder(x, y)) continue; const f = bk[Math.floor(n(x / 90, y / 90, 73) * 5 + R(i, 4, 71) * 1.4) % bk.length]; p.set(x, y + 2, pluk[0]); p.set(x, y + 3, pluk[0]); [[0, -1], [-1, 0], [1, 0], [0, 1]].forEach(([a, b]) => p.set(x + a, y + b, f[0])); p.set(x, y, f[1]); }
  yield; if (o.na) o.na(k);
  // de schaduw gaat in stroken van 32 hoog over de grond, niet over het water
  yield* leegmaken(); const grond = D.mk(W, H), g = grond.getContext('2d'), alles = new ImageData(d, W, H), SH = 32, strook = D.mk(W, SH), bg = strook.getContext('2d', { willReadFrequently: true }); g.globalAlpha = .3; tik.weer();
  for (let y = 0; y < H; y += SH) { const h = Math.min(SH, H - y), q = sg0.getImageData(0, y, W, h); let iets = 0; for (let i = 0, j = y * W; i < W * h; i++, j++) if (q.data[i * 4 + 3]) { if (isWater[j]) q.data[i * 4 + 3] = 0; else iets = 1; }
    g.putImageData(alles, 0, 0, 0, y, W, h); if (iets) { bg.globalCompositeOperation = 'copy'; bg.clearRect(0, 0, W, SH); bg.putImageData(q, 0, 0); bg.globalCompositeOperation = 'source-in'; bg.fillStyle = '#1b2a63'; bg.fillRect(0, 0, W, SH); g.drawImage(strook, 0, y); } if (tik.om()) { yield; tik.weer(); } }
  g.globalAlpha = 1; schaduw.width = strook.width = 0;
  dingen.sort((a, b) => a.voet - b.voet);
  yield;
  // Waar je niet kunt lopen, een keer uitgerekend. Een gat waar Gloop net niet of net wel in past is een val:
  // alles waar geen vak van 17 bij 10 in kan is dicht, en ook alles wat je vanaf het begin niet kunt bereiken.
  const [sx, sy] = o.start || [W >> 1, H >> 1], muur = new Uint8Array(W * H);
  tik.weer(); for (let y = 0; y < H; y++) { if (tik.om()) { yield; tik.weer(); } for (let x = 0; x < W; x++) { const i = y * W + x; if (x < 10 || y < 20 || x > W - 10 || y > H - 6 || (wat[i] < 3 && !(o.open && o.open(x, y))) || (o.dicht && o.dicht(x, y))) muur[i] = 1; } }
  // de rand is open op de plek waar je het gebied uit loopt
  for (const q of o.randen || []) for (let y = Math.max(0, q.y - 14); y < Math.min(H, q.y + 14); y++) for (let x = Math.max(0, q.x - 24); x < Math.min(W, q.x + 24); x++) if (wat[y * W + x] >= 3 || (o.open && o.open(x, y))) muur[y * W + x] = 0;
  // de hulplijsten mogen weg: wie k bewaart, houdt ze niet vast
  yield; k.wat = k.pad = k.ste = k.p = k.isWater = null; p.d = p.b32 = null; stapel.length = 0;
  const vakken = D.G.oud ? D.G.oud.bots : bots; return { W, H, grond, schoon: grond, dingen, lampen, rook, bots: vakken, deuren, isWater, naam: o.naam, ...yield* D.G.lopen(W, H, muur, vakken, sx, sy, (o.randen || []).map(q => q.kom)) };
};
// los van D.G.maak, zodat vast, pad en herken alleen vasthouden wat ze echt nodig hebben
D.G.lopen = function* (W, H, muur, bots, sx, sy, ook) { let kaart = yield* D.G.loopkaartRustig(W, H, muur, bots, sx, sy, ook);
  // herken: opnieuw uitrekenen als er een botsvlak bij kwam of weg ging
  return { vast: (x, y) => x < 0 || y < 0 || x >= W || y >= H || kaart.dicht[(y | 0) * W + (x | 0)] === 1, pad: (a, b, c, d) => D.G.route(kaart, a, b, c, d), herken: () => { kaart = D.G.loopkaart(W, H, muur, bots, sx, sy, ook); } }; };
// een bosrand of losse bomen: lijst van soorten, kans(x, y) van 0 tot 1
D.G.bomen = (k, o) => { const uit = [], min = o.min || 30; for (let i = 0; i < (o.pogingen || 2600); i++) { const x = R(i, 1, o.seed) * k.W | 0, y = 40 + R(i, 2, o.seed) * (k.H - 20) | 0; if (!k.vlak(x, y, 17) || !k.vlak(x, y + 6, 10) || R(i, 3, o.seed) > o.kans(x, y) || uit.some(b => Math.abs(b[0] - x) < min && Math.hypot(b[0] - x, (b[1] - y) * 1.5) < min) || !k.vrij(x, y, 14)) continue;
  // de kruin mag nooit over spullen of over een pad hangen
  if (k.bots.some(b => b[0] < x + 36 && b[0] + b[2] > x - 36 && b[1] + b[3] > y - 84 && b[1] < y + 10) || [-22, 0, 22].some(a => [20, 45, 66].some(h => y - h > 0 && k.op(k.pad, x + a, y - h) < 0)) || k.dingen.some(d => d.naam === 'riet' && d.x < x + 28 && d.x + 20 > x - 28 && d.y < y && d.y + 28 > y - 74)) continue; uit.push([x, y]); } uit.forEach(([x, y], i) => { const c = o.kies(x, y, i); k.zet(c, x, y, { oy: c.height - 5, b: [12, 8], wieg: 1, laag: .4, naam: 'boom' }); }); return uit; };

// loopkaart en route, hetzelfde idee als in 20-wereld.js, maar voor elk gebied
D.G.loopkaart = (...a) => { const l = D.G.loopkaartRustig(...a); let q; do q = l.next(); while (!q.done); return q.value; };
// ook: andere plekken waar je binnenkomt en die je vanaf het begin niet lopend haalt, zoals de overkant van de rivier
D.G.loopkaartRustig = function* (W, H, muur, bots, sx, sy, ook = []) {
  const BW = 17, BH = 10, tik = D.G.beurt(), vol = muur.slice(); for (const [bx, by, bb, bh] of bots) for (let y = Math.max(0, Math.floor(by)); y < H && y < by + bh; y++) { const a = Math.max(0, Math.floor(bx)), z = Math.min(W, Math.ceil(bx + bb)); if (z > a) vol.fill(1, y * W + a, y * W + z); }
  // past: hier past een leeg vak van 17 bij 10 met deze pixel linksboven. Van onder naar boven geteld.
  const past = new Uint8Array(W * H), hoog = new Uint16Array(W), pasrij = y => { for (let x = W - 1, i = y * W + x, vrij = 0; x >= 0; x--, i--) { vrij = vol[i] ? 0 : vrij + 1; hoog[x] = vrij >= BW ? hoog[x] + 1 : 0; if (hoog[x] >= BH) past[i] = 1; } };
  for (let y = H - 1; y >= 0; y--) { pasrij(y); if (tik.om()) { yield; tik.weer(); } }
  const plek = (sx, sy) => { for (let r = 0; r < 60; r++) for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { const x = sx - (BW >> 1) + i, y = sy - BH + j; if (x >= 0 && y >= 0 && x < W && y < H && past[y * W + x] === 1) return y * W + x; } return -1; };
  // vollopen vanaf het begin, een hele rij tegelijk: 2 is bereikt
  const rij = [[sx, sy], ...ook].map(q => plek(...q)).filter(q => q >= 0), loop = s => { if (past[s] !== 1) return; const y0 = s - s % W; let a = s, z = s; while (a > y0 && past[a - 1] === 1) a--; while (z < y0 + W - 1 && past[z + 1] === 1) z++; past.fill(2, a, z + 1); for (const e of [-W, W]) if (a + e >= 0 && a + e < past.length) for (let i = a + e, was = 0; i <= z + e; i++) { const nu = past[i] === 1; if (nu && !was) rij.push(i); was = nu; } };
  for (let k = 0; rij.length; k++) { loop(rij.pop()); if (!(k & 15) && tik.om()) { yield; tik.weer(); } }
  const dicht = new Uint8Array(W * H).fill(1), nog = new Uint8Array(W), openrij = y => { for (let x = 0, i = y * W, q = 0; x < W; x++, i++) { nog[x] = past[i] === 2 ? BH : nog[x] ? nog[x] - 1 : 0; q = nog[x] ? BW : q - 1; if (q > 0) dicht[i] = 0; } };
  for (let y = 0; y < H; y++) { openrij(y); if (tik.om()) { yield; tik.weer(); } }
  // rooster van 8 bij 8 voor de bewoners
  const B = W >> 3, L = H >> 3, rooster = new Uint8Array(B * L); for (let j = 0; j < L; j++) for (let i = 0; i < B; i++) { if (!i && tik.om()) { yield; tik.weer(); } const x = i * 8 + 4, y = j * 8 + 4; let q = 0; for (let a = -9; a <= 9 && !q; a += 3) for (const c of [1, 3, 6]) if (x + a < 0 || x + a >= W || dicht[Math.max(0, y - c) * W + x + a]) { q = 1; break; } rooster[j * B + i] = q; }
  return { dicht, rooster, B, L };
};
D.G.route = ({ rooster, B, L }, x0, y0, x1, y1) => {
  const cel = (x, y) => { let b = -1, m = 1e9; const I = x >> 3, J = y >> 3; for (let j = J - 4; j <= J + 4; j++) for (let i = I - 4; i <= I + 4; i++) { if (i < 0 || j < 0 || i >= B || j >= L || rooster[j * B + i]) continue; const d = (i * 8 + 4 - x) ** 2 + (j * 8 + 4 - y) ** 2; if (d < m) { m = d; b = j * B + i; } } return b; };
  const a = cel(x0, y0), z = cel(x1, y1); if (a < 0 || z < 0) return null; const van = new Int32Array(B * L).fill(-1), rij = [z]; van[z] = z;
  for (let k = 0; k < rij.length && van[a] < 0; k++) { const c = rij[k], i = c % B; for (const d of [1, -1, B, -B]) { const q = c + d; if (q < 0 || q >= van.length || van[q] >= 0 || rooster[q] || (d === 1 && i === B - 1) || (d === -1 && i === 0)) continue; van[q] = c; rij.push(q); } }
  if (van[a] < 0) return null; const punt = c => [c % B * 8 + 4, (c / B | 0) * 8 + 4], uit = [punt(a)]; for (let c = a; c !== z;) { c = van[c]; uit.push(punt(c)); } return uit;
};
