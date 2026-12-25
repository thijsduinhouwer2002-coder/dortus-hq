// Klank en sfeer: vertaalt wat er in het spel gebeurt naar 01-geluid.js. Alles mag altijd, ook voor de eerste klik.
(() => {
  const A = window.Geluid; if (!A) { const niks = () => false; D.klank = new Proxy({}, { get: () => niks }); D.sfeer = niks; return; }
  const G = A._G, klem = (x, a, b) => Math.min(b, Math.max(a, x));

  // De intro van het spel heeft andere tijden dan het stuk: feest 0, briefje 9, grot 13, zwart en stil 18, ochtend 22,5, eind 32.
  { const s = G.stukken.intro; if (s && s.lengte === 60) { s.lengte = 64; s.momenten = { feest: 0, brief: 9, grot: 13, stil: 18, ochtend: 22.5, eind: 32 };
    s.noten = s.noten.flatMap(e => { if (e.t < 17.5) return [e]; if (e.t < 26) return [{ ...e, t: e.t + .5 }]; if (e.t >= 40) return [{ ...e, t: e.t + 5 }]; return e.i === 'bom' || e.i === 'stamp' || e.t > 34 ? [] : [{ ...e, d: Math.min(e.d, 35 - e.t) }]; }); } }

  // ---- voorraad: alleen in het geheugen wat nu klinkt of zo nodig is
  // Een aparte draad rekent in vlagen: is er voor minder dan zes tellen muziek, dan start hij, vult aan tot achttien tellen en stopt weer.
  // Hij rekent noten, effecten, omgeving en galm uit, een paar tellen voor ze klinken. Wat niet meer nodig is, gaat weg.
  // De noten zijn monster voor monster gelijk aan wat 01-geluid.js zelf zou maken; is er iets niet op tijd, dan maakt die het alsnog.
  const MAX = 20 * 1048576, DICHTBIJ = 6, VER = 18, BEGIN = 5, nu = () => performance.now(), echt = { ...A };
  const FX = ['slok', 'slokgroot', 'spuug', 'vak', 'kies', 'kannie', 'klont', 'schrijf', 'schrik', 'blub', 'stap', 'stapsteen', 'staphout', 'stapnat', 'stem_truus', 'stem_bol', 'stem_prul', 'stem_kaat', 'stem_mina', 'stem_sjaan', 'kip', 'eend', 'hond', 'timmer', 'klop', 'bel', 'plons', 'beet', 'menggoed', 'mengfout', 'plat', 'hoedop', 'hoedaf'], NACHTFX = ['voetstap', 'voetstaphout', 'snurk', 'kraak', 'haan'], FILMFX = ['glas', 'blader', 'puin', 'hark', 'klokslag'], TUNES = ['hersteld', 'bewijs', 'betrapt', 'ochtend'], RUIMTES = ['dorp', 'kamer', 'nacht'];
  const stand = { klaar: 0, draad: false, muziek: null, omgeving: null, mis: 0 }, voorraad = new Map(), galm = {}, plek = {}, gebruikt = {}; let bezet = 0, aangereikt = null;
  // 01-geluid.js maakt van elk rekenresultaat een AudioBuffer. Een leeg resultaat betekent: pak de buffer die al klaarligt.
  const Buf = window.AudioBuffer; if (Buf) { window.AudioBuffer = function (o) { if (!o.length && aangereikt) return aangereikt; return new Buf(o); }; window.AudioBuffer.prototype = Buf.prototype; }
  const maakBuf = l => { const b = new Buf({ numberOfChannels: l.length, length: l[0].length, sampleRate: G.SR }); l.forEach((c, i) => b.copyToChannel(c, i)); return b; }, wis = l => l.forEach(c => { if (c.buffer.transfer) c.buffer.transfer(0); }), grootte = b => b.duration * b.sampleRate * b.numberOfChannels * 4;
  // 01-geluid.js bewaart zelf ook noten, tot een vaste grens. Met een opgegeven lengte van een achtste daarvan blijven dat er acht; de voorraad hier is de baas.
  const legNoot = (k, l) => { if (voorraad.has(k)) return voorraad.get(k); const b = maakBuf(l), n = { b, mb: grootte(b) }; Object.defineProperty(b, 'length', { value: 3 * 1048576 }); voorraad.set(k, n); bezet += n.mb; return n; };
  const naamNoot = (i, n, d, v, o) => `${i}${n}|${d}|${v}|${JSON.stringify(o || {})}`, LEEG = new Float32Array(0), leeg = G.leeg, zaad = G.zaad;
  // Galm die al uitgerekend is: laat 01-geluid.js over niets rekenen en geef de klare buffer. Alleen zolang doe() loopt.
  const metGalm = doe => { if (!RUIMTES.every(r => galm[r])) return doe(); G.leeg = (...a) => aangereikt ? LEEG : leeg(...a); G.zaad = s => { aangereikt = galm[s] || null; return zaad(s); }; /* een geluidje dat nog niet klaarlag, wordt hier gewoon alsnog gemaakt */ try { return doe(); } finally { G.leeg = leeg; G.zaad = zaad; } };
  const gewoon = doe => { const a = G.leeg, b = G.zaad; G.leeg = leeg; G.zaad = zaad; aangereikt = null; try { return doe(); } finally { G.leeg = a; G.zaad = b; } }, lijst = u => Array.isArray(u) ? u : [u];
  // Een galm van 2,4 s kost 15 MB. Muziek, effecten, omgeving en tunes delen er daarom een per ruimte, elk met een eigen kraan ervoor die hun volume volgt.
  let bus = 'sfeer', uitgang = null; const gedeeld = {}, kranen = [], kraan = b => echt.volume()[b === 'duik' ? 'muziek' : b] ** 1.6, naar = (b, doe) => { const was = bus; bus = b; try { return metGalm(doe); } finally { bus = was; } };
  const AC = window.AudioContext, gewoneGalm = AC && AC.prototype.createConvolver; if (AC) AC.prototype.createConvolver = function () { const b = bus, r = uitgang && RUIMTES.find(r => galm[r] && galm[r] === aangereikt); if (!r) return gewoneGalm.call(this);
    const c = gedeeld[r] || (gedeeld[r] = gewoneGalm.call(this)), k = this.createGain(); if (!c.buffer) { c.normalize = false; c.buffer = galm[r]; c.connect(uitgang); } k.connect(c); k.connect = () => { }; k.gain.value = kraan(b); kranen.push([k, b]); return k; };
  // de uitgang is de knop die in 01-geluid.js aan de begrenzer hangt
  const zoekUitgang = doe => { const N = window.AudioNode && AudioNode.prototype, was = N && N.connect; if (!N || !window.DynamicsCompressorNode) return doe(); N.connect = function (d, ...a) { if (d instanceof DynamicsCompressorNode) uitgang = this; return was.call(this, d, ...a); }; try { return doe(); } finally { N.connect = was; } };
  A.volume = (...a) => { const v = echt.volume(...a); if (a.length) kranen.forEach(([k, b]) => { k.gain.cancelScheduledValues(0); k.gain.value = kraan(b); }); return v; };
  // onder een tune zakt de muziek weg, en haar galm dus ook: zelfde verloop als in 01-geluid.js
  const zak = (naam, o = {}) => { const s = G.stukken[naam], laag = o.demp ?? s.demp ?? .25, L = s.lengte * 60 / s.tempo; kranen.forEach(([k, b]) => { if (b !== 'duik') return; const p = k.gain, t = k.context.currentTime, v = kraan(b); p.cancelScheduledValues(t); p.setValueAtTime(p.value, t); p.linearRampToValueAtTime(laag * v, t + .2); p.setValueAtTime(laag * v, t + Math.max(.25, L - .3)); p.linearRampToValueAtTime(v, t + L + 1.2); }); };
  const instr = { ...G.instr }, maak = {}, bedden = {};
  for (const i in instr) G.instr[i] = (n, d, v, r, o) => { const k = naamNoot(i, n, d, v, o); let h = voorraad.get(k); if (h) { voorraad.delete(k); voorraad.set(k, h); } else { stand.mis++; h = legNoot(k, lijst(gewoon(() => instr[i](n, d, v, r, o)))); } aangereikt = h.b; return LEEG; };
  for (const n in G.fx) { const f = G.fx[n]; maak[n] = f.maak; f.maak = (r, k) => { stand.mis++; return gewoon(() => maak[n](r, k)); }; }
  for (const n in G.omgeving) { const o = G.omgeving[n]; if (o.bed) { bedden[n] = o.bed; o.bed = r => { stand.mis++; return gewoon(() => bedden[n](r)); }; } }

  // Alle noten van een stuk met hun tijd. Zelfde speling als in 01-geluid.js; die neemt _p over als het er al staat.
  const partij = naam => { const s = G.stukken[naam]; if (s._lijst) return s._lijst; const r = G.rng(G.zaad(s.naam || 'stuk')), los = s.speling ?? .008, spt = 60 / s.tempo;
    s._p = s._p || s.noten.map(e => { let t = e.t; const f = t - Math.floor(t); if (s.swing && Math.abs(f - .5) < .01) t += s.swing * .5 / 3; return { ...e, sec: e.d * spt, op: Math.max(0, t * spt + (r() - .5) * 2 * los), v: klem(e.v * (.94 + r() * .12), .05, 1) }; }).sort((a, b) => a.op - b.op);
    return s._lijst = s._p.map(e => { const v = Math.round(klem(e.v, 0, 1) * 10) / 10 || .1, d = Math.round(e.sec * 40) / 40; return { op: e.op, k: naamNoot(e.i, e.n, d, v, e.o), s: 'n', a: [e.i, e.n, d, v, e.i + e.n + '|' + d + '|' + v + (e.o ? JSON.stringify(e.o) : ''), e.o || {}] }; }); };
  const duur = naam => G.stukken[naam].lengte * 60 / G.stukken[naam].tempo;
  // vanaf waar een stuk straks begint: sommige gaan verder waar ze gebleven waren, aan het begin van een maat
  const begin = (naam, o = {}) => { const s = G.stukken[naam]; if (!s.lus || !s.onthoud || o.opnieuw || !plek[naam]) return 0; const m = (s.maat || 4) * 60 / s.tempo; return Math.floor(Math.max(0, plek[naam] - .3) / m) * m; };
  const stuk = (naam, van, sec) => { const L = duur(naam), lus = G.stukken[naam].lus; return partij(naam).filter(e => e.op >= van - .1 && e.op < van + sec || lus && e.op >= van - L - .1 && e.op < van + sec - L); };
  const eens = f => { const m = new Map(); return a => { if (!m.has(a)) m.set(a, f(a)); return m.get(a); }; };
  const fxen = eens(namen => namen.flatMap(n => G.fx[n] ? Array.from({ length: G.fx[n].varianten || 1 }, (_, i) => ({ k: 'f' + n + i, s: 'f', a: [n, i] })) : [])), GALM = RUIMTES.map(r => ({ k: 'g' + r, s: 'g', a: [r] }));
  const plaats = eens(n => G.omgeving[n] ? [{ k: 'b' + n, s: 'b', a: [n] }, ...fxen((G.omgeving[n].los || []).map(l => l.fx))] : []);
  const heeft = q => q.s === 'n' ? voorraad.has(q.k) : q.s === 'f' ? !!(G.fx[q.a[0]]._b || [])[q.a[1]] : q.s === 'b' ? !!G.omgeving[q.a[0]]._b || !bedden[q.a[0]] : !!galm[q.a[0]] || !draad && !draden;

  const INTROSTUKKEN = ['intro1', 'intro1b', 'intro2', 'intro3', 'intro3b', 'intro3c', 'intro4', 'intro5', 'intro6', 'intro7'].filter(n => G.stukken[n]);
  let loopt = false, muziekNu = null, omgevingNu = null, wachtM = null, wachtO = null;
  // Wat er nodig is, het dringendste eerst.
  const nodig = () => { const s = D.S || {}, u = ((s.tijd / 60) % 24 + 24) % 24, spel = s.fase === 'spel' || s.fase === 'einde', laat = u >= 16.5 || u < 5.5, nacht = u >= 20.5 || u < 5.5, l = [];
    if (wachtM) l.push(...stuk(wachtM.naam, begin(wachtM.naam, wachtM.o), BEGIN)); if (wachtO) l.push(...plaats(wachtO.naam));
    let ver = []; if (muziekNu) { const p = loopt ? Math.max(0, (A.info(muziekNu).positie || 0) * duur(muziekNu)) : begin(muziekNu); l.push(...stuk(muziekNu, p, DICHTBIJ)); ver = stuk(muziekNu, p + DICHTBIJ, VER - DICHTBIJ); }
    if (!spel) l.push(...stuk('intro', 0, BEGIN)); l.push(...GALM);
    if (omgevingNu) l.push(...plaats(omgevingNu)); if (!spel) l.push(...plaats('dag'), ...partij('intro'), ...INTROSTUKKEN.flatMap(n => partij(n)), ...fxen(FILMFX), ...plaats('hol')); l.push(...fxen(FX));
    for (const n of !spel ? ['dag'] : nacht ? ['spanning', 'herberg', 'nacht'] : laat ? ['dag', 'nacht', 'spanning', 'herberg'] : ['dag']) if (n !== muziekNu) l.push(...stuk(n, begin(n), BEGIN));
    TUNES.forEach(n => { if (laat || !spel || n === 'hersteld' || n === 'bewijs') l.push(...partij(n)); }); if (spel) for (const n of nacht ? ['nacht', 'binnen', 'herberg'] : laat ? ['dag', 'rivier', 'nacht', 'binnen'] : ['dag', 'rivier', 'hol']) l.push(...plaats(n)); if (laat) l.push(...fxen(NACHTFX)); return [l, ver]; };

  const script = document.currentScript ? document.currentScript.textContent : '', van = script.indexOf('// Geluid voor Gloop.'), eindzin = 'window.Geluid = A;\n})();\n})();', tot = script.indexOf(eindzin, van);
  // Deze functie draait in de aparte draad, naast een eigen kopie van 01-geluid.js. De galm komt uit een nagemaakte geluidskaart.
  const rekenaar = () => { const A = self.Geluid, G = A._G; let vangst = []; self.AudioBuffer = class { constructor() { vangst = []; } copyToChannel(c, i) { vangst[i] = c; } };
    const niks = new Proxy(function () { }, { get: (_, p) => p === 'state' ? 'running' : p === 'currentTime' ? 0 : p === Symbol.toPrimitive ? () => 0 : niks, set: () => true, apply: () => niks }); self.AudioContext = function () { return niks; }; self.document = { hidden: false, addEventListener() { } }; self.setInterval = () => 0; let aan = false;
    self.onmessage = e => { const [k, s, a] = e.data; let u; if (s === 'n') u = G.instr[a[0]](a[1], a[2], a[3], G.rng(G.zaad(a[4])), a[5]); else if (s === 'f') u = G.fx[a[0]].maak(G.rng(G.zaad(a[0] + a[1])), a[1]); else if (s === 'b') u = G.omgeving[a[0]].bed(G.rng(G.zaad(a[0]))); else { if (!aan) aan = A.start(); A.speel('stap', { ruimte: a[0] }); u = vangst; }
      const l = (Array.isArray(u) ? u : [u]).map(c => c.slice()); postMessage([k, l], l.map(c => c.buffer)); }; };
  const bron = van < 0 || tot < 0 ? '' : 'self.window = self;\n' + script.slice(van, tot + eindzin.length) + `\n(${rekenaar})();`;
  let draden = !!bron && !!window.Worker && !!Buf, draad = null, wacht = 0, zelfT = 0, klaarOk, rustig = []; const onderweg = new Map(), klaar = new Promise(ok => { klaarOk = ok; });
  const bewaar = (q, l) => { if (heeft(q)) return; if (q.s === 'n') legNoot(q.k, l); else if (q.s === 'g') galm[q.a[0]] = maakBuf(l); else if (q.s === 'b') G.omgeving[q.a[0]]._b = maakBuf(l); else { const f = G.fx[q.a[0]]; (f._b = f._b || [])[q.a[1]] = maakBuf(l); } };
  const zelfDoen = q => bewaar(q, lijst(gewoon(() => { const a = q.a; return q.s === 'n' ? instr[a[0]](a[1], a[2], a[3], G.rng(G.zaad(a[4])), a[5]) : q.s === 'f' ? maak[a[0]](G.rng(G.zaad(a[0] + a[1])), a[1]) : bedden[a[0]](G.rng(G.zaad(a[0]))); })));
  const stop = () => { if (draad) draad.terminate(); draad = null; draden = false; onderweg.clear(); clearTimeout(wacht); };
  const klok = () => { clearTimeout(wacht); wacht = setTimeout(onderweg.size ? () => { stop(); vul(); } : () => { if (draad) draad.terminate(); draad = null; }, onderweg.size ? 20000 : 1000); };
  const begindraad = () => { const url = URL.createObjectURL(new Blob([bron], { type: 'text/javascript' })); draad = new Worker(url); setTimeout(() => URL.revokeObjectURL(url), 30000);
    draad.onerror = e => { e.preventDefault && e.preventDefault(); stop(); vul(); }; draad.onmessage = e => { const [k, l] = e.data, q = onderweg.get(k); if (!q) return; onderweg.delete(k); stand.draad = true; bewaar(q, l); wis(l); klok(); geefDoor(); if (onderweg.size < 3) vul(); }; };
  let rij = [], rijT = -1e9;
  // De rij opnieuw opstellen kost even, dus hooguit vier keer per tel, of als er iets dringends bij komt.
  const vul = nieuw => { if (nieuw || nu() - rijT > 250) { rijT = nu(); const [l, ver] = nodig(); rij = l.filter(q => !heeft(q)); if (rij.length || draad) rij.push(...ver.filter(q => !heeft(q))); l.push(...ver); if (!rij.length) { if (!stand.klaar++) klaarOk(); rustig.splice(0).forEach(f => f()); ruimOp(l); } }
    if (!draden) { if (rij.length && !zelfT) zelfT = setTimeout(() => { zelfT = 0; const t = nu(); while (rij.length && nu() - t < 5) { const q = rij.shift(); if (!heeft(q)) zelfDoen(q); } geefDoor(); vul(); }, 8); return; }
    try { if (!draad && rij.length) begindraad(); } catch (e) { stop(); return vul(); }
    while (rij.length && onderweg.size < 6) { const q = rij.shift(); if (heeft(q) || onderweg.has(q.k)) continue; onderweg.set(q.k, q); draad.postMessage([q.k, q.s, q.a]); if (onderweg.size === 1) klok(); } };
  const ruimOp = l => { const wel = new Set(l.map(q => q.k)); for (const [k, n] of voorraad) { if (bezet <= MAX) break; if (!wel.has(k)) { voorraad.delete(k); bezet -= n.mb; } }
    for (const n in bedden) if (G.omgeving[n]._b && !wel.has('b' + n)) G.omgeving[n]._b = null; for (const n in G.fx) if (G.fx[n]._b && !wel.has('f' + n + 0) && !(nu() - gebruikt[n] < 60000)) G.fx[n]._b = null; };
  // Muziek of omgeving waarvan het begin nog niet klaar is: het oude zakt alvast weg, het nieuwe volgt zodra het kan.
  const kan = (naam, o) => stuk(naam, begin(naam, o), 1.6).every(heeft), geefDoor = () => { if (wachtM && (kan(wachtM.naam, wachtM.o) || nu() > wachtM.tot)) { const { naam, o } = wachtM; wachtM = null; muziekNu = naam; naar('duik', () => echt.muziek(naam, o)); } if (wachtO && (!bedden[wachtO.naam] || G.omgeving[wachtO.naam]._b || nu() > wachtO.tot)) { const n = wachtO.naam; wachtO = null; omgevingNu = n; echt.omgeving(n); } };
  const onthoud = () => { if (loopt && muziekNu) { const p = A.info(muziekNu).positie; if (p) plek[muziekNu] = p * duur(muziekNu); } };
  A.muziek = (naam, o = {}) => { naam = naam || null; if (naam && !G.stukken[naam]) return false; if (wachtM && wachtM.naam === naam && !o.opnieuw) return true; onthoud(); wachtM = null; if (!loopt || !naam || muziekNu === naam || kan(naam, o)) { muziekNu = naam; return naar('duik', () => echt.muziek(naam, o)); }
    echt.muziek(null, { over: o.over ?? G.stukken[naam].over ?? 1.5 }); muziekNu = null; wachtM = { naam, o, tot: nu() + 2500 }; vul(true); return true; };
  A.omgeving = naam => { naam = naam || null; if (naam && !G.omgeving[naam]) return false; if (wachtO && wachtO.naam === naam) return true; wachtO = null; if (!loopt || !naam || !bedden[naam] || G.omgeving[naam]._b) { omgevingNu = naam; return echt.omgeving(naam); }
    echt.omgeving(null); omgevingNu = null; wachtO = { naam, tot: nu() + 4000 }; vul(true); return true; };
  A.speel = (naam, o) => { gebruikt[naam] = nu(); return naar(o && o.bus || 'fx', () => echt.speel(naam, o)); }; A.tune = (naam, o) => { const ok = naar('muziek', () => echt.tune(naam, o)); if (ok) zak(naam, o); return ok; };
  A.start = () => { if (loopt) return echt.start(); loopt = true; const ok = zoekUitgang(echt.start); if (!ok) loopt = false; return ok; };
  A._geheugen = () => Math.round((bezet + [...Object.values(G.fx).flatMap(f => f._b || []), ...Object.values(G.omgeving).flatMap(o => o._b || []), ...Object.values(galm)].reduce((s, b) => s + (b ? grootte(b) : 0), 0)) / 1048576);
  setInterval(() => { onthoud(); geefDoor(); vul(true); }, 300); vul(true);

  // ---- losse geluiden
  const laatst = {}, S = () => D.S || {}, ik = () => S().ik || {};
  // zelfde geluid niet twee keer kort na elkaar, gemeten op de echte klok
  const mag = (k, ms) => { const t = performance.now(); if (t - (laatst[k] ?? -1e9) < ms) return false; laatst[k] = t; return true; };
  const ruimte = () => !S().kamer ? 'dorp' : S().kamer === 'grot' ? 'nacht' : 'kamer';
  const links = o => o && Number.isFinite(o.x) && Number.isFinite(ik().x) ? klem((o.x - ik().x) / 360, -.7, .7) : 0;
  const speel = (naam, o = {}, ms = 60) => { if (!mag(naam, ms)) return false; return A.speel(naam, { ruimte: ruimte(), ...o }); };
  const tune = (naam, o) => mag('tune' + naam, 1500) && A.tune(naam, o);
  let gestart = false;
  const start = () => { if (gestart) return A.start(); gestart = !!A.start(); if (!gestart) return false;
    // de galm van elke ruimte alvast maken, een voor een, anders kost het eerste geluid in een nieuwe ruimte een beeldje
    ['dorp', 'kamer', 'nacht'].forEach((r, i) => ['fx', 'sfeer'].forEach((bus, j) => setTimeout(() => A.speel('stap', { volume: 0, ruimte: r, bus }), 150 * (i * 2 + j) + 60))); return true; };
  const GROND = { steen: 'stapsteen', hout: 'staphout', nat: 'stapnat', zacht: 'stap' };
  const K = D.klank = {
    start, stil: aan => aan === undefined ? A.stil() : A.stil(aan), pauze: aan => A.pauze(aan),
    pak: () => speel('vak', { volume: 1 }), slok: groot => speel(groot ? 'slokgroot' : 'slok'), spuug: () => speel('spuug'), gil: () => speel('schrik', {}, 300),
    // een kort stemgeluid per zin, uit de richting van wie er praat
    praat: id => { const m = (S().mensen || []).find(q => q.id === id); if (!mag('praat', 180)) return false; return id === 'gloop' ? speel('blub', { volume: .7 }) : m || G.fx['stem_' + id] ? speel('stem_' + id, { pan: links(m) * .6 }) : false; },
    feit: () => { speel('schrijf', {}, 500); return tune('bewijs'); }, klop: () => speel('klop', {}, 900), bel: () => speel('bel', {}, 500), fout: () => speel('kannie', {}, 150),
    tok: o => speel('kip', { pan: links(o) }, 250), kwak: o => speel('eend', { pan: links(o) }, 250), woef: o => speel('hond', { pan: links(o || (D.spel && D.spel.hond)) }, 300),
    plons: o => speel('plons', { pan: links(o) }, 200), snurk: () => speel('snurk', { toon: .82 }, 2000), beet: () => speel('beet', {}, 300), meng: goed => speel(goed === false ? 'mengfout' : 'menggoed', {}, 200),
    hersteld: () => tune('hersteld'), betrapt: () => { speel('schrik', {}, 300); return tune('betrapt'); }, ochtend: () => { if (!mag('ochtend', 5000)) return false; const ok = A.speel('haan', { pan: -.3 }); setTimeout(() => A.tune('ochtend'), 1900); return ok; },
    stap: soort => speel(GROND[soort] || (G.fx[soort] ? soort : 'stap'), { pan: 0 }, 150), schrijf: () => speel('schrijf', {}, 400),
    // extra, niet in de afspraak: voor plekken waar het oude spel een van de piepjes hergebruikte
    kies: () => speel('kies', {}, 40), timmer: () => speel('timmer', {}, 110), klont: () => speel('klont', {}, 300), deurdoor: () => speel('plat', {}, 300), hoed: op => speel(op === false ? 'hoedaf' : 'hoedop', {}, 200),
    klaar, stand, rust: () => new Promise(ok => { rustig.push(ok); vul(true); })
  };

  // ---- ondergrond: zelfde maat voor het plein als in 20-wereld.js
  const plassen = [[96, 176, 34, 12], [318, 84, 26, 10], [196, 104, 14, 6]];
  const grond = D.grondsoort = (x, y, kamer = S().kamer) => {
    const k = kamer && D.kamers && D.kamers[kamer]; if (k) return !k.donker ? 'hout' : plassen.some(([a, b, c, d]) => Math.hypot((x - k.x0 - a) / c, (y - k.y0 - b) / d) < 1) ? 'nat' : 'steen';
    if (Math.hypot((x - 560) / 96, (y - 402) / 56) < 1) return 'steen'; if (x > 716 && x < 754 && y > 494 && y < 550 || x > 1118 && x < 1212 && y > 452 && y < 490) return 'hout';
    const w = D.wereld, nat = (a, b) => w && w.isWater[(b | 0) * D.WW + (a | 0)] > 0; return nat(x, y) || nat(x - 12, y) || nat(x + 12, y) || nat(x, y - 9) || nat(x, y + 7) ? 'nat' : 'zacht';
  };

  // ---- sfeer: elke tik kiezen wat er klinkt
  let titelT = 0, loopT = 0, buurT = 0, snurkWas = -1, naspan = 0, rivier = false, kraak = false; const laagWas = {};
  const laag = (n, w) => { w = Math.round(w * 20) / 20; if (laagWas[n] !== w) { laagWas[n] = w; A.laag(n, w); } };
  const zet = (m, o) => { if (stand.muziek !== m) { stand.muziek = m; A.muziek(m); } if (stand.omgeving !== o) { stand.omgeving = o; A.omgeving(o); } };
  const wieIs = id => (S().mensen || []).find(m => m.id === id);
  D.sfeer = dt => {
    const s = D.S; if (!s) return;
    // de film regelt zijn eigen muziek; daarna beginnen we met een schone lei
    if (s.fase === 'film') { stand.muziek = stand.omgeving = undefined; return; }
    // op het titelscherm pas na de eerste toets, anders rekent die toets nog muziek uit die de intro meteen weer wegdrukt
    if (s.fase === 'titel' && (!gestart || (titelT += dt) < .5)) return;
    if (s.fase !== 'spel') return zet('dag', 'dag');
    if (D.dictee?.aan) return zet(D.dictee.muziek, D.dictee.omgeving); // nacht 10 zegt zelf wat er klinkt, en wanneer het stil is
    const u = ((s.tijd / 60) % 24 + 24) % 24, nacht = u >= 20.5 || u < 5.5, g = s.ik, k = s.kamer, hoed = nacht && g.hoed ? 1 : 0;
    let span = 0; // 0 is rustig, 1 tot 3 is hoe erg het is
    if (nacht) {
      const prul = wieIs('prul'), bol = wieIs('bol'), schim = D.spel && D.spel.wie && D.spel.wie.schim, af = m => Math.hypot(m.x - g.x, m.y - g.y), hier = m => m && !m.binnen && (m.kamer || null) === (k || null);
      if (k === 'truus' && (s.wakker || 0) > .12) span = s.wakker > .55 ? 3 : s.wakker > .3 ? 2 : 1;
      if (k === 'bakkerij' && hier(bol)) span = af(bol) < 45 ? 3 : af(bol) < 80 ? 2 : 1;
      if (k === 'herberg' && s.argwaan > 0) span = Math.min(3, s.argwaan);
      if (!k && prul && prul.boos && hier(prul)) span = af(prul) < 50 ? 3 : 2;
      if (!k && hier(schim)) span = Math.max(span, 1);
    }
    naspan = span ? 5 : Math.max(0, naspan - dt); if (!nacht || k === 'herberg' && !span) naspan = 0;
    const spannend = span > 0 || naspan > 0; laag('oog1', span >= 1 ? 1 : 0); laag('oog2', span >= 2 ? 1 : 0); laag('oog3', span >= 3 ? 1 : 0); laag('hoed', hoed);
    rivier = !k && !nacht && g.x > (rivier ? 1000 : 1040);
    if (D.wereld) { const w = D.wereld; laag('heel', klem((w.kapot.filter(q => q.gemaakt).length + w.daken.filter(q => q.weg).length) / 8, 0, 1)); }
    // bij Truus is het stil op de klok en haar gesnurk na: daar moet je naar luisteren
    const kalm = k === 'herberg' ? 'herberg' : k === 'grot' || k && nacht ? null : nacht ? 'nacht' : 'dag'; if (k === 'herberg') laag('laat', klem(((u < 12 ? u + 24 : u) - 21) / 4, 0, 1));
    zet(spannend ? 'spanning' : kalm, k === 'herberg' ? 'herberg' : k === 'grot' ? 'hol' : k ? 'binnen' : nacht ? 'nacht' : rivier ? 'rivier' : 'dag');
    // eigen stappen
    if (g.loopt) { if ((loopT -= dt) <= 0) { loopT = .3; K.stap(grond(g.x, g.y)); } } else loopT = .08;
    // 's nachts hoor je wie er vlakbij loopt
    if (nacht && (buurT -= dt) <= 0) { const m = [...(s.mensen || []), D.spel && D.spel.wie && D.spel.wie.schim].filter(q => q && !q.binnen && q.loopt && (q.kamer || null) === (k || null)).map(q => [Math.hypot(q.x - g.x, q.y - g.y), q]).sort((a, b) => a[0] - b[0])[0]; if (m && m[0] < 190) { buurT = m[1].boos ? .27 : .42; speel(k ? 'voetstaphout' : 'voetstap', { volume: klem(1.1 - m[0] / 190, .1, 1), pan: links(m[1]) }, 150); } }
    // een snurk begint als S.snurk weer vooraan staat en is uitgeklonken voor S.stil
    if (k === 'truus' && nacht) { const t = s.snurk || 0; if (!s.stil && t > 0 && (snurkWas < 0 || t < snurkWas) && t < .6) K.snurk(); if (t > 0) snurkWas = t; if (s.wakker > .4 && !kraak) speel('kraak'); kraak = s.wakker > .4; } else { snurkWas = -1; kraak = false; }
  };
})();
