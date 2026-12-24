// Geluid buiten het dorp: omgeving en stappen voor haven, akkers en bos, en losse geluiden voor de makers.
// Haakt in op 15-klank.js zonder daar iets te wijzigen: D.sfeer, D.klank.stap en Geluid.omgeving krijgen er een laagje omheen.
//   D.gebiedklank.los.meeuw(o)        speelt een los geluid. o mag een plek zijn ({x, y}: links, rechts en ver weg), of { x, y, volume, toon }
//   D.gebiedklank.plek = S => ...     zegt in welk gebied Gloop is. Nu S.plek; heet dat straks anders, zet dan alleen deze.
//   D.grondsoort(x, y, plek)          'gras', 'zand', 'steen', 'hout', 'tegel' of 'nat', ook voor de gebieden en alle kamers
// Alles wordt in een aparte draad uitgerekend zodra Gloop een gebied in loopt, en bewaard op halve maat (22050 per tel).
(() => {
  const A = window.Geluid, K = D.klank, gk = D.gebiedklank = { los: {}, plek: S => S.plek || S.oord || null, stand: { klaar: 0, draad: false, omgeving: null, zelf: 0, langst: 0 } };
  const klem = (x, a, b) => Math.min(b, Math.max(a, x)), S = () => D.S || {};
  const GEBIED = ['haven', 'akkers', 'bos', 'heuvel', 'jaagpad'], hier = () => { const s = S(); const p = gk.plek(s); return (!s.kamer || s.kamer === p) && GEBIED.includes(p) ? p : null; };   // bij de bouwer is S.kamer buiten het dorp de naam van het gebied

  // ---- waar loop je op ----------------------------------------------------------------------
  // Een rooster van 8 bij 8, een keer uit de grondtekening gehaald als het gebied af is. Een klein kopietje, dan blijft de tekening zelf snel.
  const C = 8, roosters = {}, KAMER = { bol: 'tegel', dokter: 'tegel', molen: 'steen', melkerij: 'steen', toren: 'steen' };   // de rest is hout
  const soortVan = (r, g, b) => { const hoog = Math.max(r, g, b), laag = Math.min(r, g, b); return b >= g && r < g ? 'nat' : g > r + 4 ? 'gras' : hoog - laag < 34 ? 'steen' : 'zand'; }, SOORT = ['gras', 'zand', 'steen', 'hout', 'nat'];
  // half: de rijen die al klaar zijn. Per keer vier rijen van 8 hoog, dat kost ongeveer een milliseconde.
  const half = {}, rooster = (id, rijen = Infinity) => { const o = D.gebied && D.gebied[id]; if (roosters[id] || !o || !o.af || !o.isWater) return roosters[id];
    const q = half[id] || (half[id] = { w: Math.ceil(o.W / C), h: Math.ceil(o.H / C), y: 0, cel: null, c: document.createElement('canvas') }), { w, h, c } = q; if (!q.cel) { q.cel = new Uint8Array(w * h); c.width = w * 4; c.height = 16; q.g = c.getContext('2d', { willReadFrequently: true }); }
    const cel = q.cel, tel = [0, 0, 0, 0, 0];
    for (; q.y < h && rijen > 0; q.y += 4, rijen -= 4) { q.g.clearRect(0, 0, w * 4, 16); q.g.drawImage(o.grond, 0, q.y * C, w * C, 4 * C, 0, 0, w * 4, 16); const d = q.g.getImageData(0, 0, w * 4, 16).data;
      for (let r = 0; r < 4 && q.y + r < h; r++) for (let x = 0; x < w; x++) { const y = q.y + r; tel.fill(0); for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) { const n = ((r * 4 + j) * w * 4 + x * 4 + i) * 4; tel[SOORT.indexOf(soortVan(d[n], d[n + 1], d[n + 2]))]++; }
        cel[y * w + x] = o.isWater[Math.min(o.H - 1, y * C + 4) * o.W + Math.min(o.W - 1, x * C + 4)] ? 4 : tel.indexOf(Math.max(tel[0], tel[1], tel[2])); } }
    if (q.y < h) return undefined;
    // steiger, brug en pont liggen los over het water: wie daar loopt, loopt op planken
    for (const d of o.dingen) if (['steiger', 'brug', 'pont', 'planken'].includes(d.naam)) { const b = d.stuk || d.c; if (b) for (let y = Math.max(0, d.y / C | 0); y < h && y * C < d.y + b.height; y++) for (let x = Math.max(0, d.x / C | 0); x < w && x * C < d.x + b.width; x++) if (cel[y * w + x] === 4 || d.naam === 'planken') cel[y * w + x] = 3; }
    c.width = 0; delete half[id]; return roosters[id] = { w, h, cel }; };
  // o.W is ook bij een vergeten gebied bekend, het rooster blijft dus gewoon geldig
  const dorp = D.grondsoort, grond = D.grondsoort = (x, y, plek) => { const s = S(), k = plek === undefined ? s.kamer : D.kamers && D.kamers[plek] ? plek : null, g = plek === undefined ? hier() : GEBIED.includes(plek) ? plek : null;
    if (g) { const r = roosters[g]; return r ? SOORT[r.cel[klem(y / C | 0, 0, r.h - 1) * r.w + klem(x / C | 0, 0, r.w - 1)]] : 'gras'; }
    if (k && k !== 'grot') { if (k === 'botenhuis' && D.kamers[k].isWater && D.kamers[k].isWater[(y | 0) * D.kamers[k].W + (x | 0)]) return 'nat'; return KAMER[k] || 'hout'; }
    return dorp ? dorp(x, y, plek) : 'gras'; };
  gk.grond = grond; gk.rooster = rooster;
  if (!A || !A._G || !K || !K.stand) { for (const n of 'meeuw kraai koe schaap geit varken bijen vlieg krab boei touw kabbel appel bonk boom geruis uil hek eend kip plons'.split(' ')) gk.los[n] = () => false; return; }
  const G = A._G;

  // ---- de geluiden --------------------------------------------------------------------------
  // Deze functie draait in de aparte draad, naast een eigen kopie van 01-geluid.js. Zelfde bouwstenen als het dorp.
  const makers = G => { const { bult, lijn, klap, slip, bank, hout, ruis, bel, stem, af } = G.dorpshulp, L = G.lijf, T = G.TAU, SR = G.SR, leeg = G.leeg;
    const golf = (D, r, laag, hoog, tot = 5) => { const p = Array.from({ length: tot }, (_, i) => [i + 1, r() * T, (.6 + r() * .4) / Math.sqrt(i + 1)]), m = p.reduce((a, x) => a + x[2], 0) * .75; return t => { let s = 0; for (const [k, f, a] of p) s += a * Math.sin(T * k * t / D + f); return laag + (hoog - laag) * Math.min(1, Math.max(0, .5 + .5 * s / m)); }; };
    const laag = (b, soort, f, q, v, r) => { const w = (x, t) => typeof x === 'function' ? x(t) : x, h = G.filter(soort, w(f, 0), q); let e = w(v, 0), de = 0; for (let i = 0; i < b.length; i++) { if (!(i & 255)) { const t = i / SR; if (typeof f === 'function') h.zet(f(t)); de = (w(v, t + 256 / SR) - e) / 256; } e += de; b[i] += h(r() * 2 - 1) * e; } };
    const stereo = (sec, r, maak) => { const k = [0, 1].map(() => { const b = leeg(sec + 1); maak(b, G.rng(r() * 1e9)); return G.lus(b, 1); }); let e = 0; for (const b of k) { let g = 0; for (const x of b) g += x; g /= b.length; for (let i = 0; i < b.length; i++) { b[i] -= g; e += b[i] * b[i]; } } const s = .1 / Math.sqrt(e / (2 * k[0].length)); for (const b of k) for (let i = 0; i < b.length; i++) b[i] *= s; return k; };
    const bellen = (b, r, n, van, tot, v) => { for (let i = 0; i < n; i++) bel(b, r() * (b.length / SR - .05), van * (tot / van) ** r(), v * r() ** 2, .1 + r() * .1); };
    return {
      // drie bedden van tien, elf tellen die rond lopen
      bed_haven: r => stereo(10, r, (b, q) => { const g = golf(10, q, .3, 1, 6), h = golf(10, q, .5, 1, 9); laag(b, 'bp', t => 300 + 130 * g(t), .6, t => .6 * g(t), q); laag(b, 'bp', 1150, .6, t => .13 * g(t) ** 2 * h(t), q); laag(b, 'lp', 150, .7, .4, q); bellen(b, q, 420, 280, 1100, .3); }),
      bed_akkers: r => { const g = golf(11, r, .55, 1); return stereo(11, r, (b, q) => { const e = golf(11, q, .6, 1), h = golf(11, q, .15, 1, 8); laag(b, 'bp', t => 380 + 300 * g(t), .6, t => g(t) * e(t), q); laag(b, 'bp', t => 1700 + 500 * g(t), .7, t => .3 * g(t) * h(t), q); laag(b, 'lp', 160, .7, t => .4 * e(t), q); }); },
      // de heuvel: meer wind, hoger en in vlagen. Het jaagpad: rustig stromend water, zonder de bellen van de haven
      bed_heuvel: r => { const g = golf(11, r, .35, 1, 7); return stereo(11, r, (b, q) => { const h = golf(11, q, .2, 1, 9); laag(b, 'bp', t => 460 + 520 * g(t), .8, t => g(t), q); laag(b, 'bp', t => 1900 + 700 * g(t), .9, t => .22 * g(t) * h(t), q); laag(b, 'lp', 140, .7, .3, q); }); },
      bed_jaagpad: r => stereo(10, r, (b, q) => { const g = golf(10, q, .6, 1, 5); laag(b, 'bp', t => 420 + 90 * g(t), .7, t => .5 * g(t), q); laag(b, 'bp', 1500, .7, t => .1 * g(t), q); laag(b, 'lp', 170, .7, .3, q); bellen(b, q, 160, 320, 900, .22); }),
      bed_bos: r => G.omgeving.bos.bed(r),

      meeuw: (r, k) => { const n = [1, 3, 4][k], b = leeg(.25 + n * .42); let t = .01; for (let i = 0; i < n; i++) { const d = n === 1 ? .5 : .4 - i * .03, h = [860, 920, 830][k] * (1 - i * .035); stem(b, t, d, { f: lijn([[0, h * .72], [.16, h * 1.16], [.4, h * 1.05], [1, h * .66]]), v: u => bult(u, .2) ** .8 * (1 - i * .16), scherp: 3.2, tril: .02, schor: .18, ruis: .12, vorm: [[u => 1150 + 500 * bult(u, .3), 2.4, 1], [2700, 4, .28]] }, r); t += d + .035 + r() * .03; } return af(b, 0, .06); },
      kraai: (r, k) => { const n = [1, 2, 3][k], b = leeg(.12 + n * .42); for (let i = 0; i < n; i++) stem(b, .01 + i * (.4 + r() * .03), .29, { f: u => [318, 335, 300][k] * (1.03 + .06 * bult(u, .25) - .14 * u), v: u => bult(u, .16) ** .7 * (1 - i * .12), scherp: 13, tril: .07, schor: .5, ruis: .55, vorm: [[u => 850 + 330 * bult(u, .35), 2.6, 1], [1720, 3.5, .65], [2800, 5, .14]] }, r); return af(b, 0, .05); },
      koe: (r, k) => { const d = [1.7, 1.25][k], b = leeg(d + .1); stem(b, .01, d, { f: lijn([[0, 92], [.3, [128, 140][k]], [.65, 122], [1, 88]]), v: u => bult(u, .4) ** .7, scherp: 7, tril: .015, schor: .1, ruis: .12, vorm: [[u => 260 + 260 * bult(u, .55), 2.6, 1], [u => 640 + 320 * bult(u, .55), 3.5, .5], [1700, 4, .06]] }, r); return af(b, 0, .12); },
      schaap: (r, k) => { const d = [.72, .95][k], b = leeg(d + .1); stem(b, .01, d, { f: u => [262, 214][k] * (1 + .05 * bult(u, .3) - .1 * u), v: u => bult(u, .16) ** .6 * (.68 + .32 * Math.sin(T * [9.2, 8.1][k] * d * u)), scherp: 9, tril: .03, schor: .2, ruis: .2, vorm: [[u => 480 + 180 * bult(u, .3), 3, 1], [1480, 4, .6], [2450, 5, .15]] }, r); return af(b, 0, .06); },
      geit: (r, k) => { const d = [.55, .7][k], b = leeg(d + .1); stem(b, .01, d, { f: u => [352, 318][k] * (1 + .07 * bult(u, .2) - .13 * u), v: u => bult(u, .13) ** .6 * (.6 + .4 * Math.sin(T * [11.5, 10.4][k] * d * u)), scherp: 8, tril: .03, schor: .22, ruis: .2, vorm: [[u => 620 + 190 * bult(u, .3), 3, 1], [1750, 4, .6], [2700, 5, .15]] }, r); return af(b, 0, .05); },
      varken: (r, k) => { const n = [2, 3, 1][k], b = leeg(.12 + n * .2); for (let i = 0; i < n; i++) stem(b, .01 + i * (.17 + r() * .04), n === 1 ? .22 : .13, { f: u => [84, 92, 76][k] * (1.1 - .3 * u), v: u => bult(u, .3) * (1 - i * .15), scherp: 10, tril: .1, schor: .4, ruis: .9, vorm: [[u => 330 + 120 * bult(u, .4), 2.4, 1], [960, 3, .5], [1900, 4, .1]] }, r); return af(b, 0, .04); },
      // een zwermpje: vier bijen die net niet even hoog zoemen
      bijen: (r, k) => { const d = [.85, 1.1][k], b = leeg(d + .06); for (const [f, v] of [[196, 1], [211, .8], [228, .6], [183, .7]]) { const w = r() * 6, h = 2 + r() * 3; stem(b, .005, d, { f: u => f * (1 + .05 * Math.sin(w + u * d * h * 3)), v: u => v * Math.sin(Math.PI * u) ** .8 * (.7 + .3 * Math.sin(w + u * d * h * T)), scherp: 9, tril: .012, ruis: .08, vorm: [[430, 1.4, 1], [980, 2, .4], [1900, 3, .1]] }, r); } return af(b, 0, .08); },
      vlieg: r => { const b = leeg(1.35); stem(b, .005, 1.28, { f: lijn([[0, 232], [.3, 214], [.45, 250], [.7, 206], [1, 190]]), v: u => bult(u, .45) * (.75 + .25 * Math.sin(u * 47)), scherp: 11, tril: .01, ruis: .06, vorm: [[520, 1.6, 1], [1250, 2.4, .5], [2400, 3, .12]] }, r); return af(b, 0, .08); },
      // pootjes en een schaar: harde, droge tikjes
      krab: (r, k) => { const n = [4, 6, 3][k], b = leeg(.42), x = leeg(.42); let t = .004; for (let i = 0; i < n; i++) { klap(x, t, .5 + r() * .4, (i === n - 1 ? 1 : .35 + r() * .35), r, .5); t += .028 + r() * .034; } bank(x, [[1240 + 90 * k, 1, .006], [2050, .6, .004], [3100, .25, .003], [520, .7, .007]], b); return af(b, .7, .04); },
      boei: (r, k) => { const b = leeg(2.4), x = leeg(2.4), f = 587; klap(x, .005, 1.8, 1, r, .15); if (k) klap(x, .62, 2.2, .4, r, .15); bank(x, [[f / 2, .3, .5], [f, 1, .55], [f * 1.004, .5, .6], [f * 1.5, .3, .3], [f * 2.02, .5, .22], [f * 2.98, .2, .1]], b); const l = G.filter('lp', 2200); for (let i = 0; i < b.length; i++) b[i] = l(b[i]); return af(b, 0, .5); },
      touw: (r, k) => { const d = [.75, 1.05, .6][k], b = leeg(d + .2), x = leeg(d + .2), h = [1, .87, 1.16][k]; slip(x, .02, d, u => (34 + 40 * bult(u, .45)) * h, u => .55 * bult(u, .5), r, .35); bank(x, [[238 * h, 1, .022], [415 * h, .9, .015], [760 * h, .45, .009], [1240 * h, .15, .005]], b); ruis(b, .02, d, 'bp', 620, 1, u => bult(u, .5), .05, r); return af(b, .5, .08); },
      // een golfje dat tegen de stenen klotst
      kabbel: (r, k) => { const b = leeg(.75), f = [420, 360, 480, 390][k]; ruis(b, .005, .34, 'bp', u => f * (1.5 - .8 * u), .8, u => bult(u, .22), .55, r); ruis(b, .06, .4, 'bp', 1300, .7, u => bult(u, .25), .1, r); for (let i = 0; i < 7; i++) bel(b, .05 + r() * .38, f * (.8 + r() * 1.5), .3 * r() + .05, .22); return af(b, 0, .1); },
      appel: (r, k) => { const b = leeg(.3), x = leeg(.3); klap(x, .003, 5 + r() * 2, 1, r, .15); bank(x, [[126 + k * 13, 1, .024], [231 + k * 17, .7, .017], [520, .3, .008]], b); ruis(b, .006, .11, 'bp', 1500, .7, u => bult(u, .15) * (.4 + .6 * r()), .12, r); if (k) klap(x, .14, 6, .25, r, .1); return af(b, .5, .05); },
      // een doffe klap op hout, een keer. De klop van het spel is iemand aan de deur: drie keer.
      bonk: (r, k) => { const b = leeg(.4), x = leeg(.4); klap(x, .003, 4 + k, 1, r, .25); bank(x, hout([98, 112, 88][k], .055, .68, r), b); ruis(b, .004, .06, 'lp', 260, .8, u => bult(u, .2), .25, r); return af(b, .8, .06); },
      boom: (r, k) => { const d = [.8, 1][k], b = leeg(d + .1); for (let i = 0; i < 4; i++) ruis(b, .005 + i * .17, .3, 'bp', 1500 + r() * 900, .7, u => bult(u, .25) * (.45 + .55 * r()), .5 * (1 - i * .2), r); ruis(b, .005, d, 'bp', 600, .7, u => bult(u, .15), .2, r); return af(b, 0, .1); },
      // een vlaag door het graan of door de kronen ver weg
      geruis: (r, k) => { const b = leeg(2.7), f = [1500, 1150, 1800][k]; ruis(b, .01, 2.6, 'bp', u => f * (.75 + .5 * bult(u, .45)), .8, u => bult(u, .42) * (.75 + .25 * r()), .6, r); ruis(b, .01, 2.6, 'bp', u => 420 + 260 * bult(u, .45), .7, u => bult(u, .4), .5, r); return af(b, 0, .2); },
      // Gloop op gras: zijn eigen stap, met sprietjes. En op tegels: natter en harder.
      stapgras: (r, k) => { const b = leeg(.24); G.erbij(b, G.fx.stap.maak(r, k)); for (let i = 0; i < 3; i++) L.ruis(b, .012 + i * .035 + r() * .014, .045 + r() * .025, { f: u => 1500 + 260 * (k % 4) + 500 * u, q: 1, v: u => (.14 - i * .03) * Math.sin(Math.PI * u), ruw: .8, korrel: 220 }, r); return L.af(b, { hoog: 3000, eind: .04, begin: .004 }); },
      staptegel: (r, k) => { const b = leeg(.24); G.erbij(b, G.fx.stap.maak(r, k)); L.blok(b, .007, [[560 + 40 * r(), .15, .007], [1050 + 90 * r(), .08, .004]], 1, r, .0016); L.ruis(b, .02, .085, { f: u => 760 + 420 * u, q: 1.6, v: u => .12 * Math.sin(Math.PI * u), ruw: .7, korrel: 90 }, r); L.bel(b, .075 + r() * .03, 420 + 330 * r(), .2, .7, .16); return L.af(b, { hoog: 2700, eind: .035, begin: .003 }); }
    }; };
  // naam: hoeveel soorten, sterkte in dB (zelfde maat als het dorp: kip -16, eend -14, vogel -21), galm, uitleg
  const V = dB => 10 ** ((dB - 2.7) / 20) / (.8 * Math.SQRT1_2);
  const FX = { meeuw: [3, -17, .12, 'meeuw'], kraai: [3, -16, .09, 'kraai'], koe: [2, -16, .1, 'koe in de wei'], schaap: [2, -17, .08, 'schaap'], geit: [2, -17, .07, 'geit'], varken: [3, -15, .04, 'varken knort'], bijen: [2, -20, .03, 'zwermpje bijen'], vlieg: [1, -23, .05, 'vlieg'], krab: [3, -18, .05, 'krab, pootjes en schaar'], boei: [2, -21, .16, 'bel van de boei'], touw: [3, -19, .08, 'touw kraakt'], kabbel: [4, -19, .08, 'golfje tegen de kade'], appel: [2, -14, .04, 'appel valt in het gras'], bonk: [3, -11, .06, 'doffe klap op hout'], boom: [2, -17, .05, 'boom schudt'], geruis: [3, -21, .08, 'vlaag door graan of kronen'],
    stapgras: [8, 0, 0, 'Gloop kruipt over gras'], staptegel: [6, 0, .06, 'Gloop kruipt over tegels'] }, STERK = { stapgras: .13, staptegel: .14 };
  const naamFx = n => 'gebied_' + n, buf = {}, bed = {}, halveer = l => l.map(c => { const u = new Float32Array(c.length >> 1), f = G.filter('lp', 9000, .54), g = G.filter('lp', 9000, 1.31); for (let i = 0, j = 0; i < c.length; i++) { const y = g(f(c[i])); if (i & 1 && j < u.length) u[j++] = y; } return u; });
  const maakBuf = l => { const b = new AudioBuffer({ numberOfChannels: l.length, length: l[0].length, sampleRate: G.SR / 2 }); l.forEach((c, i) => b.copyToChannel(c, i)); return b; };
  // Het spel gooit klanken weg die het zelf niet op zijn lijst heeft staan. Deze blijven: samen zijn ze klein.
  const vast = (o, get) => Object.defineProperty(o, '_b', { get, set() { }, configurable: true });
  let eigen = null; const zelfMakers = () => eigen || (eigen = makers(G));
  for (const n in FX) { const [varianten, dB, galm, uitleg] = FX[n]; buf[n] = []; G.fx[naamFx(n)] = vast({ varianten, v: STERK[n] || V(dB), galm, ruimte: 'dorp', speling: n.startsWith('stap') ? .05 : .035, uitleg, maak: (r, k) => { gk.stand.zelf++; return zelfMakers()[n](r, k); } }, () => buf[n]); }

  // ---- de aparte draad: rekent alles een keer uit en stopt dan
  const script = document.currentScript ? document.currentScript.textContent : '', van = script.indexOf('// Geluid voor Gloop.'), eindzin = 'window.Geluid = A;\n})();\n})();', tot = script.indexOf(eindzin, van);
  const rekenaar = (makers, half) => { const G = self.Geluid._G, M = makers(G), doe = half(G); self.onmessage = e => { const [n, k] = e.data, u = M[n](G.rng(G.zaad(n + k)), k), l = doe(Array.isArray(u) ? u : [u]); postMessage([n, k, l], l.map(c => c.buffer)); }; };
  const bron = van < 0 || tot < 0 ? '' : `self.window = self; self.document = { addEventListener() { } };\n${script.slice(van, tot + eindzin.length)}\n(${rekenaar})(${makers}, G => (${halveer}));`;
  let draden = !!bron && !!window.Worker && !!window.AudioBuffer, draad = null, klok = 0; const rij = [], gevraagd = new Set(), wacht = [];
  const heeft = n => n.startsWith('bed_') ? !!bed[n] : buf[n].filter(Boolean).length === FX[n][0];
  const bewaar = (n, k, l) => { gevraagd.delete(n + k); const b = maakBuf(l); if (n.startsWith('bed_')) bed[n] = b; else buf[n][k] = b; gk.stand.klaar++; if (heeft(n)) for (let i = wacht.length; i--;) if (wacht[i][0] === n) { const [, doe, op] = wacht.splice(i, 1)[0]; if (performance.now() < op) doe(); } };
  // zonder aparte draad: een klank per keer, met rust ertussen. De bedden slaan we dan over, daarvoor staan die van het dorp klaar.
  const zelf = () => { const q = rij.shift(); if (!q) return; if (!q[0].startsWith('bed_')) { const t = performance.now(), u = zelfMakers()[q[0]](G.rng(G.zaad(q[0] + q[1])), q[1]); bewaar(q[0], q[1], halveer([u])); gk.stand.langst = Math.max(gk.stand.langst, performance.now() - t); } setTimeout(zelf, 40); };
  const uitval = () => { if (draad) draad.terminate(); draad = null; draden = false; clearTimeout(klok); rij.push(...[...gevraagd].map(s => [s.replace(/\d+$/, ''), +s.match(/\d+$/)[0]])); zelf(); };
  const vraag = (...namen) => { const nieuw = []; for (const n of namen) if (!heeft(n)) for (let k = 0; k < (FX[n] ? FX[n][0] : 1); k++) if (!gevraagd.has(n + k) && !(buf[n] && buf[n][k])) { gevraagd.add(n + k); nieuw.push([n, k]); } if (!nieuw.length) return;
    if (!draden) { const stil = !rij.length; rij.push(...nieuw); if (stil) setTimeout(zelf, 0); return; }
    try { if (!draad) { const url = URL.createObjectURL(new Blob([bron], { type: 'text/javascript' })); draad = new Worker(url); setTimeout(() => URL.revokeObjectURL(url), 30000); draad.onerror = e => { e.preventDefault && e.preventDefault(); uitval(); };
      const rust = ms => { clearTimeout(klok); klok = setTimeout(() => { if (gevraagd.size) return uitval(); draad.terminate(); draad = null; }, ms); }; draad.onmessage = e => { gk.stand.draad = true; bewaar(...e.data); rust(gevraagd.size ? 20000 : 3000); }; rust(20000); } nieuw.forEach(q => draad.postMessage(q)); } catch (e) { uitval(); } };
  gk.klaar = heeft; gk.vraag = vraag; gk.geheugen = () => [...Object.values(bed), ...Object.values(buf).flat()].reduce((s, b) => s + (b ? b.length * b.numberOfChannels * 4 : 0), 0) / 1048576;

  // ---- omgeving: het bed hieronder, plus wat het spel zelf al aan vogels, krekels en plonsjes heeft
  const OMG = {
    haven: [.16, [{ fx: 'plonsklein', elke: [8, 26], v: .4, breed: .9, toon: .2 }, { fx: 'vogel', elke: [20, 55], v: .22, breed: 1, toon: .15 }, { fx: 'eend', elke: [50, 140], v: .2, breed: .9 }]],
    haven_avond: [.15, [{ fx: 'plonsklein', elke: [9, 30], v: .4, breed: .9, toon: .2 }, { fx: 'krekel', elke: [5, 15], v: .35, breed: .95 }, { fx: 'kikker', elke: [30, 90], v: .3, breed: .9 }]],
    akkers: [.16, [{ fx: 'vogel', elke: [5, 16], v: .4, breed: 1, toon: .14 }, { fx: 'kip', elke: [25, 70], v: .2, breed: .8 }]],
    akkers_avond: [.13, [{ fx: 'krekel', elke: [1.4, 5], v: .8, breed: .95 }, { fx: 'krekel', elke: [2, 8], v: .5, breed: .95, toon: .14 }, { fx: 'uil', elke: [50, 140], v: .18, breed: .9 }]],
    heuvel: [.17, [{ fx: 'vogel', elke: [9, 28], v: .3, breed: 1, toon: .18 }]],
    heuvel_avond: [.15, [{ fx: 'krekel', elke: [3, 10], v: .5, breed: .95 }, { fx: 'uil', elke: [35, 100], v: .24, breed: .9 }]],
    jaagpad: [.14, [{ fx: 'vogel', elke: [8, 26], v: .3, breed: 1, toon: .18 }, { fx: 'eend', elke: [25, 80], v: .22, breed: .9 }, { fx: 'plonsklein', elke: [14, 40], v: .35, breed: .9, toon: .2 }]],
    jaagpad_avond: [.13, [{ fx: 'kikker', elke: [7, 24], v: .35, breed: .9 }, { fx: 'krekel', elke: [3, 10], v: .4, breed: .95 }]],
    bos: [.12, [{ fx: 'tak', elke: [10, 32], v: .5, breed: .95, toon: .2 }, { fx: 'vogel', elke: [15, 45], v: .28, breed: 1, toon: .24 }]],
    bos_avond: [.11, [{ fx: 'uil', elke: [16, 46], v: .32, breed: .9 }, { fx: 'tak', elke: [14, 40], v: .5, breed: .95, toon: .2 }, { fx: 'krekel', elke: [6, 18], v: .35, breed: .95 }]]
  };
  for (const n in OMG) { const [v, los] = OMG[n], b = 'bed_' + n.split('_')[0]; G.omgeving[naamFx(n)] = vast({ naam: naamFx(n), v, los, uitleg: 'buiten het dorp: ' + n }, () => bed[b]); }
  // eigen geluiden op toevallige momenten. bij: waar het vandaan komt, dan hoor je het van die kant en zachter als je verder weg bent
  const DAG = u => u >= 6 && u < 18.5, AVOND = u => u >= 18.5 || u < 5.5;
  const LOS = {
    haven: [{ n: 'kabbel', elke: [2.5, 8], v: .5 }, { n: 'touw', elke: [9, 26], v: .5, bij: [652, 432] }, { n: 'meeuw', elke: [14, 42], v: .4, als: DAG }, { n: 'boei', elke: [11, 30], v: .55, bij: [846, 330] }],
    akkers: [{ n: 'geruis', elke: [7, 20], v: .5 }, { n: 'koe', elke: [28, 80], v: .4, als: DAG, bij: [616, 190] }, { n: 'schaap', elke: [35, 95], v: .35, als: DAG, bij: [590, 200] }, { n: 'kraai', elke: [30, 85], v: .25, als: DAG }, { n: 'koe', elke: [80, 200], v: .2, als: AVOND, bij: [616, 190] }],
    heuvel: [{ n: 'geruis', elke: [6, 18], v: .5, toon: 1.15 }],
    jaagpad: [{ n: 'kabbel', elke: [4, 13], v: .4 }, { n: 'geruis', elke: [12, 36], v: .35 }],
    bos: [{ n: 'geruis', elke: [16, 48], v: .4, toon: .8 }]
  };
  const NODIG = { haven: ['bed_haven', 'stapgras', 'kabbel', 'meeuw', 'touw', 'boei', 'krab', 'bonk'], akkers: ['bed_akkers', 'stapgras', 'geruis', 'koe', 'schaap', 'kraai', 'appel', 'bonk', 'boom', 'bijen', 'varken', 'geit'], bos: ['bed_bos', 'stapgras', 'geruis'], heuvel: ['bed_heuvel', 'stapgras', 'geruis'], jaagpad: ['bed_jaagpad', 'stapgras', 'kabbel', 'geruis'] };
  const uur = () => ((S().tijd / 60) % 24 + 24) % 24, OUD = { haven: 'rivier', akkers: 'dag', bos: 'bos', heuvel: 'dag', jaagpad: 'rivier' };
  let laatst = null; const onder = A.omgeving, vertaal = n => { const g = hier(); if (!g || !['dag', 'nacht', 'rivier'].includes(n)) return n; const a = AVOND(uur()); if (bed['bed_' + g]) return naamFx(g + (a ? '_avond' : '')); vraag(...NODIG[g]); return draden ? laatst || n : a ? 'nacht' : OUD[g]; };
  A.omgeving = n => onder(gk.stand.omgeving = laatst = vertaal(n || null));

  // ---- los spelen
  const waar = o => { const ik = S().ik || {}; if (!o || !Number.isFinite(o.x) || !Number.isFinite(ik.x)) return [1, 0]; const a = Math.hypot(o.x - ik.x, (o.y ?? ik.y) - ik.y); return [klem(1.1 - a / 620, .2, 1), klem((o.x - ik.x) / 360, -.7, .7)]; };
  const net = {}, ruimte = () => { const s = S(); return s.kamer && !hier() ? s.kamer === 'grot' ? 'nacht' : 'kamer' : AVOND(uur()) || hier() === 'bos' ? 'nacht' : 'dorp'; };
  const speel = (n, o = {}, meer = {}, ms = 90) => { const t = performance.now(); if (t - (net[n] ?? -1e9) < ms) return false; net[n] = t; const [v, pan] = waar(o), doe = () => A.speel(naamFx(n), { ruimte: ruimte(), pan, toon: o.toon || 1, ...meer, volume: v * (o.volume ?? 1) * (meer.volume ?? 1) });
    if (heeft(n)) return doe(); vraag(n); if (wacht.length < 6) wacht.push([n, doe, t + 700]); return true; };
  for (const n in FX) if (!n.startsWith('stap')) gk.los[n] = (o, meer) => speel(n, o || {}, meer);
  // deze had het spel al
  for (const [n, fx] of [['uil', 'uil'], ['hek', 'hek'], ['eend', 'eend'], ['kip', 'kip'], ['plons', 'plonsklein']]) gk.los[n] = (o = {}) => { const [v, pan] = waar(o); return A.speel(fx, { pan, volume: v * (o.volume ?? 1), toon: o.toon || 1, ruimte: ruimte() }); };

  // ---- stappen: het spel vraagt elke stap om een geluid, maar kent alleen de grond van het dorp
  const stap = K.stap, NAAR = { gras: 'stapgras', zand: 'zacht', tegel: 'staptegel', steen: 'steen', hout: 'hout', nat: 'nat' }; let vanSfeer = false;
  const zelfStap = soort => { const n = NAAR[soort] || soort; if (n === 'stapgras' || n === 'staptegel') { if (heeft(n)) return stap(naamFx(n)); vraag(n); return stap(n === 'stapgras' ? 'zacht' : 'steen'); } return stap(n); };
  K.stap = soort => { const s = S(); if (vanSfeer && s.ik && (hier() || s.kamer)) soort = grond(s.ik.x, s.ik.y); return zelfStap(soort); };

  // ---- elke tik
  let was = null, tijd = [], weg = 0; const sfeer = D.sfeer, trek = l => l.elke[0] + Math.random() * (l.elke[1] - l.elke[0]);
  D.sfeer = dt => {
    vanSfeer = true; try { sfeer(dt); } finally { vanSfeer = false; }
    const s = S(), g = s.fase === 'spel' ? hier() : null, o = K.stand.omgeving; if (o && vertaal(o) !== laatst) A.omgeving(o);
    if (g !== was) { was = g; if (g) { vraag(...NODIG[g]); tijd = LOS[g].map(l => 1 + Math.random() * l.elke[1]); weg = 0; } else weg = 30; }
    // een halve minuut weg uit de gebieden: de bedden mogen uit het geheugen, de kleine geluiden blijven
    if (weg > 0 && (weg -= dt) <= 0) for (const n in bed) delete bed[n]; if (!g) return; for (const n in bed) if (n !== 'bed_' + g && laatst && laatst.startsWith(naamFx(g))) delete bed[n];
    if (!roosters[g]) rooster(g, 4); const u = uur();
    LOS[g].forEach((l, i) => { if ((tijd[i] -= dt) > 0) return; tijd[i] = trek(l); if (l.als && !l.als(u) || !heeft(l.n)) return; const p = l.bij ? { x: l.bij[0], y: l.bij[1] } : {}; speel(l.n, p, { bus: 'sfeer', volume: l.v, toon: (l.toon || 1) * (.96 + Math.random() * .08), ...(l.bij ? {} : { pan: (Math.random() * 2 - 1) * .8 }) }); });
  };
})();
