// Klank en sfeer: vertaalt wat er in het spel gebeurt naar 01-geluid.js. Alles mag altijd, ook voor de eerste klik.
(() => {
  const A = window.Geluid; if (!A) { const niks = () => false; D.klank = new Proxy({}, { get: () => niks }); D.sfeer = niks; return; }
  const G = A._G, klem = (x, a, b) => Math.min(b, Math.max(a, x));

  // De intro van het spel heeft andere tijden dan het stuk: feest 0, briefje 9, grot 13, zwart en stil 18, ochtend 22,5, eind 32.
  // _dag is de omgeving van overdag zonder de muziek erbij, zodat die als eerste klaar kan staan.
  // Deze functie draait ook in de rekenaar op de achtergrond en mag dus niets van buiten gebruiken.
  const introtijden = G => { G.omgeving._dag = G.omgeving.dag; const s = G.stukken.intro; if (!s || s.lengte !== 60) return; s.lengte = 64; s.momenten = { feest: 0, brief: 9, grot: 13, stil: 18, ochtend: 22.5, eind: 32 };
    s.noten = s.noten.flatMap(e => { if (e.t < 17.5) return [e]; if (e.t < 26) return [{ ...e, t: e.t + .5 }]; if (e.t >= 40) return [{ ...e, t: e.t + 5 }]; return e.i === 'bom' || e.i === 'stamp' || e.t > 34 ? [] : [{ ...e, d: Math.min(e.d, 35 - e.t) }]; }); };
  introtijden(G);

  // ---- klaarzetten: het rekenwerk gebeurt in een aparte draad, zodat het titelscherm blijft lopen
  const FX = ['slok', 'slokgroot', 'spuug', 'vak', 'kies', 'kannie', 'klont', 'schrijf', 'schrik', 'blub', 'stap', 'stapsteen', 'staphout', 'stapnat', 'stem_truus', 'stem_bol', 'stem_prul', 'stem_kaat', 'stem_mina', 'stem_sjaan', 'kip', 'eend', 'hond', 'timmer', 'klop', 'bel', 'plons', 'beet', 'menggoed', 'mengfout', 'plat', 'hoedop', 'hoedaf', 'voetstap', 'snurk', 'haan'];
  // Eerst alleen wat de eerste dag nodig heeft: 01-geluid.js bewaart hooguit 96 MB aan noten en alles samen is meer dan dat.
  // De nacht komt aan het eind van de middag, en een stuk dat er weer uit gevallen kan zijn, als het begint.
  const EERST = [['intro', '_dag'], FX, ['dag'], ['hersteld', 'bewijs', 'betrapt', 'ochtend', 'binnen', 'hol', 'rivier']], NACHT = [['nacht', 'spanning'], ['herberg']];
  const script = document.currentScript ? document.currentScript.textContent : '', van = script.indexOf('// Geluid voor Gloop.'), eindzin = 'window.Geluid = A;\n})();\n})();', tot = script.indexOf(eindzin, van), pre = new Map();
  const wikkel = (G, doe) => { for (const i in G.instr) { const f = G.instr[i]; G.instr[i] = (n, d, v, r, o) => doe('n' + i + n + '|' + d + '|' + v + JSON.stringify(o), () => f(n, d, v, r, o)); } for (const n in G.fx) { const f = G.fx[n], m = f.maak; f.maak = (r, k) => doe('f' + n + k, () => m(r, k)); } for (const n in G.omgeving) { const o = G.omgeving[n], b = o.bed; if (b && n[0] !== '_') o.bed = r => doe('b' + n, () => b(r)); } };
  // in de aparte draad: zelfde code, maar elk resultaat gaat naar het spel in plaats van naar een AudioBuffer
  const rekenaar = (introtijden, wikkel) => {
    self.AudioBuffer = class { constructor() { this.length = 0; } copyToChannel() { } }; const echt = self.setTimeout; self.setTimeout = f => echt(f, 0); introtijden(Geluid._G);
    wikkel(Geluid._G, (k, reken) => { const uit = reken(), l = (Array.isArray(uit) ? uit : [uit]).map(c => c.slice()); postMessage([k, Array.isArray(uit) ? l : l[0]], [...new Set(l.map(c => c.buffer))]); return uit; });
    self.onmessage = async e => { for (let i = 0; i < e.data.length; i++) { await Geluid.klaarzetten(...e.data[i]); postMessage([i]); } };
  };
  const stand = { klaar: 0, draad: false, muziek: null, omgeving: null };
  const bron = van < 0 || tot < 0 ? '' : 'self.window = self;\n' + script.slice(van, tot + eindzin.length) + `\n(${rekenaar})(${introtijden}, ${wikkel});`; let draden = !!bron && !!window.Worker;
  wikkel(G, (k, reken) => { const h = pre.get(k); if (h) { pre.delete(k); return h; } return reken(); });
  // Een klus: groepjes namen op volgorde klaarzetten. Lukt de aparte draad niet, dan in hapjes in het spel zelf.
  const doeKlus = groepen => new Promise(ok => {
    let w, url, rij = Promise.resolve(), sleutels = [], dicht = false, wacht = 0, af = 0;
    const stop = () => { dicht = true; clearTimeout(wacht); if (w) w.terminate(); if (url) URL.revokeObjectURL(url); };
    const zelf = async () => { for (; af < groepen.length; af++) { await A.klaarzetten(...groepen[af]); stand.klaar++; } pre.clear(); ok(); };
    const mis = () => { if (dicht) return; stop(); draden = false; rij.then(zelf); };
    if (!draden) return zelf();
    try { url = URL.createObjectURL(new Blob([bron], { type: 'text/javascript' })); w = new Worker(url); } catch (e) { return mis(); }
    wacht = setTimeout(mis, 20000); w.onerror = e => { e.preventDefault(); mis(); };
    w.onmessage = e => { if (dicht) return; const [k, d] = e.data; clearTimeout(wacht); wacht = setTimeout(mis, 20000); stand.draad = true; if (typeof k === 'string') { pre.set(k, d); sleutels.push(k); return; }
      const mijn = sleutels, laatste = k === groepen.length - 1; sleutels = []; if (laatste) stop(); rij = rij.then(() => A.klaarzetten(...groepen[k])).then(() => { mijn.forEach(q => pre.delete(q)); af = k + 1; stand.klaar++; if (laatste) ok(); }); };
    w.postMessage(groepen);
  });
  let klussen = Promise.resolve(); const klus = groepen => klussen = klussen.then(() => doeKlus(groepen)), klaar = klus(EERST);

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
    klaar, stand, rust: () => klussen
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
  let nachtklaar = false; const vers = {};
  const zet = (m, o) => { if (stand.muziek !== m) { stand.muziek = m; A.muziek(m); if (m && gestart && A._geheugen() > 88 && !(performance.now() - vers[m] < 60000)) { vers[m] = performance.now(); klus([[m]]); } } if (stand.omgeving !== o) { stand.omgeving = o; A.omgeving(o); } };
  const wieIs = id => (S().mensen || []).find(m => m.id === id);
  D.sfeer = dt => {
    const s = D.S; if (!s) return;
    // de film regelt zijn eigen muziek; daarna beginnen we met een schone lei
    if (s.fase === 'film') { stand.muziek = stand.omgeving = undefined; return; }
    // op het titelscherm pas na de eerste toets, anders rekent die toets nog muziek uit die de intro meteen weer wegdrukt
    if (s.fase === 'titel' && (!gestart || (titelT += dt) < .5)) return;
    if (s.fase !== 'spel') return zet('dag', 'dag');
    const u = ((s.tijd / 60) % 24 + 24) % 24, nacht = u >= 20.5 || u < 5.5, g = s.ik, k = s.kamer, hoed = nacht && g.hoed ? 1 : 0;
    if (nacht || u >= 16.5) { if (!nachtklaar && gestart) { nachtklaar = true; klus(NACHT); } } else if (u > 6) nachtklaar = false;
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
