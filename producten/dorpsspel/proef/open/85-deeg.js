// Deeg mengen en bakken, gewoon in de bakkerij: de kamer met de tegelvloer (gebied 'bol', 28-binnen.js). Dit vervangt de losse grote beelden D.w3schudden en D.w3ovenruit (46-w3-werk.js).
// Zelfde aanpak als de smidse (46-w1-smidse-werk.js): het gewone beeld, de gewone poppetjes, de camera iets dichterbij (D.inzoom).
// Zelfde spel als eerst: spatie vasthouden, Gloop bolt op, op tijd loslaten. Te lang is een meelwolk. Uitslag: { goed: 1 of 2, wolk }.
// Twee manieren om te beginnen:
//   D.werk.start('bol', 'beslag', { klaar(u) })          je bent al binnen. Net zo: 'oven'
//   D.w3schudden.open({ klaar(u) })                      vanaf buiten: hij gaat eerst naar binnen, en Bol gaat mee
(() => {
  const M = D.motor, { S, ik, wie } = M, KAMER = 'bol', x0 = D.W - 430 >> 1, y0 = (D.H - 246 >> 1) + 52, klem = (v, a, b) => Math.max(a, Math.min(b, v)), glad = u => u * u * (3 - 2 * u), R = D.hash, K = D.kleur, mix = D.mix;
  const fx = (n, volume = 1, meer = {}) => { try { window.Geluid?.speel?.(n, { volume, ...meer }); } catch (e) { /* zonder geluid kan het ook */ } };
  const VOET = [x0 + 60, y0 + 130], BOL = [x0 + 104, y0 + 126], KOM = [x0 + 33, y0 + 68], POT = [x0 + 210, y0 - 14], BAK = [x0 + 84, y0 + 148];
  // wat hij opslokt, op volgorde: [wat, waarvandaan, wanneer]
  const HAPJES = [['ei', [x0 + 50, y0 + 88], .35], ['ei', [x0 + 57, y0 + 88], .75], ['honing', POT, 1.2], ['meel', BAK, 1.65]], VLUCHT = .42, BEGIN = 2.35;
  let s = null, o = null, laatst = null;
  const nu = () => { const n = D.werk?.nu(); return n && n.plek === KAMER && (n.naam === 'beslag' || n.naam === 'oven') ? n : null; }, aan = () => !!(s || o) && !!nu() && S.kamer === KAMER && S.fase === 'spel';
  const mag = () => aan() && !D.praatNu() && !S.zwart && document.getElementById('boek').hidden, k3 = () => S.w3k ||= {};
  const nieuw = () => ({ t: 0, p: 0, houd: false, meng: 0, klots: 0, vklots: 0, golf: 0, vgolf: 0, wolk: 0, keer: 0, over: 0, bots: 0, stof: [], einde: 0, tik: 0, in: 0, wit: S.wit ? 1 : 0 });

  // ---- de kamer. Hij stond al getekend in 28-binnen.js, maar het spel kon er nog niet in
  const uur = () => (D.S.tijd / 60 % 24 + 24) % 24, stand = () => uur() >= 6.5 && uur() < 18.5 ? 'dag' : 'avond', b = () => { const g = D.gebied.bol; g.grond; return g; };
  let kamer = null; const maakKamer = () => { const G = b(), lijst = [...G.dingen], kom = D.mk(11, 5), plaat = D.mk(36, 14), doe = (c, x, y, b2, h, k) => { const g = c.getContext('2d'); g.fillStyle = k; g.fillRect(x, y, b2, h); };
    // in de getekende kom zit al iets. Leeg is hij donker, en vol is het jouw deeg
    const vul = vol => { const [l, d] = vol ? ['#ffe08a', '#ecc060'] : ['#5f8ea0', '#3a5c70']; doe(kom, 1, 0, 9, 1, d); doe(kom, 0, 1, 11, 2, l); doe(kom, 2, 3, 7, 1, l); if (vol) doe(kom, 2, 1, 4, 1, '#fff6cf'); }; let was = null;
    const tafel = lijst.findIndex(d => d.x === x0 + 24 && d.y === y0 + 62) + 1; lijst.splice(tafel, 0, { get c() { const n = k3().beslag ? 1 : 0; if (n !== was) vul(was = n); return kom; }, x: x0 + 28, y: y0 + 67, voet: y0 + 106 }, { c: plaat, x: x0 + 36, y: y0 + 72, voet: y0 + 106, get weg() { return !k3().plaat; } });
    doe(plaat, 0, 0, 36, 14, '#241a34'); doe(plaat, 1, 1, 34, 11, '#5c5e76'); doe(plaat, 1, 1, 34, 1, '#a0a4bc'); for (const [x, y] of [[7, 4], [18, 4], [29, 4], [7, 9], [18, 9], [29, 9]]) koek((a, c, d, e, k) => doe(plaat, a, c, d, e, typeof k === 'string' ? k : `rgb(${k.map(q => q | 0)})`), x, y, 1);
    kamer = { id: KAMER, naam: G.naam, W: D.W, H: D.H, x0, y0, binnen: true, donker: 0, ogen: [], stof: [x0, y0, 430, 190], deur: { x: G.deuren[0].x, y: G.deuren[0].y }, grond: G.grond, schoon: G.grond, bots: G.bots, vast: G.vast, pad: G.pad, get dingen() { const s2 = stand(); for (const d of G.wissel) if (d.beeld) d.c = d.beeld[s2]; return lijst; }, get licht() { return stand() === 'dag' ? [218, 206, 192] : [132, 110, 140]; }, get lampen() { return G.licht3[stand()]; }, get straal() { return G.straal[stand()]; }, get gloed() { return G.glas[stand()]; } }; return kamer; };
  if (!D.kamers[KAMER]) { Object.defineProperty(D.kamers, KAMER, { get: () => kamer || maakKamer(), enumerable: false, configurable: true }); M.BUITEN[KAMER] = [584, 390]; }

  // ---- spelen
  const druk = neer => { if (!s) return; if (s.in < BEGIN || s.einde || s.bots > 0) { s.houd = false; return; }
    if (neer && !s.houd) { s.houd = true; s.keer++; fx('zucht', .5, { toon: 1.3 }); }
    else if (!neer && s.houd) { s.houd = false; const v = s.p; if (v > .12) { s.vgolf += (s.keer & 1 ? 1 : -1) * (6 + v * 22); s.vklots += v * 10; s.meng = Math.min(1, s.meng + (v > .55 ? .055 : .018)); fx('slok', .5 + v * .5, { toon: .7 + v * .25 }); } } };
  const poef = () => { s.houd = false; s.bots = 1.5; s.wolk++; S.wit = 1; s.meng = Math.max(0, s.meng - .04); s.vgolf += 26; fx('plop', .9); fx('plat', .9, { toon: .7 }); M.klank.gil?.();
    for (let i = 0; i < 46; i++) { const a = R(i, s.wolk, 21) * 6.283, v = 14 + R(i, s.wolk, 22) * 62; s.stof.push({ x: VOET[0], y: VOET[1] - 18, vx: Math.cos(a) * v, vy: Math.sin(a) * v * .6 - 12, r: 2 + R(i, s.wolk, 23) * 4, t: 0, d: 1 + R(i, s.wolk, 24) * 1.2 }); } };
  const stap = dt => { s.t += dt;
    if (s.in < BEGIN) { const was = s.in; s.in += dt; for (const [, , t] of HAPJES) if (was < t + VLUCHT && s.in >= t + VLUCHT) { fx('slok', .8, { toon: .8 + t * .15 }); s.vklots += 14; s.vgolf += t > 1 ? 12 : -9; s.hap = .22; } }
    s.hap = Math.max(0, (s.hap || 0) - dt);
    if (s.houd) { s.p = Math.min(1, s.p + dt / 1.15); if (s.p > .3) s.meng = Math.min(1, s.meng + dt * .085); if ((s.tik -= dt) <= 0) { s.tik = .24; s.vklots += 3; s.vgolf += (s.t * 4 | 0) & 1 ? 5 : -5; } if (s.p >= 1) { if (!s.over) fx('blub', .7, { toon: 1.6 }); s.over += dt; if (s.over > 1.05) poef(); } } else { s.p = Math.max(0, s.p - dt * 3.4); s.over = 0; }
    s.vgolf += (-s.golf * 46 - s.vgolf * 2.1) * dt; s.golf = klem(s.golf + s.vgolf * dt, -15, 15); s.vklots += (-s.klots * 90 - s.vklots * 4) * dt; s.klots += s.vklots * dt;
    s.bots = Math.max(0, s.bots - dt); s.stof = s.stof.filter(q => { q.t += dt; q.x += q.vx * dt; q.y += q.vy * dt; q.vx *= 1 - 2.4 * dt; q.vy = q.vy * (1 - 2.4 * dt) + 5 * dt; return q.t < q.d; }); if (s.wolk) s.wit = Math.min(1, s.wit + dt * 3);
    if (s.meng >= 1 && !s.einde && !s.houd && s.p < .05 && s.bots <= 0) s.einde = .001;
    if (s.einde) { const was = s.einde; s.einde += dt; if (was < .7 && s.einde >= .7) { fx('spuug', 1); M.klank.spuug?.(); } if (was < 1.1 && s.einde >= 1.1) k3().beslag = 1; if (was < 1.5 && s.einde >= 1.5) { M.klank.meng?.(true); if (wie.bol.kamer === KAMER) M.hartje(wie.bol); } if (s.einde > 2.6) D.werk.af({ goed: s.wolk ? 1 : 2, wolk: s.wolk }); } };
  // iedereen op zijn plek zolang er gewerkt wordt
  const tip = () => s.in < BEGIN || s.einde ? null : ['Spatie', s.bots > 0 ? 'te lang, laat eerder los' : s.p > .82 ? 'loslaten' : s.houd ? 'vasthouden tot hij bol staat' : s.keer ? 'nog eens: vasthouden en loslaten' : 'vasthouden, en loslaten als hij bol staat'];
  const zetneer = () => { const m = wie.bol; Object.assign(ik, { x: VOET[0] + (s.over > .1 ? Math.round(Math.sin(s.t * 58) * (s.over > .6 ? 1.4 : .8)) : 0), y: VOET[1], r: 'onder', links: false, loopt: false, weg: false }); D.inzoom = { x: x0 + 146, y: y0 + 66, w: 320 }; D.werktip = D.praatNu() || S.zwart ? null : tip();
    if (m.kamer === KAMER && !m.binnen) Object.assign(m, { x: BOL[0], y: BOL[1], r: s.in < 1.6 || s.einde ? 'rechts' : 'onder', links: s.in < 1.6 || !!s.einde, loopt: false, route: null }); };
  const opruimen = () => { if (!s && !o) return; if (o) { const d = ding(); if (d) d.vervang = null; ik.oog = null; } s = o = null; laatst = null; D.inzoom = D.werktip = null; };

  // ---- tekenen. Dit is de Gloop uit het dorp (D.gloop, 30-wezens.js): zelfde vorm, kleuren, ogen en rand. Alleen de maat loopt mee met p.
  // Het deeg is geen vak: net als het water op het erf van Kaat (46-w2-werk.js) krijgen zijn eigen pixels onder een golvende lijn een andere kleur, zodat vorm, licht en rand blijven.
  // [halve breedte, hoogte] in rust en vol, en hoe je de inhoud ziet: 'deeg' of 'los' (alleen de stukjes, in zijn roze slijm)
  const VORM = { a: { rust: [9, 16], vol: [12.5, 21], hoe: 'deeg' }, b: { rust: [12, 19], vol: [15.5, 25], hoe: 'deeg' }, c: { rust: [9, 16], vol: [12.5, 21], hoe: 'los' } }; let vorm = 'a';
  const T = ['#7a1f6e', '#ad2f86', '#e0509c', '#ff80b4', '#ffbcd0'].map(K), TW = ['#9c6a86', '#cfa6b0', '#ecd8d2', '#fdf6ee', '#ffffff'].map(K), DEEG0 = ['#a8683c', '#dca05c', '#f6cf84', '#ffe8ac', '#fff6d4'].map(K), DEEG1 = ['#8e5424', '#c88434', '#efb850', '#ffdc7c', '#fff4b8'].map(K), CB = 26, BOT = 37;
  const maakGloop = (q, f, vm = vorm) => { const V = VORM[vm], sn = Math.sin(f / 6 * Math.PI * 2), pp = klem(q.p, -.15, 1.1), bw = V.rust[0] + (V.vol[0] - V.rust[0]) * pp + sn * (1 - pp), hh = V.rust[1] + (V.vol[1] - V.rust[1]) * pp - sn * 1.8 * (1 - pp), p = new D.Doek(52, 40), wit = q.wit || 0, m = q.meng, t = q.t, vol = q.vol, rij = [];
    const lijn = vol > 0 ? BOT - 1 - (hh * .56 - 1) * vol : 99, golf = x => lijn + (x / bw) ** 4 * (2 + pp * 2) - q.klots * .25 + (x / bw) * q.golf * .16 + Math.sin(x * .6 + t * 4) * .7;
    for (let y = 0; y <= hh; y++) { const u = y / hh, w = Math.round((u < .55 ? Math.sqrt(1 - (1 - u / .55) ** 2) * bw * .88 : bw * (.88 + (u - .55) * .3)) + Math.sin(u * Math.PI) * pp * 2.2 - (u > .8 ? (u - .8) * 9 * pp : 0)), Y = Math.round(BOT - hh + y); rij[Y] = w;
      for (let x = -w; x <= w; x++) { const li = .82 - u * .55 - x / bw * .38; let k = li > .92 ? 4 : li > .66 ? 3 : li > .38 ? 2 : li > .14 ? 1 : 0; if (u > .93) k = Math.max(0, k - 1); let c = T[k]; if (wit) c = mix(c, TW[k], wit * (R(x >> 1, Y >> 1, 4) > .35 || u < .5 ? .8 : .3));
        const l = golf(x), rand = w - Math.abs(x); if (Y >= l && rand > 0 && Y < BOT - 1.2 - (x / w) ** 4 * 4) { if (V.hoe === 'deeg') { const d = mix(DEEG0[Math.min(4, k + 1)], DEEG1[Math.min(4, k + 1)], m); c = Y < l + 1 ? mix(d, [255, 255, 240], .7) : mix(c, d, rand === 1 ? .4 : .86); } else c = mix(c, DEEG1[Math.min(4, k + 1)], (Y < l + 1 ? .3 : .12) + m * .7); }
        p.set(CB + x, Y, c); } }
    const n = Math.round(bw * 2 / 4.5); for (let i = 0; i < n; i++) p.rect(CB + Math.round(-bw + 1 + i * (bw * 2 - 3) / (n - 1)), BOT, 2 + (i & 1), 1 + ((f + i * 2) % 6 < 2 ? 1 : 0), wit ? mix(T[1], TW[1], wit * .5) : T[1]);
    // de stukjes drijven rond, blijven binnen zijn lijf en lossen op
    const rest = vol ? 1 - klem(m * 1.2, 0, 1) : 0, zet = (x, y, k, a = 1) => { x = Math.round(x); y = Math.round(y); if (Math.abs(x) < (rij[y] || 0) - 0 && y > golf(x) + .5 && y < BOT - 1.2 - (x / (rij[y] || 1)) ** 4 * 4) p.set(CB + x, y, a < 1 ? mix(p.get(CB + x, y), K(k), a) : k); };
    if (rest > 0) { const r0 = bw * .62, mid = (lijn + BOT) / 2 + .5, half = (BOT - lijn) / 2 - 1.5, los = (aantal, k, f2) => { for (let i = 0; i < aantal; i++) { const a = q.draai * (i & 1 ? .8 : 1) + i * 6.283 / aantal + k; f2(Math.cos(a) * r0 * (.75 + R(i, k, 5) * .35) + q.golf * .15, mid + Math.sin(a) * half * .75, i); } };
      if (q.n > 3) los(5, 7, (x, y) => { zet(x, y, '#fffdf4'); if (rest > .3) zet(x + 1, y, '#fffdf4'); if (rest > .6) { zet(x, y + 1, '#d9bf98'); zet(x + 1, y + 1, '#d9bf98'); } });
      if (q.n > 2) los(2, 2, (x, y, i) => { const w = 1 + Math.round(rest * 3); for (let j = 0; j < w; j++) zet(x + j, y + (j + i + (t * 3 | 0) & 1), '#b8600c'); });
      los(Math.min(2, q.n), 4, (x, y) => { const d = rest > .55 ? 2 : rest > .2 ? 1 : 0, dd = vm === 'b' ? d : Math.min(d, 1); for (let j = -dd; j <= dd; j++) for (let i = -dd; i <= dd; i++) if (Math.abs(i) + Math.abs(j) < dd * 2 || dd === 0) zet(x + i, y + j, j === dd || i === dd ? '#d8680c' : '#ff9410'); if (dd) zet(x, y, '#ff9e18'); if (dd) zet(x - 1, y, '#fff0a0'); if (dd === 1) { zet(x + 1, y, '#d8680c'); zet(x, y + 1, '#d8680c'); zet(x, y - 1, '#ff9e18'); } }); }
    // ogen en mond precies zoals in het dorp
    const top = Math.round(BOT - hh), cx = CB, oog = q.oog; p.rect(cx - 5, top + 2, 3, 1, '#fff0f4').rect(cx - 6, top + 3, 1, 2, '#fff0f4'); const tt = wit ? TW : T;
    const kijker = (x, d) => { if (oog === 1) { p.rect(x, top + 5, 5, 4, tt[2]).rect(x, top + 8, 5, 1, T[0]); return; } p.rect(x, top + 5, 5, 5, '#fffdf0').rect(x + 1, top + 4, 3, 7, '#fffdf0').rect(x + 1 + d, top + 6, 3, 3, '#1c2440').set(x + 1 + d, top + 6, '#ffffff'); if (oog === 5) p.rect(x, top + 9, 5, 2, tt[2]).rect(x + 1, top + 9, 3, 1, tt[1]); if (oog === 6) { const b = x < cx ? 0 : 1; p.rect(x, top + 4, 5, 1, tt[2]).rect(x + b * 3, top + 5, 2, 1, tt[2]); if (b) p.rect(x, top + 2, 2, 1, T[0]).rect(x + 2, top + 3, 2, 1, T[0]); else p.rect(x + 3, top + 2, 2, 1, T[0]).rect(x + 1, top + 3, 2, 1, T[0]); } };
    const wijd = Math.round(pp > .5 ? 1 : 0); kijker(cx - 6 - wijd, 1); kijker(cx + 1 + wijd, 0);
    if (q.open) p.rect(cx - 2, top + 11, 4, 4, '#5a1454').rect(cx - 1, top + 12, 2, 2, '#2c0a2c'); else if (oog === 5) p.rect(cx - 3, top + 11, 1, 1, '#5a1454').rect(cx + 2, top + 11, 1, 1, '#5a1454').rect(cx - 3, top + 12, 6, 1, '#5a1454').rect(cx - 2, top + 13, 4, 1, '#5a1454'); else if (pp > .3) p.rect(cx - 1, top + 12, 2, 1, '#5a1454').rect(cx - 7 - wijd, top + 11, 2, 1, '#ffbcd0').rect(cx + 5 + wijd, top + 11, 2, 1, '#ffbcd0'); else p.rect(cx - 2, top + 12, 4, 1, '#5a1454').set(cx - 1, top + 13, '#ffffff');
    const c = p.rand(.3).klaar(); c.b = bw; c.mond = top + 12 - BOT; return c; };
  let g = null, CX = 0, CY = 0; const v = (kl, x, y, b, h) => { g.fillStyle = kl; g.fillRect(Math.round(x - CX), Math.round(y - CY), b, h); }, rgb = (a, b, u) => `rgb(${mix(a, b, u).map(q => q | 0)})`;
  const klont = (x, y, r) => { v('#cdb48c', x - r, y - r + 1, r * 2 + 1, r * 2); v('#fffaf0', x - r, y - r, r * 2 + 1, r * 2); };
  const honing = (x, y, n, f) => { for (let q = 0; q < n; q++) v(q & 2 ? '#e8981c' : '#b8680c', x - (n >> 1) + q, y + Math.round(Math.sin(q * .9 + f)), 1, 2); };
  // de riem: een strook leer met stiksel. Hij loopt vol met deeg
  const riem = (X, Y) => { const B = 50; v('#2a0f22', X - B / 2 - 3, Y - 1, B + 6, 11); v('#2a0f22', X - B / 2 - 4, Y, B + 8, 9); v('#8f4658', X - B / 2 - 3, Y, B + 6, 9); v('#b9647a', X - B / 2 - 2, Y, B + 4, 1); v('#6b2f44', X - B / 2 - 3, Y + 8, B + 6, 1); for (let x = 0; x < B + 4; x += 4) { v('#f3cf9a', X - B / 2 - 2 + x, Y + 1, 2, 1); v('#f3cf9a', X - B / 2 - 2 + x, Y + 7, 2, 1); } v('#2a0f22', X - B / 2, Y + 3, B, 3);
    const n = Math.round(B * s.meng); if (n) { v('#e0a040', X - B / 2, Y + 3, n, 3); v('#ffe08a', X - B / 2, Y + 3, n, 1); if (n > 3) v('#fff6cf', X - B / 2 + n - 1, Y + 3, 1, 3); } if (s.meng >= 1 && (s.t * 5 | 0) & 1) v('#fff6cf', X - B / 2, Y + 3, B, 1); };
  // Gloop zelf tekent het spel, op zijn gewone plek tussen de anderen. Zo krijgt hij hetzelfde licht en dezelfde schaduw als altijd
  const beeld = () => { const zak = s.einde > .35 && s.einde < 1.4 ? .12 : 0, leeg = klem((s.einde - .7) / .8, 0, 1), n = s.in < BEGIN ? HAPJES.filter(q => s.in >= q[2] + VLUCHT).length : 4;
    const open = s.hap > 0 || s.in < BEGIN && HAPJES.some(q => s.in > q[2] + .1 && s.in < q[2] + VLUCHT) || s.bots > .6 || s.einde > .55 && s.einde < 1.45, oog = s.einde > 1.45 ? 5 : s.bots > 0 ? 6 : s.over > 0 || !s.houd && s.t % 3.7 < .13 ? 1 : 0;
    return laatst = maakGloop({ p: s.p + s.klots * .015 - zak, meng: s.meng, t: s.t, vol: n / 4 * (1 - leeg), n, klots: s.klots, golf: s.golf, draai: s.draai, wit: s.wit, oog, open }, s.t * 5 % 6); };
  { const oud = D.gloop.nu; D.gloop.nu = (r, f) => s && aan() ? beeld() : oud(r, f); }
  const teken = (gg, cx, cy) => { if (!s) return; g = gg; CX = cx; CY = cy; const X = VOET[0], Y = VOET[1], my = Y - 1 + (laatst?.mond ?? -6);
    // de hapjes vliegen naar zijn mond
    if (s.in < BEGIN) for (const [wat, [hx, hy], t] of HAPJES) { const u = (s.in - t) / VLUCHT; if (u >= 1 || u < 0 && wat !== 'ei') continue; const q = glad(klem(u, 0, 1)), x = hx + (X - hx) * q, y = hy + (my - hy) * q - Math.sin(q * Math.PI) * 16; if (wat === 'ei') { v('#7a4a3c', x - 2, y - 3, 5, 6); v('#fff4e0', x - 1, y - 3, 3, 6); v('#fff4e0', x - 2, y - 1, 5, 3); v('#e4c4a4', x - 1, y + 2, 3, 1); } else if (wat === 'honing') { honing(x, y, 8, s.t * 9); v('#ffd34e', x - 1, y - 1, 3, 3); } else { klont(x, y, 3); klont(x - 4, y + 2, 1); klont(x + 4, y - 2, 1); } }
    // aan het eind in een boog de kom in
    if (s.einde > .7 && s.einde < 1.55) { const u0 = klem((s.einde - 1.2) / .35, 0, 1), u1 = klem((s.einde - .7) / .35, 0, 1), punt = q => [X + (KOM[0] - X) * q, my + (KOM[1] - my) * q - Math.sin(q * Math.PI) * 14]; for (const [kl, d] of [['#a86a2c', 2], ['#f0c870', 1]]) for (let q = u0; q <= u1; q += .02) { const [x, y] = punt(q); v(kl, x - d, y - d, d * 2 + 1, d * 2 + 1); } for (let q = u0; q <= u1; q += .02) { const [x, y] = punt(q); v('#fff0b8', x - 1, y - 1, 1, 1); } }
    for (const q of s.stof) { const u = q.t / q.d, r = Math.round(q.r * (.7 + u * 1.2)); g.globalAlpha = klem((1 - u) * 1.5, 0, 1) * .9; v('#e4d4c0', q.x - r, q.y - r + 2, r * 2, r * 2 - 2); v('#fffaf0', q.x - r, q.y - r + 1, r * 2, r * 2 - 3); v('#fffaf0', q.x - r + 1, q.y - r, r * 2 - 2, r * 2 - 1); } g.globalAlpha = 1;
    if (s.in >= BEGIN - .3 && s.einde < 1.9) riem(VOET[0], VOET[1] - 84); };

  // ================= DE OVEN =================
  // Je kijkt door het ruitje van de oven in de kamer zelf. Zelfde spel als eerst: eruit halen als hij goudbruin is. Uitslag: { goed, bleek, zwart }
  const OVEN = [x0 + 49, y0 - 9], WACHT = [x0 + 49, y0 + 47], BOLO = [x0 + 90, y0 + 46], TEMPO = { 1: .115, 2: .15, 3: .15 }, GOUD = [.82, 1.24];
  const KOEK = [[0, '#f8ebc8'], [.55, '#f0d090'], [.85, '#eaa83c'], [1.1, '#d88a2c'], [1.4, '#84461f'], [1.75, '#40242a'], [2.2, '#241820']], koekkleur = q => { let i = 1; while (i < KOEK.length - 1 && KOEK[i][0] < q) i++; const [a, p] = KOEK[i - 1], [b, z] = KOEK[i]; return mix(K(p), K(z), klem((q - a) / (b - a), 0, 1)); };
  const koek = (zet, x, y, q) => { const k = koekkleur(q); zet(x - 2, y - 2, 5, 1, mix(k, [255, 250, 220], .45)); zet(x - 3, y - 1, 7, 2, k); zet(x - 3, y - 1, 2, 1, mix(k, [255, 250, 220], .3)); zet(x - 2, y + 1, 5, 1, mix(k, [70, 24, 30], .4)); if (q > .5) zet(x + 1, y - 1, 1, 1, mix(k, [70, 24, 30], .35)); };
  const ding = () => D.gebied.bol.dingen.find(d => d.x === x0 + 11 && d.y === y0 - 56); let doek = null;
  // de oven zoals hij in de kamer staat. In de mond liggen geen broden maar jouw plaat, zodat je de koeken ziet kleuren
  const ovenbeeld = () => { const d = ding(); if (!d) return; doek ||= D.mk(76, 76); const c = doek.getContext('2d'), zet = (x, y, b, h, k) => { c.fillStyle = typeof k === 'string' ? k : `rgb(${k.map(q => q | 0)})`; c.fillRect(Math.round(x), Math.round(y), b, h); }, t = o.t, in1 = (x, y) => x > 22 && x < 54 && (y > 42 || Math.hypot((x - 38) / 15.5, (y - 43) / 10) < 1); c.clearRect(0, 0, 76, 76); c.drawImage(d.c, 0, 0);
    for (let y = 33; y < 56; y++) for (let x = 23; x < 54; x++) if (in1(x, y)) zet(x, y, 1, 1, y > 45 ? '#7a2e24' : '#2a1626');
    for (const [kl, h0] of [['#c8432f', 11], ['#f0823c', 8], ['#ffc04c', 5], ['#fff0a8', 2]]) for (let x = 24; x < 53; x++) { const h = h0 * (.4 + .5 * Math.abs(Math.sin(x * .55 + t * 4)) + .25 * Math.sin(t * 8 + x * 1.3)); for (let j = 0; j < h; j++) if (in1(x, 45 - j)) zet(x, 45 - j, 1, 1, kl); }
    if (!o.open) { zet(24, 45, 29, 10, '#3e3c54'); zet(24, 45, 29, 1, '#8a8ca4'); zet(23, 54, 31, 1, '#a0a4bc'); for (const [x, y] of [[29, 48], [38, 48], [47, 48], [29, 52], [38, 52], [47, 52]]) koek(zet, x, y, o.v); } d.vervang = doek; };
  const pak = () => { if (!o || o.open || o.t < .7) return; o.open = .001; o.uit = o.v < GOUD[0] ? 'bleek' : o.v > GOUD[1] ? 'zwart' : 'goud'; fx('vensteropen', .8, { toon: .8 }); M.klank.deurdoor?.(); };
  const ovenstap = dt => { o.t += dt; if ((o.tik -= dt) <= 0) { o.tik = 1; fx('kies', .25, { toon: .6 }); } o.rook = o.rook.filter(q => (q.t += dt) < 1.8);
    if (!o.open) { const mis = o.bleek + o.zwart, inzone = o.v > GOUD[0] && o.v < GOUD[1]; o.v += dt * (TEMPO[o.ronde] || .15) * (o.v > .8 && o.v < 1.24 ? .72 : 1) * (mis > 1 && inzone ? .5 : 1); if (o.v > 2.05) { o.open = .001; o.uit = 'zwart'; } }
    const rookt = o.v > 1.2 ? Math.min(1, (o.v - 1.2) * 1.6) : 0; if (rookt && R(o.t * 60 | 0, 1, 3) < rookt * .3) o.rook.push({ x: (o.open ? WACHT[0] : OVEN[0]) + (R(o.t * 60 | 0, 2, 3) - .5) * 22, y: o.open ? WACHT[1] - 24 : OVEN[1] - 16, t: 0, r: 2 + R(o.t * 60 | 0, 4, 3) * 3 });
    if (o.open) { const was = o.open; o.open += dt; if (was < .55 && o.open >= .55) { if (o.uit === 'goud') { M.klank.pak(); if (wie.bol.kamer === KAMER) M.hartje(wie.bol); } else M.klank.fout(); if (wie.bol.kamer === KAMER) M.roep(wie.bol, { bleek: 'Nog bleek. Terug ermee.', goud: 'Goudbruin.', zwart: o.v < 1.62 ? 'Te donker. Er is nog deeg.' : 'Zwart. Er is nog deeg.' }[o.uit], 1.7); }
      if (o.open > (o.uit === 'goud' ? 2.3 : 2)) { if (o.uit === 'goud') { if (S.deegterug) Object.assign(k3(), { plaat: 1, beslag: 0 }); return D.werk.af({ goed: o.bleek + o.zwart ? 1 : 2, bleek: o.bleek, zwart: o.zwart }); } o[o.uit]++; if (o.uit === 'zwart') { o.v = 0; o.rook = []; } o.open = 0; o.uit = ''; o.t = 0; } } };
  const ovenzet = () => { const m = wie.bol, inzone = !o.open && o.v > GOUD[0]; Object.assign(ik, { x: WACHT[0], y: WACHT[1], r: o.open ? 'onder' : 'boven', links: false, loopt: false }); ik.oog = o.open > .5 ? o.uit === 'goud' ? 5 : 6 : null; D.inzoom = { x: x0 + 146, y: y0 + 28, w: 320 }; D.werktip = o.open || o.t < .7 || S.zwart ? null : ['E', 'eruit halen'];
    if (m.kamer === KAMER && !m.binnen) { Object.assign(m, { x: BOLO[0], y: BOLO[1], r: o.open || inzone && o.ronde === 1 ? 'rechts' : 'boven', links: !!o.open || inzone && o.ronde === 1, loopt: false, route: null }); if (inzone && o.ronde === 1) Object.assign(m, { wijst: .2, wx: OVEN[0] + 14, wy: OVEN[1] + 6 }); } ovenbeeld(); };
  const vv = (x, y, b, h, k) => v(typeof k === 'string' ? k : `rgb(${k.map(q => q | 0)})`, x, y, b, h);
  const oventeken = (gg, cx, cy) => { if (!o) return; g = gg; CX = cx; CY = cy; const [X, Y] = WACHT;
    // zo hoort hij eruit te zien: drie koeken op een stuk leer, de goede in een geel vakje
    if (!o.open) { const px = x0 + 122, py = y0 + 28; v('#2a0f22', px - 1, py, 46, 17); v('#2a0f22', px, py - 1, 44, 19); v('#8f4658', px, py, 44, 17); v('#b9647a', px + 1, py, 42, 1); v('#6b2f44', px, py + 16, 44, 1); for (let x = 1; x < 43; x += 4) { v('#f3cf9a', px + x, py + 1, 2, 1); v('#f3cf9a', px + x, py + 15, 2, 1); } v('#ffd860', px + 15, py + 3, 14, 11); v('#4a2434', px + 16, py + 4, 12, 9); [.05, 1, 1.9].forEach((q, i) => koek(vv, px + 7 + i * 15, py + 8, q)); }
    else { const u = glad(klem((o.open - .1) / .45, 0, 1)), terug = o.uit === 'bleek' ? glad(klem((o.open - 1.45) / .4, 0, 1)) : 0, q = u * (1 - terug), top = Y - 25, y = Math.round(OVEN[1] + 2 + (top - OVEN[1] - 2) * q), b = Math.round(14 + q * 3); // de plaat komt eruit, boven op zijn hoofd
      v('#241a34', X - b - 1, y - 6, b * 2 + 2, 12); v('#5c5e76', X - b, y - 5, b * 2, 10); v('#a0a4bc', X - b, y - 5, b * 2, 1); v('#3a3850', X - b, y + 4, b * 2, 1); for (const [kx, ky] of [[-.62, -1], [0, -1], [.62, -1], [-.62, 3], [0, 3], [.62, 3]]) koek(vv, Math.round(X + kx * b), y + ky, o.v); if (o.uit === 'goud' && o.open > .6) for (let i = 0; i < 5; i++) { const w = (o.open * .9 + i * .21) % 1; g.globalAlpha = (1 - w) * .7; v('#fff4d8', X - 14 + i * 7 + Math.sin(w * 7 + i) * 2, y - 8 - w * 14, 1, 2); } g.globalAlpha = 1; }
    for (const q of o.rook) { const u = q.t / 1.8, rr = Math.round(q.r * (1 + u)), x = q.x + Math.sin(u * 5 + q.r) * 4, y = q.y - u * 26; g.globalAlpha = (1 - u) * .6; v('#4a4050', x - rr, y - rr + 1, rr * 2, rr * 2 - 2); v('#4a4050', x - rr + 1, y - rr, rr * 2 - 2, rr * 2); v('#7a7080', x - rr + 1, y - rr + 1, rr, 1); } g.globalAlpha = 1; };

  // ---- aanmelden
  const P = D.werk.P[KAMER] || { doe: {} }; if (!D.werk.P[KAMER]) D.werk.maak(KAMER, P);
  const begin = () => { s = nieuw(); s.draai = 0; k3().beslag = 0; ik.loopt = false; for (const n of ['slok', 'zucht', 'blub', 'plop', 'plat', 'spuug']) { try { window.Geluid?.klaarzetten?.(n); } catch (e) { /* idem */ } } };
  P.doe.beslag = { uitleg: 'Spatie vasthouden, en op tijd loslaten', begin, hervat: begin, tik: dt => { if (aan()) { s.draai += dt * (.5 + s.p * 2.4 + Math.abs(s.vgolf) * .03); stap(Math.min(.05, dt)); } }, kansen: k => { if (!S.zwart) k(ik, 9999, null, () => {}, 1e6); }, teken, stop: opruimen };
  const ovenbegin = d => { o = { t: 0, v: 0, open: 0, uit: '', bleek: 0, zwart: 0, ronde: d?.ronde || 1, tik: 0, rook: [] }; ik.loopt = false; };
  P.doe.oven = { uitleg: 'Eruit als hij goudbruin is', begin: ovenbegin, hervat: ovenbegin, tik: dt => { if (aan()) ovenstap(Math.min(.05, dt)); }, kansen: P.doe.beslag.kansen, teken: oventeken, stop: opruimen };
  // de oude schermen bestaan niet meer. Wie ze van buiten opent, gaat naar binnen. S.deegterug onthoudt waar iedereen stond
  const binnen = (naam, q) => { const m = wie.bol; S.deegterug = { bol: [m.x, m.y, m.r, !!m.links, !!m.binnen], ik: [ik.x, ik.y], wit: S.wit || 0 }; M.kamerIn(KAMER); Object.assign(m, { x: BOL[0], y: BOL[1], kamer: KAMER, binnen: false, loopt: false, route: null, zit: 0 }); Object.assign(k3(), { beslag: 0, plaat: 0 }); D.werk.start(KAMER, naam, { ronde: q.ronde, klaar: q.klaar }); };
  const scherm = naam => ({ aan: false, dicht: () => {}, toets: () => {}, muis: () => {}, stap: () => {}, teken: () => {}, staat: () => naam === 'oven' ? o : s, open: q => S.kamer === KAMER ? D.werk.start(KAMER, naam, { ronde: q.ronde, klaar: q.klaar }) : (S.wachtOp = () => !D.gebied.bol.alvast || D.gebied.bol.alvast(14), M.overgang(() => binnen(naam, q))) });
  // het oude verhaal van dag 3 speelt in een eigen kamer (bakkerijw3) en houdt zijn eigen schermen, tot dat verhaal ook hierheen verhuist
  for (const [n, naam] of [['w3schudden', 'beslag'], ['w3ovenruit', 'oven']]) { const oud = D[n], nieuw2 = scherm(naam), open = nieuw2.open; nieuw2.open = q => { if (S.kamer !== 'bakkerijw3' || !oud) return open(q); D[n] = oud; const { open: o1, dicht } = oud; oud.dicht = () => { dicht(); D[n] = nieuw2; oud.dicht = dicht; }; o1(q); }; D[n] = nieuw2; }
  D.deeg = { aan, staat: () => s, oven: () => o, druk, pak, vorm: k => { if (k) vorm = k; return vorm; }, gloop: maakGloop };
  const naarbuiten = () => { const m = wie.bol, q = S.deegterug; delete S.deegterug; if (S.kamer === null) [ik.x, ik.y] = q.ik; Object.assign(m, { kamer: null, x: q.bol[0], y: q.bol[1], r: q.bol[2], links: q.bol[3], binnen: q.bol[4] }); S.wit = q.wit; };

  const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (aan()) { if (s) zetneer(); else ovenzet(); } else if ((s || o) && !nu()) opruimen();
    // geladen midden in het werk: het verhaal weet dan niet meer waar het was, dus sta je weer buiten en kun je opnieuw beginnen
    if (!s && !o && nu() && S.deegterug && S.fase === 'spel') { D.werk.stop(); if (S.kamer === KAMER) M.naarBuiten(...S.deegterug.ik); }
    if (S.deegterug && S.kamer !== KAMER && !S.zwart && S.fase === 'spel') naarbuiten(); $v.classList.toggle('deeg', aan()); return uit; };
  const $v = document.getElementById('v'), stijl = document.createElement('style'); stijl.textContent = '#v.deeg #onder,#v.deeg #knoppen,#v.deeg #doel{display:none}'; document.head.append(stijl);
  const reisstap = D.reis.stap; D.reis.stap = dt => aan() ? true : reisstap(dt);
  const OK = k => k === ' ' || k === 'e' || k === 'enter';
  addEventListener('keydown', e => { if (!aan() || e.ctrlKey || e.metaKey || e.altKey || D.praatNu()) return; const k = e.key.toLowerCase(); if (k === 'm' || k === 'f' || k === 'p' || k === 'escape') return; e.preventDefault(); e.stopImmediatePropagation(); if (OK(k) && !e.repeat && mag()) { if (o) pak(); else druk(true); } }, true);
  addEventListener('keyup', e => { if (s && OK(e.key?.toLowerCase())) druk(false); }, true); addEventListener('blur', () => druk(false));
  document.getElementById('s').addEventListener('pointerdown', () => { if (!mag()) return; if (o) pak(); else druk(true); }); addEventListener('pointerup', () => druk(false));
})();
