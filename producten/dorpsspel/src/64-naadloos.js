// Het dorp loopt aan de linkerkant door in de akkers, zonder zwart beeld. S.oord en S.kamer blijven 'akkers', net als eerst.
// Bij de rand tekenen we het buurgebied ernaast (zodra de akkers getekend zijn), ook als er nog een boom over het pad ligt. Wie over de streep loopt
// krijgt andere getallen, maar blijft op het scherm op dezelfde plek. Oversteken kan als de weg open is (D.reis.open('akkers')), of als S.naad = 1:
// dan ligt de boom er nog, maar kun je er met Kaat onderdoor (dag 2, onderaan dit bestand).
//   m.mee = 1            deze bewoner loopt met Gloop mee. Hij houdt altijd de getallen van het gebied waar Gloop is, ook als hij al voorbij de streep loopt,
//                        en gaat mee over zodra Gloop oversteekt. Laat hem lopen met D.naad.stap(m, x, y, snelheid, dt), dat kijkt niet naar botsen
//   D.naad.plek(x, y)    een plek op de akkers, in dorpsgetallen
//   D.naad.aan()         kun je nu naadloos oversteken
D.naad = (() => {
  const M = D.motor, { S, ik, hond } = M, w = D.wereld, A = D.gebied.akkers, R = D.reis, W = D.W, H = D.H, OX = 1100, OY = 486, STREEP = 20, HOOG = 842;
  const klem = (v, a, b) => Math.max(a, Math.min(b, v)), glad = t => (t = klem(t, 0, 1), t * t * (3 - 2 * t)), nacht = () => S.stap[0] === 'n';
  // het varkenshok staat vlak achter de streep, en de bosrand van het dorp groeide er dwars overheen. Die bomen gaan weg, en het hek houdt je tegen
  { const PEN = [1062 - OX, 198 + OY, 1150 - OX, 312 + OY], raakt = d => !d.naam && !d.huis && d.c && d.c.width < 70 && d.x < PEN[2] && d.x + d.c.width > PEN[0] && d.y < PEN[3] - 8 && d.voet > PEN[1] && d.voet < 812; for (const d of w.dingen.filter(raakt)) { const v = w.bots.findIndex(b => b[2] < 16 && b[3] < 12 && Math.abs(b[1] + b[3] - d.voet) < 6 && Math.abs(b[0] + b[2] / 2 - d.x - d.c.width / 2) < 8); if (v >= 0) w.bots.splice(v, 1); w.dingen.splice(w.dingen.indexOf(d), 1); } w.bots.push([PEN[0], PEN[1] + 12, PEN[2] - PEN[0], 88]); }
  let zacht = 0; const zie = () => S.fase === 'spel' && !!A.af, aan = () => zie() && !!(S.open?.akkers || S.naad), inA = () => S.kamer === 'akkers' && S.oord === 'akkers', inD = () => !S.kamer, bij = () => zie() && (inA() || inD());
  // hoe ver het beeld over de rand mag: helemaal bij het pad, verder weg langzaam niets
  const ruimte = y => (W / 2 + 24) * glad(zacht) * glad((250 - Math.abs(y - (inA() ? HOOG - OY : HOOG))) / 130);
  const beeldX = (kx, b = W) => { D.naad.sx = S.oord === 'akkers' ? OX : 0; const g = bij() ? ruimte(ik.y) : 0, h = S.oord ? D.gebied[S.oord] : w; return Math.max(inD() ? -g : 0, Math.min(h.W - b + (inA() ? g : 0), kx - b / 2)); };
  const beeldY = (ky, b = H) => { const h = S.oord ? D.gebied[S.oord] : w, g = bij() ? glad((420 - Math.abs(ik.x - (inA() ? OX + STREEP : STREEP))) / 300) * glad(zacht) : 0; const y = Math.max(0, Math.min(h.H - b + (inD() ? 40 * g : 0), ky - b / 2)); if (b === H) boven = y; return y; }; let boven = 0;

  // ---- de grond ernaast. Wat bij geen van beide hoort, is bos
  let bos = null, band = null;
  const STUK = [[-700, -20, 760, 520], [-20, 1000, 720, 380]];                                  // in dorpsgetallen: boven de akkers, en onder het dorp
  const maakBos = () => bos = STUK.map(([x0, y0, b, h], n) => { const c = D.mk(b, h), g = c.getContext('2d'), gr = ['#4b9552', '#58a453', '#68b256'], l = [], T = D.T, soort = [T.boom(1), T.boom(2), T.boom(3), T.den(0), T.den(1), T.boom(4)]; g.fillStyle = gr[0]; g.fillRect(0, 0, b, h);
    for (let y = 0; y < h; y += 2) for (let x = 0; x < b; x += 2) { const v = D.fbm((x + x0) / 40, (y + y0) / 40, 77); if (v > .42) { g.fillStyle = gr[v > .56 ? 2 : 1]; g.fillRect(x, y, 2, 2); } }
    for (let i = 0; i < 1500; i++) { const x = D.hash(i, 1, 640 + n) * b, y = 30 + D.hash(i, 2, 640 + n) * (h + 30); if (l.some(q => Math.hypot(q[0] - x, (q[1] - y) * 1.5) < 27)) continue; l.push([x, y, i]); }
    l.sort((p, q) => p[1] - q[1]).forEach(([x, y, i]) => { const t = soort[i % 6]; g.fillStyle = 'rgba(27,42,99,.28)'; g.beginPath(); g.ellipse(x - 8, y - 2, 20, 7, 0, 0, 7); g.fill(); g.drawImage(t, Math.round(x - t.width / 2), Math.round(y - t.height + 5)); }); return c; });
  // op de streep lopen de twee kleuren gras korrelig in elkaar over, veertig pixels breed
  const maakBand = () => { const h = w.H - OY, a = D.mk(40, h), q = a.getContext('2d'); q.drawImage(A.grond, OX, 0, 40, h, 0, 0, 40, h); const d = q.getImageData(0, 0, 40, h); for (let y = 0; y < h; y++) for (let x = 0; x < 40; x++) { const t = x / 40 + (D.fbm(x / 9, y / 9, 78) - .5) * .7 + (D.hash(x, y, 79) - .5) * .3; if (t > .5) d.data[(y * 40 + x) * 4 + 3] = 0; } q.putImageData(d, 0, 0); const c = D.mk(40, h), g = c.getContext('2d'); g.drawImage(S.schoon ? w.schoon : w.grond, 0, OY, 40, h, 0, 0, 40, h); g.drawImage(a, 0, 0); c.schoon = S.schoon; return band = c; };
  const grond = (g, cx, cy) => { if (!bij()) return; const u = inA() ? cx - OX : cx, v = inA() ? cy + OY : cy; if (u > 60 || u + W < -60) return; if (!bos) maakBos(); if (!band || band.schoon !== S.schoon) maakBand();
    if (inD()) { STUK.forEach(([x, y], i) => { if (i) { if (v + H > w.H) { g.save(); g.beginPath(); g.rect(0, w.H - v, W, H); g.clip(); g.drawImage(bos[i], x - u, y - v); g.restore(); } } else if (u < 0) { g.save(); g.beginPath(); g.rect(0, 0, -u, H); g.clip(); g.drawImage(bos[i], x - u, y - v); g.restore(); } }); if (u < 0) { g.save(); g.beginPath(); g.rect(0, 0, -u, H); g.clip(); g.drawImage(A.grond, -OX - u, OY - v); g.restore(); } }
    else if (u + W > 0) { const x = Math.max(0, STREEP + 20 - u); g.save(); g.beginPath(); g.rect(x, 0, W, H); g.clip(); if (v + H > w.H - 20) g.drawImage(bos[1], STUK[1][0] - u, STUK[1][1] - v); g.drawImage(S.schoon ? w.schoon : w.grond, -u, -v); g.restore(); }
    g.drawImage(band, -u, OY - v); };
  const onder = R.onder; R.onder = (g, cx, cy) => { grond(g, cx, cy); onder(g, cx, cy); };

  // ---- de spullen, lampen en mensen ernaast. Een buurding kijkt door naar het echte ding, dus wat daar verandert zie je hier ook
  const buur = (d, dx, dy) => Object.defineProperties(Object.create(d), { ...(d.nacht ? { c: { get: () => inD() && A.aan > .5 ? d.nacht : d.c } } : {}), x: { get: () => d.x + dx }, y: { get: () => d.y + dy }, voet: { get: () => d.voet < 10 ? d.voet : d.voet + dy }, door: { value: 0, writable: true }, van: { value: d }, dx: { value: dx }, dy: { value: dy } });
  // wat beweegt (kippen, een kar) schuift mee in de volgorde: bijna alles staat al goed, dus dit kost niets
  const netjes = l => { let v = -1e9; for (let i = 0; i < l.length; i++) { const d = l[i], q = d.voet; if (q >= v) { v = q; continue; } let j = i; while (j && l[j - 1].voet > q) { l[j] = l[j - 1]; j--; } l[j] = d; } };
  let keer = 0; const lijst = {}; const samen = (naam, h) => { const dorp = h === w, b = dorp ? A : w, dx = dorp ? -OX : OX, dy = dorp ? OY : -OY, l = lijst[naam + dorp]; if (l && l.a === h[naam] && l.n === h[naam].length && l.m === b[naam].length && l.b === b[naam]) { if (naam === 'dingen' && !(++keer & 3)) netjes(l.uit); return l.uit; }
    const mag = d => dorp ? d.x > OX - W / 2 - 200 : d.x < W / 2 + 110, uit = [...h[naam], ...b[naam].filter(d => mag(d)).map(d => naam === 'lampen' && d.raam ? Object.defineProperty(buur(d, dx, dy), 'dingen', { get: () => samen('dingen', h) }) : buur(d, dx, dy))]; if (naam === 'dingen') uit.sort((p, q) => p.voet - q.voet); lijst[naam + dorp] = { a: h[naam], b: b[naam], n: h[naam].length, m: b[naam].length, uit }; return uit; };
  const naast = cx => bij() && (inD() ? cx < 60 : cx > OX - W - 60);
  // alleen wat in beeld staat, dan kost het buurgebied zo weinig mogelijk
  const nu = [], dingen = (h, cx) => { if (!naast(cx)) return h.dingen; const l = samen('dingen', h), cy = boven; nu.length = 0; for (let i = 0; i < l.length; i++) { const d = l[i], o = d.van || d; if (o.weg) continue; const x = (d.van ? o.x + d.dx : o.x) - cx; if (x > W) continue; const y = (d.van ? o.y + d.dy : o.y) - cy; if (y > H + 2) continue; const c = o.c || d.c; if (x + c.width < 0 || y + c.height < -2) continue; nu.push(d); } return nu; }, lampen = (h, cx) => naast(cx) ? samen('lampen', h) : h.lampen;
  const mensen = cx => { if (!naast(cx)) return []; const d = inD(), dx = d ? -OX : OX, dy = d ? OY : -OY; const daar = o => (d ? o.kamer === 'akkers' : !o.kamer) && o.x + dx > cx - 40 && o.x + dx < cx + W + 40; return [...S.mensen.filter(m => !m.binnen && daar(m)).map(m => ({ voet: m.y + dy, m: buur(m, dx, dy) })), ...S.los.filter(o => daar(o) && !o.vl && !o.bij && !o.dak).map(o => ({ voet: o.y + dy, d: buur(o, dx, dy) }))]; };

  // ---- over de streep
  const plek = (x, y) => [x - OX, y + OY];
  const lopend = (m, x, y, v, dt) => { const a = x - m.x, b = y - m.y, l = Math.hypot(a, b); m.wacht = Math.max(m.wacht || 0, .3); m.route = null; if (l < 1.5) { m.loopt = false; return true; } const s = Math.min(l, v * dt); m.x += a / l * s; m.y += b / l * s; M.kijk(m, a, b); m.f += dt * v / 5; m.loopt = true; return false; };
  const over = naar => { const x = ik.x, y = ik.y, r = ik.r, l = ik.links, hx = hond.x, hy = hond.y, b = S.ballon, f = S.fx, rook = S.rook, dx = naar ? OX : -OX, dy = naar ? -OY : OY, was = S.mensen.filter(m => m.mee && !m.binnen && (m.kamer || null) === (naar ? null : 'akkers')).map(m => [m, m.x, m.y, m.r, m.links]);
    R.aan(naar); Object.assign(ik, { x: x + dx, y: y + dy, r, links: l, loopt: true }); if (!D.vrijNu(ik.x, ik.y)) [ik.x, ik.y] = M.zoekVrij(ik.x, ik.y); Object.assign(hond, { x: hx + dx, y: hy + dy, route: null, wacht: 0 }); S.drempel = null; S.zwart = 0; S.wachtOp = null;
    // wie met je meeloopt gaat mee over, op precies dezelfde plek in beeld
    for (const [m, X, Y, mr, ml] of was) Object.assign(m, { x: X + dx, y: Y + dy, r: mr, links: ml, kamer: naar, gebied: naar, geleend: naar ? m.geleend || m.plekken[0].slice(0, 2) : null, bron: null, binnen: false, route: null });
    S.fx = f.map(q => ({ ...q, x: q.x + dx, y: q.y + dy })); S.rook = rook.map(q => ({ ...q, x: q.x + dx, y: q.y + dy })); S.ballon = b.filter(q => q.o === ik || q.o === hond || q.o.mee); naOver?.(naar); }; let naOver = null;
  // 's nachts in de eerste dagen blijf je in het dorp, behalve als het verhaal je naar de akkers stuurt
  const mag = () => !nacht() || S.dag >= 5 || D.dagen?.[S.stap]?.overal;
  const rand = R.WEG.akkers, oudD = rand.dorp.rand, oudA = rand.daar.rand; let nee = 0; rand.dorp.rand = (x, y) => !aan() && mag() && oudD(x, y); rand.daar.rand = (x, y) => !aan() && oudA(x, y);
  rand.dorp.uit = [24, 824]; rand.daar.uit = [1140, 338];
  // sta je in het dorp vlak bij de rand, dan leven de akkers alvast: dieren lopen, en deuren staan zoals ze straks ook staan
  const leef = dt => D.naad.alsof(() => A.tik?.(dt, S, M));
  // de boom over het pad (20-wereld.js) laat je door zolang S.naad aan staat. Daarna ligt hij weer dicht
  const u = w.uitgang.akkers, STAM = u.wat[0].vak; w.uitgang.onderdoor = { x: u.x, y: u.y, open: false, wat: [] };
  const boom = () => { const door = u.open || S.naad && A.af, i = w.bots.indexOf(STAM); if (door ? i < 0 : i >= 0) return; if (door) w.bots.splice(i, 1); else w.bots.push(STAM); w.zetUit('onderdoor', !w.uitgang.onderdoor.open); };
  // de akkers worden vast getekend terwijl je praat, stilstaat of binnen bent, en een klein beetje tijdens het lopen
  const tik = R.tik; R.tik = dt => { tik(dt); if (!A.af && S.fase === 'spel' && !S.oord && !S.zwart && !S.wachtOp) A.alvast(ik.loopt && !D.praatNu() ? 1 : 2); zacht = zie() ? S.zwart ? 1 : Math.min(1, zacht + dt * .8) : 0; boom(); };
  // een opgeslagen spel begint met de akkers af, zodat het beeld bij de rand meteen goed staat
  if (D.vanaf0) { const v0 = D.vanaf0; D.vanaf0 = (...q) => { const r = v0(...q); A.alvast(Infinity); return r; }; }
  // alleen bij het pad kun je oversteken. Tussen de bomen erboven en eronder houdt het gebied gewoon op
  const opPad = y => y > 806 && y < 926;
  const stap = R.stap; R.stap = dt => { nee -= dt; if (!S.zwart && aan() && inD() && ik.x < 420) leef(dt); if (!S.zwart && aan()) { if (inD() && ik.x <= 28.9) { if (!opPad(ik.y)) ik.x = 29; else if (mag() && !D.naad.dicht?.()) over('akkers'); else { ik.x = 29; if (nee <= 0) { nee = 6; M.denk(D.naad.dicht?.() || 'Niet nu. Het is nacht.'); } } } else if (inA() && ik.x >= OX + 35) { if (opPad(ik.y + OY)) over(null); else ik.x = OX + 34; } } return stap(dt); };
  const kansen = R.kansen; R.kansen = k => kansen(S.naad ? (o, ...a) => { if (o !== u) k(o, ...a); } : k);
  // de pijl: ligt het doel aan de andere kant van de streep, dan in getallen van dit gebied. via: waar je de streep over gaat
  let ruw = null; const wijs = R.wijs; R.wijs = d => { ruw = d?.[2] || null; return wijs(d); };
  const wijzer = p => { if (!aan() || !ruw) return p; const g = ruw[2] && ruw[2] !== 'dorp' ? ruw[2] : null; if (inA() && p[0] === rand.daar.uit[0] && p[1] === rand.daar.uit[1]) { const q = g && g !== 'akkers' ? R.WEG[g]?.dorp.uit : ruw; return q ? [q[0] + OX, q[1] - OY] : p; } return inD() && g === 'akkers' && p[0] === rand.dorp.uit[0] && p[1] === rand.dorp.uit[1] ? plek(ruw[0], ruw[1]) : p; };
  const via = p => !aan() ? null : inA() && p[0] > OX + 36 ? [OX + 30, 357] : inD() && p[0] < 20 ? [30, 842] : null;
  // iets laten doen alsof Gloop op de akkers staat, terwijl hij nog in het dorp is
  const alsof = f => { const x = ik.x, y = ik.y; S.kamer = S.oord = 'akkers'; ik.x = x + OX; ik.y = y - OY; try { return f(); } finally { S.kamer = S.oord = null; ik.x = x; ik.y = y; } };
  return { wijzer, via, aan, zie, beeldX, beeldY, dingen, lampen, mensen, stap: lopend, plek, over, alsof, opOver: f => { naOver = f; }, dicht: null, sx: 0, OX, OY };
})();

// Dag 2: met Kaat onder de boom door naar haar erf, en 's avonds met Kaat en Mina weer terug. 46-w2.js deed dat met een zwart beeld (S.w2.f 'zwart').
// Dat moment vangen we hier op: S.w2.f blijft 'loop' en S.w2.door telt langs welke plek Kaat al is. Alles staat in S, dus laden halverwege gaat goed.
(() => {
  const M = D.motor, { S, ik, wie } = M, N = D.naad, A = D.gebied.akkers, E = D.w2erf, T = D.dagen, { OX, OY } = N; if (!E || !T.w2mee) return;
  // boven de houtstapel langs en onder de stam door. In dorpsgetallen
  const HEEN = [[120, 826], [54, 828], [4, 840], [-26, 841]], TERUG = [[4, 840], [54, 828], [120, 826], [150, 810]];
  const meelopen = (ids, l, dt) => { const q = S.w2, k = wie[ids[0]], ax = S.oord ? OX : 0, ay = S.oord ? -OY : 0, ver = Math.hypot(k.x - ik.x, k.y - ik.y) > 96; ids.forEach((id, i) => { const m = wie[id]; m.mee = 1; if (S.staat) delete S.staat[id]; if (ver) { m.loopt = false; m.wacht = .3; M.kijk(m, ik.x - m.x, ik.y - m.y); return; } const n = 'door' + (i || ''), p = l[Math.min(l.length, q[n] || 1) - 1]; if (N.stap(m, p[0] + ax + (i ? 20 : 0), p[1] + ay - (i ? 4 : 0), i ? 48 : 46, dt) && (q[n] || 1) < l.length) q[n] = (q[n] || 1) + 1; }); };
  const uit = () => { delete S.w2.door; delete S.w2.door1; wie.kaat.mee = wie.mina.mee = 0; };
  const { tik: heen } = T.w2mee, { tik: terug } = T.w2thuis;
  T.w2mee.tik = dt => { const q = S.w2 ||= { f: 'start', t: 0 };
    if (!S.oord && q.f === 'buk' && q.t + dt > 3.35) { if (!A.af) { A.alvast(12); q.t = 3; return; } q.f = 'loop'; q.t = 0; q.door = 1; q.oud ||= JSON.stringify(S.gebied?.akkers || null); }
    // was Gloop haar voor, dan staat Kaat nog in het dorp als hij al op het erf is. Ze loopt dan gewoon door tot ze er ook is, hoe ver hij ook weg is
    if (S.oord === 'akkers' && q.f === 'erf' && wie.kaat.kamer === 'akkers' && wie.kaat.x > 1100) { const k = wie.kaat; S.mee = null; if (S.staat) delete S.staat.kaat; const p = k.x > 1158 ? [1154, 342] : k.x > 1106 ? [1104, 354] : [1092, 354]; N.stap(k, p[0], p[1], 72, dt); if (k.x <= 1100) D.zet('kaat', k.x, k.y, 'rechts', true); return; }
    if (S.oord || !q.door) return heen(dt); S.naad = 1; q.t += dt; E.begin(); meelopen(['kaat'], HEEN, dt);
    // Mina speelt nog bij het huis van Kaat. Ze gaat naar binnen, zodat ze niet voor je ogen verdwijnt
    const m = wie.mina, p = [200, 562]; if (!m.binnen && !m.kamer && m.x < 460) { if (Math.hypot(m.x - p[0], m.y - p[1]) < 8) { m.binnen = true; delete S.staat?.mina; } else if (S.staat?.mina?.[0] !== p[0]) D.zet('mina', p[0], p[1], 'boven', 0, 66); } };
  T.w2thuis.tik = dt => { const q = S.w2 ||= { f: 'start', t: 0 };
    if (S.oord && q.f === 'zwart') { q.f = 'loop'; q.t = 0; q.door = q.door1 = 1; }
    if (!S.oord || !q.door) return terug(dt); S.naad = 1; q.t += dt; meelopen(['kaat', 'mina'], TERUG, dt); };
  // Gloop is over de streep: de stand goedzetten, zoals 46-w2.js dat onder het zwarte beeld deed
  N.opOver(naar => { if (!/^w2/.test(S.stap)) return; const q = S.w2;
    if (naar) { q.oud ||= JSON.stringify(S.gebied?.akkers || null); S.w2oord = 1; uit(); q.f = 'erf'; q.t = 0; q.net = 1; const m = wie.mina; D.meteen('mina', ...E.LUW, 'onder', false, 'akkers'); Object.assign(m, { geleend: m.plekken[0].slice(0, 2), gebied: 'akkers', bron: null }); D.zet('kaat', wie.kaat.x, wie.kaat.y, wie.kaat.r, wie.kaat.links); return; }
    S.los = S.los.filter(d => d.kamer !== 'akkers' && !D.kamers[d.kamer]?.gebied); for (const id of ['appel', 'zonnebloem']) while (M.tel(id)) M.eruit(id); S.geweest = (S.geweest || []).filter(n => n !== 'akkers'); S.w2oord = 0; q.water = 0; uit(); q.f = 'dorp'; q.t = 0;
    for (const id of ['kaat', 'mina']) { const m = wie[id]; D.zet(id, m.x, m.y, m.r, m.links); } for (const id of ['bol', 'prul', 'sjaan']) Object.assign(wie[id], { binnen: true, route: null, loopt: false }); });
  // thuisgekomen: de akkers zijn weer zoals ze waren, en de boom ligt weer dicht
  const R = D.reis, { tik, stap } = R; R.tik = dt => { if (S.naad && !(S.stap === 'w2mee' && (S.w2?.door || S.oord) || S.stap === 'w2thuis' || /^w2/.test(S.stap) && S.oord)) { S.naad = 0; const o = S.w2?.oud; if (o && !S.oord && S.gebied) { const v = JSON.parse(o); if (v) S.gebied.akkers = v; else delete S.gebied.akkers; } } tik(dt); };
  // net over de streep staat Gloop nog voorbij de grens die 46-w2.js op het erf bewaakt (1118): die geldt pas als hij binnen is
  R.stap = dt => { const q = S.w2; if (S.oord === 'akkers' && q?.net) { if (ik.x < 1112) q.net = 0; else if (ik.x > 1131) ik.x = 1131; } return stap(dt); };
  N.dicht = () => S.naad && S.stap === 'w2thuis' && !S.oord && 'Nu eerst naar huis.';
  // het erf van Kaat (de kippen, de bank, de soep) leeft al als je er vanuit het dorp naar kijkt
  const kijkt = () => S.naad && !S.oord && !S.kamer && A.af && S.nieuwbegin && S.vdag === 2, { hier, tik: et, onder, teken } = E;
  E.hier = () => hier() || !!kijkt(); E.tik = dt => S.oord || !kijkt() ? et(dt) : N.alsof(() => et(dt));
  E.onder = (g, x, y) => S.oord || !kijkt() ? onder(g, x, y) : onder(g, x + OX, y - OY); E.teken = (g, x, y) => S.oord || !kijkt() ? teken(g, x, y) : teken(g, x + OX, y - OY);
})();
