// Het jaagpad om op te spelen: takjes blazen, een kikker die meegaat, riet dat opengaat, plat in het zand, en een eend die niet wakker wordt.
// Wat het spel hier onthoudt, staat in S.gebied.jaagpad. DEZE MAG DE BOUWER ZETTEN (leeg laten is ook goed):
//   palen     lijst van drie: eiland, riet, zandbank. 0 kapot (het vlammetje blijft bij de paal), 1 heel. Leeg: [0, 0, 0]
//   gordijn   0 dicht, 1 op een kier, 2 open. Leeg: overdag open, 's avonds dicht
//   stil      1: het spelen en de dieren uit, voor een eigen scene
// En dit schrijft het spel zelf: takken (gewonnen wedstrijden, 0 tot 6), riet ([dag, 0 tot 2]), zand ([dag, [[x, y], ...]]), kuiken (1 is gezien)
{
  const G = () => D.gebied.jaagpad, ik = () => D.S.ik, T = D.T, A = window.Geluid, klem = (v, a, b) => Math.max(a, Math.min(b, v)), ver = (x, y) => Math.hypot(ik().x - x, ik().y - y);
  const uur = S => S.tijd % 1440, avond = S => uur(S) > 1140 || uur(S) < 330, plons = (S, x, y) => S.fx.push({ plons: 1, x, y, t: 0 }), hier = S => S.kamer || S.plek || null, zeg = (S, M, x, y, t, s = 1.6) => M.roep({ x, y, kamer: hier(S) }, t, s);
  // geluid gaat nooit voor beeld
  const klink = (n, o, meer) => { try { if (!A?.speel) return; const a = o ? ver(o.x, o.y) : 0; if (a > 420) return; A.speel(n, { volume: klem(1 - a / 440, .1, 1) * (meer?.volume ?? 1), toon: meer?.toon || 1, pan: o ? klem((o.x - ik().x) / 360, -.7, .7) : 0 }); } catch (e) { } };
  const los = (n, o) => { try { D.gebiedklank?.los[n]?.(o); } catch (e) { } }, kl = (M, n) => { const f = M.klank[n]; if (typeof f === 'function') f.call(M.klank); };
  const spiegel = c => { const n = D.mk(c.width, c.height), g = n.getContext('2d'); g.translate(c.width, 0); g.scale(-1, 1); g.drawImage(c, 0, 0); return n; }, paar = c => [c, spiegel(c)], leeg = D.mk(1, 1);

  let P = null, B = null;                                                                   // P: dingen in het gebied, B: beelden, een keer gemaakt
  const beelden = () => B ||= { paal: [0, 1].map(T.jaagpaal), gordijn: [0, 1, 2].map(T.jaaggordijn), riet: [0, 1].map(v => [0, 1, 2].map(s => [-2, -1, 0, 1, 2].map(b => T.jaagriet(v, b, s)))), slaap: paar(T.jaageend(0)), zwem: paar(T.jaagzwem(0)), duik: paar(T.jaagzwem(1)), piep: paar(T.jaagpiep()), reiger: [0, 1, 2, 3, 4, 5].map(i => paar(T.jaagreiger(i))), kikker: [0, 1, 2].map(i => paar(T.jaagkikker(i))), libel: [0, 1].map(i => paar(T.jaaglibel(i))), vogel: paar(T.jaagvogel()), tak: [0, 1, 2].map(T.jaagtak), vlag: [0, 1, 2, 3, 4, 5, 6].map(T.jaagvlag), afdruk: [0, 1].map(T.jaagafdruk) };
  const schuif = d => { const l = G().dingen; let i = l.findIndex(q => q !== d && q.voet > d.voet); if (i < 0) i = l.length; l.splice(i, 0, d); }, verzet = (d, v) => { if (Math.abs(d.voet - v) < .8) return; const l = G().dingen; l.splice(l.indexOf(d), 1); d.voet = v; schuif(d); };
  const opzet = (S, h) => { const l = G().dingen; if (P) for (const d of P.eigen) { const i = l.indexOf(d); if (i >= 0) l.splice(i, 1); } beelden(); const zoek = n => l.find(d => d.naam === n), nw = (naam, c, voet) => { const d = { naam, c, x: 0, y: 0, voet, wieg: 0, dobber: 0, weg: true }; schuif(d); P.eigen.push(d); return d; };
    P = { h, eigen: [], paal: [0, 1, 2].map(i => zoek('jaagpaal' + i)), lamp: [0, 1, 2].map(i => G().lampen.find(q => q.naam === 'jaaglamp' + i)), gordijn: zoek('gordijn'), vlag: zoek('vlag'), eend: G().plekken.eenden.map((p, i) => ({ x: p[0], y: p[1], d: zoek('slaapeend' + i), t: 0, n: 0, l: i & 1 })), lelie: [0, 1, 2, 3].map(i => zoek('lelie' + i)) };
    P.riet = l.filter(d => d.naam === 'jaagriet' || d.naam === 'oeverriet').map((d, i) => ({ d, x: d.x + 12, y: d.voet, v: i & 1, s: 0, eiland: d.naam === 'jaagriet', duw: 0 }));
    P.kik = nw('kikker', B.kikker[0][0], 3); P.reiger = nw('reiger', B.reiger[0][0], 300); P.vogel = nw('rietvogel', B.vogel[0], 300);
    race = golf = val = null; kik = { i: 0, st: 'zit', t: 0 }; rei = { x: 1256, y: 318, st: 'sta', t: 0, l: 1, plek: 0 }; vog = null; uitje = null; for (const q of pluis) q.t = 9; };
  // de dag van vandaag: riet en zand worden elke ochtend weer nieuw
  const vandaag = (S, h, n, leegte) => { const q = h[n]; return Array.isArray(q) && q[0] === S.dag ? q : h[n] = [S.dag, leegte]; };

  // ================= 1. takjes: het jouwe heeft een roze stip. Blazen helpt, maar alleen van achteren
  const VAN = 100, TOT = 292; let race = null; const pad = () => ik().y > 262 && ik().x < 330;
  const takstart = (S, M) => { kl(M, 'spuug'); ik().bol = 1; ik().r = 'onder'; race = { t: 0, rust: 0, l: [0, 1, 2].map(i => ({ i, x: VAN - 4 + i * 4, y: [310, 324, 338][i], v: 0, basis: [27, 35, 32][i] + Math.random() * 3, duw: 0, geul: Math.random() * 3 | 0 })), klaar: 0 }; race.l.forEach(q => plons(S, q.x, q.y)); kl(M, 'plons'); };
  const mijn = () => race && race.l[0], blaasmag = () => race && !race.klaar && Math.abs(mijn().x - ik().x) < 76 && ik().y > 196 && ik().y < 312;
  let adem = [], uitje = null; const blaas = (S, M) => { if (race.rust > 0) return; race.rust = .55; const i = ik(), s = mijn().x >= i.x - 2 ? 1 : -1; i.bol = 1; i.r = 'onder'; klink('windstoot', i, { volume: .5, toon: 1.5 }); klink('stap', i); adem.push({ x: i.x, y: i.y - 6, s, t: 0, doel: mijn().y });
    for (const q of race.l) { const a = (q.x - i.x) * s; if (a > -6 && a < 74) q.duw = s * (q.i ? 26 : 62) * (1 - Math.max(0, a) / 110); } };
  const taktik = (dt, S, M, h) => { for (const q of adem) q.t += dt * 2.6; if (adem.length && adem[0].t > 1) adem.shift(); if (!race) return; race.t += dt; race.rust = Math.max(0, race.rust - dt);
    for (const q of race.l) { q.duw *= Math.exp(-dt * 2.2); q.v += (q.basis + q.duw + Math.sin(S.t * 1.7 + q.i * 2) * 3 - q.v) * Math.min(1, dt * 5); q.x = Math.max(VAN - 10, q.x + q.v * dt); if (q.x > 330) { const b = G().geul(q.geul, q.x) + (q.i - 1) * 5; q.y += (b - q.y) * Math.min(1, dt * 1.6); } else q.y = [310, 324, 338][q.i] + Math.sin(S.t * 2 + q.i * 2) * 1.5;
      if (!race.klaar && q.x > TOT) { race.klaar = 1; const v = P.vlag; v.hup = 1; if (!q.i) { h.takken = Math.min(6, (h.takken || 0) + 1); kl(M, 'hersteld'); ik().bol = 1; S.fx.push({ hart: 1, x: 290, y: 262, t: 0 }); zeg(S, M, 290, 262, 'Eerste!'); } else { kl(M, 'fout'); zeg(S, M, 290, 262, 'Verloren van een blad.', 2.2); } } }
    if (race.l.every(q => q.x > 620) || race.t > 40) race = null; };

  // ================= 2. de kikker: kwaak terug en hij komt een blad dichterbij. Vanaf het laatste blad springt hij op je hoofd
  let kik = null; const LEL = i => [P.lelie[i].x + 9, P.lelie[i].y + 5], LELX = [422, 446, 471, 496];
  const kwaak = (S, o, toon = 1) => { klink('kikker', o, { toon }); kik.mond = .5; };
  const kikdoe = (S, M) => { kik.wil = .55; ik().bol = .8; klink('kikker', null, { toon: .62 }); M.roep(ik(), 'Kwaak.', .9); };
  const spring = (naar, dan, hoog = 22) => { kik.van = [kik.x, kik.y]; kik.naar = naar; kik.dan = dan; kik.st = 'spring'; kik.t = 0; kik.hoog = hoog; };
  const kiktik = (dt, S, M) => { const k = kik, d = P.kik, i = ik(); k.mond = Math.max(0, (k.mond || 0) - dt); d.weg = false; k.t += dt;
    if (k.st === 'zit') { [k.x, k.y] = LEL(k.i); k.l = i.x < k.x; if (k.wil && (k.wil -= dt) <= 0) { k.wil = 0; kwaak(S, k, 1 + k.i * .12); if (k.i < 3) spring(LEL(++k.i), 'zit'); else spring(null, 'hoofd', 30); } else if (!k.wil && k.t > 9 && ver(k.x, k.y) < 260) { k.t = Math.random() * 4; kwaak(S, k, .9); } if (!k.wil && k.i && ver(k.x, k.y) > 260) k.i = 0; }
    if (k.st === 'spring') { const u = Math.min(1, k.t * 2.6), n = k.naar || [i.x, i.y - 13]; k.x = k.van[0] + (n[0] - k.van[0]) * u; k.y = k.van[1] + (n[1] - k.van[1]) * u; k.h = Math.sin(u * Math.PI) * k.hoog; k.l = n[0] < k.van[0]; if (u >= 1) { k.st = k.dan; k.t = 0; k.h = 0; if (k.dan === 'hoofd') { i.bol = 1; klink('plop', i); kwaak(S, k, 1.3); } if (k.dan === 'weg') { plons(S, k.x, k.y); los('plons', k); } if (k.dan === 'zit') klink('druppel', k); } }
    if (k.st === 'hoofd') { k.x = i.x; k.y = i.y - 13 - (i.hop || 0); k.l = i.links; k.h = i.loopt ? Math.abs(Math.sin(S.t * 9)) * 2 : 0; if (k.t > 6 && k.t % 7 < dt) kwaak(S, k, 1.2); if (k.t > 22 || S.zit) { const gx = klem(i.x, 20, 1320); let b = [gx, 340], m = 1e9; for (const q of [0, 1, 2]) { const y = G().geul(q, gx); if (Math.abs(y - i.y) < m) { m = Math.abs(y - i.y); b = [gx, y]; } } if (m < 90) spring(b, 'weg', 26); else if (k.t > 60) k.t = 22; } }
    if (k.st === 'weg') { d.weg = true; if (k.t > 5) { k.st = 'zit'; k.i = 0; k.t = 0; } return; }
    d.c = B.kikker[k.st === 'spring' ? 2 : k.mond > 0 ? 1 : 0][k.l ? 1 : 0]; d.x = Math.round(k.x - 5); d.y = Math.round(k.y - 7 - (k.h || 0)); verzet(d, k.st === 'hoofd' || k.st === 'spring' && k.dan !== 'zit' ? i.y + .4 : 3); };

  // ================= 3. het riet: het buigt voor je opzij. Een keer blazen en alle sigaren springen open, nog een keer en het pluis vliegt weg
  let golf = null, vog = null; const pluis = Array.from({ length: 70 }, () => ({ t: 9 })); let pn = 0; const inriet = () => ik().x > 706 && ik().x < 884 && ik().y > 172 && ik().y < 412;
  const rietdoe = (S, M) => { const h = P.h, r = vandaag(S, h, 'riet', 0); golf = { x: ik().x, r: 0, s: Math.min(2, r[1] + 1), oud: r[1] }; r[1] = golf.s; ik().bol = 1; klink('windstoot', ik(), { volume: .8 }); los('geruis', ik()); if (vog) vog.t = 9; };
  const riettik = (dt, S, M, h) => { const i = ik(), r = vandaag(S, h, 'riet', 0)[1], bij = i.x > 90 && i.y > 160; if (golf) { golf.r += dt * 190; if (golf.r > 330) golf = null; } let ritsel = 0;
    for (const q of P.riet) { const a = golf ? golf.r - Math.abs(q.x - golf.x) : -1, langs = golf && a > 0, wil = q.eiland ? golf ? langs ? golf.s : golf.oud : r : 0; if (q.s !== wil) { if (wil > 0 && golf && q.eiland) for (let n = 0; n < (wil === 2 ? 3 : 1); n++) { const f = pluis[pn = (pn + 1) % 70]; Object.assign(f, { x: q.x - 6 + n * 5, y: q.y - 24 + n * 3, vx: 12 + R(pn, 1, 170) * 22, vy: -9 - R(pn, 2, 170) * 13, t: 0, z: pn }); } q.s = wil; }
      const dx = q.x - i.x, dy = q.y - i.y; let b = 0; if (bij && Math.abs(dx) < 19 && dy > -14 && dy < 34) { b = (dx < 0 ? -1 : 1) * (Math.abs(dx) < 11 ? 2 : 1); if (i.loopt) ritsel = 1; } else if (langs && a < 70) b = (q.x < golf.x ? -1 : 1) * (a < 34 ? 2 : 1); else { const w = Math.sin(S.t * .9 - q.x * .03 + q.v); b = w > .82 ? 1 : w < -.93 ? -1 : 0; } q.d.c = B.riet[q.v][q.s][b + 2]; }
    if (ritsel && (P.rt = (P.rt || 0) - dt) <= 0) { P.rt = .42; klink('tak', i, { volume: .3, toon: 1.7 }); }
    // sta je even stil tussen het riet, dan komt er iemand kijken
    const d = P.vogel; if (!vog && inriet() && S.stilT > 1.7 && !golf && !avond(S)) { const l = P.riet.filter(q => q.eiland && q.y > 250 && q.y < 330 && Math.abs(q.x - i.x) > 30 && Math.abs(q.x - i.x) < 70); if (l.length) { const q = l[(S.t * 7 | 0) % l.length]; vog = { x: q.x, y: q.y, t: 0, op: 0, l: i.x < q.x, zing: .8 }; } }
    if (vog) { const weg = i.loopt || golf; vog.op = klem(vog.op + (weg ? -6 : 3) * dt, 0, 1); vog.t += dt; if (!weg && (vog.zing -= dt) <= 0) { vog.zing = 2.4; vog.noot = .9; klink('vogel', vog, { volume: .8, toon: 1.3 }); } vog.noot = Math.max(0, (vog.noot || 0) - dt); if (!vog.op && vog.t > .5) { vog = null; if (weg) klink('fladder', null, { volume: .3 }); } }
    d.weg = !vog; if (vog) { d.c = B.vogel[vog.l ? 1 : 0]; d.x = Math.round(vog.x - 5); d.y = Math.round(vog.y - 18 - vog.op * 16); verzet(d, vog.y - .9); } for (const f of pluis) if (f.t < 5) { f.t += dt; f.x += (f.vx + Math.sin(f.t * 2 + f.z) * 9) * dt; f.y += (f.vy + f.t * 5) * dt; } };

  // ================= 4. plat in het zand. De afdruk blijft liggen en loopt vol water
  let val = null; const DEKKEN = G().plekken.dekken, opzand = (x, y) => (x > 1064 && x < 1196 && (y > 300 && y < 311 || y > 410 && y < 421) || Math.hypot((x - 1282) / 1.2, y - 256) < 17) && Math.hypot(x - 1122, y - 414) > 22 && !DEKKEN.some(d => x > d.x0 && x < d.x1 && y > d.y - 14 && y < d.y + 16);
  const zandoe = (S, M) => { val = { t: 0, x: ik().x, y: ik().y }; ik().r = 'onder'; ik().links = false; kl(M, 'spuug'); };
  const zandtik = (dt, S, M, h) => { const z = vandaag(S, h, 'zand', []); if (!Array.isArray(z[1])) z[1] = []; P.zandt ||= {}; for (const k in P.zandt) P.zandt[k] += dt; if (!val) return; const i = ik(); val.t += dt; if (i.loopt && val.t < .42) { val = null; i.hop = 0; return; }
    if (val.t < .42) i.hop = Math.sin(val.t / .42 * Math.PI) * 17; else if (!val.plat) { val.plat = 1; i.hop = 0; i.bol = 1; los('bonk', i); klink('plat', i); S.fx.push({ stof: 1, x: i.x, y: i.y + 4, t: 0 }); const p = [Math.round(i.x), Math.round(i.y)]; z[1] = z[1].filter(q => Math.hypot(q[0] - p[0], q[1] - p[1]) > 9); z[1].push(p); if (z[1].length > 6) z[1].shift(); P.zandt[p.join()] = 0; } else if (val.t > .75) val = null; };

  // ================= 5. de eend die slaapt. Wat je ook doet
  const dichtst = () => { let b = null, m = 58; for (const e of P?.eend || []) { const a = ver(e.x, e.y); if (a < m) { m = a; b = e; } } return b; };
  const eenddoe = (S, M) => { const e = dichtst(); if (!e) return; const i = ik(); if (e.t > 0) return; i.bol = .7; i.r = Math.abs(e.x - i.x) > Math.abs(e.y - i.y) ? 'rechts' : e.y < i.y ? 'boven' : 'onder'; i.links = i.r === 'rechts' && e.x < i.x; kl(M, 'spuug'); e.t = 1; e.n++; plons(S, e.x, e.y); klink('druppel', e); e.s = i.x < e.x ? 1 : -1;
    if (e.n === 4) { e.piep = 3.2; P.h.kuiken = 1; uitje = e; klink('eend', e, { volume: .4, toon: 1.9 }); zeg(S, M, e.x, e.y - 14, 'Sst.', 1.6); e.n = 0; } else { klink('snurk', e, { volume: .5, toon: 1.5 }); zeg(S, M, e.x, e.y - 12, ['Zzz.', 'Zz.', '...'][e.n - 1] || 'Zzz.', 1.3); } };
  const eendtik = (dt, S) => { for (const e of P.eend) { e.t = Math.max(0, e.t - dt * .9); e.piep = Math.max(0, (e.piep || 0) - dt); const u = 1 - e.t, w = e.t > 0 ? Math.sin(u * 14) * e.t * 3 + (e.s || 0) * Math.sin(u * Math.PI) * 6 : 0, om = e.t > .5 && e.t < .8; e.d.c = B.slaap[(e.l ? 1 : 0) ^ (om ? 1 : 0)]; e.d.x = Math.round(e.x - 10 + w); e.d.y = Math.round(e.y - 13 + Math.sin(S.t * 1.3 + e.x) * .7); } };

  // ================= wie er verder leeft: een eendenmoeder met kuikens, een reiger, libellen, 's avonds vuurvliegjes
  const REI = [[1256, 318], [628, 316], [962, 372]]; let rei = null; const moeder = { d: 0 };
  const reitik = (dt, S, M) => { const r = rei, d = P.reiger, i = ik(); r.t += dt; const a = ver(r.x, r.y); d.weg = false; let c = 0;
    if (r.st === 'vlieg') { const u = Math.min(1, r.t / r.duur), n = REI[r.plek]; r.x = r.van[0] + (n[0] - r.van[0]) * u; r.y = r.van[1] + (n[1] - r.van[1]) * u; r.h = Math.sin(u * Math.PI) * 70; r.l = n[0] < r.van[0]; c = 4 + (S.t * 3.4 & 1); if (u >= 1) { r.st = 'sta'; r.t = 0; r.h = 0; plons(S, r.x, r.y); } }
    else if (avond(S)) c = 1; else { r.l = r.plek ? i.x < r.x : 1; if (a < 62 && i.loopt && S.fase !== 'film') { r.st = 'vlieg'; r.van = [r.x, r.y]; r.plek = (r.plek + 1) % 3; if (Math.hypot(REI[r.plek][0] - i.x, REI[r.plek][1] - i.y) < 120) r.plek = (r.plek + 1) % 3; r.duur = Math.hypot(REI[r.plek][0] - r.x, REI[r.plek][1] - r.y) / 105; r.t = 0; r.vis = 0; klink('fladder', r); klink('eend', r, { toon: .55, volume: .6 }); }
      else { if (!r.vis && r.t > 5 && a < 340 && !i.loopt && S.stilT > 1.5) { r.vis = .001; klink('plonsklein', r); plons(S, r.x + (r.l ? -9 : 9), r.y + 1); } if (r.vis) { r.vis += dt; c = r.vis < .35 ? 2 : r.vis < 1.5 ? 3 : 0; if (r.vis > 2.6) { r.vis = 0; r.t = -2; } } } }
    d.c = B.reiger[c][r.l ? 1 : 0]; const slik = r.vis > 1.5 && r.vis < 1.9 ? 1 : 0; d.x = Math.round(r.x - d.c.width / 2); d.y = Math.round(r.y - d.c.height + 1 - (r.h || 0) + slik); verzet(d, r.st === 'vlieg' ? 700 : r.y); };
  const LIB = [[150, 292], [262, 284], [456, 318], [610, 280], [742, 250], [812, 300], [866, 330], [1130, 236], [1240, 300]].map(([x, y], i) => ({ hx: x, hy: y, x, y, t: i * .7, i, nx: x, ny: y })); let gast = null;
  const libtik = (dt, S) => { const dag = !avond(S), i = ik(); if (gast && (i.loopt || !dag)) { gast.t = .1; gast.nx = gast.hx; gast.ny = gast.hy; gast = null; } for (const l of LIB) { l.t -= dt; if (l === gast) { const a = i.x - l.x, b = i.y - 21 - l.y; l.x += a * Math.min(1, dt * 7); l.y += b * Math.min(1, dt * 7); l.zit = Math.hypot(a, b) < 2; continue; } l.zit = 0; if (l.t <= 0) { l.t = .5 + Math.random() * 1.7; l.nx = l.hx + (Math.random() - .5) * 74; l.ny = l.hy + (Math.random() - .5) * 38; if (!gast && dag && kik.st !== 'hoofd' && S.stilT > 3 && ver(l.x, l.y) < 90) gast = l; } const a = l.nx - l.x, b = l.ny - l.y; l.l = Math.abs(a) > 3 ? a < 0 : l.l; l.x += a * Math.min(1, dt * 5); l.y += b * Math.min(1, dt * 5); } };
  // de moeder zwemt rondjes op het rustige stuk. Kom je naar de oever, dan gaat haar kont omhoog
  const zwemplek = t => [198 + Math.cos(t) * 82, 358 + Math.sin(t) * 15], zwemtik = (dt, S) => { moeder.d += dt * .16; moeder.duik = Math.max(0, (moeder.duik || 0) - dt); if (!moeder.duik && Math.sin(S.t * .37) > .985) { moeder.duik = 1.6; los('plons', { x: 198, y: 354, volume: .5 }); } };

  const lijn = (g, x, y, l, k) => { g.fillStyle = k; g.fillRect(x | 0, y | 0, l, 1); };
  Object.assign(D.gebied.jaagpad, {
    bewoners: [],
    klankplekken: { riet: [795, 300], rots: [1300, 330] },
    doen: [
      { id: 'takjes', x: 84, y: 286, r: 22, voor: 6, t: 'takjes erin', als: S => P && !P.h.stil && !race && !S.zit, doe: takstart },
      { id: 'blazen', get x() { return ik().x; }, get y() { return ik().y; }, r: 13, voor: 24, t: 'blazen', als: S => P && !P.h.stil && !S.zit && !!blaasmag(), doe: blaas },
      { id: 'kikker', get x() { return kik && P ? klem(ik().x, 410, 508) : 446; }, y: 298, r: 24, voor: 5, t: 'terugkwaken', als: S => P && !P.h.stil && !S.zit && kik.st === 'zit' && !kik.wil && ik().y > 270, doe: kikdoe },
      { id: 'riet', get x() { return inriet() ? ik().x : 795; }, get y() { return inriet() ? ik().y : 279; }, r: 13, voor: 0, t: 'hard blazen', als: S => P && !P.h.stil && !S.zit && !golf && inriet(), doe: rietdoe },
      { id: 'zand', get x() { return opzand(ik().x, ik().y) ? ik().x : 1160; }, get y() { return opzand(ik().x, ik().y) ? ik().y : 306; }, r: 12, voor: 3, t: 'plat gaan', als: S => P && !P.h.stil && !S.zit && !val && opzand(ik().x, ik().y), doe: zandoe },
      { id: 'eend', get x() { return dichtst()?.x ?? 460; }, get y() { return dichtst()?.y ?? 230; }, r: 58, voor: -4, t: 'zachtjes porren', als: S => P && !P.h.stil && !S.zit && !!dichtst() && dichtst().t <= 0 && !race, doe: eenddoe }],
    tik: (dt, S, M) => { const h = (S.gebied ||= {}).jaagpad ||= {}; if (!P || P.h !== h || !G().dingen.includes(P.kik)) opzet(S, h);
      if (!Array.isArray(h.palen)) h.palen = [0, 0, 0]; const nacht = avond(S); [0, 1, 2].forEach(i => { const s = h.palen[i] ? 1 : 0; P.paal[i].c = B.paal[s]; P.lamp[i].r = s ? 96 : 26; }); P.gordijn.c = B.gordijn[h.gordijn ?? (nacht ? 0 : 2)]; P.vlag.c = B.vlag[klem(h.takken | 0, 0, 6)];
      const st = !!h.stil; if (st) { P.kik.weg = P.reiger.weg = P.vogel.weg = true; race = golf = null; if (val) { val = null; ik().hop = 0; } riettik(dt, S, M, h); eendtik(dt, S); return; }
      taktik(dt, S, M, h); kiktik(dt, S, M); riettik(dt, S, M, h); zandtik(dt, S, M, h); eendtik(dt, S); reitik(dt, S, M); libtik(dt, S); zwemtik(dt, S); },
    onder: (g, cx, cy, S) => { if (!P) return; const h = P.h, nacht = avond(S), in_ = (x, y, r = 30) => x > cx - r && x < cx + D.W + r && y > cy - r && y < cy + D.H + r;
      // de stroom: streepjes die meegaan met het water, sneller bij de stenen aan het eind
      for (let i = 0; i < 64; i++) { const v = 20 + R(i, 1, 180) * 16, x = (R(i, 2, 180) * 1380 + S.t * v) % 1380 - 20; if (x < cx - 12 || x > cx + D.W) continue; const q = i % 3, o = (R(i, 3, 180) - .5), b = Math.abs(G().geul(0, x) - 340) / 110, y = G().geul(q, x) + o * (78 - 40 * b); g.globalAlpha = .5; lijn(g, x - cx, y - cy, 5 + i % 7, i & 1 ? '#a8e4e4' : '#7cc8d4'); }
      g.globalAlpha = .8; if (cx + D.W > 1262) for (let i = 0; i < 26; i++) { const x = 1262 + (R(i, 4, 180) * 80 + S.t * (58 + i % 5 * 9)) % 80, y = 304 + R(i, 5, 180) * 76 + Math.sin(x * .2 + i) * 2; lijn(g, x - cx, y - cy, 3 + i % 5, i % 3 ? '#e4fbf4' : '#a8e4e4'); } g.globalAlpha = 1;
      if (Array.isArray(h.zand?.[1])) for (const [x, y] of h.zand[1]) if (in_(x, y)) { const t = P.zandt?.[x + ',' + y] ?? 99; g.drawImage(B.afdruk[t > 2.5 ? 1 : 0], x - 13 - cx, y - 9 - cy); }
      if (h.stil) return;
      // de moeder met haar kuikens
      if (in_(198, 354, 120)) for (let i = 4; i >= 0; i--) { const t = moeder.d * 2 - (i ? .12 + i * .21 : 0), [x, y] = zwemplek(t), l = Math.sin(t) > 0 ? 1 : 0, c = i ? B.piep[l] : moeder.duik > 0 ? B.duik[l] : B.zwem[l], X = Math.round(x - c.width / 2 - cx), Y = Math.round(y - c.height + 3 - cy + Math.sin(S.t * 2 + i) * .8); g.drawImage(c, 0, 0, c.width, c.height - 2, X, Y, c.width, c.height - 2); lijn(g, X + 1, Y + c.height - 2, c.width - 2, '#a8e4e4'); if (!i) lijn(g, X + (l ? c.width : -8), Y + c.height, 7, '#7cc8d4'); }
      for (const e of P.eend) { if (!in_(e.x, e.y)) continue; const w = 7 + Math.sin(S.t * 1.3 + e.x) * 1.5; lijn(g, e.d.x + 10 - w - cx, e.y + 1 - cy, w * 2, '#a8e4e4'); }
      if (race) for (const q of race.l) if (q.x < 640) { const c = B.tak[q.i]; g.globalAlpha = klem((640 - q.x) / 40, 0, 1); g.drawImage(c, Math.round(q.x - 6 - cx), Math.round(q.y - 4 - cy)); lijn(g, q.x - 13 - cx, q.y + 1 - cy, 6, '#d6f6f0'); if (Math.abs(q.duw) > 12) lijn(g, q.x - (q.duw > 0 ? 18 : -8) - cx, q.y - 1 - cy, 9, '#e4fbf4'); g.globalAlpha = 1; }
      if (nacht) for (const [i, q] of G().plekken.palen.entries()) if (h.palen?.[i]) for (let n = 0; n < 7; n++) { g.globalAlpha = .75 - n * .08; const b = 4 + n * 1.6 + Math.sin(S.t * 3 + n * 2) * 2; lijn(g, q[0] + 13 - b / 2 + Math.sin(S.t * 2 + n) * 2 - cx, 300 + n * 5 - cy, b, n < 3 ? '#fff0b0' : '#ffd772'); } g.globalAlpha = 1; },
    teken: (g, cx, cy, S) => { if (!P || P.h.stil) return; const nacht = avond(S), i = ik();
      for (const q of adem) { g.globalAlpha = .7 * (1 - q.t); for (let n = 0; n < 4; n++) lijn(g, q.x + q.s * (8 + q.t * 44 + n * 5) - cx, q.y + (q.doel - q.y) * q.t * .8 + n * 4 - 6 - cy, 7, '#f4fbf4'); }
      for (const f of pluis) if (f.t < 5) { const x = f.x - cx | 0, y = f.y - cy | 0; g.globalAlpha = (nacht ? .5 : .95) * Math.min(1, 5 - f.t); g.fillStyle = '#fffaf0'; g.fillRect(x, y, 2, 2); g.fillRect(x - 1, y - 1, 1, 1); g.fillRect(x + 2, y - 1, 1, 1); g.fillStyle = '#c8a888'; g.fillRect(x, y + 2, 1, 1); }
      g.globalAlpha = 1; if (vog?.noot > 0) { const u = 1 - vog.noot / .9, x = vog.x + 8 + u * 6 - cx | 0, y = vog.y - 40 - u * 10 - cy | 0; g.globalAlpha = 1 - u; g.fillStyle = '#4a2c48'; g.fillRect(x - 1, y - 1, 5, 9); g.fillStyle = '#fff4d8'; g.fillRect(x + 1, y, 1, 6); g.fillRect(x - 1, y + 5, 3, 2); g.fillRect(x + 1, y, 3, 1); }
      g.globalAlpha = 1; if (uitje?.piep > 0) { const e = uitje, u = Math.min(1, (3.2 - e.piep) * 5, e.piep * 5), c = B.piep[e.l ? 1 : 0], n = Math.round(u * 6); g.globalAlpha = nacht ? .6 : 1; if (n > 0) g.drawImage(c, 0, 0, c.width, n, e.d.x + 9 - cx, e.d.y + 6 - n - cy, c.width, n); }
      if (nacht) for (let n = 0; n < 26; n++) { const a = Math.sin(S.t * (.7 + n % 4 * .2) + n * 2.3); if (a < .1) continue; const x = 690 + R(n, 1, 190) * 230 + Math.sin(S.t * .4 + n) * 16 - (n % 5 === 0 ? 470 : 0) - cx | 0, y = 206 + R(n, 2, 190) * 210 + Math.cos(S.t * .5 + n * 1.7) * 9 - cy | 0; g.globalAlpha = a * .28; g.fillStyle = '#d8f07c'; g.fillRect(x - 2, y - 1, 5, 3); g.fillRect(x - 1, y - 2, 3, 5); g.globalAlpha = a; g.fillStyle = '#f8ffc0'; g.fillRect(x, y, 1, 1); }
      else for (const l of LIB) { const x = l.x - cx, y = l.y - cy; if (x < -12 || y < -12 || x > D.W + 12 || y > D.H + 12) continue; g.globalAlpha = 1; const c = B.libel[l.zit ? S.t % 2 < .15 ? 1 : 0 : S.t * 14 + l.i & 1][l.l ? 1 : 0]; g.drawImage(c, Math.round(x - 6), Math.round(y - 4 + (l === gast ? i.loopt ? 0 : Math.sin(i.f / 6 * 6.28) * .5 : Math.sin(S.t * 3 + l.i) * 1.5))); }
      g.globalAlpha = 1; }
  });
}
