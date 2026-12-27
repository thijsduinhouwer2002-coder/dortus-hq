// Dag 2, het erf van Kaat: alles wat je ziet en doet. Drie kippen, de kolen, de put, Mina op de rand, het bankje met soep.
// Het verhaal staat in 46-w2.js. De handelingen staan ook bij D.werk: 'kaaterf' met 'kippen', 'kolen' (ronde is de rij) en 'kussen'.
// Alles wat bewaard moet blijven staat in S.w2. D.w2erf is het gereedschap voor het verhaal.
(() => {
  const M = D.motor, { S, ik, wie, klank, tel, erin, eruit, roep, afst } = M, G = D.gebied.akkers, T = D.T, klem = (v, a, b) => Math.max(a, Math.min(b, v)), ver = (x, y, a, b) => Math.hypot(x - a, y - b), R = D.hash, glad = u => u * u * (3 - 2 * u);
  const E = D.w2erf = {}, W2 = () => S.w2 ||= { f: '', t: 0 }, klinkt = (n, o) => D.gebiedklank?.los[n]?.({ x: o.x, y: o.y, ...o });
  E.hier = () => S.nieuwbegin && S.vdag === 2 && S.oord === 'akkers';
  // knoppen die je ingedrukt kunt houden
  const vast = {}; addEventListener('keydown', e => { vast[e.key.toLowerCase()] = 1; }); addEventListener('keyup', e => { delete vast[e.key.toLowerCase()]; }); addEventListener('blur', () => { for (const k in vast) delete vast[k]; });
  const houdt = () => vast[' '] || vast.e || vast.enter;

  // ---- waar alles staat
  const REN = [664, 424, 780, 528], POORT = [722, 424], LOOP = [[752, 452], [762, 470], [750, 492], [758, 512], [732, 513], [708, 511], [684, 511]], RIJ = [583, 613, 643], KX = i => 812 + i * 16, PUT = [854, 744], RAND = [854, 722, 18, 7], STOEP = [854, 768], BANK = [856, 322];
  Object.assign(E, { REN, POORT, RIJ, KX, PUT, STOEP, BANK, LUW: [700, 214], BIJPUT: [902, 716], HEK: [759, 424] });
  const KIP = [{ x: 914, y: 352 }, { x: 948, y: 146 }, { x: 700, y: 212 }], VAK = [932, 100, 1052, 166];

  // ---- dingen in het beeld: gewone dingen in G.dingen, zodat het licht en de volgorde kloppen
  const inzet = (d, v) => { v = Math.round(v * 10) / 10; if (d.voet === v) return; const l = G.dingen, i = l.indexOf(d); if (i >= 0) l.splice(i, 1); d.voet = v; let a = 0, b = l.length; while (a < b) { const m = a + b >> 1; if (l[m].voet < v) a = m + 1; else b = m; } l.splice(a, 0, d); };
  const ding = (c, naam) => { const d = { c, x: 0, y: 0, voet: -1, wieg: 0, dobber: 0, naam, weg: true }; inzet(d, 0); return d; };
  const zet = (d, c, x, y, v = y) => { d.c = c; d.x = Math.round(x - c.width / 2); d.y = Math.round(y - c.height + 2); d.weg = false; inzet(d, v); };
  const om = c => { const o = D.mk(c.width, c.height), g = o.getContext('2d'); g.scale(-1, 1); g.drawImage(c, -c.width, 0); return o; };
  const verf = (c, f) => { const o = D.mk(c.width, c.height), g = o.getContext('2d', { willReadFrequently: true }); g.drawImage(c, 0, 0); const b = g.getImageData(0, 0, o.width, o.height), p = b.data; for (let i = 0; i < p.length; i += 4) if (p[i + 3] > 200) { const q = f([p[i], p[i + 1], p[i + 2]], i / 4 % o.width, i / 4 / o.width | 0); if (q) [p[i], p[i + 1], p[i + 2]] = q; } g.putImageData(b, 0, 0); return o; };

  // de kip van Kaat: wit, bruin, en Gerda met spikkels
  const kleur = [null, ([r, g, b]) => r > 190 && g > 170 ? D.mix([112, 62, 48], [226, 168, 108], (r + g + b) / 765 * 1.6 - .8) : null, ([r, g, b], x, y) => r > 190 && g > 170 && b > 150 ? (x * 7 + y * 3) % 5 < 2 ? [104, 98, 128] : [176, 168, 190] : null];
  const kipmem = new Map(), kipbeeld = (i, d, links) => { const c = D.dierbeeld(d); let m = kipmem.get(c); if (!m) kipmem.set(c, m = {}); const k = i * 2 + (links ? 1 : 0); if (!m[k]) { const v = kleur[i] ? verf(c, kleur[i]) : c; m[k] = links ? om(v) : v; } return m[k]; };

  let P = null; const plaat = () => P ||= (() => {
    const kool = T.oogst('sla', 0), dof = verf(kool, c => D.mix(D.mix(c, [150, 138, 84], .55), [70, 50, 70], .16)), slap = D.mk(kool.width, kool.height); { const g = slap.getContext('2d'); g.imageSmoothingEnabled = false; g.drawImage(dof, 0, 0, dof.width, dof.height, 0, 4, dof.width, dof.height - 4); }
    const half = D.mk(kool.width, kool.height); { const g = half.getContext('2d'); g.imageSmoothingEnabled = false; const c = verf(kool, q => D.mix(q, [150, 138, 84], .22)); g.drawImage(c, 0, 0, c.width, c.height, 0, 2, c.width, c.height - 2); }
    // de deken over het hek: de voorkant hangt lager dan de achterkant
    const RD = ['#c8505c', '#8e3450', '#eadcb8', '#e88088'], ruit = (x, y) => ((x >> 2) % 3 === 0) !== ((y >> 2) % 3 === 0) ? RD[2] : (x >> 2) % 3 === 0 ? RD[3] : RD[0], deken = doe(32, 28, p => { for (let x = 0; x < 26; x++) { const l = 19 + Math.round(Math.sin(x / 4) * 1.4), plooi = Math.sin(x / 2.6); for (let y = 0; y < l; y++) p.set(3 + x, 3 + y, y < 2 ? '#ffb4b4' : y === l - 1 ? RD[1] : D.mix(K(ruit(x, y)), plooi > .4 ? [255, 240, 220] : [60, 20, 70], plooi > .4 ? .12 : plooi < -.4 ? .26 : 0)); if (x % 3 === 0) p.set(3 + x, 3 + l, '#eadcb8'); } });
    const vouw = doe(22, 12, p => { for (let j = 0; j < 8; j++) for (let x = 0; x < 18; x++) p.set(2 + x, 2 + j, j === 3 || j === 7 ? RD[1] : x === 17 ? RD[1] : ruit(x, j + 2)); p.rect(2, 2, 18, 1, '#ffb4b4'); });
    // aan twee vingers: een lange lap die naar beneden hangt
    const lap = [0, 1, 2].map(f => doe(18, 30, p => { for (let y = 0; y < 25; y++) { const b = 2 + Math.min(5, y * .7), z = Math.sin(y / 5 + f * 1.4) * (y / 14); for (let x = Math.ceil(-b); x < b; x++) p.set(9 + x + z, 2 + y, D.mix(K(ruit(x + 20, y)), [60, 20, 70], x > b - 3 ? .3 : 0)); } }));
    const bank = doe(98, 26, p => { for (const x of [6, 46, 86]) p.rect(x, 14, 5, 10, '#6b4038').rect(x, 14, 1, 10, '#a86f4a'); p.rect(3, 10, 92, 6, '#a86f4a').rect(3, 10, 92, 2, '#ecc088').rect(3, 15, 92, 1, '#6b4038'); for (let i = 0; i < 9; i++) p.rect(8 + i * 10, 13, 5, 1, '#8f5a42'); p.rect(3, 2, 92, 4, '#c08a58').rect(3, 2, 92, 1, '#f3cc92').rect(3, 5, 92, 1, '#7d4c40'); for (const x of [10, 85]) p.rect(x, 5, 3, 6, '#855340'); });
    const kom = [0, 1, 2, 3].map(n => doe(14, 11, p => { p.rect(2, 3, 10, 2, '#fff8ec').rect(3, 5, 8, 2, '#e4d6c8').rect(4, 7, 6, 1, '#b9a4a4').rect(5, 8, 4, 1, '#8f7f86'); p.rect(3, 3, 8, 1, n < 3 ? ['#e8923c', '#d07f34', '#a8602c'][n] : '#cbbcb0'); if (n < 2) p.rect(4, 3, 1, 1, '#aad75e').rect(8, 3, 1, 1, '#ffd98a'); }));
    return { kool: [slap, half, kool], deken, vouw, lap, bank, kom, gieter: T.gieter(), gieterom: om(T.gieter()) }; })();
  Object.defineProperty(E, 'P', { get: plaat });

  // ---- iemand in een houding: zitten, of ergens bovenop staan. De hoed gaat mee in het plaatje
  E.pose = (id, q) => { const m = wie[id]; if (!q) { if (m.echt) { m.beeld = m.echt; m.echt = null; m.pose = null; } if (!m.hoed) m.hoed = m.eigen; return; }
    if (!m.echt) { void m.beeld.onder; m.echt = m.beeld; const doek = D.mk(48, 80), g = doek.getContext('2d'), geef = r => { const p = m.pose, b = m.echt[p.zit ? 'onder' : r], c = b[Math.floor(m.loopt ? m.f : 0) % b.length], h = D.hoeden[m.eigen], zak = p.zit || 0, til = Math.round(p.til || 0), y0 = 80 - 34 - til, ox = 24 - (c.width >> 1);
      g.clearRect(0, 0, 48, 80); if (zak) { const heup = 25; g.drawImage(c, 0, 0, c.width, heup, ox, y0 + zak, c.width, heup); g.drawImage(c, 0, heup + zak, c.width, 34 - heup - zak, ox, y0 + heup + zak, c.width, 34 - heup - zak); } else g.drawImage(c, ox, y0);
      if (p.wijd) { const z = Math.round(Math.sin(S.t * 5) * (p.wijd > 1 ? 4 : 1.6)); for (const s of [-1, 1]) for (let i = 0; i < 9; i++) { const x = 24 + s * (5 + i) - (s < 0 ? 1 : 0), y = y0 + 18 + Math.round(-i * .25 + s * z * i / 9); g.fillStyle = '#4a2438'; g.fillRect(x, y - 1, 1, 4); g.fillStyle = i > 5 ? '#e2a07c' : '#f0bd6a'; g.fillRect(x, y, 1, 2); } }
      if (h) g.drawImage(h, 12, y0 - 6 + zak); return doek; };
      const lijst = r => [geef(r)]; m.beeld = { get onder() { return lijst('onder'); }, get rechts() { return lijst('rechts'); }, get boven() { return lijst('boven'); }, gezicht: m.echt.gezicht }; }
    m.pose = q; m.hoed = null; if (q.zit) { m.r = 'onder'; m.links = false; } };

  // wie zit of ergens op staat heeft zijn hoed in het plaatje: in het portret hoort hij er gewoon op
  { const oud = D.portret; D.portret = Object.assign((id, ...a) => { const m = D.motor.wie[id]; if (!m?.pose) return oud(id, ...a); const h = m.hoed; m.hoed = m.eigen; try { return oud(id, ...a); } finally { m.hoed = h; } }, oud); }

  // ---- druppels
  let pr = [], stippen = []; const spat = (n, f) => { for (let i = 0; i < n; i++) pr.push({ t: 0, g: 260, k: i & 1 ? '#8fd4e8' : '#e4fbff', s: 2, ...f(i) }); if (pr.length > 260) pr.splice(0, pr.length - 260); }, rnd = (a, b) => a + Math.random() * (b - a);
  E.spat = spat;
  const druppels = dt => { for (const q of pr) { q.t += dt; q.x += q.vx * dt; q.y += q.vy * dt; q.vy += q.g * dt; if (q.vloer && q.y > q.vloer) { if (stippen.length < 60 && Math.random() < .3) stippen.push({ x: q.x, y: q.vloer, t: 0 }); q.t = 99; } } pr = pr.filter(q => q.t < q.l); for (const q of stippen) q.t += dt; stippen = stippen.filter(q => q.t < 5); };

  // ---- klaarzetten en weer opruimen
  let wereld = null, dg = null, weggezet = [], koe = [], stap0 = null; const eigenVast = (x, y) => { if (x > 792 && x < 944 && y > 552 && y < 664) return x >= 804 && x <= 932 && RIJ.some(v => y >= v - 6 && y <= v); if (BANKAAN && Math.abs(x - BANK[0]) < 47 && y > BANK[1] - 10 && y <= BANK[1]) return true; return stap0(x, y); }; let BANKAAN = false;
  E.begin = () => { const w = W2(); w.kip ||= KIP.map((k, i) => ({ i, x: k.x, y: k.y, w: i === 2 ? 'schoot' : 'los', links: true })); w.nat ||= Array(24).fill(0); w.water ??= 0; };
  const opzet = () => { E.begin(); if (wereld === G.dingen && dg) { if (G.vast !== eigenVast) { stap0 = G.vast; G.vast = eigenVast; } return; }
    wereld = G.dingen; plaat(); stap0 = G.vast === eigenVast ? stap0 : G.vast; G.vast = eigenVast;
    const l = G.dingen.slice(); weggezet = l.filter(d => d.naam === 'oogst' && d.x > 790 && d.x < 940 && d.voet > 556 && d.voet < 662 || d.naam === 'dier' && d.c.width < 20 && d.x > REN[0] && d.x < REN[2] && d.y > REN[1] - 4 && d.voet < REN[3]); weggezet.forEach(d => { d.w2weg = 1; d.weg = true; });
    koe = l.filter(d => (d.naam === 'dier') && !weggezet.includes(d) && d.c.width >= 20).map((d, i) => ({ d, c: d.c, y: d.y, f: i * 2.7, k: graas(d.c) }));
    dg = { kip: [0, 1, 2].map(i => ding(P.kom[0], 'w2kip' + i)), kool: RIJ.flatMap((y, r) => [...Array(8)].map((_, i) => { const d = ding(P.kool[0], 'w2kool'); zet(d, P.kool[0], KX(i), y); return d; })), deken: ding(P.deken, 'w2deken'), gieter: ding(P.gieter, 'w2gieter'), bank: ding(P.bank, 'w2bank'), kom: [0, 1].map(() => ding(P.kom[0], 'w2kom')), hand: ding(P.kom[0], 'w2hand'), raam: ding(D.mk(16, 12), 'w2raam'), oudgieter: l.find(d => d.x === 890 - 9 && d.voet === 746) }; };
  // grazen: hetzelfde beest met zijn kop twee pixels lager
  const graas = c => { const o = D.mk(c.width, c.height), g = o.getContext('2d', { willReadFrequently: true }); g.drawImage(c, 0, 0); const d = g.getImageData(0, 0, c.width, c.height).data; let li = 0, re = 0; for (let y = 0; y < c.height >> 1; y++) for (let x = 0; x < c.width; x++) if (d[(y * c.width + x) * 4 + 3]) { if (x < c.width >> 1) li++; else re++; } const b = c.width * .36 | 0, x0 = li > re ? 0 : c.width - b, h = c.height * .72 | 0; g.clearRect(x0, 0, b, h); g.drawImage(c, x0, 0, b, h, x0, 2, b, h); return o; };
  E.weg = () => { if (dg) { for (const d of [...dg.kip, ...dg.kool, dg.deken, dg.gieter, dg.bank, ...dg.kom, dg.hand, dg.raam]) { const i = G.dingen.indexOf(d); if (i >= 0) G.dingen.splice(i, 1); } weggezet.forEach(d => { d.weg = false; delete d.w2weg; }); koe.forEach(q => { q.d.c = q.c; }); if (dg.oudgieter) dg.oudgieter.weg = false; } if (G.af && G.vast === eigenVast) G.vast = stap0; dg = wereld = null; BANKAAN = false; pr = []; stippen = []; ['kaat', 'mina'].forEach(id => E.pose(id, null)); };

  // ---- de kippen
  const KW = () => W2().kip, inren = () => (W2().kip || []).filter(k => k.w === 'ren').length; E.inren = inren;
  const stapje = (o, x, y, v, dt) => { const a = x - o.x, b = y - o.y, l = Math.hypot(a, b); if (l < 1.5) { o.loopt = false; return true; } const s = Math.min(l, v * dt); o.x += a / l * s; o.y += b / l * s; o.links = a < 0; o.loopt = true; return false; }; E.stapje = stapje;
  const bijren = () => { const a = Math.max(REN[0] - ik.x, 0, ik.x - REN[2]), b = Math.max(REN[1] - 4 - ik.y, 0, ik.y - REN[3] - 6); return Math.hypot(a, b) < 26; };
  const kippen = dt => { for (const k of KW()) { k.f = (k.f || 0) + dt; k.wissel ??= k.i * 3.1; const a = ver(k.x, k.y, ik.x, ik.y); if (k.hop > 0) { k.hop = Math.max(0, k.hop - dt * 2.6); k.loopt = true; const u = 1 - k.hop; k.x = k.vx + (k.nx - k.vx) * u; k.y = k.vy + (k.ny - k.vy) * u; k.z = Math.sin(u * Math.PI) * 30; if (!k.hop) { k.z = 0; klank.tok(); k.wacht = .8; for (let i = 0; i < 5; i++) spat(1, () => ({ x: k.x + rnd(-4, 4), y: k.y - 8, vx: rnd(-26, 26), vy: rnd(-40, -10), g: 60, l: .7, k: ['#fffaf0', '#c98f5a', '#b0a8be'][k.i] })); } continue; }
      if (k.w === 'buik') { k.loopt = false; continue; }
      if (k.w === 'ren') { if ((k.wacht -= dt) > 0) { k.loopt = false; continue; } k.p ??= k.i * 2; if (stapje(k, ...LOOP[k.p], k.i === 2 ? 11 : 20, dt)) { k.wacht = 1.5 + R(S.t * 9 | 0, k.i) * 4; k.p = klem(k.p + (R(S.t * 7 | 0, k.i, 3) > .5 ? 1 : -1), 0, LOOP.length - 1); } continue; }
      if (k.w === 'schoot') { k.x = wie.mina.x + 1; k.y = wie.mina.y; k.links = false; k.loopt = false; continue; }
      if (k.w === 'volgt') { if (a > 30) { const v = 74 * dt / a, ox = k.x, oy = k.y; D.spel.plaats(k, (ik.x - k.x) * v, (ik.y - k.y) * v); k.links = ik.x < k.x; k.loopt = Math.hypot(k.x - ox, k.y - oy) > .1; } else k.loopt = false; continue; }
      // de eerste doet niets. Kijkt je hooguit aan
      if (k.i === 0) { k.loopt = false; k.links = a < 60 ? ik.x < k.x : true; continue; }
      if (k.i === 2) { k.loopt = false; k.links = false; continue; }
      // de tweede rent zodra jij loopt, en komt kijken als je stilstaat
      if (ik.loopt && a < 78) { const v = 122 * dt / (a || 1), dx = (k.x - ik.x) * v, dy = (k.y - ik.y) * v, x0 = k.x, y0 = k.y; D.spel.plaats(k, dx, dy); k.x = klem(k.x, VAK[0], VAK[2]); k.y = klem(k.y, VAK[1], VAK[3]); if (Math.hypot(k.x - x0, k.y - y0) < 60 * dt) { const z = k.kant ||= 1, ox = k.x; D.spel.plaats(k, -dy * z, dx * z); if (Math.hypot(k.x - ox) < .05) k.kant = -z; k.x = klem(k.x, VAK[0], VAK[2]); k.y = klem(k.y, VAK[1], VAK[3]); } k.links = k.x < x0; k.loopt = true; k.stil = 0; if (!W2().rende) { W2().rende = 1; klank.tok(); } k.weg = (k.weg || 0) + dt; continue; }
      if (S.stilT > .7 && a < 190 && a > 20) { const v = 30 * dt / a; D.spel.plaats(k, (ik.x - k.x) * v, (ik.y - k.y) * v); k.links = ik.x < k.x; k.loopt = (k.f % 1.7) < 1.1; if (!k.loopt) { k.x -= (ik.x - k.x) * v; k.y -= (ik.y - k.y) * v; } continue; }
      k.loopt = false; }
    if (KW()[1].weg > .5 && !W2().stilgezegd) { W2().stilgezegd = 1; klank.praat('kaat'); roep(wie.kaat, D.LOS.w2.stil[1], 4); } };
  const slik = k => { if (!M.ruimte('kip')) { klank.fout(); return M.meld(D.MELD.vol); } k.w = 'buik'; S.fx.push({ slok: 'kip', x: k.x, y: k.y, t: 0 }); klank.slok(); klank.tok(); const wit = D.SPUL.kip.c; if (kleur[k.i]) D.SPUL.kip.c = verf(wit, kleur[k.i]); try { erin('kip'); } finally { D.SPUL.kip.c = wit; } };
  const kipkans = k => { for (const q of KW()) if (!q.hop && (q.w === 'volgt' || q.w === 'los')) k({ x: q.x, y: q.y, kamer: 'akkers' }, q.i === 1 ? 36 : 34, 'slikken', () => slik(q), 44, 'kip slikken'); };
  E.kipspuug = b => { if (!b('kip') || S.oord !== 'akkers') return null; const erin1 = bijren(); return { id: 'kip', t: erin1 ? 'in de ren zetten' : 'neerzetten hier', l: erin1 ? 'in de ren zetten' : 'neerzetten', f: () => { const k = KW().find(q => q.w === 'buik'); eruit('kip'); klank.spuug(); ik.bol = 1; if (!k) return; let p; if (erin1) { k.p = klem(LOOP.length - 1 - k.i * 2, 0, LOOP.length - 1); if (ik.y < 470 || ik.x > 740) k.p = k.i; p = LOOP[k.p]; k.w = 'ren'; } else { p = M.zoekVrij(ik.x + (ik.links ? -24 : 24), ik.y + 4); k.w = 'volgt'; roep(wie.kaat, D.LOS.w2.ernaast[1], 3.6); klank.praat('kaat'); } Object.assign(k, { hop: 1, vx: ik.x, vy: ik.y, nx: p[0], ny: p[1], links: p[0] < ik.x }); } }; };
  E.kipdoel = () => { if (tel('kip')) return [POORT[0], POORT[1] - 24, 'akkers']; const k = KW().find(q => q.w === 'los' || q.w === 'schoot' || q.w === 'volgt'); return k ? k.w === 'schoot' ? [wie.mina.x, wie.mina.y - 44, 'akkers'] : [k.x, k.y - 20, 'akkers'] : null; };

  // ---- water: drinken bij de put, spuiten bij de kolen
  let straal = 0, slok = 0, natkaat = 0; const VOL = 5; E.VOL = VOL;
  const natrij = r => W2().nat.slice(r * 8, r * 8 + 8).filter(n => n >= 1).length; E.natrij = natrij; E.rijen = () => [0, 1, 2].filter(r => natrij(r) === 8).length;
  const bijput = () => ver(ik.x, ik.y, PUT[0], PUT[1] - 6) < 42;
  const drink = () => { const w = W2(); if (slok > 0 || w.water >= VOL - .05) return; slok = .5; w.water = Math.min(VOL, Math.ceil(w.water + .99)); ik.bol = .9; klank.slok(); const a = PUT[0] + klem(ik.x - PUT[0], -12, 12), b = PUT[1] - 20; spat(14, i => ({ x: a + rnd(-3, 3), y: b, vx: (ik.x - a) * 2.3 + rnd(-7, 7), vy: rnd(-74, -52) + (ik.y - b) * 1.1, g: 210, l: .44 })); if (w.water >= VOL) { klank.klont?.(); roep(ik, 'Vol.', 1.4); } };
  const nu = r => { const w = W2(); for (let i = r * 8; i < r * 8 + 8; i++) if (w.nat[i] < 1) return i; return -1; };
  E.rij = () => { const l = [0, 1, 2].filter(r => natrij(r) < 8); return !l.length ? -1 : S.vrij ? l.reduce((a, b) => Math.abs(RIJ[b] - ik.y) < Math.abs(RIJ[a] - ik.y) ? b : a) : l[0]; }; /* vrije dagen: elke droge rij mag, de dichtstbijzijnde telt */
  const mond = () => ik.r === 'rechts' ? [ik.x + (ik.links ? -9 : 9), ik.y - 9] : [ik.x, ik.y - (ik.r === 'boven' ? 13 : 8)];
  const richt = () => { const w = W2(), fx = ik.r === 'rechts' ? ik.links ? -1 : 1 : 0, fy = ik.r === 'boven' ? -1 : ik.r === 'onder' ? 1 : 0, m = wie.kaat, a = m.x - ik.x, b = m.y - ik.y, l = Math.hypot(a, b); const opkaat = !m.binnen && l < 56 && l > 4 && (a * fx + b * fy) / l > .75;
    let beste = null, s = 70; const r = Math.max(w.nu ?? 0, 0);   // alleen de rij die aan de beurt is
    w.nat.forEach((n, i) => { if (n >= 1 || (i >> 3) !== r) return; const x = KX(i % 8), y = RIJ[i >> 3], d = ver(x, y - 3, ik.x, ik.y), q = d - 12 * ((x - ik.x) * fx + (y - ik.y) * fy) / (d || 1); if (d < 64 && q < s) { s = q; beste = { i, x, y: y - 5 }; } }); return beste || opkaat && { kaat: 1, x: m.x, y: m.y - 24 } || { x: ik.x + fx * 34, y: ik.y + fy * 26 - 2 }; };
  const water = dt => { const w = W2(); slok = Math.max(0, slok - dt); natkaat = Math.max(0, natkaat - dt); if (straal > 0 && (vast.q || S.vrij && vast.e) && w.water > 0) straal = Math.max(straal, .12); if (straal > 0) { straal -= dt; if (w.water <= 0) { straal = 0; return; } w.water = Math.max(0, w.water - dt * .8); const q = richt(), [mx, my] = mond(), T = .34; spat(3, () => ({ x: mx, y: my, vx: (q.x - mx) / T + rnd(-9, 9), vy: (q.y - my) / T - 260 * T / 2 + rnd(-9, 9), g: 260, l: T + .05, vloer: q.kaat ? 0 : q.y + 7 })); if ((klater -= dt) <= 0) { klater = .3; klank.plons(); }
      if (q.kaat) { if (natkaat <= 0) { natkaat = 5; W2().natspuit = (W2().natspuit || 0) + 1; wie.kaat.wacht = 3; M.kijk(wie.kaat, ik.x - wie.kaat.x, ik.y - wie.kaat.y); klank.praat('kaat'); roep(wie.kaat, D.LOS.w2.natgespoten[1], 3.4); } spat(2, () => ({ x: q.x + rnd(-5, 5), y: q.y, vx: rnd(-50, 50), vy: rnd(-80, -20), g: 240, l: .5 })); return; }
      if (q.i !== undefined) giet(q.i, dt * 3.2); } }; let klater = 0;
  const giet = (i, n) => { const w = W2(), was = w.nat[i]; w.nat[i] = Math.min(1, was + n); if (was < 1 && w.nat[i] >= 1) { klank.kies?.(); dg.kool[i].veer = .5; const x = KX(i % 8), y = RIJ[i >> 3]; spat(6, () => ({ x: x + rnd(-6, 6), y: y - 8, vx: rnd(-30, 30), vy: rnd(-60, -30), g: 220, l: .5, k: '#ffffff', s: 1 })); } }; E.giet = giet;
  E.spuit = b => W2().water > 0 && S.oord === 'akkers' ? { id: 'w2water', t: 'spuiten', l: 'vasthouden: spuiten', f: () => { straal = .32; ik.bol = Math.max(ik.bol, .4); klater = 0; } } : null;
  E.drinkkans = k => { if (S.stap === 'w2kolen' && /^(start|voor)$/.test(W2().f)) return; if (W2().water < VOL - .5) k({ x: PUT[0], y: PUT[1], kamer: 'akkers', hoog: 46 }, 62, 'drinken', drink, 46); };
  E.kooldoel = () => { const w = W2(), r = E.rij(); if (r < 0) return null; if (w.water < .3) return [PUT[0], PUT[1] - 52, 'akkers']; let b = null; for (let i = r * 8; i < r * 8 + 8; i++) if (w.nat[i] < 1 && (!b || ver(KX(i % 8), RIJ[r], ik.x, ik.y) < ver(b[0], b[1], ik.x, ik.y))) b = [KX(i % 8), RIJ[r]]; return [b[0], b[1] + 1, 'akkers']; };

  // ---- Mina op de rand van de put, en Gloop als kussen
  let blaas = 0; E.blaas = () => blaas; const opstoep = () => ver(ik.x, ik.y, ...STOEP) < 30 && ik.y > PUT[1]; E.opstoep = opstoep;
  const randpunt = h => [RAND[0] + Math.cos(h) * RAND[2], RAND[1] + Math.sin(h) * RAND[3]];
  const oprand = (h, wijd = 1) => { const m = wie.mina, [x, y] = randpunt(h), voor = Math.sin(h) > -.15, v = voor ? 745 : 743; delete S.staat?.mina; Object.assign(m, { x, y: v, binnen: false, route: null }); E.pose('mina', { til: v - y, wijd }); };
  E.oprand = oprand;
  const mina = dt => { const w = W2(), m = wie.mina; w.mf ||= 'loopt'; w.mt = (w.mt || 0) + dt; w.mh ??= Math.PI / 2;
    const kan = opstoep() && w.mf !== 'weg'; if (kan && houdt() || w.mf === 'stap') { blaas = Math.min(1, blaas + dt / 1.15); if (!w.blies) { w.blies = 1; klank.spuug(); } const u = Math.min(1, dt * 7); ik.x += (STOEP[0] - ik.x) * u; ik.y += (STOEP[1] - 4 - ik.y) * u; ik.r = 'onder'; ik.loopt = false; } else { if (blaas > .3 && w.blies) klank.klont?.(); w.blies = 0; blaas = Math.max(0, blaas - dt * 2.4); }
    if (w.mf === 'loopt') { const v = blaas > .4 ? 2.4 : 1.05; w.kant ??= 1; m.f += dt * 6; const naar = Math.PI / 2, hoek = ((w.mh - naar + Math.PI * 9) % (Math.PI * 2)) - Math.PI; if (blaas >= 1 && Math.abs(hoek) < .12) { w.mf = 'wiebel'; w.mt = 0; } else if (Math.sin(S.t * .7) > -.75 || blaas > .4) { w.mh += v * dt * (blaas > .4 ? (hoek > 0 ? -1 : 1) : 1); m.loopt = true; } else m.loopt = false; const dx = -Math.sin(w.mh); m.r = Math.abs(dx) > .5 ? 'rechts' : Math.sin(w.mh) > 0 ? 'onder' : 'boven'; m.links = m.r === 'rechts' && dx < 0; if (blaas > .4 && hoek > 0 && m.r === 'rechts') m.links = !m.links; const l = m.loopt; oprand(w.mh); m.loopt = l;
      if (blaas < .2 && (w.vraag = (w.vraag ?? 5) - dt) <= 0 && w.randgezegd) { w.vraag = 11; klank.praat('mina'); roep(m, D.GESPREK.w2.stoepje[0][1], 3.6); } return; }
    if (w.mf === 'wiebel') { m.loopt = false; m.r = 'onder'; m.links = false; oprand(Math.PI / 2, 2); m.x += Math.round(Math.sin(w.mt * 11) * 1.5); if (blaas < .9) { w.mf = 'loopt'; return; } if (w.mt > 1.5) { w.mf = 'stap'; w.mt = 0; } return; }
    if (w.mf === 'stap') { const t = w.mt; m.r = 'onder'; m.loopt = false; let x = 854, y = 770, til; if (t < .55) { const u = glad(t / .55); til = 770 - (729 + (742 - 729) * u) + Math.sin(u * Math.PI) * 6; } else if (t < 1.5) { til = 28 - Math.sin((t - .55) * 5) * 1.5; if (!w.plof) { w.plof = 1; klank.klont?.(); klank.pak(); ik.bol = 1; } } else if (t < 2.1) { const u = (t - 1.5) / .6; x += 30 * u; y += 8 * u; til = 28 * (1 - u) + Math.sin(u * Math.PI) * 12; } else { w.mf = 'weg'; w.mt = 0; E.pose('mina', null); Object.assign(m, { x: 884, y: 778 }); klank.stap?.(); S.fx.push({ stof: 1, x: 884, y: 778, t: 0 }); D.zet('mina', 797, 312, 'boven', 0, 88); M.hartje(m); return; }
      Object.assign(m, { x, y }); E.pose('mina', { til, wijd: 2 }); return; }
  };
  E.kussenkans = k => { if (W2().mf === 'loopt' && opstoep()) k(ik, 90, 'opblazen', () => {}, 80, 'opblazen'); };
  E.hint = () => S.stap === 'w2mina' && W2().mf === 'loopt' && opstoep() && blaas < 1 ? ['Spatie', 'vasthouden: opblazen'] : null;

  // ---- Gloop met water in zijn buik, en Gloop als kussen
  const gmem = new WeakMap(), gnu = D.gloop.nu, blauw = [92, 188, 226];
  D.gloop.nu = (r, f) => { const c = gnu(r, f); if (!S.w2 || S.fase !== 'spel' || !(E.hier() && (S.w2.water > 0 || blaas > 0))) return c; const w = Math.ceil(S.w2.water), b = Math.round(blaas * 8), kl = w ? Math.floor(S.t * 3) & 1 : 0; let m = gmem.get(c); if (!m) gmem.set(c, m = {}); const s = w * 100 + b * 2 + kl; if (m[s]) return m[s];
    let q = c; if (w) { const top = 31 - 3 - w * 2.5; q = verf(c, (k, x, y) => { const lijn = top + (kl ? Math.sin(x * .6) : Math.cos(x * .6)) * .8; if (y < lijn || k[0] + k[1] + k[2] < 230 || k[0] > 235 && k[1] > 235) return null; const l = (k[0] + k[1] + k[2]) / 765; return y < lijn + 1.2 ? [226, 250, 255] : D.mix([24, 92, 176], [132, 224, 250], klem(l * 1.7 - .35, 0, 1)); }); }
    const br = Math.round(c.width * (1 + w * .035 + b * .075) / 2) * 2, ho = Math.round(c.height * (1 + b * .012 - (b ? .0 : 0))), o = D.mk(br, c.height + 0 * ho), g = o.getContext('2d'); g.imageSmoothingEnabled = false; g.drawImage(q, 0, 0, c.width, c.height, 0, 0, br, c.height); return m[s] = o; };

  // ---- elke tik op het erf
  E.tik = dt => { if (!E.hier()) { if (dg) E.weg(); return; } opzet(); const w = W2(); weggezet.forEach(d => { d.weg = true; }); druppels(dt); kippen(dt); water(dt); if (S.stap !== 'w2mina') blaas = Math.max(0, blaas - dt * 2);
    dg.kool.forEach((d, i) => { if (d.veer > 0) d.veer -= dt; const n = w.nat[i], c = P.kool[n >= 1 ? 2 : n > .4 ? 1 : 0]; zet(d, c, KX(i % 8) + (d.veer > 0 ? Math.round(Math.sin(d.veer * 30)) : 0), RIJ[i >> 3] - (d.veer > .25 ? 1 : 0), RIJ[i >> 3]); });
    koe.forEach((q, i) => { const u = (S.t + q.f) % 7.5; if (q.d.naam === 'dier') q.d.c = u < 3.4 && (u * 2.2 | 0) & 1 ? q.k : q.c; });
    if (w.deken === 'hek') zet(dg.deken, P.deken, E.HEK[0], 436, 431); else dg.deken.weg = true;
    const m = wie.kaat; if (w.gieter && dg.oudgieter) dg.oudgieter.weg = true; else if (dg.oudgieter) dg.oudgieter.weg = false; if (w.gieter && !w.bank) { const l = m.r === 'rechts' && m.links ? -1 : 1; zet(dg.gieter, l > 0 ? P.gieterom : P.gieter, m.x + l * 12, m.y - 7 + (w.gietend ? Math.round(Math.sin(S.t * 9)) : 0), m.y + (m.r === 'boven' ? -1 : 1)); if (w.gietend) spat(1, () => ({ x: m.x + l * 21, y: m.y - 15, vx: l * rnd(8, 24), vy: rnd(-6, 8), g: 240, l: .3 })); } else dg.gieter.weg = true;
    if (natkaat > 0 && Math.random() < dt * 14 * natkaat / 5) spat(1, () => ({ x: m.x + rnd(-6, 6), y: m.y - 28, vx: 0, vy: 10, g: 160, l: .5 })); m.arm = natkaat > 3 ? 'hoed' : w.arm || undefined;
    BANKAAN = !!w.bank; if (w.bank) { zet(dg.bank, P.bank, BANK[0], BANK[1], BANK[1] - 2); if (w.kom) dg.kom.forEach((d, i) => { const n = klem(i ? w.hap || 0 : (w.hap || 0) + (w.hap ? 0 : 0), 0, 3); zet(d, P.kom[n], i ? BANK[0] + 17 : BANK[0] - 17, BANK[1] - 7, BANK[1] - 1); }); else dg.kom.forEach(d => { d.weg = true; }); } else { dg.bank.weg = true; dg.kom.forEach(d => { d.weg = true; }); }
    // wat Kaat in haar handen heeft: de deken aan twee vingers, of opgevouwen
    if (w.hand === 'lap') zet(dg.hand, P.lap[(S.t * 3 | 0) % 3], m.x + (m.r === 'rechts' && m.links ? -13 : 13), m.y + 2, m.y + 1); else if (w.hand === 'vouw') zet(dg.hand, P.vouw, m.x, m.y - 8, m.y + 1); else dg.hand.weg = true;
    // Mina doet binnen de afwas
    if (w.afwas) { const g = dg.raam.c.getContext('2d'), c = (wie.mina.echt || wie.mina.beeld).gezicht({ mood: 'blij' }), y = Math.round(Math.sin(S.t * 3)); g.clearRect(0, 0, 16, 12); g.fillStyle = '#7a4a44'; g.fillRect(0, 0, 16, 12); g.fillStyle = '#e8a04c'; g.globalAlpha = .35; g.fillRect(0, 0, 16, 12); g.globalAlpha = 1; g.drawImage(c, 5, 4, 14, 12, 1, 1 + (y > 0 ? 1 : 0), 14, 12); g.fillStyle = '#fff8ec'; for (let i = 0; i < 4; i++) g.fillRect(3 + i * 3 + y, 10 + (i & 1), 2, 1); g.fillStyle = '#c98f5a'; g.fillRect(7, 0, 1, 12); Object.assign(dg.raam, { x: 770, y: 271, weg: false }); inzet(dg.raam, 299); if ((w.klets = (w.klets || 2) - dt) <= 0) { w.klets = 2 + Math.random() * 4; klank.kies?.(); } } else dg.raam.weg = true; };
  E.kipteken = () => { if (!dg || !W2().kip) return; for (const k of KW()) { const d = dg.kip[k.i]; if (k.w === 'buik' && !k.hop) { d.weg = true; continue; } zet(d, kipbeeld(k.i, { id: 'kip', f: k.f || 0, wissel: k.wissel || 0, loopt: k.loopt || k.hop > 0 }, k.links), k.x, k.y - (k.z || 0) - (k.w === 'schoot' ? 7 : k.loopt && (k.f * 9 | 0) & 1 ? 1 : 0), k.y + (k.w === 'schoot' ? 1 : 0)); } };
  const schim = (g, X, Y, b) => { g.fillStyle = 'rgba(27,42,99,.32)'; g.fillRect(X - b + 2, Y - 2, b * 2 - 2, 4); g.fillRect(X - b, Y - 1, b * 2 + 2, 2); };
  E.onder = (g, cx, cy) => { if (!E.hier() || !dg) return; E.kipteken(); const w = W2();
    w.nat.forEach((n, i) => { if (!n) return; const x = KX(i % 8) - cx, y = RIJ[i >> 3] - cy; g.fillStyle = `rgba(38,16,44,${(.2 + .4 * n).toFixed(2)})`; g.fillRect(x - 8, y - 6, 16, 9); g.fillRect(x - 6, y - 8, 13, 13); if (n >= 1 && !w.gezakt) { g.fillStyle = 'rgba(160,220,240,.55)'; const l = 2 + Math.round(Math.sin(S.t * 2 + i) * 1.4); g.fillRect(x - 5, y + 2, l + 2, 1); g.fillRect(x + 3, y + 3, l, 1); } });
    for (const q of stippen) { g.fillStyle = `rgba(38,16,44,${(.35 * (1 - q.t / 5)).toFixed(2)})`; g.fillRect(q.x - 2 - cx | 0, q.y - cy | 0, 4, 2); }
    for (const k of KW()) if (k.w !== 'buik' && k.w !== 'schoot') schim(g, Math.round(k.x) - cx, Math.round(k.y) - cy, 5); if (w.bank) schim(g, BANK[0] - cx, BANK[1] - cy, 46); };
  E.teken = (g, cx, cy) => { if (!E.hier() || !dg) return; const w = W2(); for (const q of pr) { g.globalAlpha = klem((q.l - q.t) * 6, 0, 1); g.fillStyle = q.k; g.fillRect(Math.round(q.x - cx), Math.round(q.y - cy), q.s, q.s); } g.globalAlpha = 1;
    // glinstering op wat net water kreeg
    w.nat.forEach((n, i) => { if (n < 1 || w.gezakt) return; const u = (S.t * .7 + R(i, 4)) % 1; if (u < .25) { g.fillStyle = '#ffffff'; g.globalAlpha = .9 - u * 3; g.fillRect(KX(i % 8) - 4 + R(i, 7) * 8 - cx | 0, RIJ[i >> 3] - 12 + R(i, 8) * 5 - cy | 0, 2, 2); } }); g.globalAlpha = 1;
    // damp van de soep
    if (w.kom && (w.hap || 0) < 3) for (const s of [-17, 17]) for (let i = 0; i < 3; i++) { const u = (S.t * .5 + i / 3 + (s > 0 ? .2 : 0)) % 1; g.globalAlpha = .5 * (1 - u); g.fillStyle = '#fff4e4'; g.fillRect(BANK[0] + s + Math.sin(u * 7 + i) * 2 - cx | 0, BANK[1] - 18 - u * 15 - cy | 0, 2, 3); } g.globalAlpha = 1;
    vlinders(g, cx, cy); };
  // twee vlinders overdag, en een zwerm spreeuwen als de zon laag staat
  const vlinders = (g, cx, cy) => { const u = S.tijd; if (u < 1080) for (let i = 0; i < 5; i++) { const x = 760 + i * 71 + Math.sin(S.t * .31 + i * 2) * 60 + Math.sin(S.t * 1.7 + i) * 9 - cx | 0, y = [470, 560, 330, 690, 214][i] + Math.cos(S.t * .27 + i) * 34 + Math.sin(S.t * 3.1 + i) * 4 - cy | 0, op = (S.t * 9 + i | 0) & 1; g.fillStyle = ['#fff8ec', '#ffd95e', '#a9c4f0'][i % 3]; g.fillRect(x - (op ? 3 : 2), y - (op ? 1 : 2), 2, 3); g.fillRect(x + 1, y - (op ? 1 : 2), 2, 3); g.fillStyle = '#4a2c48'; g.fillRect(x, y - 1, 1, 3); }
    else if (u < 1190) { const s = (S.t * 26) % 1100; for (let i = 0; i < 17; i++) { const x = s - 200 + R(i, 1, 5) * 110 + Math.sin(S.t * .8 + i) * 12 | 0, y = 26 + R(i, 2, 5) * 46 + Math.sin(S.t * .6 + i * .4) * 10 | 0, op = (S.t * 8 + i * 3 | 0) % 3; g.fillStyle = '#4a3658'; g.fillRect(x, y, 2, 1); g.fillRect(x - 2, y - (op ? 1 : 0), 2, 1); g.fillRect(x + 2, y - (op ? 1 : 0), 2, 1); } } };

  // ---- aanmelden bij D.werk. Dat bestand komt later, dus pas bij de eerste keer
  E.meld = () => { if (!D.werk || D.werk.P.kaaterf) return; const rust = () => !document.getElementById('boek').hidden; D.werk.maak('kaaterf', { stand: {}, doe: {
    kippen: { uitleg: 'E is slikken, Q is neerzetten', waar: () => E.kipdoel(), tik: () => { if (!rust() && inren() === 3 && KW().every(k => !k.hop)) D.werk.af({ goed: 2 }); }, kansen: kipkans },
    kolen: { uitleg: 'Drinken bij de put, spuiten bij een rij', waar: () => E.kooldoel(), tik: (dt, d) => { if (!rust() && natrij(d.ronde - 1) === 8) D.werk.af({ goed: W2().natspuit ? 1 : 2, nat: W2().natspuit || 0 }); }, kansen: E.drinkkans },
    kussen: { uitleg: 'Houd spatie vast', waar: () => [STOEP[0], STOEP[1] - 20, 'akkers'], tik: dt => { if (rust()) return; mina(dt); if (W2().mf === 'weg' && blaas < .05) D.werk.af({ goed: 2 }); }, kansen: E.kussenkans } } }); };
})();
