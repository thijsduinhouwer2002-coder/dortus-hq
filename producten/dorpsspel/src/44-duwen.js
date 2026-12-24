// Dag 5: het karrenpad vrijmaken. Duwen, rollen, en jezelf plat maken als wig of kussen.
// Eigen scherm met eigen natuurkunde: D.duwen.open({ onthoud, klaar }), zie de lijst onderaan. De tekeningen staan in 26-karrenpad.js.
D.DUWEN = {
  doel: { vrij: 'Maak het pad vrij', modder: 'Hout in de modder', kar: 'De kar naar het hek', hek: 'Naar de akkers' },
  tip: { lopen: ['WASD', 'lopen en duwen'], plat: ['E', 'plat maken'], los: ['E', 'loslaten, dan veer je op'], zet: ['E', 'plat maken en opveren'] },
  // Mina ziet alles vanaf het hek. Van elke rij komt steeds de volgende zin
  mina: {
    begin: ['Het pad ligt dicht. Ik zit hier al sinds het ontbijt.'],
    greppel: ['Die ligt goed. Niemand die hem daar mist.', 'Twee. Ik tel mee voor mama.', 'Netjes. Daar krijg je bijna niets voor.', 'Nog een. Jij kunt dit.'],
    kar: ['Raak. Was dat de bedoeling?', 'Dat was het brood van morgen.', 'Oma zegt altijd: niet met eten gooien.', 'Ik zeg niets. Ik zit hier alleen.'],
    modder: ['Vorig jaar lag daar hout in. Toen kwam hij er wel overheen.'],
    voorbij: ['Die had haast.', 'Er liggen er genoeg, hoor.', 'Als er nou iemand onder ging liggen.', 'Hij luistert niet naar mij. Naar jou ook niet.'],
    een: ['Die ligt. Naast hem past er nog een.'], kei: ['Een kei. Ook goed.'], twee: ['Zo lag het vorig jaar ook.'],
    ligt: ['Er ligt nog iets op het pad.'], keiweg: ['Die kei staat nog in de weg.'],
    wek: ['Teun! Je kunt erdoor!'], kom: ['Wacht. Ik maak hem wel wakker.'], boe: ['Boe.'], jammer: ['Laat maar. Ik zit al weer.'], open: ['Wacht, hij klemt altijd.'], wit: ['Je bent wit. Het staat je.'],
  },
  teun: {
    klop: ['Binnen.', 'Regent het?', 'Ik sliep niet. Wat was dat?', 'Zet maar neer...'],
    wek: ['Wakker. Ik stond alleen even...'], trek: ['Ik trek. Duw jij?'],
    gaap: ['Het gaat best zo. Het gaat...', 'Mijn vader trok hem alleen. Die was...', 'We zijn er bijna. Dan kan ik even...'], op: ['Wakker. Zie je wel.', 'Ik keek naar de weg. Van binnen.', 'Wie zei daar boe?'],
    klem: ['Hij zit vast. Geef eens een zetje?'], over: ['Zo. Dat deed hij vanzelf.'], boem: ['Zijn we er?', 'Was dit ook omhoog?', 'Ik ken dit stuk. Hier waren we al.'], prik: ['Nog heel even...'], slaap: ['Ik sta niet stil. Ik wacht op het pad...', 'Dat komt vanzelf vrij...'], links: ['Links aanhouden...'], einde: ['Dat ging vanzelf.'],
  },
  gloop: { boem: ['Nog niet helemaal.', 'Bijna. De andere kant op.'], einde: ['Ja. Vanzelf.'] },
  // getallen: afstanden in spelpixels, tijd in tellen
  loop: 96, vaart: 760, kracht: 430, rem: 640,            // Gloop: topsnelheid, optrekken, duwkracht, uitlopen
  helling: 46, taai: .34, dwars: 16, tol: 2.4,           // stam: hoe hard hij rolt, rolweerstand, remmen in de lengte, remmen van het draaien
  modder: 1.7, vang: 32, om: 72, omtijd: .85,            // modder remt, onder deze vaart blijft hij liggen, vanaf deze vaart rolt hij over je heen
  veer: 105, bol: .3,                                    // opveren: stoot tegen een stam, en hoe lang je bol bent
  stammen: [[194, 27, -.4], [246, -3, 1.18], [296, 17, .72]], kei: [436, 7],
  kar: { alleen: 9, samen: 21, zak: 34, om: 50, dut: [168, 452, 640], houd: [1.8, 2.2, 9], prik: [1, 1, 3], stop: [74, 382, 540] },
  duur: { film: 2.6, eind: 7.5 },
};

D.duwen = (() => {
  const C = D.DUWEN, P = D.KARRENPAD, { U, V, PLEK, punt, st, W: WW, H: WH } = P, TAU = Math.PI * 2, klem = (x, a, b) => Math.max(a, Math.min(b, x)), H = Math.hypot, wil = Math.random;
  let s = null, wereld = null, spoor = null, sg = null, opties = {}; const toets = {};
  const M = () => D.motor, klank = (k, ...a) => { try { M().klank[k]?.(...a); } catch (e) { /* geluid mag ontbreken */ } };
  // een los geluid op eigen hoogte en sterkte, hooguit eens per ms
  const laatst = {}, fx = (naam, volume = 1, toon = 1, ms = 70, x) => { const t = performance.now(); if (t - (laatst[naam] || -1e9) < ms) return; laatst[naam] = t; try { window.Geluid?.speel(naam, { volume: Math.min(1.4, volume), toon, ruimte: 'dorp', pan: x === undefined ? 0 : klem((x - s.cam.x - 320) / 420, -.8, .8) }); } catch (e) { /* idem */ } };

  // ---- openen en sluiten
  const neer = e => { if (!s) return; const k = e.key.toLowerCase(); if (e.ctrlKey || e.metaKey || e.altKey) return; if (/^arrow|^ $/.test(k)) e.preventDefault(); if (e.repeat) return; toets[k] = 1; druk(k); };
  const op = e => { const k = e.key.toLowerCase(); delete toets[k]; if (s && (k === 'e' || k === ' ')) laat(); }, leeg = () => { for (const k in toets) delete toets[k]; if (s) laat(true); };
  const luister = aan => { const f = aan ? addEventListener : removeEventListener; f('keydown', neer); f('keyup', op); f('blur', leeg); };
  const nieuweStam = (x, y, a, o = {}) => ({ soort: 'stam', nr: ++s.nr, x, y, a, vx: 0, vy: 0, w: 0, rol: wil() * TAU, r: 7, L: 20, m: 2.6, staat: 'slaapt', wrik: 0, t: 0, z: 0, ...o });
  const mens = id => M().wie[id];
  const open = (o = {}) => {
    opties = o; const h = o.onthoud = o.onthoud || {}; wereld = P.maak(); Object.assign(wereld.poort, { c: wereld.poort.dicht, x: PLEK.hek.x - 13, y: PLEK.hek.y - 18 });
    // Teun komt op dag 4 in het dorp. Is hij er nog niet, dan zetten we hem klaar maar uit beeld
    if (!M().wie.teun) { const t = M().wie.teun = M().mens('teun', 'Molenaar Teun', { ...D.TEUN }, [1085, 468], [[1082, 470]], 0); t.binnen = true; M().S.mensen.push(t); }
    spoor = D.mk(WW, WH); sg = spoor.getContext('2d'); const b = punt(148, 12);
    s = { t: 0, tijd: h.tijd || 0, omver: h.omgevallen || 0, meel: h.meel || 0, fase: 'film', filmT: C.duur.film, nr: 0, lijf: [], stof: [], z: [], praat: [], rij: {}, wacht: [], schud: 0, brug: [], groef: 0, weg: 0, hint: {}, stilT: 0,
      ik: { x: b.x, y: b.y, vx: 0, vy: 0, r: 'rechts', links: false, f: 0, q: 0, qv: 0, plat: 0, vast: 0, bol: 0, om: 0, heel: 0, wit: 0, druk: 0, r0: 8, stap: 0 },
      kar: { s: PLEK.kar, v: 0, rol: 0, mode: 'staat', t: 0, dut: 0, mis: 0, houd: 0, prik: 0, wrik: 0, schok: 0, steun: true, over: false, helt: .5 },
      teun: { ...punt(PLEK.kar - 41, 3), wakker: false, loopt: false, r: 'onder', links: true, f: 0, hop: 0, z: 0 }, mina: { x: PLEK.hek.x - 34, y: PLEK.hek.y + 1, r: 'onder', links: false, f: 0, loopt: false, zit: 1, hop: 0 },
      cam: { x: 260, y: 0, sx: 0, sy: 0 } };
    C.stammen.forEach(([a, t, h2]) => { const q = punt(a, t); s.lijf.push(nieuweStam(q.x, q.y, h2)); });
    { const q = punt(...C.kei); s.lijf.push({ soort: 'kei', nr: ++s.nr, x: q.x, y: q.y, vx: 0, vy: 0, w: 0, a: 0, r: 11, L: 0, m: 3.4, staat: 'los', m0: 0, z: 0, t: 0, m: 3.4, stand: 0 }); const k = s.lijf[s.lijf.length - 1]; k.mat = [1, 0, 0, 0, 1, 0, 0, 0, 1]; }
    leg();
    // verder waar je was: wat al goed lag, ligt weer goed
    if (h.brug) for (let i = 0; i < h.brug; i++) { const b2 = nieuweStam(0, 0, 0); s.lijf.push(b2); vang(b2, 1); }
    if (h.weg) s.lijf.filter(q => q.soort === 'stam' && q.staat === 'slaapt' && !q.klaar).slice(0, h.weg).forEach((q, i) => greppel(q, i & 1 ? 1 : -1, 1));
    if (h.deel === 'kar') { s.lijf = s.lijf.filter(q => q.staat === 'brug'); while (s.brug.length < 2) { const b2 = nieuweStam(0, 0, 0); s.lijf.push(b2); vang(b2, 1); } s.kar.s = h.kar || PLEK.kar; s.kar.over = s.kar.s > PLEK.modder; s.kar.dut = C.kar.dut.filter(q => q < s.kar.s).length; Object.assign(s.ik, punt(s.kar.s - 50, 10)); s.fase = 'vrij'; s.wit = 0; }
    if (h.brug || h.weg || h.deel) s.fase = 'vrij'; else zeg('mina', 'begin', 3.6);
    leeg(); luister(true); D.duwen.aan = true; volg(1, true); return s;
  };
  const bewaar = () => { const h = opties.onthoud; if (!h) return; Object.assign(h, { tijd: s.tijd, omgevallen: s.omver, meel: s.meel, brug: s.brug.filter(Boolean).length, weg: s.lijf.filter(q => q.staat === 'greppel' || q.staat === 'hooi').length, deel: s.fase === 'kar' || s.fase === 'hek' ? 'kar' : 'vrij', kar: C.kar.stop.filter(q => q <= s.kar.s + 1).pop() || PLEK.kar }); };
  const dicht = () => { luister(false); if (s) bewaar(); s = null; leeg(); D.duwen.aan = false; };
  const af = () => { const u = { tijd: Math.round(s.tijd), omgevallen: s.omver, meel: s.meel }, k = opties.klaar; if (opties.onthoud) opties.onthoud.klaar = u; dicht(); k && k(u); };

  // ---- praten: korte ballonnen, een tegelijk per persoon
  const zeg = (wie, soort, duur) => { const l = C[wie][soort], k = wie + soort, i = s.rij[k] || 0; s.rij[k] = i + 1; const tekst = l[i % l.length]; s.praat = s.praat.filter(p => p.wie !== wie); s.praat.push({ wie, tekst, t: duur || 1.7 + tekst.length * .042 }); klank('praat', wie); if (wie !== 'gloop') s[wie].hop = .3; };
  const straks = (t, f) => s.wacht.push({ t, f });

  // ---- wolkjes, meel en vlekken
  const wolk = (x, y, n2, o = {}) => { for (let i = 0; i < n2 && s.stof.length < 260; i++) { const h = wil() * TAU, v = (o.v || 26) * (.35 + wil() * .8); s.stof.push({ x: x + Math.cos(h) * (o.b || 4), y: y + Math.sin(h) * (o.b || 4) * .6, z: o.z ? wil() * o.z : 1, vx: Math.cos(h) * v + (o.vx || 0), vy: Math.sin(h) * v * .6 + (o.vy || 0), vz: (o.op || 14) * (.4 + wil()), t: 0, d: (o.d || .5) * (.6 + wil() * .7), g: (o.g || 3) * (.6 + wil() * .8), k: o.k ? o.k[wil() * o.k.length | 0] : wil() > .5 ? '#ecd9b4' : '#cfae86', meel: o.meel }); } };
  const spat = (x, y, n2) => wolk(x, y, n2, { k: ['#573842', '#6b464a', '#84595a'], v: 46, op: 60, d: .55, g: 2 });
  const vlek = (x, y, r, k, a) => { sg.fillStyle = k; sg.globalAlpha = a; for (let i = 0; i < r * r * .35; i++) { const h = wil() * TAU, q = Math.sqrt(wil()) * r; sg.fillRect(x + Math.cos(h) * q | 0, y + Math.sin(h) * q * .55 | 0, 1 + wil() * 2 | 0, 1); } sg.globalAlpha = 1; };
  const meelwolk = (x, y, kr) => { s.meel++; const n2 = 34 + kr * 40 | 0; wolk(x, y - 26, n2, { k: ['#fffaf0', '#fbf0d8', '#ead9bd'], v: 62 + kr * 40, op: 46, d: 1.5, g: 7, b: 14, meel: 1 }); vlek(x, y + 4, 34 + kr * 16, '#fff6e4', .75); const d = H(s.ik.x - x, s.ik.y - y); if (d < 86) { s.ik.wit = 1; } s.schud = Math.max(s.schud, 3 + kr * 3); fx('plat', 1, .7); fx('puin', .8, 1.1, 300, x); };

  // ---- wat er met een stam gebeurt als hij ergens terechtkomt
  const recht = (a, doel) => { let d = (a - doel) % Math.PI; if (d > Math.PI / 2) d -= Math.PI; if (d < -Math.PI / 2) d += Math.PI; return a - d; };
  const DW = Math.atan2(V[1], V[0]), LA = Math.atan2(U[1], U[0]);
  const glij = (b, x, y, a, d, hoog = 0) => { b.van = [b.x, b.y, b.a]; b.naar = [x, y, a]; b.t = 0; b.d = d; b.hoog = hoog; b.vx = b.vy = b.w = 0; };
  const greppel = (b, kant, meteen) => { const q = st(b.x, b.y), doel = punt(klem(q.s, 84, PLEK.plat - 40), kant * 57); b.staat = 'greppel'; b.klaar = 1; if (meteen) { Object.assign(b, { x: doel.x, y: doel.y, a: recht(b.a, LA), t: 9, d: .1, zink: .5 }); return; } glij(b, doel.x, doel.y + 2, recht(b.a, LA), .34); s.weg++; };
  const hooi = b => { const q = wereld.hooi, i = s.lijf.filter(o => o.staat === 'hooi').length; b.staat = 'hooi'; b.klaar = 1; glij(b, q.x - 26 + (i % 3) * 15, q.y + 4 + (i % 2) * 9 - i * 2, recht(b.a, -.1 + (i % 3 - 1) * .3), .75, 34); s.weg++; };
  const vang = (b, meteen) => { let i = s.brug[0] ? 1 : 0; if (s.brug[0] && s.brug[1]) return false; if (!s.brug[0] && !s.brug[1] && !meteen && st(b.x, b.y).s > PLEK.modder) i = 1; if (s.brug[i]) i = 1 - i; const q = st(b.x, b.y), doel = punt(PLEK.modder + (i ? 8 : -8), meteen ? 0 : klem(q.t, -7, 7)); s.brug[i] = b; b.staat = 'brug'; b.klaar = 1; const a = b.soort === 'kei' ? 0 : recht(b.a, DW); if (meteen) { Object.assign(b, { x: doel.x, y: doel.y, a, t: 9, d: .1, zink: 1 }); return true; } glij(b, doel.x, doel.y, a, .5); return true; };
  // op de losse plek bij de houtstapel ligt altijd een stam klaar, zolang de modder nog niet vol is
  const leg = val => { const q = punt(PLEK.hout, 2), b = nieuweStam(q.x, q.y, DW + .04); b.reserve = 1; if (val) { const h = punt(PLEK.hout, -72); Object.assign(b, { x: h.x, y: h.y, a: .1, staat: 'valt' }); glij(b, q.x, q.y, DW + (wil() - .5) * .14, .8, 30); } s.lijf.push(b); s.klaarstam = b;
    // oude stammen in de greppel verdwijnen buiten beeld, anders wordt het er vol
    const oud = s.lijf.filter(q2 => q2.staat === 'greppel' && q2.reserve && Math.abs(q2.x - s.cam.x - 320) > 360); if (oud.length > 2) s.lijf.splice(s.lijf.indexOf(oud[0]), 1); };

  // ---- toetsen
  const druk = k => { const i = s.ik; if (s.fase === 'film' && k !== 'm') { if (s.filmT > .5 && s.filmT < C.duur.film - .3) s.filmT = .5; }
    if (k === 'e' || k === ' ') { if (i.vast) { i.vast = 0; return laat(true); } if (i.om > 0 || i.plat) return; i.plat = 1; i.platT = 0; i.qv -= 7; fx('blub', .8, .8); wolk(i.x, i.y, 5); }
    // na een korte tik blijf je liggen tot je weer een kant op wilt. Een toets die je al vasthield telt niet
    if (i.vast && /^(arrow|[wasd]$)/.test(k)) { i.vast = 0; laat(true); }
    if (k === 'q' && i.plat) { i.vast = 0; laat(true); } };
  // kort tikken laat je liggen, vasthouden en loslaten veert meteen
  const laat = zeker => { const i = s.ik; if (!i.plat || i.vast) return; if (!zeker && i.platT < .2) { i.vast = 1; return; } const lang = i.platT > .14; i.plat = 0; i.vast = 0; if (!lang) return; i.bol = C.bol; i.qv += 9; fx('blub', 1, 1.25); fx('plat', .35, 1.7); wolk(i.x, i.y, 4); s.veer = 1; };

  // ---- natuurkunde
  const mod = (x, y) => { const q = st(x, y); return Math.abs(q.s - PLEK.modder) < PLEK.dun + 3 && Math.abs(q.t) < 42; };
  const opEind = (b, x, y) => { const c = Math.cos(b.a), q = Math.sin(b.a), l = klem((x - b.x) * c + (y - b.y) * q, -b.L, b.L); return { x: b.x + c * l, y: b.y + q * l }; };
  const wek = (b, hard) => { if (b.staat !== 'slaapt') return; b.staat = 'los'; fx('kraak', .5, 1.2, 200, b.x); fx('staphout', .9, .6, 60, b.x); wolk(b.x, b.y, 8); if (hard) s.schud = Math.max(s.schud, 1); s.hint.rolt = 1; };
  const traag = b => b.m * (4 * b.L * b.L) / 12 * 2.6 + 40;
  // stoot tussen a (mag vast zijn: ma = 0 betekent oneindig zwaar) en lijf b in punt (px, py) met richting n van a naar b
  const stoot = (b, px, py, nx, ny, va, mi, e) => { const rx = px - b.x, ry = py - b.y, vx = b.vx - b.w * ry - va.vx, vy = b.vy + b.w * rx - va.vy, vn = vx * nx + vy * ny; if (vn >= 0) return 0; const rn = rx * ny - ry * nx, I = b.L ? rn * rn / traag(b) : 0, j = -(1 + e) * vn / (mi + 1 / b.m + I); b.vx += j * nx / b.m; b.vy += j * ny / b.m; if (b.L) b.w += j * rn / traag(b); va.vx -= j * nx * mi; va.vy -= j * ny * mi; return j; };
  const tik = (b, j, x, y) => { if (j < 90) return; const k = Math.min(1, j / 420); fx('klop', .3 + k * .7, 1.2 - k * .5 + wil() * .1, 60, x); wolk(x, y, 3 + k * 9 | 0, { v: 20 + k * 30 }); if (k > .5) s.schud = Math.max(s.schud, k * 3); };
  // zolang Teun erachter slaapt hoort hij bij het blok, zodat niemand ertussen klem komt
  const karvak = () => ({ s0: s.kar.s - (s.fase === 'vrij' ? 50 : 20), s1: s.kar.s + 31, b: 12 });

  const gloop = h => { const i = s.ik; let dx = 0, dy = 0; if (s.fase !== 'film' || s.filmT < .5) { dx = (toets.d || toets.arrowright ? 1 : 0) - (toets.a || toets.arrowleft ? 1 : 0); dy = (toets.s || toets.arrowdown ? 1 : 0) - (toets.w || toets.arrowup ? 1 : 0); }
    if (i.plat || i.om > 0) dx = dy = 0; const l = H(dx, dy) || 1; dx /= l; dy /= l;
    // schuin tegen iets aan duwen gaat recht vooruit, anders glijdt hij er steeds langs
    if (i.raak && dx * i.raak.x + dy * i.raak.y > .72) { dx = i.raak.x; dy = i.raak.y; if (i.raak.kar) { const q = klem(-st(i.x, i.y).t * .05, -.3, .3); dx += V[0] * q; dy += V[1] * q; } } i.dx = dx; i.dy = dy; i.loopt = !!(dx || dy); const nat = !brugVol() && mod(i.x, i.y), top = C.loop * (nat ? .5 : 1) * (1 - .14 * (dx * U[0] + dy * U[1]));
    if (i.loopt) { if (Math.abs(dx) >= Math.abs(dy) * .99) { i.r = 'rechts'; i.links = dx < 0; } else { i.r = dy < 0 ? 'boven' : 'onder'; i.links = false; } }
    // tegen iets aan is er alleen duwkracht, opzij en vrij trekt hij snel op
    let ax = dx * top - i.vx, ay = dy * top - i.vy; const c = i.raak, vrij = i.loopt ? C.vaart : i.plat ? 420 : C.rem; if (c && i.loopt) { const an = ax * c.x + ay * c.y, lx = ax - an * c.x, ly = ay - an * c.y, ll = H(lx, ly), f = Math.min(1, vrij * h / (ll || 1)), g = klem(an, -vrij * h, C.kracht * h); i.vx += lx * f + c.x * g; i.vy += ly * f + c.y * g; } else { const ll = H(ax, ay), f = Math.min(1, vrij * h / (ll || 1)); i.vx += ax * f; i.vy += ay * f; }
  };
  const rollen = (b, h) => { if (b.staat !== 'los') return; const down = [-U[0], -U[1]], m = mod(b.x, b.y) && !s.brug.includes(b) ? 1 : 0;
    if (b.soort === 'kei') { const v = H(b.vx, b.vy), f = 24 + m * 60; b.vx += down[0] * 12 * h; b.vy += down[1] * 12 * h; const v2 = H(b.vx, b.vy), k = v2 < f * h && v < 3 ? 0 : Math.max(0, 1 - f * h / (v2 || 1)) * Math.exp(-1.1 * h); b.vx *= k; b.vy *= k; const d = v2 * k * h; if (d > .001) b.mat = P.draai(b.mat, -b.vy / v2 / (k || 1), b.vx / v2 / (k || 1), d / b.r); return; }
    const nx = -Math.sin(b.a), ny = Math.cos(b.a), ex = ny, ey = -nx, vlak = st(b.x, b.y).s > PLEK.plat ? 0 : 1; let vn = b.vx * nx + b.vy * ny, ve = b.vx * ex + b.vy * ey; const g = (down[0] * nx + down[1] * ny) * C.helling * vlak;
    vn += g * h; const f = (4 + m * 14) * h; vn = Math.abs(vn) < f && Math.abs(g) < 5 ? 0 : (vn - Math.sign(vn) * Math.min(Math.abs(vn), f)) * Math.exp(-(C.taai + m * C.modder) * h); ve *= Math.exp(-C.dwars * h); b.w *= Math.exp(-(C.tol + m * 3) * h); 
    // de karrensporen houden een stam die bijna dwars ligt netjes dwars; ligt hij schuiner, dan zwaait hij door
    { const q = st(b.x, b.y); let f2 = (b.a - DW) % Math.PI; if (f2 > Math.PI / 2) f2 -= Math.PI; if (f2 < -Math.PI / 2) f2 += Math.PI; if (Math.abs(f2) < .62 && Math.abs(q.t) < 40) b.w -= f2 * 7 * Math.min(1, Math.abs(vn) / 30) * h; }
    b.vx = vn * nx + ve * ex; b.vy = vn * ny + ve * ey; b.rol += vn * h / b.r; };

  const botsIk = h => { const i = s.ik; i.raak = null; i.last = 0; const bol = i.bol > 0, pl = i.plat, mi = pl ? 1 / 11 : bol ? 1 / 5 : 1, r = pl ? 7 : i.r0 + (bol ? 2 : 0), punten = pl ? [-9, 0, 9] : [0];
    for (const b of s.lijf) { if (b.staat !== 'los' && b.staat !== 'slaapt' || i.om > 0) continue; if (b.mist > 0) continue;
      for (const o of punten) { const gx = i.x + V[0] * o, gy = i.y + V[1] * o, c = b.L ? opEind(b, gx, gy) : b, dx = c.x - gx, dy = c.y - gy, d = H(dx, dy) || .01, tot = r + b.r; if (d > tot + (s.veer ? 5 : .6)) continue; const nx = dx / d, ny = dy / d, px = c.x - nx * b.r, py = c.y - ny * b.r;
        // opveren geeft alles wat tegen je aan ligt een stoot
        if (s.veer) { if (b.staat === 'slaapt') wek(b, 1); const k = C.veer / punten.length * (b.L ? 1 : .6); b.vx += nx * k; b.vy += ny * k; i.vx -= nx * 18; i.vy -= ny * 18; fx('plat', .8, 1.5); s.hint.veer = 1; wolk(px, py, 6); if (d > tot) continue; }
        if (d > tot) { i.raak = i.raak || { x: nx, y: ny, b }; continue; }
        const komt = -(b.vx * nx + b.vy * ny), rel = komt + i.vx * nx + i.vy * ny;
        if (!pl && !bol && i.heel <= 0 && komt > C.om * .8 && rel > C.om) { om(b); break; }
        if (b.staat === 'slaapt') { // eerst schommelt hij in zijn kuil, dan schiet hij los
          if (i.loopt && i.dx * nx + i.dy * ny > .3) { const nn = Math.abs(-Math.sin(b.a) * nx + Math.cos(b.a) * ny); b.wrik += h * (nn > .5 ? 1 : .6); if (b.wrik > .3) wek(b); else if (wil() < h * 8) fx('kraak', .25, 1.5, 160, b.x); } const over = tot - d; i.x -= nx * over; i.y -= ny * over; const vn = i.vx * nx + i.vy * ny; if (vn > 0) { if (vn > 60) i.qv -= 1.5; i.vx -= vn * nx; i.vy -= vn * ny; } i.raak = { x: nx, y: ny, b }; continue; }
        const e = pl ? .18 : bol ? .85 : .05, j = stoot(b, px, py, nx, ny, i, mi, e); if (j > 90) { i.qv -= Math.min(6, j / 60) * (pl ? 1 : .6); tik(b, j, px, py); if (pl) { s.hint.ving = 1; if (j > 160) { fx('blub', 1, .7); wolk(px, py, 6); } } if (bol) fx('plat', 1, 1.3); }
        i.raak = { x: nx, y: ny, b }; if (pl) i.last = Math.max(i.last, .5); const over = (tot - d) * .6, a = pl ? .1 : b.soort === 'kei' ? .8 : .6; i.x -= nx * over * a; i.y -= ny * over * a; b.x += nx * over * (1 - a); b.y += ny * over * (1 - a); } }
    s.veer = 0; };
  // de stam rolt over hem heen
  const om = (b, kar) => { const i = s.ik; i.om = C.omtijd; i.heel = C.omtijd + .7; i.plat = 0; i.vast = 0; i.qv = -14; i.vx = i.vy = 0; s.omver++; if (b) { b.mist = .7; b.z = 4; b.vx *= .8; b.vy *= .8; } fx('blub', 1.2, .6); fx('plat', 1, .8); wolk(i.x, i.y, 8); s.schud = Math.max(s.schud, 2); if (kar) i.wit = 1; };

  const onderling = () => { const l = s.lijf.filter(b => b.staat === 'los' || b.staat === 'slaapt'); for (let a = 0; a < l.length; a++) for (let c = a + 1; c < l.length; c++) { const A = l[a], B = l[c]; if (H(A.x - B.x, A.y - B.y) > A.L + B.L + A.r + B.r) continue; if (A.staat === 'slaapt' && B.staat === 'slaapt') continue;
      const einden = o => o.L ? [-1, 1].map(k => ({ x: o.x + Math.cos(o.a) * o.L * k, y: o.y + Math.sin(o.a) * o.L * k })) : [{ x: o.x, y: o.y }], raak = (p, van, naar, om2) => { const q = naar.L ? opEind(naar, p.x, p.y) : naar, dx = q.x - p.x, dy = q.y - p.y, d = H(dx, dy) || .01, tot = van.r + naar.r; if (d >= tot) return; const k = om2 ? -1 : 1, nx = dx / d * k, ny = dy / d * k, px = p.x + dx / 2, py = p.y + dy / 2; bots(px, py, nx, ny, tot - d); };
      const bots = (px, py, nx, ny, over) => { const snel = H(A.vx - B.vx, A.vy - B.vy); for (const o of [A, B]) if (o.staat === 'slaapt') { if (snel > 22) wek(o, 1); } const vastA = A.staat === 'slaapt', vastB = B.staat === 'slaapt', ra = [px - A.x, py - A.y], rna = ra[0] * ny - ra[1] * nx, va = { vx: vastA ? 0 : A.vx - A.w * ra[1], vy: vastA ? 0 : A.vy + A.w * ra[0] }, mi = vastA ? 0 : 1 / A.m + (A.L ? rna * rna / traag(A) : 0); let j;
        if (vastB) { const vn = (A.vx * nx + A.vy * ny); if (vn > 0) { A.vx -= nx * vn * 1.2; A.vy -= ny * vn * 1.2; } j = vn * A.m; } else { j = stoot(B, px, py, nx, ny, va, mi, .25); if (!vastA && j) { A.vx -= j * nx / A.m; A.vy -= j * ny / A.m; if (A.L) A.w -= j * rna / traag(A); } } if (j > 60) tik(B, j, px, py); const k = vastA ? 0 : vastB ? 1 : .5; A.x -= nx * over * k; A.y -= ny * over * k; B.x += nx * over * (1 - k); B.y += ny * over * (1 - k); };
      einden(A).forEach(p => raak(p, A, B)); einden(B).forEach(p => raak(p, B, A, true)); } };

  const brugVol = () => !!(s.brug[0] && s.brug[1]);
  const landen = (b, h) => { if (b.staat !== 'los') return; const q = st(b.x, b.y);
    if (Math.abs(q.t) > 50 && q.s < PLEK.plat - 8 && q.s > 60) { greppel(b, Math.sign(q.t)); return; }
    if (b.L && !brugVol() && Math.abs(q.s - PLEK.modder) < PLEK.dun + 3 && Math.abs(q.t) < 34 && H(b.vx, b.vy) < C.vang && (b.traagT = (b.traagT || 0) + h) > .12) { vang(b); return; }
    if (!b.L && !brugVol() && Math.abs(q.s - PLEK.modder) < 13 && Math.abs(q.t) < 32 && H(b.vx, b.vy) < 26) { vang(b); return; }
    if (b.staat === 'los' && !(Math.abs(q.s - PLEK.modder) < PLEK.dun + 3)) b.traagT = 0;
    if (b.L && b.z < 1 && Math.abs(q.s - PLEK.drempel) < 7 && H(b.vx, b.vy) > 30 && !b.hopt) { b.hopt = 1; b.vz = 34; fx('staphout', .7, .7, 60, b.x); } else if (Math.abs(q.s - PLEK.drempel) > 14) b.hopt = 0;
    if (b.L && s.brug[0] && Math.abs(q.s - PLEK.modder) < 16 && H(b.vx, b.vy) > 30 && !b.brugt) { b.brugt = 1; b.vz = 22; fx('klop', .5, 1.3, 60, b.x); } else if (Math.abs(q.s - PLEK.modder) > 24) b.brugt = 0;
    if (b.L && !b.voorbij && b.reserve && q.s < PLEK.modder - 40) { b.voorbij = 1; if (!brugVol()) zeg('mina', 'voorbij'); }
    // onderaan staat de kar
    const kop = punt(s.kar.s + 55, 0), c = b.L ? opEind(b, kop.x, kop.y) : b, k = st(c.x, c.y), raakt = Math.abs(k.t) < 13 && k.s < s.kar.s + 58 && s.fase !== 'kar';
    if (!b.L) { const e = karvak(); if (Math.abs(q.t) < e.b + b.r && q.s < e.s1 + b.r && q.s > e.s0 - b.r) { if (s.fase === 'kar') { const p2 = punt(q.s, (q.t < 0 ? -1 : 1) * (e.b + b.r + 5)); b.x = p2.x; b.y = p2.y; fx('stapsteen', .8, .7); return; } const p = punt(e.s1 + b.r + 1, q.t); b.x = p.x; b.y = p.y; const v = b.vx * U[0] + b.vy * U[1]; if (v < 0) { b.vx -= v * U[0]; b.vy -= v * U[1]; } } if (q.s < 40) { const p = punt(40, q.t); b.x = p.x; b.y = p.y; b.vx = b.vy = 0; } if (q.s > PLEK.plat - 24) { const p = punt(PLEK.plat - 24, q.t); b.x = p.x; b.y = p.y; } return; }
    if (raakt) { const v = H(b.vx, b.vy); if (v > 34) { const kr = Math.min(1, v / 130); s.kar.schok = 6 + kr * 8; meelwolk(punt(s.kar.s).x, punt(s.kar.s).y, kr); fx('klop', 1.2, .6); zeg('teun', 'klop'); s.teun.hop = .5; straks(1.3, () => { if (s.fase === 'vrij') zeg('mina', 'kar'); }); } hooi(b); return; }
    if (q.s < 44) { fx('plat', .6, .9); hooi(b); }
    if (q.s > WW) hooi(b); };
  const landing = (b, h) => { if (b.t >= b.d) return; b.t += h; const u = Math.min(1, b.t / b.d), k = b.hoog ? u : 1 - (1 - u) * (1 - u); b.x = b.van[0] + (b.naar[0] - b.van[0]) * k; b.y = b.van[1] + (b.naar[1] - b.van[1]) * k; b.a = b.van[2] + (b.naar[2] - b.van[2]) * k; b.z = b.hoog ? Math.sin(u * Math.PI) * b.hoog + (b.staat === 'hooi' ? u * 5 : 0) : 0; b.rol += h * (b.hoog ? 9 : 3) * (1 - u * .8);
    if (b.staat === 'brug' || b.staat === 'greppel') b.zink = u > .55 ? b.staat === 'brug' ? 1 : .5 : 0; if (u < 1) return;
    if (b.staat === 'greppel') { fx('plat', 1, .75, 60, b.x); fx('klop', .7, .7, 60, b.x); wolk(b.x, b.y, 14, { v: 34 }); s.schud = Math.max(s.schud, 2); if (s.fase === 'vrij') { if (b.soort === 'kei') s.keiweg = 1; else if (!b.reserve && s.weg < 5) zeg('mina', 'greppel'); } bewaar(); }
    if (b.staat === 'hooi') { fx('plat', .7, 1); wolk(b.x, b.y, 10, { k: ['#f4cd62', '#ffe99a', '#dca544'], v: 40, op: 34 }); bewaar(); }
    if (b.staat === 'valt') { b.staat = 'slaapt'; fx('klop', .8, .6, 60, b.x); wolk(b.x, b.y, 12, { v: 34 }); s.schud = Math.max(s.schud, 1.5); }
    if (b.staat === 'brug') { spat(b.x, b.y, 22); fx('plons', .7, .7, 100, b.x); fx('klop', .8, .5, 60, b.x); s.schud = Math.max(s.schud, 2); if (s.fase === 'vrij') zeg('mina', brugVol() ? 'twee' : b.soort === 'kei' ? 'kei' : 'een'); bewaar(); } };

  // ---- de kar met Teun ervoor
  const DUT = () => C.kar.dut[s.kar.dut], wakker = soort => { const k = s.kar; k.mode = 'trekt'; k.dut++; k.mis = 0; k.houd = 0; k.prik = 0; s.teun.wakker = true; s.teun.hop = .5; s.praat = s.praat.filter(p => p.wie !== 'teun'); if (soort) zeg('teun', 'op'); else klank('praat', 'teun'); bewaar(); };
  const kar = h => { const k = s.kar, i = s.ik, q = st(i.x, i.y), achter = k.s - 20, bij = q.s > achter - (i.plat ? 13 : 15) && q.s < achter + 4 && Math.abs(q.t) < 17 && i.om <= 0, duwt = bij && !i.plat && i.dx * U[0] + i.dy * U[1] > .4;
    k.duwt = duwt; k.bij = bij; if (k.t > 0) k.t -= h; const oud = k.v;
    if (k.mode === 'trekt' || k.mode === 'gaap') { const doel = (duwt ? C.kar.samen : C.kar.alleen) * (k.mode === 'gaap' ? .45 : 1); k.v += klem(doel - k.v, -50 * h, 42 * h); if (bij && s.karveer) k.v += 16;
      if (!k.over && k.s >= PLEK.modder - 21) { k.mode = 'klem'; k.v = 0; k.wrik = 0; k.duwd = 0; k.schok = 4; fx('klop', .9, .7); zeg('teun', 'klem'); }
      else if (k.mode === 'trekt' && DUT() && k.s > DUT()) { k.mode = 'gaap'; k.t = 1.5; s.praat = s.praat.filter(p => p.wie !== 'teun'); const l = C.teun.gaap; s.praat.push({ wie: 'teun', tekst: l[k.dut % l.length], t: 2.4 }); klank('praat', 'teun'); } else if (k.mode === 'gaap' && k.t <= 0) { k.mode = 'slaapt'; s.teun.wakker = false; k.houd = 0; k.prik = 0; klank('snurk'); if (k.dut === 2) { s.minaT = .5; } } }
    else if (k.mode === 'klem') { k.v = 0; const raakt = s.karveer && bij ? 3 : bij && duwt && i.stoot > 50 ? 1 : 0; if (raakt) { k.wrik += raakt; k.schok = 5 + raakt; fx('klop', .8, .8); wolk(punt(achter).x, punt(achter).y, 6); } if (duwt) { k.duwd += h; if ((k.duwd * 3 | 0) !== ((k.duwd - h) * 3 | 0)) { k.schok = Math.max(k.schok, 2); fx('kraak', .4, .9, 200); } } if (k.wrik >= 3 || k.duwd > 5) { k.over = true; k.mode = 'trekt'; k.v = 62; s.schud = 3; fx('klop', 1, .6); spat(punt(PLEK.modder).x, punt(PLEK.modder).y, 14); straks(1, () => zeg('teun', 'over')); bewaar(); } }
    else if (k.mode === 'slaapt') { k.v -= C.kar.zak * h; if (duwt) k.v += 17 * h; if (bij && i.plat) { if (k.v < -16 && oud < -16) { i.qv -= 4; fx('blub', 1, .65, 300); fx('kraak', .6, .8, 300); wolk(i.x, i.y, 8); s.schud = Math.max(s.schud, 2); } k.v += (-1.6 - k.v) * Math.min(1, 11 * h); k.houd += h; i.last = 1; s.hint.rem = 1; if (k.houd > C.kar.houd[k.dut]) wakker(1); } if (bij && s.karveer) k.v += 40;
      const t = s.teun; if (i.om <= 0 && H(i.x - t.x, i.y - t.y) < 15) { if (!k.prikt) { k.prikt = 1; k.prik++; t.hop = .4; fx('blub', .8, 1.3); if (k.prik >= C.kar.prik[k.dut]) wakker(1); else zeg('teun', 'prik', 1); } } else k.prikt = 0;
      const stop = C.kar.stop.filter(a => a <= DUT()).pop(); if (k.mode === 'slaapt' && k.s <= stop) { const kr = klem(-k.v / 120, .1, 1); k.s = stop; k.v = 0; k.mode = 'boem'; k.t = 2; k.schok = 8 + kr * 6; const p = punt(stop); meelwolk(p.x, p.y, kr); fx('klop', 1.2, .55); k.mis++; s.teun.hop = .5; if (stop < 100) wolk(p.x - 40, p.y + 14, 22, { k: ['#f4cd62', '#ffe99a', '#dca544'], v: 60, op: 60, d: .9 }); straks(.7, () => { s.teun.wakker = true; zeg('teun', 'boem'); }); if (s.rij.gloopboem < 2 || !s.rij.gloopboem) straks(2.1, () => zeg('gloop', 'boem')); if (k.mis >= 3) { k.dut++; k.mis = 0; } } }
    else if (k.mode === 'boem') { k.v = 0; if (k.t <= 0) { k.mode = 'trekt'; s.teun.wakker = true; } }
    if (k.mode === 'slaapt' && k.v < -36 && oud >= -36) zeg('teun', 'links', 1.4);
    k.s += k.v * h; k.rol += k.v * h / 13; k.helt = .5 * klem((PLEK.plat + 6 - k.s) / 40, 0, 1); s.karveer = 0;
    if (k.s >= PLEK.plat + 8 && s.fase === 'kar') { k.s = PLEK.plat + 8; k.v = 0; k.mode = 'staat'; k.steun = true; s.fase = 'hek'; s.eindT = 0; } };
  // de kar is een blok dat zich van jou niets aantrekt, behalve als je eronder ligt
  const botsKar = () => { const i = s.ik, k = s.kar, e = karvak(), q = st(i.x, i.y), r = i.plat ? 7 : 8; if (i.om > 0) { i.stoot = 0; return; } const a = q.s - (e.s0 - r), b = e.s1 + r - q.s, c = q.t + e.b + r, d = e.b + r - q.t; i.stoot = 0; if (a <= 0 || b <= 0 || c <= 0 || d <= 0) return; const m = Math.min(a, b, c, d), vs = i.vx * U[0] + i.vy * U[1], vt = i.vx * V[0] + i.vy * V[1]; let ns = q.s, nt = q.t;
    if (m === a) { if (k.v < -C.kar.om && !i.plat && i.bol <= 0 && i.heel <= 0) return om(null, 1); ns -= a; i.stoot = vs - k.v; if (vs > k.v) { if (i.stoot > 50) i.qv -= 2; const x = k.v - vs; i.vx += U[0] * x; i.vy += U[1] * x; } i.raak = { x: U[0], y: U[1], kar: 1 }; } else if (m === b) { ns += b; if (vs < k.v) { const x = k.v - vs; i.vx += U[0] * x; i.vy += U[1] * x; } } else { nt += m === c ? -c : d; if (m === c ? vt > 0 : vt < 0) { i.vx -= V[0] * vt; i.vy -= V[1] * vt; } }
    const p = punt(ns, nt); i.x = p.x; i.y = p.y; };
  const rand = () => { const i = s.ik, q = st(i.x, i.y), top = PLEK.plat + 24; let S0 = klem(q.s, 6, 760), t = q.t; if (S0 < top) t = klem(t, -46, 46); else t = klem(t, -40, 30); const p = punt(S0, t); if (Math.abs(p.x - i.x) + Math.abs(p.y - i.y) > .01) { if (t !== q.t) { const v = i.vx * V[0] + i.vy * V[1]; if (v * q.t > 0) { i.vx -= v * V[0]; i.vy -= v * V[1]; } } else { i.vx *= .5; i.vy *= .5; } i.x = p.x; i.y = p.y; }
    if (i.y < 112) { i.y = 112; i.vy = Math.max(0, i.vy); } if (s.fase === 'vrij') { const T2 = s.teun, d = H(i.x - T2.x, i.y - T2.y); if (d < 24) { if (i.loopt && !s.teunT) { s.teunT = 5; s.teun.hop = .3; zeg('teun', 'slaap'); } } } };

  // ---- mensen
  const loop = (m, x, y, v, dt) => { const a = x - m.x, b = y - m.y, l = H(a, b), q = Math.min(l, v * dt); if (l < 1.5) { m.loopt = false; return true; } m.x += a / l * q; m.y += b / l * q; m.loopt = true; m.f += dt * v / 5; if (Math.abs(a) > Math.abs(b)) { m.r = 'rechts'; m.links = a < 0; } else { m.r = b < 0 ? 'boven' : 'onder'; m.links = false; } return false; };
  const mensen = dt => { const t = s.teun, m = s.mina, k = s.kar; for (const q of [t, m]) q.hop = Math.max(0, q.hop - dt); if (s.teunT) s.teunT = Math.max(0, s.teunT - dt);
    if (s.fase === 'wek') { s.wekT += dt; if (s.wekT > 1.1 && !t.wakker) { t.wakker = true; t.links = false; zeg('teun', 'wek'); } if (s.wekT > 2.4) { const p = [punt(k.s - 30, 24), punt(k.s + 50, 24), punt(k.s + 62, 1)][s.wekI || 0]; if (loop(t, p.x, p.y, 62, dt)) { s.wekI = (s.wekI || 0) + 1; if (s.wekI > 2) { s.fase = 'kar'; k.mode = 'trekt'; k.steun = false; t.r = 'rechts'; t.links = false; zeg('teun', 'trek'); bewaar(); } } } }
    else if (s.fase === 'kar') { const p = punt(k.s + 62, 1); t.x = p.x; t.y = p.y; t.r = 'rechts'; t.links = false; t.loopt = t.wakker && Math.abs(k.v) > 3; if (t.loopt) t.f += dt * (3 + Math.abs(k.v) / 6); }
    else if (s.fase === 'vrij') { const p = punt(PLEK.kar - 41, 3); t.x = p.x + (k.schok > 1 ? -2 : 0); t.y = p.y; }
    // Mina: van het hek af als Teun het langst slaapt
    if (s.fase === 'kar' && k.mode === 'slaapt' && k.dut === 2) { if (s.minaT > 0 && (s.minaT -= dt) <= 0) { zeg('mina', 'kom'); m.zit = 0; m.hop = .4; s.minaT = 0; s.minaW = .9; } if (!m.zit && !s.minaT) { if ((s.minaW -= dt) <= 0 && loop(m, t.x + 16, t.y - 2, 52, dt)) { zeg('mina', 'boe'); wakker(1); s.minaUit = 1; m.links = true; m.r = 'rechts'; } } }
    else if (!m.zit && s.fase === 'kar') { if (k.mode === 'boem' && !s.minaUit) { s.minaUit = 1; zeg('mina', 'jammer'); } if (loop(m, PLEK.hek.x - 34, PLEK.hek.y + 7, 46, dt)) { m.zit = 1; m.r = 'onder'; m.y = PLEK.hek.y + 1; s.minaUit = 0; } } };
  const einde = dt => { const e = s.eindT += dt, m = s.mina, t = s.teun; t.loopt = false; t.r = 'onder'; const op1 = f => { s.eindI = s.eindI || 0; return f; }; void op1; const stappen = [[.3, () => zeg('teun', 'einde')], [1.9, () => zeg('gloop', 'einde')], [3, () => { if (s.ik.wit > .1 || s.meel) zeg('mina', 'wit', 1.6); else zeg('mina', 'open', 1.6); }], [4.4, () => { fx('kraak', 1, .8); fx('klop', .7, .8); klank('hersteld'); Object.assign(wereld.poort, { c: wereld.poort.open }); wereld.poort.x = PLEK.hek.x - 46; wereld.poort.y += 4; wolk(PLEK.hek.x, PLEK.hek.y + 4, 14); }]]; while ((s.eindI || 0) < stappen.length && e > stappen[s.eindI || 0][0]) { const f = stappen[s.eindI || 0][1]; s.eindI = (s.eindI || 0) + 1; f(); }
    if (m.zit) { m.zit = 0; m.hop = .4; } if (e < 4.3) loop(m, PLEK.hek.x - 18, PLEK.hek.y + 9, 40, dt) && (m.r = 'onder'); else if (e > 4.8) loop(m, PLEK.hek.x, PLEK.hek.y - 50, 44, dt); if (e > C.duur.eind) af(); };

  // ---- een stap van het hele gebied
  const volg = (dt, meteen) => { const c = s.cam, i = s.ik; let x = i.x + klem(i.vx * .45, -40, 40) + 30, y = i.y - 26 + klem(i.vy * .3, -24, 24); if (s.fase === 'kar') { const k = punt(s.kar.s + 14); x = (k.x * 1.3 + i.x * .7) / 2 + 20; y = (k.y * 1.3 + i.y * .7) / 2 - 24; } if (s.fase === 'hek') { x = 780; y = 150; } if (s.fase === 'film' && s.filmT > 1.2) { x = 760; y = 130; } x = klem(x - 320, 0, WW - 640); y = klem(y - 180, 0, WH - 360); const v = meteen ? 1 : 1 - Math.exp(-dt * (s.fase === 'film' ? 3.6 : 4.2)); c.x += (x - c.x) * v; c.y += (y - c.y) * v; };
  const stap = dt => { if (!s) return; dt = Math.min(dt, .05); s.t += dt; const i = s.ik; if (s.fase === 'film') { if ((s.filmT -= dt) <= 0) s.fase = 'vrij'; } else if (s.fase !== 'hek') s.tijd += dt;
    for (const w of s.wacht) w.t -= dt; { const nu = s.wacht.filter(w => w.t <= 0); s.wacht = s.wacht.filter(w => w.t > 0); for (const w of nu) w.f(); }
    const n2 = Math.max(1, Math.ceil(dt * 120)), h = dt / n2; for (let q = 0; q < n2; q++) {
      if (i.plat) i.platT += h; i.bol = Math.max(0, i.bol - h); i.om = Math.max(0, i.om - h); i.heel = Math.max(0, i.heel - h); if (i.omwas && i.om <= 0) { i.qv += 11; fx('blub', .9, 1.2); } i.omwas = i.om > 0;
      if (s.veer) s.karveer = 1; gloop(h); s.lijf.forEach(b => { rollen(b, h); if (b.mist > 0) b.mist -= h; if (b.vz || b.z > 0 && b.staat === 'los') { b.vz = (b.vz || 0) - 260 * h; b.z = Math.max(0, b.z + b.vz * h); if (!b.z) { b.vz = 0; } } });
      botsIk(h); botsKar(); onderling(); s.lijf.forEach(b => { if (b.staat === 'los') { b.x += b.vx * h; b.y += b.vy * h; b.a += b.w * h; landen(b, h); } else if (b.klaar || b.staat === 'valt') landing(b, h); });
      i.x += i.vx * h; i.y += i.vy * h; if (s.fase === 'kar') kar(h); else s.karveer = 0; rand();
      // de veer in zijn lijf
      const doel = i.om > 0 ? -.78 : i.plat ? -.36 - i.last * .1 : i.bol > 0 ? .26 : i.raak && i.loopt ? .07 : 0; i.qv += (doel - i.q) * 460 * h - i.qv * 15 * h; i.q = klem(i.q + i.qv * h, -.82, .5); }
    const v = H(i.vx, i.vy); i.f += dt * (3 + v / 13); i.druk += ((i.raak && i.loopt ? 1 : 0) - i.druk) * Math.min(1, dt * 10); if (i.loopt && v > 30 && (i.stap -= dt * v) < 0) { i.stap = 26; if (mod(i.x, i.y) && !brugVol()) { klank('stap', 'nat'); spat(i.x, i.y, 3); vlek(i.x, i.y, 5, '#573842', .5); } else { klank('stap', 'zacht'); if (v > 80) wolk(i.x, i.y, 1, { v: 8, op: 8 }); } } if (i.loopt !== i.liep) { i.qv += i.loopt ? 1.6 : -2.2; i.liep = i.loopt; } if (i.raak && i.loopt && wil() < dt * 7) wolk(i.x - i.dx * 7, i.y - i.dy * 4, 1, { v: 14 }); if (i.wit > 0) { i.wit = Math.max(.0, i.wit - dt * (i.loopt ? .035 : .012)); if (i.loopt && wil() < dt * 9 * i.wit) { wolk(i.x, i.y - 6, 1, { k: ['#fffaf0'], v: 10, d: .8 }); vlek(i.x, i.y, 3, '#fff6e4', .5); } }
    // rollen hoor je en zie je: hoe harder, hoe sneller het bonkt
    for (const b of s.lijf) { if (b.staat !== 'los') continue; const w = H(b.vx, b.vy); if (w < 8) continue; b.rit = (b.rit || 0) + w * dt; if (b.rit > (b.L ? 13 : 16)) { b.rit = 0; fx(b.L ? 'staphout' : 'stapsteen', .25 + Math.min(.9, w / 110), .5 + w / 320 + wil() * .08, 45, b.x); if (w > 26) { const c = Math.cos(b.a), z = Math.sin(b.a), k = (wil() * 2 - 1) * b.L; wolk(b.x + c * k, b.y + z * k, 1 + w / 60 | 0, { vx: -b.vx * .12, vy: -b.vy * .12 }); } }
      if (w > 14 && b.L) { const c = Math.cos(b.a), z = Math.sin(b.a); sg.fillStyle = '#6b3f34'; sg.globalAlpha = .028; for (let k = -b.L; k <= b.L; k += 1.4) if (wil() > .35) sg.fillRect(b.x + c * k | 0, b.y + z * k + 3 | 0, 2, 1); sg.globalAlpha = 1; } if (w > 60) s.schud = Math.max(s.schud, .6); }
    if (s.fase === 'kar') { const k = s.kar, w = Math.abs(k.v); k.rit = (k.rit || 0) + w * dt; if (k.rit > 12) { k.rit = 0; fx('staphout', .3 + Math.min(.8, w / 90), .55 + w / 300, 60, punt(k.s).x); if (wil() > .5) fx('kraak', .3, 1.1, 500); const p = punt(k.s - 6); wolk(p.x, p.y, 1 + w / 40 | 0); } if (Math.abs(k.s - PLEK.drempel) < 3 && !k.dr) { k.dr = 1; k.schok = 4; fx('klop', .6, .8); } else if (Math.abs(k.s - PLEK.drempel) > 12) k.dr = 0; }
    s.kar.schok = Math.max(0, s.kar.schok - dt * 14); s.schud = Math.max(0, s.schud - dt * 11);
    s.stof = s.stof.filter(p => { p.t += dt; if (p.t > p.d) { if (p.meel && wil() > .6) vlek(p.x, p.y, 3, '#fff6e4', .4); return false; } const r = Math.exp(-(p.meel ? 2.6 : 3.4) * dt); p.vx *= r; p.vy *= r; p.vz -= (p.meel ? 30 : 46) * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.z = Math.max(0, p.z + p.vz * dt); return true; }); s.praat = s.praat.filter(p => (p.t -= dt) > 0);
    if (!s.teun.wakker && (s.zT = (s.zT || 0) - dt) < 0) { s.zT = .9; s.z.push({ t: 0 }); } s.z = s.z.filter(z => (z.t += dt) < 2);
    mensen(dt); if (s.fase === 'vrij') regie(dt); if (s.fase === 'hek') einde(dt); if (s) volg(dt); };

  // ---- de regie: wat ligt er nog, en is het pad vrij
  const regie = dt => { const i = s.ik, q = st(i.x, i.y), los = s.lijf.filter(b => b.L && !b.klaar), kei = s.lijf.find(b => !b.L), inWeg = kei && !kei.klaar && Math.abs(st(kei.x, kei.y).t) < 27;
    if (!s.zagmodder && q.s > PLEK.modder - 70 && s.brug.filter(Boolean).length < 2) { s.zagmodder = 1; zeg('mina', 'modder', 4.5); }
    // nieuwe stam van de stapel, zolang er hout nodig is
    if (!brugVol()) { const k = s.klaarstam; if (!k || k.klaar || k.staat === 'los' && st(k.x, k.y).s < PLEK.modder - 30) { const p = punt(PLEK.hout, 2); if (H(i.x - p.x, i.y - p.y) > 40 && !s.lijf.some(b => !b.klaar && H(b.x - p.x, b.y - p.y) < 46)) { s.klaarT = (s.klaarT || 0) + dt; if (s.klaarT > 1.1) { s.klaarT = 0; leg(1); } } } }
    else if (s.klaarstam && s.klaarstam.staat === 'slaapt' && s.klaarstam.wrik === 0 && !s.terug) { /* de laatste stam gaat terug op de stapel, die is niet meer nodig */ const b = s.klaarstam, h = punt(PLEK.hout, -72); if (H(i.x - b.x, i.y - b.y) > 60) { s.terug = 1; greppel(b, -1); s.weg--; void h; } }
    // wat stilligt en door niemand geraakt wordt, zakt na een tijd vanzelf verder: het pad raakt nooit voorgoed dicht
    for (const b of los) if (b.staat === 'los') { b.stil = H(b.vx, b.vy) < 4 && i.raak?.b !== b ? (b.stil || 0) + dt : 0; if (b.stil > 14) { b.stil = 0; b.w += (wil() - .5) * 2; const p = st(b.x, b.y); b.vx += V[0] * 40 * (p.t < 0 ? -1 : 1); b.vy += V[1] * 40 * (p.t < 0 ? -1 : 1); } }
    if (brugVol() && !los.length && !inWeg) { s.vrijT = (s.vrijT || 0) + dt; if (s.vrijT > 1.4) { s.fase = 'wek'; s.wekT = 0; zeg('mina', 'wek'); } } else { s.vrijT = 0; if (brugVol()) { s.nog = (s.nog || 0) + dt; if (s.nog > 9) { s.nog = -14; zeg('mina', los.length ? 'ligt' : 'keiweg'); } } } };

  // ---- tekenen
  const FONT = `${56 / 3}px J10, monospace`, letters = new Map(), meet = D.mk(4, 4).getContext('2d'), breed = t => { meet.font = FONT; return Math.ceil(meet.measureText(t).width); };
  if (document.fonts) document.fonts.load(FONT).then(() => letters.clear()).catch(() => {});
  const schrijf = (g, t, x, y, kl) => { const k = t + kl; let c = letters.get(k); if (!c) { c = D.mk(breed(t) + 2, 16); const q = c.getContext('2d'); q.font = FONT; q.textBaseline = 'alphabetic'; q.fillStyle = '#fff'; q.fillText(t, 1, 11); const b = q.getImageData(0, 0, c.width, 16), v = D.rgb(kl); for (let i = 0; i < b.data.length; i += 4) { const a = b.data[i + 3] > 127; b.data[i] = v[0]; b.data[i + 1] = v[1]; b.data[i + 2] = v[2]; b.data[i + 3] = a ? 255 : 0; } q.putImageData(b, 0, 0); if (letters.size > 200) letters.clear(); letters.set(k, c); } g.drawImage(c, Math.round(x) - 1, Math.round(y)); };
  const vakje = (g, x, y, w, h, l) => { l.forEach((k, i) => { g.fillStyle = k; g.fillRect(x + i, y + i, w - i * 2, h - i * 2); }); };
  const regels = (t, w) => { const uit = []; let r = ''; for (const q of t.split(' ')) { const n = r ? r + ' ' + q : q; if (r && breed(n) > w) { uit.push(r); r = q; } else r = n; } uit.push(r); return uit; };
  const bezet = [], ballon = (g, W, H2, p, cx, cy) => { const o = p.wie === 'gloop' ? s.ik : s[p.wie], hoog = p.wie === 'gloop' ? 30 : p.wie === 'mina' ? 36 : 42, l = p.l = p.l || (() => { const ver = o.x - cx < -10 || o.x - cx > W + 10 || o.y - cy < 0 || o.y - cy > H2 + 40; if (ver && p.wie !== 'gloop') p.tekst = (p.wie === 'mina' ? 'Mina: ' : 'Teun: ') + p.tekst; const b = breed(p.tekst); return regels(p.tekst, b > 150 ? Math.max(120, b / Math.ceil(b / 160) + 18) : 999); })(), b = Math.max(...l.map(breed)) + 14, h = l.length * 12 + 9, ax = o.x - cx, ay = o.y - cy - hoog, buiten = ax < -10 || ax > W + 10 || ay < -20 || ay > H2 + 20, x = Math.round(klem(ax - b / 2, 6, W - b - 6)); let y = Math.round(klem(ay - h, 30, H2 - h - 30));
    // nooit over een andere ballon heen: eerst naar boven, anders eronder
    for (const v of bezet) if (x < v[0] + v[2] + 3 && x + b + 3 > v[0] && y < v[1] + v[3] + 5 && y + h + 5 > v[1]) y = v[1] - h - 7 >= 30 ? v[1] - h - 7 : v[1] + v[3] + 7; bezet.push([x, y, b, h]); 
    g.globalAlpha = Math.min(1, p.t * 6); vakje(g, x, y, b, h, ['#5a3020', '#fbeabf', '#e9ca90', '#f0d8a4']); if (!buiten) { const px = klem(Math.round(ax), x + 8, x + b - 9); for (let i = 0; i < 5; i++) { g.fillStyle = '#5a3020'; g.fillRect(px - 5 + i, y + h - 1 + i, 11 - i * 2, 1); g.fillStyle = '#f0d8a4'; if (i < 4) g.fillRect(px - 4 + i, y + h - 2 + i, 9 - i * 2, 1); } } l.forEach((t, i) => schrijf(g, t, x + Math.round((b - breed(t)) / 2), y + 4 + i * 12, '#4a2412')); g.globalAlpha = 1; };
  const tip = () => { const h = s.hint, i = s.ik, k = s.kar; if (s.fase === 'film' || s.fase === 'hek' || s.fase === 'wek') return null; if (s.fase === 'kar') { if (k.mode === 'klem') return 'zet'; if ((k.mode === 'slaapt' || k.mode === 'gaap') && !i.plat) return 'plat'; return null; } if (i.plat && i.raak) return h.veer ? null : 'los'; if (!h.ving && s.lijf.some(b => b.L && b.staat === 'los' && H(b.x - i.x, b.y - i.y) < 190 && -(b.vx * U[0] + b.vy * U[1]) > 16 && st(b.x, b.y).s > st(i.x, i.y).s + 12)) return 'plat'; if (!h.rolt && s.tijd > 1) return 'lopen'; return null; };
  const wolkc = (() => { const c = D.mk(260, 110), q = c.getContext('2d'); q.fillStyle = 'rgba(40,60,130,.075)'; [[0, 0, 84, 34], [58, 16, 60, 26], [-56, 18, 60, 24]].forEach(e => { q.beginPath(); q.ellipse(130 + e[0], 48 + e[1], e[2], e[3], 0, 0, 7); q.fill(); }); return c; })();
  // ochtendlicht van linksboven, en iets donkerder in de hoeken
  const sfeer = (() => { const c = D.mk(320, 180), q = c.getContext('2d'); let v = q.createLinearGradient(0, 0, 220, 180); v.addColorStop(0, 'rgba(255,226,150,.2)'); v.addColorStop(.6, 'rgba(255,226,170,0)'); q.fillStyle = v; q.fillRect(0, 0, 320, 180); v = q.createRadialGradient(160, 90, 95, 160, 90, 200); v.addColorStop(0, 'rgba(24,16,60,0)'); v.addColorStop(1, 'rgba(24,16,60,.3)'); q.fillStyle = v; q.fillRect(0, 0, 320, 180); return c; })();
  const lap = D.mk(38, 34), lg = lap.getContext('2d'), poeder = (() => { const c = D.mk(38, 34), l = []; for (let y = 0; y < 34; y++) for (let x = 0; x < 38; x++) l.push([x, y, D.hash(x, y, 91) * .8 + D.noise(x / 4, y / 4, 92) * .5 + (y > 17 && y < 28 && Math.abs(x - 18) < 8 ? .28 : 0)]); let was = -1; return w => { const n = Math.round(w * 24) / 24; if (n === was) return c; was = n; const q = c.getContext('2d'); q.clearRect(0, 0, 38, 34); for (const [x, y, v] of l) if (v < n * 1.15) { q.fillStyle = v < n * .5 ? '#fffaf0' : '#efe0c8'; q.fillRect(x, y, 1, 1); } return c; }; })();
  const tekenIk = (g, cx, cy) => { const i = s.ik, E = D.S.ik, bew = [E.oog, E.loopt], X = Math.round(i.x - cx), Y = Math.round(i.y - cy); E.oog = i.om > 0 || i.plat ? 1 : i.bol > 0 ? 0 : null; E.loopt = i.loopt; let c = D.gloop.nu(i.plat || i.om > 0 ? 'onder' : i.r, i.f); [E.oog, E.loopt] = bew;
    if (i.wit > .02) { lg.globalCompositeOperation = 'source-over'; lg.clearRect(0, 0, 38, 34); lg.drawImage(c, 0, 0); lg.globalCompositeOperation = 'source-atop'; lg.drawImage(poeder(i.wit), 0, 0); c = lap; }
    const sy = 1 + i.q, sx = 1 - i.q * (i.q < 0 ? .72 : .6), w = Math.round(38 * sx * (1 - i.druk * .06)), h = Math.max(6, Math.round(34 * sy)), tr = i.last > .4 && !i.om ? Math.round(Math.sin(s.t * 47) * .7) : 0; g.fillStyle = 'rgba(27,42,99,.32)'; const b = 9 * sx | 0; g.fillRect(X - b + 1, Y - 3, b * 2, 4); g.fillRect(X - b - 1, Y - 2, b * 2 + 4, 2); g.save(); g.translate(X + tr + Math.round(i.druk * (i.dx || 0) * 2), 0); if (i.links && !i.plat) g.scale(-1, 1); g.drawImage(c, -(w >> 1), Y + 2 - h, w, h); g.restore();
    // plat houdt hij zijn ogen open: opzij kijkend, en onder druk stijf dichtgeknepen
    if (i.plat && i.q < -.15) { const y = Y + 2 - Math.round(h * .5), kn = i.last > .4; for (const e of [-7, 2]) { const x = X + tr + e; if (kn) { g.fillStyle = '#4a1030'; g.fillRect(x, y + (e < 0 ? 0 : 2), 2, 1); g.fillRect(x + 2, y + 1, 2, 1); g.fillRect(x + 4, y + (e < 0 ? 2 : 0), 1, 1); g.fillRect(x + (e < 0 ? 0 : 3), y + (e < 0 ? 2 : 2), 2, 1); g.fillRect(x + (e < 0 ? 0 : 3), y + (e < 0 ? 2 : 0), 1, 1); } else { g.fillStyle = '#fffdf0'; g.fillRect(x, y - 1, 5, 4); g.fillStyle = '#1c2440'; g.fillRect(x + 3, y - 1, 2, 3); g.fillStyle = '#7a1f6e'; g.fillRect(x, y - 2, 5, 1); } } g.fillStyle = '#5a1454'; g.fillRect(X + tr - 1, y + 3, 3, 1); }
    if (i.om > 0) for (let k = 0; k < 3; k++) { const h2 = s.t * 6 + k * 2.1; g.fillStyle = '#ffe07a'; g.fillRect(X + Math.cos(h2) * 13 | 0, Y - 15 + Math.sin(h2) * 4 | 0, 2, 2); } };
  // de bewoners horen bij het dorp: even lenen, tekenen, terugzetten
  const tekenMens = (g, id, cx, cy) => { const m = mens(id), o = s[id], van = {}; for (const k of ['r', 'links', 'f', 'loopt', 'wakker', 'arm']) { van[k] = m[k]; m[k] = o[k]; } const X = Math.round(o.x - cx), hop = Math.round(Math.sin(Math.min(1, o.hop * 3) * Math.PI) * 4), Y = Math.round(o.y - cy) - (o.zit ? 2 : 0) - hop; g.fillStyle = 'rgba(27,42,99,.32)'; if (!o.zit) { g.fillRect(X - 6, Y + hop - 3, 14, 4); g.fillRect(X - 8, Y + hop - 2, 18, 2); } const c = m.beeld[o.r][Math.floor(o.f) % 4 || 0] || m.beeld[o.r][0], hd = D.hoeden[m.eigen]; g.save(); g.translate(X, 0); if (o.links) g.scale(-1, 1); if (o.zit) g.drawImage(c, 0, 0, 24, 29, -12, Y - 32, 24, 29); else g.drawImage(c, -12, Y - 32); if (hd) g.drawImage(hd, -12, Y - 38 - (o.loopt && Math.floor(o.f) & 1 ? 1 : 0)); g.restore(); for (const k in van) m[k] = van[k]; };
  const tekenKar = (g, cx, cy) => { const k = s.kar, p = punt(k.s, 0), sch = k.schok > .5 ? Math.round(Math.sin(s.t * 40) * k.schok * .3) : 0, X = Math.round(p.x - cx), Y = Math.round(p.y - cy); g.fillStyle = 'rgba(27,42,99,.3)'; for (let i = 0; i < 52; i++) g.fillRect(X - 20 + i, Y - Math.round((i - 20) * k.helt) - 2, 1, 7); g.drawImage(P.kar(k.steun, k.helt), X - 25, Y - 13 - 62 + sch - Math.round(k.schok * .4)); g.drawImage(P.wiel(k.rol), X - 15, Y - 28); };
  const tekenLijf = (g, b, cx, cy) => { const X = Math.round(b.x - cx), Y = Math.round(b.y - cy), wr = b.staat === 'slaapt' && b.wrik ? Math.round(Math.sin(s.t * 26) * b.wrik * 3) : 0; if (b.L) { const c = P.stam(b, b.zink || 0); g.drawImage(c, X - (P.SM >> 1) + wr, Y - (P.SM >> 1) - Math.round(b.z || 0)); } else { const c = P.kei(b, b.zink || 0); g.drawImage(c, X - 17, Y - 23); } };
  const teken = (g, W, H2) => { if (!s) return; const was = D.tekent; D.tekent = true; const sch = s.schud, cx = Math.round(klem(s.cam.x + (sch > .4 ? (wil() - .5) * sch * 1.6 : 0), 0, WW - W)), cy = Math.round(klem(s.cam.y + (sch > .4 ? (wil() - .5) * sch * 1.6 : 0), 0, WH - H2)); g.imageSmoothingEnabled = false; g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
    g.drawImage(wereld.grond, cx, cy, W, H2, 0, 0, W, H2); g.drawImage(spoor, cx, cy, W, H2, 0, 0, W, H2);
    const i = s.ik, l = []; for (const b of s.lijf) { if (b.staat === 'brug' || b.staat === 'greppel') { if (b.zink || b.t < b.d) { tekenLijf(g, b, cx, cy); continue; } } const o = b.L ? opEind(b, i.x, i.y).y : b.y; l.push([b.hoog && b.z > 3 ? b.y + 40 : o + (b.staat === 'hooi' ? 20 : 0), () => tekenLijf(g, b, cx, cy)]); }
    l.push([i.y + (i.plat || i.om > 0 ? -3 : .5), () => tekenIk(g, cx, cy)], [s.teun.y, () => tekenMens(g, 'teun', cx, cy)], [s.mina.y + (s.mina.zit ? 2 : 0), () => tekenMens(g, 'mina', cx, cy)]); { const k = punt(s.kar.s), q = st(i.x, i.y); l.push([q.t > 0 || q.s < s.kar.s - 20 ? Math.min(k.y + 1, i.y - .1 > k.y - 40 ? i.y - .1 : k.y) : Math.max(k.y + 1, i.y + .1), () => tekenKar(g, cx, cy)]); } l.sort((a, b) => a[0] - b[0]); let k = 0;
    for (const d of wereld.dingen) { while (k < l.length && l[k][0] <= d.voet) l[k++][1](); const x = d.x - cx, y = d.y - cy, c = d.c; if (x > W || y > H2 || x + c.width < 0 || y + c.height < 0) continue; if (d.wieg && c.height > 24) { const w = Math.round(Math.sin(s.t * 1.1 + d.x * .05) * .8), h = c.height * .55 | 0; g.drawImage(c, 0, h, c.width, c.height - h, x, y + h, c.width, c.height - h); g.drawImage(c, 0, 0, c.width, h, x + w, y, c.width, h); } else g.drawImage(c, x, y); } while (k < l.length) l[k++][1]();
    for (const p of s.stof) { const u = p.t / p.d, z = Math.max(1, Math.round(p.g * (p.meel ? .6 + u : 1 - u * .5))), X = p.x - cx - z / 2 | 0, Y = p.y - cy - p.z - z / 2 | 0; g.globalAlpha = p.meel ? .85 * (1 - u * u) : .8 * (1 - u); g.fillStyle = p.k; if (z > 3) { g.fillRect(X, Y + 1, z, z - 2); g.fillRect(X + 1, Y, z - 2, z); } else g.fillRect(X, Y, z, z); } g.globalAlpha = 1;
    for (const z of s.z) { const X = s.teun.x - cx + 6 + Math.sin(z.t * 3) * 3 + z.t * 5, Y = s.teun.y - cy - 44 - z.t * 11; g.globalAlpha = Math.min(1, (2 - z.t) * 1.5); schrijf(g, z.t > .7 ? 'Z' : 'z', X + 1, Y + 1, '#1c0d22'); schrijf(g, z.t > .7 ? 'Z' : 'z', X, Y, '#fff6e4'); } g.globalAlpha = 1;
    for (let q = 0; q < 3; q++) { const x = (q * 460 + s.t * 9) % 1300 - 260 - cx, y = [40, 250, 380][q] - cy; if (x < W && x > -260) g.drawImage(wolkc, x | 0, y | 0); } g.drawImage(sfeer, 0, 0, W, H2);
    // wat nog moet, en welke toets
    const kant = s.fase === 'film' ? null : s.fase === 'hek' ? 'hek' : s.fase === 'kar' || s.fase === 'wek' ? 'kar' : s.zagmodder ? 'modder' : 'vrij'; if (kant) { const n2 = s.brug.filter(Boolean).length, t = C.doel[kant === 'modder' && n2 > 1 ? 'vrij' : kant] + (kant === 'modder' && n2 < 2 ? `  ${n2}/2` : ''), b = breed(t) + 16; vakje(g, 6, 6, b, 20, ['#1c0d22', '#f0b870', '#a86a40', '#7a4a30']); schrijf(g, t, 14, 10, '#3a1a20'); schrijf(g, t, 14, 9, '#fff0cc'); }
    bezet.length = 0; for (const p of s.praat.slice().sort((a, b) => (b.wie === 'gloop') - (a.wie === 'gloop') || (b.wie === 'teun') - (a.wie === 'teun'))) ballon(g, W, H2, p, cx, cy); const tt = tip(); if (tt) { const [a, b] = C.tip[tt], w1 = breed(a) + 6, w = w1 + breed(b) + 16, x = (W - w) >> 1, y = H2 - 26; g.fillStyle = '#1c0d22d9'; g.fillRect(x, y, w, 18); g.fillStyle = '#fff0cc'; g.fillRect(x + 4, y + 3, w1, 12); schrijf(g, a, x + 7, y + 3, '#2a1420'); schrijf(g, b, x + w1 + 9, y + 3, '#fff0cc'); }
    if (s.fase === 'hek' && s.eindT > C.duur.eind - .6) { g.globalAlpha = klem((s.eindT - C.duur.eind + .6) / .55, 0, 1); g.fillStyle = '#0d0814'; g.fillRect(0, 0, W, H2); g.globalAlpha = 1; } D.tekent = was; };

  return { aan: false, open, stap, teken, dicht, klaarzetten: () => P.klaarzetten(), muis: () => {}, toets: k => { if (k === 'm') klank('stil'); },
    staat: () => s && { fase: s.fase, tijd: s.tijd, omgevallen: s.omver, meel: s.meel, brug: s.brug.filter(Boolean).length, ik: { ...st(s.ik.x, s.ik.y), x: s.ik.x, y: s.ik.y, plat: !!s.ik.plat, om: s.ik.om > 0, wit: s.ik.wit }, kar: { s: s.kar.s, v: s.kar.v, mode: s.kar.mode, dut: s.kar.dut }, teun: { ...st(s.teun.x, s.teun.y), wakker: s.teun.wakker }, lijf: s.lijf.map(b => ({ nr: b.nr, soort: b.soort, staat: b.staat, ...st(b.x, b.y), a: b.a, v: H(b.vx, b.vy), klaar: !!b.klaar })), praat: s.praat.map(p => p.wie + ': ' + p.tekst), tip: tip() }, hart: () => s };
})();
D.motor.SCHERMEN.includes('duwen') || D.motor.SCHERMEN.push('duwen');
