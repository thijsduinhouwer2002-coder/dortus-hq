// Dag 5: het karrenpad naar de akkers. Twee stammen opzij, en dan de kar met de slapende Teun de helling af.
// Eigen scherm met eigen natuurkunde: D.duwen.open({ onthoud, klaar }), zie de lijst onderaan. De tekeningen staan in 26-karrenpad.js.
D.DUWEN = {
  doel: { een: 'Duw de stammen in de berm', twee: 'Deze ligt op de helling', kar: 'Breng de kar naar beneden', rit: 'Breng de kar naar beneden' },
  tip: { lopen: ['WASD', 'lopen en duwen'], plat: ['E', 'vasthouden: plat worden'], onder: ['E', 'onder de kar kruipen'], rem: ['E', 'vasthouden: remmen'], los: ['E', 'loslaten: vaart'], verder: ['E', 'verder'] },
  // Kaat staat onderaan bij haar kolen en telt alles. Van elke rij komt steeds de volgende zin
  kaat: {
    berm: ['Achtenveertig kolen, en eentje minder op het pad.', 'Twee. Dan kan de kar erlangs.'], modder: ['Die blijft liggen. Achtenveertig. Nog steeds.'],
    pas: ['Gloop. Hij komt deze kant op.', 'Daar komt er weer een.'], kool: ['Tweeënveertig, Gloop!'], koolweer: ['Dezelfde zes. Die waren al plat.'],
    plat: ['Dat is één keer plat.', 'Twee keer.', 'Drie. Doet dat geen pijn?', 'Ik ben gestopt met tellen. Dat doe ik nooit.'],
    vrij: ['Het pad is vrij. Nu Teun nog.'], bocht: ['Remmen! Daar staan mijn kolen!'], zak: ['Dat was één zak meel.', 'Twee zakken.', 'Drie. Nu is hij leeg.'], kip: ['Dat is Gerda. Die hoort hier niet.'],
    goed: ['Kijk. En nog steeds achtenveertig.'], klaar: ['Tweeënveertig. En de kar is er.'], wit: ['Je bent wit, Gloop.'],
  },
  teun: { slaap: ['Ik lig niet stil. Ik wacht op het pad...', 'Dat komt vanzelf vrij...'], hard: ['Links aanhouden...', 'Ho, paard...', 'We hebben geen paard...'], zacht: ['Zijn we er al?', 'Is dit de molen?', 'Waarom staan we stil?'], weer: ['Dan ga ik nog even...', 'O. Nou ja...'], hobbel: ['Hm.', 'Drempel...'] },
  gloop: { zacht: ['Bijna.', 'Nog niet.', 'Slaap maar.'] },
  // getallen: afstanden in spelpixels, tijd in tellen
  loop: 96, vaart: 760, kracht: 430, rem: 640,            // Gloop: topsnelheid, optrekken, duwkracht, uitlopen
  helling: 46, taai: .34, dwars: 16, tol: 2.4,           // stam: hoe hard hij rolt, rolweerstand, remmen in de lengte, remmen van het draaien
  modder: 1.7, vang: 34, om: 72, omtijd: .85,            // modder remt, onder deze vaart blijft hij liggen, vanaf deze vaart rolt hij over je heen
  veer: 105, bol: .3,                                    // opveren: stoot tegen een stam, en hoe lang je bol bent
  stammen: [[606, 4, .42], [486, -2, 1.13]],
  // de kar: helling per stuk pad (vanaf s), remkracht, weerstand, te hard, te zacht, en hoe hard je de bocht nog haalt
  rit: { hel: [[640, 20], [575, 26], [470, 40], [392, 58], [262, 30], [0, 46]], rem: 96, weer: .22, hard: 66, zacht: 7, bocht: 58, kip: 318 },
  duur: { eind: 3.4 },
};
if (D.DUWEN_EN) for (const k in D.DUWEN_EN) D.DUWEN[k] = { ...D.DUWEN[k], ...D.DUWEN_EN[k] };

D.duwen = (() => {
  const C = D.DUWEN, P = D.KARRENPAD, { U, V, PLEK, KOLEN, punt, st, W: WW, H: WH } = P, TAU = Math.PI * 2, klem = (x, a, b) => Math.max(a, Math.min(b, x)), H = Math.hypot, wil = Math.random;
  let s = null, wereld = null, spoor = null, sg = null, opties = {}; const toets = {};
  const M = () => D.motor, klank = (k, ...a) => { try { M().klank[k]?.(...a); } catch (e) { /* geluid mag ontbreken */ } };

  // een los geluid op eigen hoogte en sterkte, hooguit eens per ms
  const laatst = {}, fx = (naam, volume = 1, toon = 1, ms = 70, x) => { const t = performance.now(); if (t - (laatst[naam] || -1e9) < ms) return; laatst[naam] = t; try { window.Geluid?.speel(naam, { volume: Math.min(1.4, volume), toon, ruimte: 'dorp', pan: x === undefined ? 0 : klem((x - s.cam.x - 320) / 420, -.8, .8) }); } catch (e) { /* idem */ } };

  // ---- openen en sluiten
  const neer = e => { if (!s) return; const k = e.key.toLowerCase(); if (e.ctrlKey || e.metaKey || e.altKey) return; if (/^arrow|^ $/.test(k)) e.preventDefault(); if (e.repeat) return; toets[k] = 1; druk(k); };
  const op = e => { const k = e.key.toLowerCase(); delete toets[k]; if (s && (k === 'e' || k === ' ')) laat(); }, leeg = () => { for (const k in toets) delete toets[k]; if (s) laat(true); };
  const luister = aan => { const f = aan ? addEventListener : removeEventListener; f('keydown', neer); f('keyup', op); f('blur', leeg); };
  const nieuweStam = (x, y, a, o = {}) => ({ soort: 'stam', nr: ++s.nr, x, y, a, vx: 0, vy: 0, w: 0, rol: wil() * TAU, r: 7, L: 20, m: 2.6, staat: 'slaapt', wrik: 0, t: 0, z: 0, ...o });
  const mens = id => M().wie[id], G3 = () => D.GESPREK.n3 || {};
  const open = (o = {}) => {
    opties = o; const h = o.onthoud = o.onthoud || {}; wereld = P.maak();
    // Teun komt op dag 4 in het dorp. Is hij er nog niet, dan zetten we hem klaar maar uit beeld
    if (!M().wie.teun) { const t = M().wie.teun = M().mens('teun', 'Molenaar Teun', { ...D.TEUN }, [1535, 578], [[1532, 580]], 0); t.binnen = true; M().S.mensen.push(t); }
    spoor = D.mk(WW, WH); sg = spoor.getContext('2d'); const b = punt(752, 6);
    s = { t: 0, tijd: h.tijd || 0, omver: h.omgevallen || 0, meel: h.meel || 0, wek: 0, fase: 'film', nr: 0, lijf: [], stof: [], z: [], praat: [], rij: {}, wacht: [], schud: 0, hint: {}, blad: [], zakken: [], kolen: KOLEN.map(q => ({ ...q, plat: 0 })), aantal: 48,
      ik: { x: b.x + 14, y: b.y - 46, vx: 0, vy: 0, r: 'onder', links: false, f: 0, q: 0, qv: 0, plat: 0, vast: 0, bol: 0, om: 0, heel: 0, wit: 0, druk: 0, r0: 8, stap: 0 },
      kar: { s: PLEK.kar, v: 0, rol: 0, mode: 'staat', schok: 0, steun: true, wiebel: 0, traag: 0, wek: 0 }, kip: { s: C.rit.kip, t: 2, staat: 'staat', z: 0, f: 0 },
      teun: { ...punt(PLEK.kar, 0), hop: 0, recht: 0 }, kaat: { x: 184, y: 584, r: 'boven', links: false, f: 0, loopt: false, hop: 0 }, hond: { x: b.x + 34, y: b.y - 50, f: 0, links: true },
      cam: { x: 260, y: 0, sx: 0, sy: 0 } };
    if (h.kolen === 42) plet(-1);
    (o.stammen || C.stammen).forEach(([a, t, h2], i) => { const l = h.stammen?.[i]; if (l) { const q = nieuweStam(l[0], l[1], l[2], { staat: l[3], klaar: 1, t: 9, d: .1, zink: l[3] === 'modder' ? 1 : .5 }); s.lijf.push(q); return; } const q = punt(a, t); s.lijf.push(nieuweStam(q.x, q.y, h2)); });
    // verder waar je was: wat al goed lag, ligt weer goed
    if (h.bezig || h.stammen) { s.fase = 'vrij'; Object.assign(s.ik, punt(655, -26), { r: 'onder' }); s.gezegd = 1; if (s.lijf.every(q => q.klaar)) s.fase = 'kar'; } else straks(1.5, () => gesprek(G3().teunpad, () => { s.fase = 'pan'; s.panT = 0; }));
    leeg(); luister(true); D.duwen.aan = true; volg(1, true); return s;
  };
  const bewaar = () => { const h = opties.onthoud; if (!h || !s) return; Object.assign(h, { bezig: 1, tijd: s.tijd, omgevallen: s.omver, meel: 0, kolen: s.aantal, stammen: s.lijf.map(q => q.klaar ? [Math.round(q.naar?.[0] ?? q.x), Math.round(q.naar?.[1] ?? q.y), +(q.naar?.[2] ?? q.a).toFixed(3), q.staat] : 0) }); };
  const dicht = () => { luister(false); if (s) bewaar(); s = null; leeg(); D.duwen.aan = false; };
  const af = () => { const u = { tijd: Math.round(s.tijd), omgevallen: s.omver, meel: s.meel, kolen: s.aantal, wakker: s.wek }, k = opties.klaar; dicht(); if (opties.onthoud) opties.onthoud.klaar = u; k && k(u); };

  // ---- praten: korte ballonnen, een tegelijk per persoon
  const zeg = (wie, soort, duur) => { const l = C[wie][soort], k = wie + soort, i = s.rij[k] || 0; s.rij[k] = i + 1; const tekst = l[i % l.length]; s.praat = s.praat.filter(p => p.wie !== wie); s.praat.push({ wie, tekst, t: duur || 1.9 + tekst.length * .045 }); klank('praat', wie); if (wie !== 'gloop') s[wie].hop = .3; };
  const straks = (t, f) => s.wacht.push({ t, f });
  // een echt gesprek: venster onderaan met een gezicht, E is verder
  const gesprek = (l, erna) => { if (!l?.length) return erna?.(); leeg(); s.praat = []; s.gesprek = { l, i: 0, n: 0, erna }; klank('praat', l[0][0]); };
  const verder = () => { const g = s.gesprek; if (g.n < g.l[g.i][1].length) { g.n = 999; return; } if (++g.i < g.l.length) { g.n = 0; klank('praat', g.l[g.i][0]); return; } s.gesprek = null; g.erna?.(); };

  // ---- wolkjes, meel en vlekken
  const wolk = (x, y, n2, o = {}) => { for (let i = 0; i < n2 && s.stof.length < 260; i++) { const h = wil() * TAU, v = (o.v || 26) * (.35 + wil() * .8); s.stof.push({ x: x + Math.cos(h) * (o.b || 4), y: y + Math.sin(h) * (o.b || 4) * .6, z: o.z ? wil() * o.z : 1, vx: Math.cos(h) * v + (o.vx || 0), vy: Math.sin(h) * v * .6 + (o.vy || 0), vz: (o.op || 14) * (.4 + wil()), t: 0, d: (o.d || .5) * (.6 + wil() * .7), g: (o.g || 3) * (.6 + wil() * .8), k: o.k ? o.k[wil() * o.k.length | 0] : wil() > .5 ? '#ecd9b4' : '#cfae86', meel: o.meel }); } };
  const spat = (x, y, n2) => wolk(x, y, n2, { k: ['#573842', '#6b464a', '#84595a'], v: 46, op: 60, d: .55, g: 2 });
  const vlek = (x, y, r, k, a) => { sg.fillStyle = k; sg.globalAlpha = a; for (let i = 0; i < r * r * .35; i++) { const h = wil() * TAU, q = Math.sqrt(wil()) * r; sg.fillRect(x + Math.cos(h) * q | 0, y + Math.sin(h) * q * .55 | 0, 1 + wil() * 2 | 0, 1); } sg.globalAlpha = 1; };
  const meelwolk = (x, y, kr) => { const n2 = 34 + kr * 40 | 0; wolk(x, y - 26, n2, { k: ['#fffaf0', '#fbf0d8', '#ead9bd'], v: 62 + kr * 40, op: 46, d: 1.5, g: 7, b: 14, meel: 1 }); vlek(x, y + 4, 34 + kr * 16, '#fff6e4', .75); s.ik.wit = 1; s.schud = Math.max(s.schud, 3 + kr * 3); fx('plat', 1, .7); fx('puin', .8, 1.1, 300, x); };

  // ---- wat er met een stam gebeurt als hij ergens terechtkomt
  const recht = (a, doel) => { let d = (a - doel) % Math.PI; if (d > Math.PI / 2) d -= Math.PI; if (d < -Math.PI / 2) d += Math.PI; return a - d; };
  const DW = Math.atan2(V[1], V[0]), LA = Math.atan2(U[1], U[0]);
  const glij = (b, x, y, a, d, hoog = 0) => { b.van = [b.x, b.y, b.a]; b.naar = [x, y, a]; b.t = 0; b.d = d; b.hoog = hoog; b.vx = b.vy = b.w = 0; };
  const greppel = (b, kant) => { const q = st(b.x, b.y), doel = punt(klem(q.s, kant > 0 ? 224 : 150, PLEK.eind - 40), kant * 57); b.staat = 'greppel'; b.klaar = 1; glij(b, doel.x, doel.y + 2, recht(b.a, LA), .34); };
  const inmodder = b => { const q = st(b.x, b.y), doel = punt(PLEK.modder, klem(q.t, -9, 9)); b.staat = 'modder'; b.klaar = 1; glij(b, doel.x, doel.y, recht(b.a, DW), .5); };
  // dwars door de kolen: zes gaan er plat, daarna altijd dezelfde zes
  const plet = (y, b) => { const eerst = s.aantal === 48; if (eerst) { const Y = y < 0 ? 452 : y, l = s.kolen.slice().sort((a, c) => Math.abs(a.y - 7 - Y - (a.x - 90) * -.12) + (150 - a.x) * .06 - Math.abs(c.y - 7 - Y - (c.x - 90) * -.12) - (150 - c.x) * .06).slice(0, 6); s.aantal = 42; l.sort((a, c) => c.x - a.x).forEach((q, i) => { if (y < 0) q.plat = 1; else straks(.12 + i * .13, () => { q.plat = 1; fx('kruimel', 1, .8, 40, q.x); fx('plat', .7, 1.2, 40, q.x); wolk(q.x, q.y - 5, 12, { k: ['#569c4e', '#7dbb52', '#aad75e', '#eaf8c0'], v: 58, op: 74, d: .9, g: 4 }); }); }); } if (y >= 0) straks(b ? .9 : .5, () => zeg('kaat', eerst ? 'kool' : 'koolweer', 3.4)); };
  const dekool = b => { b.staat = 'kool'; b.klaar = 1; const Y = klem(b.y, 430, 482); plet(Y, b); glij(b, 34 + b.nr * 9, Y + 12, recht(b.a, DW - .3), 1.05); s.schud = Math.max(s.schud, 3); fx('klop', 1, .6, 60, b.x); };

  // ---- toetsen
  const druk = k => { const i = s.ik, e = k === 'e' || k === ' ' || k === 'enter'; if (s.gesprek) { if (e) verder(); return; } if (s.fase === 'pan' || s.fase === 'terug') { if (e) s.panT = Math.max(s.panT, s.fase === 'pan' ? 1.6 : .9); return; } if (s.fase === 'film' || s.fase === 'eind') return;
    if (e && s.fase === 'kar' && bijkar()) return begin(); if (s.fase === 'rit') { if (e) { fx('blub', .8, .8); i.qv -= 5; } return; }
    if (e) { if (i.vast) { i.vast = 0; return laat(true); } if (i.om > 0 || i.plat) return; i.plat = 1; i.platT = 0; i.qv -= 7; fx('blub', .8, .8); wolk(i.x, i.y, 5); }
    // na een korte tik blijf je liggen tot je weer een kant op wilt. Een toets die je al vasthield telt niet
    if (i.vast && /^(arrow|[wasd]$)/.test(k)) { i.vast = 0; laat(true); }
    if (k === 'q' && i.plat) { i.vast = 0; laat(true); } };
  // kort tikken laat je liggen, vasthouden en loslaten veert meteen
  const laat = zeker => { const i = s.ik; if (s.fase === 'rit') { i.qv += 4; return; } if (!i.plat || i.vast) return; if (!zeker && i.platT < .2) { i.vast = 1; return; } const lang = i.platT > .14; i.plat = 0; i.vast = 0; if (!lang) return; i.bol = C.bol; i.qv += 9; fx('blub', 1, 1.25); fx('plat', .35, 1.7); wolk(i.x, i.y, 4); s.veer = 1; };

  // ---- natuurkunde
  const mod = (x, y) => { const q = st(x, y); return Math.abs(q.s - PLEK.modder) < PLEK.dun + 3 && Math.abs(q.t) < 42; };
  const opEind = (b, x, y) => { const c = Math.cos(b.a), q = Math.sin(b.a), l = klem((x - b.x) * c + (y - b.y) * q, -b.L, b.L); return { x: b.x + c * l, y: b.y + q * l }; };
  const wek = (b, hard) => { if (b.staat !== 'slaapt') return; b.staat = 'los'; fx('kraak', .5, 1.2, 200, b.x); fx('staphout', .9, .6, 60, b.x); wolk(b.x, b.y, 8); if (hard) s.schud = Math.max(s.schud, 1); s.hint.rolt = 1; };
  const traag = b => b.m * (4 * b.L * b.L) / 12 * 2.6 + 40;
  // stoot tussen a (mag vast zijn: ma = 0 betekent oneindig zwaar) en lijf b in punt (px, py) met richting n van a naar b
  const stoot = (b, px, py, nx, ny, va, mi, e) => { const rx = px - b.x, ry = py - b.y, vx = b.vx - b.w * ry - va.vx, vy = b.vy + b.w * rx - va.vy, vn = vx * nx + vy * ny; if (vn >= 0) return 0; const rn = rx * ny - ry * nx, I = b.L ? rn * rn / traag(b) : 0, j = -(1 + e) * vn / (mi + 1 / b.m + I); b.vx += j * nx / b.m; b.vy += j * ny / b.m; if (b.L) b.w += j * rn / traag(b); va.vx -= j * nx * mi; va.vy -= j * ny * mi; return j; };
  const tik = (b, j, x, y) => { if (j < 90) return; const k = Math.min(1, j / 420); fx('klop', .3 + k * .7, 1.2 - k * .5 + wil() * .1, 60, x); wolk(x, y, 3 + k * 9 | 0, { v: 20 + k * 30 }); if (k > .5) s.schud = Math.max(s.schud, k * 3); };
  const gloop = h => { const i = s.ik; let dx = 0, dy = 0; if (!s.gesprek && (s.fase === 'vrij' || s.fase === 'kar')) { dx = (toets.d || toets.arrowright ? 1 : 0) - (toets.a || toets.arrowleft ? 1 : 0); dy = (toets.s || toets.arrowdown ? 1 : 0) - (toets.w || toets.arrowup ? 1 : 0); }
    if (i.plat || i.om > 0) dx = dy = 0; const l = H(dx, dy) || 1; dx /= l; dy /= l;
    // schuin tegen iets aan duwen gaat recht vooruit, anders glijdt hij er steeds langs
    if (i.raak && dx * i.raak.x + dy * i.raak.y > .72) { dx = i.raak.x; dy = i.raak.y; } i.dx = dx; i.dy = dy; i.loopt = !!(dx || dy); const nat = mod(i.x, i.y), top = C.loop * (nat ? .5 : 1) * (1 - .14 * (dx * U[0] + dy * U[1]));
    if (i.loopt) { if (Math.abs(dx) >= Math.abs(dy) * .99) { i.r = 'rechts'; i.links = dx < 0; } else { i.r = dy < 0 ? 'boven' : 'onder'; i.links = false; } }
    // tegen iets aan is er alleen duwkracht, opzij en vrij trekt hij snel op
    let ax = dx * top - i.vx, ay = dy * top - i.vy; const c = i.raak, vrij = i.loopt ? C.vaart : i.plat ? 420 : C.rem; if (c && i.loopt) { const an = ax * c.x + ay * c.y, lx = ax - an * c.x, ly = ay - an * c.y, ll = H(lx, ly), f = Math.min(1, vrij * h / (ll || 1)), g = klem(an, -vrij * h, C.kracht * h); i.vx += lx * f + c.x * g; i.vy += ly * f + c.y * g; } else { const ll = H(ax, ay), f = Math.min(1, vrij * h / (ll || 1)); i.vx += ax * f; i.vy += ay * f; }
  };
  const rollen = (b, h) => { if (b.staat !== 'los') return; const down = [-U[0], -U[1]], m = mod(b.x, b.y) ? 1 : 0;
    const nx = -Math.sin(b.a), ny = Math.cos(b.a), ex = ny, ey = -nx, vlak = klem((PLEK.plat + 12 - st(b.x, b.y).s) / 24, 0, 1); let vn = b.vx * nx + b.vy * ny, ve = b.vx * ex + b.vy * ey; const g = (down[0] * nx + down[1] * ny) * C.helling * vlak;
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
        i.raak = { x: nx, y: ny, b }; if (pl) i.last = Math.max(i.last, .5); const over = (tot - d) * .6, a = pl ? .1 : .6; i.x -= nx * over * a; i.y -= ny * over * a; b.x += nx * over * (1 - a); b.y += ny * over * (1 - a); } }
    s.veer = 0; };
  // de stam rolt over hem heen
  const om = b => { const i = s.ik; i.om = C.omtijd; i.heel = C.omtijd + .7; i.plat = 0; i.vast = 0; i.qv = -14; i.vx = i.vy = 0; s.omver++; if (b) { b.mist = .7; b.z = 4; b.vx *= .8; b.vy *= .8; } fx('blub', 1.2, .6); fx('plat', 1, .8); wolk(i.x, i.y, 8); s.schud = Math.max(s.schud, 2); straks(.7, () => { if (s.fase === 'vrij') zeg('kaat', 'plat'); }); };

  const onderling = () => { const l = s.lijf.filter(b => b.staat === 'los' || b.staat === 'slaapt'); for (let a = 0; a < l.length; a++) for (let c = a + 1; c < l.length; c++) { const A = l[a], B = l[c]; if (H(A.x - B.x, A.y - B.y) > A.L + B.L + A.r + B.r) continue; if (A.staat === 'slaapt' && B.staat === 'slaapt') continue;
      const einden = o => o.L ? [-1, 1].map(k => ({ x: o.x + Math.cos(o.a) * o.L * k, y: o.y + Math.sin(o.a) * o.L * k })) : [{ x: o.x, y: o.y }], raak = (p, van, naar, om2) => { const q = naar.L ? opEind(naar, p.x, p.y) : naar, dx = q.x - p.x, dy = q.y - p.y, d = H(dx, dy) || .01, tot = van.r + naar.r; if (d >= tot) return; const k = om2 ? -1 : 1, nx = dx / d * k, ny = dy / d * k, px = p.x + dx / 2, py = p.y + dy / 2; bots(px, py, nx, ny, tot - d); };
      const bots = (px, py, nx, ny, over) => { const snel = H(A.vx - B.vx, A.vy - B.vy); for (const o of [A, B]) if (o.staat === 'slaapt') { if (snel > 22) wek(o, 1); } const vastA = A.staat === 'slaapt', vastB = B.staat === 'slaapt', ra = [px - A.x, py - A.y], rna = ra[0] * ny - ra[1] * nx, va = { vx: vastA ? 0 : A.vx - A.w * ra[1], vy: vastA ? 0 : A.vy + A.w * ra[0] }, mi = vastA ? 0 : 1 / A.m + (A.L ? rna * rna / traag(A) : 0); let j;
        if (vastB) { const vn = (A.vx * nx + A.vy * ny); if (vn > 0) { A.vx -= nx * vn * 1.2; A.vy -= ny * vn * 1.2; } j = vn * A.m; } else { j = stoot(B, px, py, nx, ny, va, mi, .25); if (!vastA && j) { A.vx -= j * nx / A.m; A.vy -= j * ny / A.m; if (A.L) A.w -= j * rna / traag(A); } } if (j > 60) tik(B, j, px, py); const k = vastA ? 0 : vastB ? 1 : .5; A.x -= nx * over * k; A.y -= ny * over * k; B.x += nx * over * (1 - k); B.y += ny * over * (1 - k); };
      einden(A).forEach(p => raak(p, A, B)); einden(B).forEach(p => raak(p, B, A, true)); } };

  const landen = (b, h) => { if (b.staat !== 'los') return; const q = st(b.x, b.y), v = H(b.vx, b.vy);
    if (Math.abs(q.t) > 50 && q.s < PLEK.eind - 8 && q.s > (q.t > 0 ? 205 : 130)) { greppel(b, Math.sign(q.t)); return; }
    if (q.s < 100 || q.s < 205 && Math.abs(q.t) > 50) { dekool(b); return; }
    if (Math.abs(q.s - PLEK.modder) < PLEK.dun + 3 && Math.abs(q.t) < 36 && v < C.vang && (b.traagT = (b.traagT || 0) + h) > .12 && s.ik.raak?.b !== b) { inmodder(b); return; }
    if (Math.abs(q.s - PLEK.modder) > PLEK.dun + 3) b.traagT = 0; else if (v > 60 && !b.spat) { b.spat = 1; spat(b.x, b.y, 26); fx('plons', .8, .8, 100, b.x); }
    if (b.z < 1 && Math.abs(q.s - PLEK.drempel) < 7 && v > 30 && !b.hopt) { b.hopt = 1; b.vz = 34; fx('staphout', .7, .7, 60, b.x); } else if (Math.abs(q.s - PLEK.drempel) > 14) b.hopt = 0;
    if (!b.gezien && q.s < 370 && v > 78) { b.gezien = 1; zeg('kaat', 'pas', 2.4); }
    // boven staat de kar: verder dan dat gaat een stam niet omhoog
    const c = q.s + 20 * Math.abs(Math.cos(b.a - LA)), top = PLEK.kar - 34; if (c > top) { b.x -= U[0] * (c - top); b.y -= U[1] * (c - top); const w = b.vx * U[0] + b.vy * U[1]; if (w > 0) { b.vx -= w * U[0]; b.vy -= w * U[1]; } } };
  const landing = (b, h) => { if (b.t >= b.d) return; b.t += h; const u = Math.min(1, b.t / b.d), k = 1 - (1 - u) * (1 - u); b.x = b.van[0] + (b.naar[0] - b.van[0]) * k; b.y = b.van[1] + (b.naar[1] - b.van[1]) * k; b.a = b.van[2] + (b.naar[2] - b.van[2]) * k; b.z = b.staat === 'kool' ? Math.abs(Math.sin(u * 9)) * 7 * (1 - u) : 0; b.rol += h * (b.staat === 'kool' ? 16 : 3) * (1 - u * .9);
    if (b.staat !== 'kool') b.zink = u > .55 ? b.staat === 'modder' ? 1 : .5 : 0; if (u < 1) return; s.schud = Math.max(s.schud, 2); fx('klop', .8, .6, 60, b.x);
    if (b.staat === 'greppel') { fx('plat', 1, .75, 60, b.x); wolk(b.x, b.y, 14, { v: 34 }); zeg('kaat', 'berm'); } else if (b.staat === 'modder') { spat(b.x, b.y, 22); fx('plons', .7, .7, 100, b.x); zeg('kaat', 'modder'); } else wolk(b.x, b.y, 14, { v: 34 }); bewaar(); };

  // ---- de kar: je ligt eronder. Vasthouden is remmen, loslaten is vaart
  const bijkar = () => { const q = st(s.ik.x, s.ik.y); return Math.abs(q.s - (s.kar.s - 32)) < 20 && Math.abs(q.t) < 24; };
  const remt = () => !!(toets.e || toets[' '] || toets.enter);
  const begin = () => { const i = s.ik, k = s.kar; s.fase = 'rit'; i.plat = i.vast = 0; i.vx = i.vy = 0; k.steun = false; k.mode = 'rolt'; k.t = 0; k.schok = 4; i.van = [i.x, i.y]; i.in1 = 0; s.praat = []; fx('blub', 1, .8); fx('kraak', .8, .9); bewaar(); };
  const hel = a => C.rit.hel.find(q => a >= q[0])[1];
  const zakvalt = kr => { const k = s.kar, p = punt(k.s + 26, 12 + s.meel * 3); s.meel++; k.wiebel = 0; k.schok = 9; s.zakken.push({ x: punt(k.s + 20).x, y: punt(k.s + 20).y, z: 44, naar: p, t: 0 }); s.teun.hop = .5; klank('gil'); zeg('teun', 'hard', 2); };
  const rit = h => { const k = s.kar, i = s.ik, R1 = C.rit, rem = remt(), was = k.s; k.t += h; if (i.in1 < 1) i.in1 = Math.min(1, i.in1 + h * 4);
    if (k.mode === 'uit') { k.v *= Math.exp(-(k.recht ? 1.8 : 4.2) * h); if (k.v < 2) k.v = 0; } else {
      let a = hel(k.s) - R1.weer * k.v; if (rem) a -= R1.rem; if (Math.abs(k.s - PLEK.modder) < 16) a -= 26; k.v = Math.max(0, k.v + a * h);
      // te hard: de zakken gaan schuiven. Te zacht: Teun merkt het
      k.wiebel = klem(k.wiebel + (k.v > R1.hard ? h * (k.v - R1.hard + 8) / 26 : -h * .9), 0, 1.2); if (k.wiebel >= 1 && s.meel < 3) zakvalt();
      k.traag = k.v < R1.zacht && k.t > 1.6 ? k.traag + h : Math.max(0, k.traag - h * 2); if (k.traag > .75 && k.wek <= 0) { k.wek = 2.6; k.traag = -1.6; s.wek++; s.teun.hop = .4; zeg('teun', 'zacht', 2); straks(1.1, () => { if (s.fase === 'rit') zeg('gloop', 'zacht', 1.6); }); }
      if (k.wek > 0) { const o = k.wek; k.wek -= h; if (k.wek <= 0 && o > 0) zeg('teun', 'weer', 1.5); } }
    k.s -= k.v * h; k.rol -= k.v * h / 13; const langs = q => was > q && k.s <= q;
    const hobbel = kr => { k.schok = 5 + kr * 7; fx('klop', .6 + kr * .5, .8); wolk(punt(k.s).x, punt(k.s).y, 6 + kr * 10 | 0); s.schud = Math.max(s.schud, 1 + kr * 3); if (k.v > R1.hard - 6) k.wiebel += .35 + kr * .4; else if (wil() < .5) zeg('teun', 'hobbel', 1.2); };
    if (langs(PLEK.drempel) || langs(PLEK.drempel - 13)) hobbel(klem(k.v / 110, 0, 1)); if (langs(PLEK.modder)) { hobbel(.3); spat(punt(k.s).x, punt(k.s).y, 20); fx('plons', .7, .8, 200); } if (langs(PLEK.plat - 6)) { fx('kraak', .8, .7); } if (langs(300)) zeg('kaat', 'bocht', 2.2);
    // Gerda zit op het pad. Rustig aan en ze stapt opzij, anders rijdt ze mee
    const g = s.kip; if (g.staat === 'staat' && k.s < g.s + 74) { if (k.v < 46) { g.staat = 'loopt'; klank('tok'); } else if (k.s < g.s + 36) { g.staat = 'vliegt'; g.van = { ...punt(g.s, g.t) }; g.u = 0; fx('kipschrik', 1, 1, 200); klank('tok'); wolk(g.van.x, g.van.y - 8, 14, { k: ['#fff8ec', '#ffffff', '#ead9bd'], v: 46, op: 50, d: 1.1 }); straks(1, () => zeg('kaat', 'kip', 2.4)); } } if (g.staat === 'loopt' && g.t < 60) { g.t += h * 40; g.f += h * 9; } if (g.staat === 'vliegt') g.u = Math.min(1, g.u + h * 1.6);
    // de bocht: wie te hard gaat, gaat rechtdoor
    if (k.mode === 'rolt' && k.s <= PLEK.bocht + 34) { if (k.v > R1.bocht) { k.mode = 'uit'; k.recht = 1; k.v = klem(k.v * 1.5, 165, 185); s.schud = 5; plet(456); } else { k.mode = 'uit'; k.v = 34 * 4.2 + 2; k.v = Math.min(k.v, 34 * 4.2); } }
    if (k.mode === 'uit' && k.v < 8 && !k.op) { k.op = 1; k.v = 0; s.fase = 'eind'; s.eindT = 0; k.steun = true; }
    const p = punt(k.s - 27, 0); i.x = p.x + (i.van[0] - p.x) * (1 - i.in1); i.y = p.y + (i.van[1] - p.y) * (1 - i.in1); i.vx = -U[0] * k.v; i.vy = -U[1] * k.v; i.last = rem && k.v > 4 ? 1 : 0; i.f += h * k.v / 9;
    if (rem && k.v > 14) { if (wil() < h * 30) wolk(i.x, i.y, 1, { v: 20 }); if ((k.piep = (k.piep || 0) - h) < 0) { k.piep = .42; fx('kraak', .35, .8 + k.v / 200, 200); fx('blub', .5, .6, 200); } vlek(i.x, i.y, 4, '#e0509c', .05); } };
  const eind = dt => { const e = s.eindT += dt; if (!s.eindI && e > .5) { s.eindI = 1; s.teun.hop = .4; if (!s.kar.recht) zeg('kaat', s.aantal === 48 ? 'goed' : 'klaar', 3); else if (s.meel) zeg('kaat', 'wit', 2.4); wolk(s.ik.x, s.ik.y, 6); } if (e > C.duur.eind) af(); };
  // de kar boven op het pad is een blok, voor Gloop
  const botsKar = () => { const i = s.ik, k = s.kar; if (s.fase === 'rit' || s.fase === 'eind') return; const q = st(i.x, i.y), r = i.plat ? 7 : 8, a = q.s - (k.s - 20 - r), b = k.s + 31 + r - q.s, c = q.t + 12 + r, d = 12 + r - q.t; i.stoot = 0; if (a <= 0 || b <= 0 || c <= 0 || d <= 0) return; const m = Math.min(a, b, c, d); let ns = q.s, nt = q.t; if (m === a) ns -= a; else if (m === b) ns += b; else nt += m === c ? -c : d; const p = punt(ns, nt); i.x = p.x; i.y = p.y;
    if (i.loopt && !s.teunT) { s.teunT = 6; s.teun.hop = .3; zeg('teun', 'slaap'); } };
  const rand = () => { const i = s.ik; if (s.fase === 'rit' || s.fase === 'eind' || s.fase === 'film') return; const q = st(i.x, i.y); let S0 = klem(q.s, 128, 800), t = klem(q.t, -46, S0 > 700 ? 34 : 46); const p = punt(S0, t); if (Math.abs(p.x - i.x) + Math.abs(p.y - i.y) > .01) { if (t !== q.t) { const v = i.vx * V[0] + i.vy * V[1]; if (v * q.t > 0) { i.vx -= v * V[0]; i.vy -= v * V[1]; } } else { i.vx *= .5; i.vy *= .5; } i.x = p.x; i.y = p.y; } if (i.y < 112) { i.y = 112; i.vy = Math.max(0, i.vy); } if (i.x > 846) i.x = 846; };

  // ---- mensen, Bobbel en de regie
  const loop = (m, x, y, v, dt) => { const a = x - m.x, b = y - m.y, l = H(a, b), q = Math.min(l, v * dt); if (l < 1.5) { m.loopt = false; return true; } m.x += a / l * q; m.y += b / l * q; m.loopt = true; m.f += dt * v / 5; if (Math.abs(a) > Math.abs(b)) { m.r = 'rechts'; m.links = a < 0; } else { m.r = b < 0 ? 'boven' : 'onder'; m.links = false; } return false; };
  const mensen = dt => { const m = s.kaat, i = s.ik, h = s.hond; m.hop = Math.max(0, m.hop - dt); s.teun.hop = Math.max(0, s.teun.hop - dt); if (s.teunT) s.teunT = Math.max(0, s.teunT - dt); s.teun.recht += ((s.kar.wek > 0 ? 1 : 0) - s.teun.recht) * Math.min(1, dt * 9); const p = punt(s.kar.s, 0); s.teun.x = p.x + 6; s.teun.y = p.y;
    // Kaat kijkt naar wat eraan komt
    const wat = s.fase === 'rit' ? p : s.lijf.find(b => b.staat === 'los') || i; if (Math.abs(wat.x - m.x) > Math.abs(wat.y - m.y)) { m.r = 'rechts'; m.links = wat.x < m.x; } else { m.r = wat.y < m.y ? 'boven' : 'onder'; m.links = false; } if (s.fase === 'pan' || s.gesprek?.l === G3().kolen) { m.r = 'onder'; m.links = false; }
    // Bobbel blijft op veilige afstand meelopen
    const dx = i.x + 26 - h.x, dy = i.y + 9 - h.y, l = H(dx, dy); h.loopt = l > 26; if (h.loopt) { const v = Math.min(l, (l > 90 ? 130 : 84) * dt); h.x += dx / l * v; h.y += dy / l * v; h.links = dx < 0; h.f += dt * 9; } };
  const regie = dt => { const los = s.lijf.filter(b => !b.klaar);
    if (!s.gezegd && s.fase === 'vrij') s.gezegd = 1;
    // blijft er een stam ergens hangen, dan geeft Bobbel hem een duw: het pad raakt nooit voorgoed dicht
    for (const b of los) if (b.staat === 'los') { b.stil = H(b.vx, b.vy) < 4 && s.ik.raak?.b !== b ? (b.stil || 0) + dt : 0; if (b.stil > 12) { b.stil = 0; b.w += (wil() - .5) * 2; const p = st(b.x, b.y), z = p.t < 0 ? -1 : 1; b.vx += V[0] * 40 * z - U[0] * 14; b.vy += V[1] * 40 * z - U[1] * 14; klank('woef'); Object.assign(s.hond, { x: b.x - V[0] * 16 * z, y: b.y - V[1] * 16 * z }); } }
    if (s.fase === 'vrij' && !los.length && s.lijf.every(b => b.t >= b.d) && (s.vrijT = (s.vrijT || 0) + dt) > 2) { s.fase = 'kar'; zeg('kaat', 'vrij'); bewaar(); } };

  // ---- een stap van het hele gebied
  const volg = (dt, meteen) => { const c = s.cam, i = s.ik; let x = i.x + klem(i.vx * .45, -40, 40) - 24, y = i.y - 16 + klem(i.vy * .3, -24, 24), sn = 4.2; if (s.fase === 'film') { x = 660; y = 190; } if (s.fase === 'pan' || s.fase === 'pan2') { x = 300; y = 380; sn = 2.4; } if (s.fase === 'rit' || s.fase === 'eind') { const k = punt(s.kar.s - 34 - klem(s.kar.v * .5, 0, 60)); x = k.x; y = k.y; } x = klem(x - 320, 0, WW - 640); y = klem(y - 180, 0, WH - 360); const v = meteen ? 1 : 1 - Math.exp(-dt * sn); c.x += (x - c.x) * v; c.y += (y - c.y) * v; };
  const stap = dt => { if (!s) return; dt = Math.min(dt, .05); s.t += dt; const i = s.ik; if (s.gesprek) { s.gesprek.n += dt * 48; i.loopt = false; i.f += dt * 3; volg(dt); s.z = s.z.filter(z => (z.t += dt) < 2); return; } if (s.fase === 'vrij' || s.fase === 'kar' || s.fase === 'rit') s.tijd += dt;
    if (s.fase === 'film') { const p = punt(752, 6); i.loopt = !loop(i, p.x, p.y, 58, dt); }
    if (s.fase === 'pan' && (s.panT += dt) > 2.1) { s.fase = 'pan2'; gesprek(G3().kolen, () => { s.fase = 'terug'; s.panT = 0; }); } if (s.fase === 'terug' && (s.panT += dt) > 1) { s.fase = 'vrij'; bewaar(); }
    for (const w of s.wacht) w.t -= dt; { const nu = s.wacht.filter(w => w.t <= 0); s.wacht = s.wacht.filter(w => w.t > 0); for (const w of nu) w.f(); }
    const n2 = Math.max(1, Math.ceil(dt * 120)), h = dt / n2; for (let q = 0; q < n2; q++) {
      if (i.plat) i.platT += h; i.bol = Math.max(0, i.bol - h); i.om = Math.max(0, i.om - h); i.heel = Math.max(0, i.heel - h); if (i.omwas && i.om <= 0) { i.qv += 11; fx('blub', .9, 1.2); } i.omwas = i.om > 0;
      if (s.fase === 'rit') rit(h); else gloop(h); if (s.fase === 'eind') { i.vx = i.vy = 0; }
      s.lijf.forEach(b => { rollen(b, h); if (b.mist > 0) b.mist -= h; if (b.vz || b.z > 0 && b.staat === 'los') { b.vz = (b.vz || 0) - 260 * h; b.z = Math.max(0, b.z + b.vz * h); if (!b.z) b.vz = 0; } });
      if (s.fase !== 'rit' && s.fase !== 'eind') { botsIk(h); botsKar(); } onderling(); s.lijf.forEach(b => { if (b.staat === 'los') { b.x += b.vx * h; b.y += b.vy * h; b.a += b.w * h; landen(b, h); } else if (b.klaar) landing(b, h); });
      if (s.fase === 'vrij' || s.fase === 'kar') { i.x += i.vx * h; i.y += i.vy * h; } rand();
      // de veer in zijn lijf
      const rj = s.fase === 'rit', doel = i.om > 0 ? -.78 : rj && remt() ? -.46 : rj ? -.2 : i.plat ? -.36 - i.last * .1 : i.bol > 0 ? .26 : i.raak && i.loopt ? .07 : 0; i.qv += (doel - i.q) * 460 * h - i.qv * 15 * h; i.q = klem(i.q + i.qv * h, -.82, .5); }
    if (!s) return;
    const v = H(i.vx, i.vy); i.f += dt * (s.fase === 'rit' ? 3 : 3 + v / 13); i.druk += ((i.raak && i.loopt ? 1 : 0) - i.druk) * Math.min(1, dt * 10); if (i.loopt && v > 30 && (i.stap -= dt * v) < 0) { i.stap = 26; if (mod(i.x, i.y)) { klank('stap', 'nat'); spat(i.x, i.y, 3); vlek(i.x, i.y, 5, '#573842', .5); } else { klank('stap', 'zacht'); if (v > 80) wolk(i.x, i.y, 1, { v: 8, op: 8 }); } } if (i.loopt !== i.liep) { i.qv += i.loopt ? 1.6 : -2.2; i.liep = i.loopt; } if (i.raak && i.loopt && wil() < dt * 7) wolk(i.x - i.dx * 7, i.y - i.dy * 4, 1, { v: 14 }); if (i.wit && i.loopt && wil() < dt * 5) { wolk(i.x, i.y - 6, 1, { k: ['#fffaf0'], v: 10, d: .8 }); vlek(i.x, i.y, 3, '#fff6e4', .4); }
    // rollen hoor je en zie je: hoe harder, hoe sneller het bonkt
    for (const b of s.lijf) { if (b.staat !== 'los') continue; const w = H(b.vx, b.vy); if (w < 8) continue; b.rit = (b.rit || 0) + w * dt; if (b.rit > (b.L ? 13 : 16)) { b.rit = 0; fx(b.L ? 'staphout' : 'stapsteen', .25 + Math.min(.9, w / 110), .5 + w / 320 + wil() * .08, 45, b.x); if (w > 26) { const c = Math.cos(b.a), z = Math.sin(b.a), k = (wil() * 2 - 1) * b.L; wolk(b.x + c * k, b.y + z * k, 1 + w / 60 | 0, { vx: -b.vx * .12, vy: -b.vy * .12 }); } }
      if (w > 14 && b.L) { const c = Math.cos(b.a), z = Math.sin(b.a); sg.fillStyle = '#6b3f34'; sg.globalAlpha = .028; for (let k = -b.L; k <= b.L; k += 1.4) if (wil() > .35) sg.fillRect(b.x + c * k | 0, b.y + z * k + 3 | 0, 2, 1); sg.globalAlpha = 1; } if (w > 60) s.schud = Math.max(s.schud, .6); }
    if (s.fase === 'rit') { const k = s.kar, w = k.v; k.rit = (k.rit || 0) + w * dt; if (k.rit > 12) { k.rit = 0; fx('staphout', .3 + Math.min(.8, w / 90), .55 + w / 300, 60, punt(k.s).x); if (wil() > .5) fx('kraak', .3, 1.1, 500); const p = punt(k.s + 6); wolk(p.x, p.y, 1 + w / 40 | 0); } if (w > C.rit.hard) s.schud = Math.max(s.schud, .8); }
    for (const z of s.zakken) if (z.t < 1) { z.t = Math.min(1, z.t + dt * 2.1); if (z.t >= 1) { meelwolk(z.naar.x, z.naar.y, .7); straks(.8, () => zeg('kaat', 'zak', 2.2)); } }
    s.kar.schok = Math.max(0, s.kar.schok - dt * 14); s.schud = Math.max(0, s.schud - dt * 11);
    s.stof = s.stof.filter(p => { p.t += dt; if (p.t > p.d) { if (p.meel && wil() > .6) vlek(p.x, p.y, 3, '#fff6e4', .4); return false; } const r = Math.exp(-(p.meel ? 2.6 : 3.4) * dt); p.vx *= r; p.vy *= r; p.vz -= (p.meel ? 30 : 46) * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.z = Math.max(0, p.z + p.vz * dt); return true; }); s.praat = s.praat.filter(p => (p.t -= dt) > 0);
    if (s.kar.wek <= 0 && (s.zT = (s.zT || 0) - dt) < 0) { s.zT = .9; s.z.push({ t: 0 }); } s.z = s.z.filter(z => (z.t += dt) < 2);
    mensen(dt); if (s.fase === 'vrij' || s.fase === 'kar') regie(dt); if (s.fase === 'eind') eind(dt); if (s) volg(dt); };

  // ---- tekenen
  const FONT = `${56 / 3}px J10, monospace`, letters = new Map(), meet = D.mk(4, 4).getContext('2d'), breed = t => { meet.font = FONT; return Math.ceil(meet.measureText(t).width); };
  if (document.fonts) document.fonts.load(FONT).then(() => letters.clear()).catch(() => {});
  const schrijf = (g, t, x, y, kl) => { const k = t + kl; let c = letters.get(k); if (!c) { c = D.mk(breed(t) + 2, 16); const q = c.getContext('2d'); q.font = FONT; q.textBaseline = 'alphabetic'; q.fillStyle = '#fff'; q.fillText(t, 1, 11); const b = q.getImageData(0, 0, c.width, 16), v = D.rgb(kl); for (let i = 0; i < b.data.length; i += 4) { const a = b.data[i + 3] > 127; b.data[i] = v[0]; b.data[i + 1] = v[1]; b.data[i + 2] = v[2]; b.data[i + 3] = a ? 255 : 0; } q.putImageData(b, 0, 0); if (letters.size > 200) letters.clear(); letters.set(k, c); } g.drawImage(c, Math.round(x) - 1, Math.round(y)); };
  const vakje = (g, x, y, w, h, l) => { l.forEach((k, i) => { g.fillStyle = k; g.fillRect(x + i, y + i, w - i * 2, h - i * 2); }); };
  const regels = (t, w) => { const uit = []; let r = ''; for (const q of t.split(' ')) { const n = r ? r + ' ' + q : q; if (r && breed(n) > w) { uit.push(r); r = q; } else r = n; } uit.push(r); return uit; };
  const bezet = [], ballon = (g, W, H2, p, cx, cy) => { const o = p.wie === 'gloop' ? s.ik : s[p.wie], hoog = p.wie === 'gloop' ? 30 : p.wie === 'teun' ? 66 : 42, l = p.l = p.l || (() => { const ver = o.x - cx < -10 || o.x - cx > W + 10 || o.y - cy < 0 || o.y - cy > H2 + 40; if (ver && p.wie !== 'gloop') p.tekst = `${D.TAFELS_EN ? D.NAMEN_EN[p.wie] : p.wie === 'kaat' ? 'Kaat' : 'Teun'}: ` + p.tekst; const b = breed(p.tekst); return regels(p.tekst, b > 150 ? Math.max(120, b / Math.ceil(b / 160) + 18) : 999); })(), b = Math.max(...l.map(breed)) + 14, h = l.length * 12 + 9, ax = o.x - cx, ay = o.y - cy - hoog, buiten = ax < -10 || ax > W + 10 || ay < -20 || ay > H2 + 20, x = Math.round(klem(ax - b / 2, 6, W - b - 6)); let y = Math.round(klem(ay - h, 30, H2 - h - 30));
    // nooit over een andere ballon heen: eerst naar boven, anders eronder
    for (const v of bezet) if (x < v[0] + v[2] + 3 && x + b + 3 > v[0] && y < v[1] + v[3] + 5 && y + h + 5 > v[1]) y = v[1] - h - 7 >= 30 ? v[1] - h - 7 : v[1] + v[3] + 7; bezet.push([x, y, b, h]); 
    g.globalAlpha = Math.min(1, p.t * 6); vakje(g, x, y, b, h, ['#5a3020', '#fbeabf', '#e9ca90', '#f0d8a4']); if (!buiten) { const px = klem(Math.round(ax), x + 8, x + b - 9); for (let i = 0; i < 5; i++) { g.fillStyle = '#5a3020'; g.fillRect(px - 5 + i, y + h - 1 + i, 11 - i * 2, 1); g.fillStyle = '#f0d8a4'; if (i < 4) g.fillRect(px - 4 + i, y + h - 2 + i, 9 - i * 2, 1); } } l.forEach((t, i) => schrijf(g, t, x + Math.round((b - breed(t)) / 2), y + 4 + i * 12, '#4a2412')); g.globalAlpha = 1; };
  const tip = () => { const h = s.hint, i = s.ik, k = s.kar; if (s.gesprek || !['vrij', 'kar', 'rit'].includes(s.fase)) return null; if (s.fase === 'rit') { if (k.mode !== 'rolt') return h.remde ? null : 'rem'; if (remt()) { h.remde = 1; return k.v < 16 && k.t > 1 ? 'los' : null; } return !h.remde || k.v > 60 ? 'rem' : null; } if (s.fase === 'kar') return bijkar() ? 'onder' : null; if (i.plat) return null; if (!h.ving && s.lijf.some(b => b.staat === 'los' && H(b.x - i.x, b.y - i.y) < 190 && -(b.vx * U[0] + b.vy * U[1]) > 16 && st(b.x, b.y).s > st(i.x, i.y).s + 8)) return 'plat'; if (!h.rolt && s.tijd > 1) return 'lopen'; const op = s.lijf[s.lijf.length - 1]; if (!h.ving && op && op.staat === 'slaapt' && H(op.x - i.x, op.y - i.y) < 70 && st(i.x, i.y).s < st(op.x, op.y).s) return 'plat'; return null; };
  const wolkc = (() => { const c = D.mk(260, 110), q = c.getContext('2d'); q.fillStyle = 'rgba(40,60,130,.075)'; [[0, 0, 84, 34], [58, 16, 60, 26], [-56, 18, 60, 24]].forEach(e => { q.beginPath(); q.ellipse(130 + e[0], 48 + e[1], e[2], e[3], 0, 0, 7); q.fill(); }); return c; })();
  // ochtendlicht van linksboven, en iets donkerder in de hoeken
  const sfeer = (() => { const c = D.mk(320, 180), q = c.getContext('2d'); let v = q.createLinearGradient(0, 0, 220, 180); v.addColorStop(0, 'rgba(255,226,150,.2)'); v.addColorStop(.6, 'rgba(255,226,170,0)'); q.fillStyle = v; q.fillRect(0, 0, 320, 180); v = q.createRadialGradient(160, 90, 95, 160, 90, 200); v.addColorStop(0, 'rgba(24,16,60,0)'); v.addColorStop(1, 'rgba(24,16,60,.3)'); q.fillStyle = v; q.fillRect(0, 0, 320, 180); return c; })();
  const lap = D.mk(38, 34), lg = lap.getContext('2d'), poeder = (() => { const c = D.mk(38, 34), l = []; for (let y = 0; y < 34; y++) for (let x = 0; x < 38; x++) l.push([x, y, D.hash(x, y, 91) * .8 + D.noise(x / 4, y / 4, 92) * .5 + (y > 17 && y < 28 && Math.abs(x - 18) < 8 ? .28 : 0)]); let was = -1; return w => { const n = Math.round(w * 24) / 24; if (n === was) return c; was = n; const q = c.getContext('2d'); q.clearRect(0, 0, 38, 34); for (const [x, y, v] of l) if (v < n * 1.15) { q.fillStyle = v < n * .5 ? '#fffaf0' : '#efe0c8'; q.fillRect(x, y, 1, 1); } return c; }; })();
  const tekenIk = (g, cx, cy) => { const i = s.ik, E = D.S.ik, bew = [E.oog, E.loopt], X = Math.round(i.x - cx), Y = Math.round(i.y - cy); E.oog = i.om > 0 || i.plat || s.fase === 'rit' && remt() ? 1 : i.bol > 0 ? 0 : null; E.loopt = i.loopt; let c = D.gloop.nu(i.plat || i.om > 0 || s.fase === 'rit' ? 'onder' : i.r, i.f); [E.oog, E.loopt] = bew;
    if (i.wit > .02) { lg.globalCompositeOperation = 'source-over'; lg.clearRect(0, 0, 38, 34); lg.drawImage(c, 0, 0); lg.globalCompositeOperation = 'source-atop'; lg.drawImage(poeder(i.wit), 0, 0); c = lap; }
    const sy = 1 + i.q, sx = 1 - i.q * (i.q < 0 ? .72 : .6), w = Math.round(38 * sx * (1 - i.druk * .06)), h = Math.max(6, Math.round(34 * sy)), tr = i.last > .4 && !i.om ? Math.round(Math.sin(s.t * 47) * .7) : 0; g.fillStyle = 'rgba(27,42,99,.32)'; const b = 9 * sx | 0; g.fillRect(X - b + 1, Y - 3, b * 2, 4); g.fillRect(X - b - 1, Y - 2, b * 2 + 4, 2); g.save(); g.translate(X + tr + Math.round(i.druk * (i.dx || 0) * 2), 0); if (i.links && !i.plat) g.scale(-1, 1); g.drawImage(c, -(w >> 1), Y + 2 - h, w, h); g.restore();
    // plat houdt hij zijn ogen open: opzij kijkend, en onder druk stijf dichtgeknepen
    if ((i.plat || s.fase === 'rit' && remt()) && i.q < -.15) { const y = Y + 2 - Math.round(h * .5), kn = i.last > .4; for (const e of [-7, 2]) { const x = X + tr + e; if (kn) { g.fillStyle = '#4a1030'; g.fillRect(x, y + (e < 0 ? 0 : 2), 2, 1); g.fillRect(x + 2, y + 1, 2, 1); g.fillRect(x + 4, y + (e < 0 ? 2 : 0), 1, 1); g.fillRect(x + (e < 0 ? 0 : 3), y + (e < 0 ? 2 : 2), 2, 1); g.fillRect(x + (e < 0 ? 0 : 3), y + (e < 0 ? 2 : 0), 1, 1); } else { g.fillStyle = '#fffdf0'; g.fillRect(x, y - 1, 5, 4); g.fillStyle = '#1c2440'; g.fillRect(x + 3, y - 1, 2, 3); g.fillStyle = '#7a1f6e'; g.fillRect(x, y - 2, 5, 1); } } g.fillStyle = '#5a1454'; g.fillRect(X + tr - 1, y + 3, 3, 1); }
    if (i.om > 0) for (let k = 0; k < 3; k++) { const h2 = s.t * 6 + k * 2.1; g.fillStyle = '#ffe07a'; g.fillRect(X + Math.cos(h2) * 13 | 0, Y - 15 + Math.sin(h2) * 4 | 0, 2, 2); } };
  // de bewoners horen bij het dorp: even lenen, tekenen, terugzetten
  const tekenMens = (g, id, cx, cy) => { const m = mens(id), o = s[id], van = {}; for (const k of ['r', 'links', 'f', 'loopt', 'wakker', 'arm']) { van[k] = m[k]; m[k] = o[k]; } const X = Math.round(o.x - cx), hop = Math.round(Math.sin(Math.min(1, o.hop * 3) * Math.PI) * 4), Y = Math.round(o.y - cy) - hop; g.fillStyle = 'rgba(27,42,99,.32)'; { g.fillRect(X - 6, Y + hop - 3, 14, 4); g.fillRect(X - 8, Y + hop - 2, 18, 2); } const c = m.beeld[o.r][Math.floor(o.f) % 4 || 0] || m.beeld[o.r][0], hd = D.hoeden[m.eigen]; g.save(); g.translate(X, 0); if (o.links) g.scale(-1, 1); g.drawImage(c, -12, Y - 32); if (hd) g.drawImage(hd, -12, Y - 38 - (o.loopt && Math.floor(o.f) & 1 ? 1 : 0)); g.restore(); for (const k in van) m[k] = van[k]; };
  // Teun ligt boven op de zakken: zijn eigen poppetje, op zijn kant. Wordt hij wakker, dan komt hij half overeind
  let ligt = null; const slaper = () => { if (ligt) return ligt; const m = mens('teun'), was = m.wakker, t = D.tekent; m.wakker = false; D.tekent = false; const b = m.beeld.onder[0], c = D.mk(34, 24), g = c.getContext('2d'); g.translate(34, 0); g.rotate(Math.PI / 2); g.drawImage(b, 0, 1); m.wakker = was; D.tekent = t; // oogjes dicht
    const q = c.getContext('2d'), d = q.getImageData(0, 0, 34, 24); for (let i = 0; i < d.data.length; i += 4) if (d.data[i + 3] && d.data[i] === 42 && d.data[i + 1] === 33 && d.data[i + 2] === 64) { d.data[i] = 150; d.data[i + 1] = 96; d.data[i + 2] = 84; } q.setTransform(1, 0, 0, 1, 0, 0); q.putImageData(d, 0, 0); return ligt = c; };
  const tekenKar = (g, cx, cy) => { const k = s.kar, helt = k.recht ? .25 : .5, p = punt(k.s, 0), wb = k.wiebel > .25 ? Math.round(Math.sin(s.t * 26) * k.wiebel * 2.4) : 0, sch = k.schok > .5 ? Math.round(Math.sin(s.t * 40) * k.schok * .3) : 0, X = Math.round(p.x - cx), Y = Math.round(p.y - cy), hop = Math.round(Math.sin(Math.min(1, s.teun.hop * 3) * Math.PI) * 5), top = Y - 13 - 62 + sch - Math.round(k.schok * .4); g.fillStyle = 'rgba(27,42,99,.3)'; for (let i = 0; i < 52; i++) g.fillRect(X - 20 + i, Y - Math.round((i - 20) * helt) - 2, 1, 7); g.drawImage(P.kar(k.steun, helt, 3 - s.meel), X - 25, top); g.drawImage(P.wiel(k.rol), X - 15, Y - 28);
    const c = slaper(), r = s.teun.recht, ty = top + 18 - hop + Math.round(s.meel * 3), tx = X - 21 + wb; if (r > .5) { const m = mens('teun'), b = m.beeld.onder[0], hd = D.hoeden[m.eigen]; g.drawImage(b, 0, 0, 24, 21, X - 6 + wb, ty - 7, 24, 21); if (hd) g.drawImage(hd, X - 6 + wb, ty - 13); } else { g.save(); g.translate(tx + 17, ty + 12); g.transform(1, -helt * .8, 0, 1, 0, 0); g.drawImage(c, -17, -12); g.restore(); }
    const kp = s.kip; if (kp.staat === 'vliegt' && kp.u >= 1) g.drawImage(D.SPUL.kip.c, X - 24 + wb, top + 30 - (Math.sin(s.t * 7) > .7 ? 1 : 0)); };
  const tekenLijf = (g, b, cx, cy) => { const X = Math.round(b.x - cx), Y = Math.round(b.y - cy), wr = b.staat === 'slaapt' && b.wrik ? Math.round(Math.sin(s.t * 26) * b.wrik * 3) : 0, c = P.stam(b, b.zink || 0); g.drawImage(c, X - (P.SM >> 1) + wr, Y - (P.SM >> 1) - Math.round(b.z || 0)); };
  // het bordje van Kaat: het getal is met de hand geschreven, en het oude staat er nog
  const bordje = D.duwbord = (() => { const m = {}; const CIJ = { 4: ['x..x', 'x..x', 'x..x', 'xxxx', '...x', '...x', '...x'], 8: ['.xx.', 'x..x', 'x..x', '.xx.', 'x..x', 'x..x', '.xx.'], 2: ['.xx.', 'x..x', '...x', '..x.', '.x..', 'x...', 'xxxx'] }; return n => m[n] ||= doe(34, 36, p => { const zet = (t, x, y, k) => [...String(t)].forEach((c, i) => CIJ[c].forEach((r, j) => [...r].forEach((q, a) => q === 'x' && p.set(x + i * 5 + a, y + j, k)))); p.rect(15, 20, 4, 15, '#7d4c40').rect(15, 20, 1, 15, '#b67e54').rect(2, 2, 30, 20, '#a86f4a').rect(2, 2, 30, 1, '#f3cc92').rect(2, 21, 30, 1, '#6b4038').rect(4, 4, 26, 16, '#f0d8a4').rect(4, 4, 26, 1, '#fff0cc'); if (n === 48) zet(48, 12, 8, '#4a2412'); else { zet(48, 5, 5, '#b89468'); p.rect(4, 8, 11, 1, '#a02c50').rect(4, 9, 11, 1, '#a02c50'); zet(42, 18, 11, '#4a2412'); } }); })();
  const hondje = (g, cx, cy) => { const h = s.hond, X = Math.round(h.x - cx), Y = Math.round(h.y - cy), c = D.hond[h.loopt ? 1 + (Math.floor(h.f) & 1) : 0]; g.fillStyle = 'rgba(27,42,99,.32)'; g.fillRect(X - 7, Y - 2, 15, 3); g.save(); g.translate(X, 0); if (h.links) g.scale(-1, 1); g.drawImage(c, -10, Y - 13); g.restore(); };
  // het gesprek: hetzelfde idee als het venster in het dorp
  const venster = (g, W, H2) => { const q = s.gesprek, [id, t] = q.l[q.i], x = 74, b = W - 148, h = 66, y = H2 - h - 8, ikzelf = id === 'gloop', m = mens(id); vakje(g, x, y, b, h, ['#5a3020', '#fbeabf', '#e9ca90', '#f0d8a4']); const px = ikzelf ? x + b - 61 : x + 7; vakje(g, px, y + 6, 54, 54, ['#1c0d22', '#8a6070', '#7cc0cc']); g.drawImage(D.portret(id, q.l[q.i][3], s.t, q.n < t.length), px + 1, y + 7, 52, 52); const tx = ikzelf ? x + 12 : x + 70; schrijf(g, ikzelf ? 'Gloop' : D.v(m?.naam || id), tx, y + 7, '#a02c50'); regels(t, b - 90).forEach((r, i, l) => { const voor = l.slice(0, i).join(' ').length + (i ? 1 : 0); schrijf(g, r.slice(0, Math.max(0, (q.n | 0) - voor)), tx, y + 22 + i * 13, '#4a2412'); }); if (q.n >= t.length) schrijf(g, D.v('E: verder'), (ikzelf ? x + 12 : x + b - 12 - breed(D.v('E: verder'))), y + h - 16, '#8a5a48'); };
  // hoe de rit gaat: links een open oog (Teun wordt wakker), rechts een zak (die valt eraf), en het balkje ertussen
  const meter = (g, W) => { const k = s.kar, w = 150, x = (W - w) >> 1, y = 12, u = klem(k.v / 96, 0, 1), a = C.rit.zacht / 96, z = C.rit.hard / 96; vakje(g, x - 26, y - 5, w + 52, 22, ['#1c0d22', '#f0b870', '#a86a40', '#4a2826']); for (let i = 0; i < w; i += 3) { const q = i / w; g.fillStyle = q < a ? '#8494ac' : q > z ? '#c8505c' : q > z - .1 ? '#e2a23c' : '#7dbb52'; g.fillRect(x + i, y + 4, 2, 5); } const X = x + Math.round(u * (w - 3)); g.fillStyle = '#1c0d22'; g.fillRect(X - 2, y, 7, 13); g.fillStyle = '#fff8ec'; g.fillRect(X - 1, y + 1, 5, 11);
    // oog
    const wak = k.wek > 0 || k.traag > .1; g.fillStyle = '#fff8ec'; if (wak) { g.fillRect(x - 19, y + 3, 10, 6); g.fillRect(x - 17, y + 2, 6, 8); g.fillStyle = '#2a2140'; g.fillRect(x - 16, y + 4, 4, 4); } else { g.fillRect(x - 19, y + 6, 2, 1); g.fillRect(x - 17, y + 7, 6, 1); g.fillRect(x - 11, y + 6, 2, 1); }
    const zw = Math.round(Math.sin(s.t * 26) * k.wiebel * 2), zx = x + w + 8 + zw; g.fillStyle = '#fbf0d8'; g.fillRect(zx, y + 3, 10, 8); g.fillRect(zx + 2, y + 1, 6, 2); g.fillStyle = '#cdb79a'; g.fillRect(zx + 7, y + 4, 3, 7); g.fillStyle = '#8f5a34'; g.fillRect(zx + 2, y + 3, 6, 1); };
  const teken = (g, W, H2) => { if (!s) return; const was = D.tekent; D.tekent = true; const sch = s.schud, cx = Math.round(klem(s.cam.x + (sch > .4 ? (wil() - .5) * sch * 1.6 : 0), 0, WW - W)), cy = Math.round(klem(s.cam.y + (sch > .4 ? (wil() - .5) * sch * 1.6 : 0), 0, WH - H2)); g.imageSmoothingEnabled = false; g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
    g.drawImage(wereld.grond, cx, cy, W, H2, 0, 0, W, H2); g.drawImage(spoor, cx, cy, W, H2, 0, 0, W, H2);
    const i = s.ik, l = []; for (const b of s.lijf) { if (b.zink) { tekenLijf(g, b, cx, cy); continue; } l.push([b.staat === 'kool' ? b.y + 4 : opEind(b, i.x, i.y).y, () => tekenLijf(g, b, cx, cy)]); }
    for (const q of s.kolen) { const X = q.x - cx, Y = q.y - cy; if (X < -20 || X > W + 20 || Y < -4 || Y > H2 + 20) continue; if (q.plat) { g.drawImage(P.kool(q.v, 1), X - 10, Y - 8); continue; } l.push([q.y, () => g.drawImage(P.kool(q.v, 0), X - 8, Y - 13)]); } l.push([PLEK.bord.y, () => g.drawImage(bordje(s.kolen.some(q => q.plat) ? 42 : 48), PLEK.bord.x - 17 - cx, PLEK.bord.y - 34 - cy)]);
    const rj = s.fase === 'rit' || s.fase === 'eind'; l.push([rj ? punt(s.kar.s).y + 1.5 : i.y + (i.plat || i.om > 0 ? -3 : .5), () => tekenIk(g, cx, cy)], [s.kaat.y, () => tekenMens(g, 'kaat', cx, cy)], [s.hond.y, () => hondje(g, cx, cy)]); { const k = punt(s.kar.s), q = st(i.x, i.y); l.push([rj ? k.y + 1 : q.t > 0 || q.s < s.kar.s - 20 ? Math.min(k.y + 1, i.y - .1 > k.y - 40 ? i.y - .1 : k.y) : Math.max(k.y + 1, i.y + .6), () => tekenKar(g, cx, cy)]); }
    { const q = s.kip, c = D.SPUL.kip.c; if (q.staat !== 'vliegt') { const p = punt(q.s, q.t), h = q.staat === 'loopt' && q.t < 60 ? Math.floor(q.f) & 1 : 0; l.push([p.y, () => { g.fillStyle = 'rgba(27,42,99,.32)'; g.fillRect(p.x - cx - 6 | 0, p.y - cy - 2 | 0, 13, 3); g.drawImage(c, p.x - cx - 6 | 0, p.y - cy - 10 - h | 0); }]); } else if (q.u < 1) { const k = punt(s.kar.s), x = q.van.x + (k.x - 20 - q.van.x) * q.u, y = q.van.y + (k.y - 40 - q.van.y) * q.u - Math.sin(q.u * Math.PI) * 26; l.push([999, () => g.drawImage(c, x - cx - 6 | 0, y - cy - 10 | 0)]); } }
    for (const z of s.zakken) { if (z.t >= 1) { g.drawImage(P.zak(), z.naar.x - cx - 15 | 0, z.naar.y - cy - 13 | 0); continue; } const x = z.x + (z.naar.x - z.x) * z.t, y = z.y + (z.naar.y - z.y) * z.t - z.z * (1 - z.t * z.t) - Math.sin(z.t * Math.PI) * 14; l.push([z.naar.y + 20, () => g.drawImage(P.zak(), 0, 2, 22, 14, x - cx - 11 | 0, y - cy - 7 | 0, 22, 14)]); }
    l.sort((a, b) => a[0] - b[0]); let k = 0;
    for (const d of wereld.dingen) { while (k < l.length && l[k][0] <= d.voet) l[k++][1](); const x = d.x - cx, y = d.y - cy, c = d.c; if (x > W || y > H2 || x + c.width < 0 || y + c.height < 0) continue; if (d.wieg && c.height > 24) { const w = Math.round(Math.sin(s.t * 1.1 + d.x * .05) * .8), h = c.height * .55 | 0; g.drawImage(c, 0, h, c.width, c.height - h, x, y + h, c.width, c.height - h); g.drawImage(c, 0, 0, c.width, h, x + w, y, c.width, h); } else g.drawImage(c, x, y); } while (k < l.length) l[k++][1]();
    for (const p of s.stof) { const u = p.t / p.d, z = Math.max(1, Math.round(p.g * (p.meel ? .6 + u : 1 - u * .5))), X = p.x - cx - z / 2 | 0, Y = p.y - cy - p.z - z / 2 | 0; g.globalAlpha = p.meel ? .85 * (1 - u * u) : .8 * (1 - u); g.fillStyle = p.k; if (z > 3) { g.fillRect(X, Y + 1, z, z - 2); g.fillRect(X + 1, Y, z - 2, z); } else g.fillRect(X, Y, z, z); } g.globalAlpha = 1;
    for (const z of s.z) { const X = s.teun.x - cx - 14 + Math.sin(z.t * 3) * 3 + z.t * 5, Y = s.teun.y - cy - 62 - z.t * 11; g.globalAlpha = Math.min(1, (2 - z.t) * 1.5); schrijf(g, z.t > .7 ? 'Z' : 'z', X + 1, Y + 1, '#1c0d22'); schrijf(g, z.t > .7 ? 'Z' : 'z', X, Y, '#fff6e4'); } g.globalAlpha = 1;
    for (let q = 0; q < 3; q++) { const x = (q * 460 + s.t * 9) % 1300 - 260 - cx, y = [40, 250, 380][q] - cy; if (x < W && x > -260) g.drawImage(wolkc, x | 0, y | 0); } g.drawImage(sfeer, 0, 0, W, H2);
    // wat nog moet, en welke toets
    { const n = s.lijf.filter(b => b.klaar).length, al = s.lijf.length, laatst = s.lijf[al - 1], kant = s.fase === 'vrij' ? al < 2 || s.lijf[0].klaar || laatst.staat === 'los' || st(i.x, i.y).s < 545 ? 'twee' : 'een' : s.fase === 'kar' ? 'kar' : null; if (kant && !s.gesprek) { const t = (al < 2 && kant !== 'kar' ? C.doel.enkel || C.doel.een : C.doel[kant === 'twee' && laatst.klaar ? 'een' : kant]) + (kant === 'kar' || al < 2 ? '' : `  ${n}/${al}`), b = breed(t) + 16; vakje(g, 6, 6, b, 20, ['#1c0d22', '#f0b870', '#a86a40', '#7a4a30']); schrijf(g, t, 14, 10, '#3a1a20'); schrijf(g, t, 14, 9, '#fff0cc'); } }
    if (s.fase === 'rit' && s.kar.mode === 'rolt') meter(g, W);
    // waar je onder de kar kruipt
    if (s.fase === 'kar' && !bijkar()) { const p = punt(s.kar.s - 34, 0), x = p.x - cx | 0, y = p.y - cy - 22 + Math.sin(s.t * 5) * 3 | 0; g.fillStyle = '#4a2c38'; for (let q = 0; q < 9; q++) g.fillRect(x - 9 + q, y - 5 + q, 18 - q * 2, 2); g.fillRect(x - 4, y - 11, 8, 8); g.fillStyle = '#ffd24a'; for (let q = 0; q < 6; q++) g.fillRect(x - 6 + q, y - 4 + q, 12 - q * 2, 1); g.fillRect(x - 2, y - 9, 4, 6); }
    bezet.length = 0; for (const p of s.praat.slice().sort((a, b) => (b.wie === 'gloop') - (a.wie === 'gloop') || (b.wie === 'teun') - (a.wie === 'teun'))) ballon(g, W, H2, p, cx, cy); const tt = tip(); if (tt) { const [a, b] = C.tip[tt], w1 = breed(a) + 6, w = w1 + breed(b) + 16, x = (W - w) >> 1, y = H2 - 26; g.fillStyle = '#1c0d22d9'; g.fillRect(x, y, w, 18); g.fillStyle = '#fff0cc'; g.fillRect(x + 4, y + 3, w1, 12); schrijf(g, a, x + 7, y + 3, '#2a1420'); schrijf(g, b, x + w1 + 9, y + 3, '#fff0cc'); }
    if (s.fase === 'eind' && s.eindT > C.duur.eind - .6) { g.globalAlpha = klem((s.eindT - C.duur.eind + .6) / .55, 0, 1); g.fillStyle = '#0d0814'; g.fillRect(0, 0, W, H2); g.globalAlpha = 1; } if (s.gesprek) venster(g, W, H2); D.tekent = was; };

  return { aan: false, open, stap, teken, dicht, schrijf, breed, slaper, STAMMEN: C.stammen, klaarzetten: () => P.klaarzetten(), muis: (x, y, soort) => { if (!s) return; if (soort === 'neer') { toets.e = 1; druk('e'); } if (soort === 'op') { delete toets.e; laat(); } }, toets: k => { if (k === 'm') klank('stil'); },
    staat: () => s && { fase: s.fase, gesprek: s.gesprek ? s.gesprek.l[s.gesprek.i][1] : null, tijd: s.tijd, omgevallen: s.omver, meel: s.meel, kolen: s.aantal, wakker: s.wek, kip: s.kip.staat, ik: { ...st(s.ik.x, s.ik.y), x: s.ik.x, y: s.ik.y, plat: !!s.ik.plat, om: s.ik.om > 0, wit: s.ik.wit }, kar: { s: s.kar.s, v: s.kar.v, mode: s.kar.mode, wiebel: s.kar.wiebel }, lijf: s.lijf.map(b => ({ nr: b.nr, soort: b.soort, staat: b.staat, ...st(b.x, b.y), a: b.a, v: H(b.vx, b.vy), klaar: !!b.klaar })), praat: s.praat.map(p => p.wie + ': ' + p.tekst), tip: tip() }, hart: () => s };
})();
D.motor.SCHERMEN.includes('duwen') || D.motor.SCHERMEN.push('duwen');
