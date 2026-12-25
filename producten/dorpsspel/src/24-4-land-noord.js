// Ontdekkingen in het noordoosten: de uitkijksteen, de holle boom, de schroothoop, de koets, de schommel en de vogelverschrikker.
// Het beeld van het hele dorp vanaf de steen staat in 66-land-uitkijk.js. Hier staat alleen de steen zelf en hoe Gloop erop komt.
// D.land.geheugen().noord = { dag, schroot: hoeveel er vandaag af viel, koets: 1 is dicht }
// D.land.noord: bezig (naam van wat er nu loopt), stop() maakt alles netjes af. Dat roept 66-land-uitkijk.js aan bij een gesprek, een zwart beeld of een kamer.
Object.assign(D.land.PLEK, {
  uitkijk: [958, 160],        // de platte steen langs de weg naar de heuvel, midden onder
  holleboom: [971, 416],      // dikke boom met een gat, langs de weg van het plein naar de smederij
  schroot: [1186, 402],       // hoop oud ijzer rechts onder de smederij
  koets: [1296, 420],         // koets zonder linkerwielen, bij de weg naar de grot
  schommel: [994, 291],       // onder de plank. De stam staat 46 naar links
  vogelschrik: [1162, 226],   // vogelverschrikker achter de smederij
});
Object.assign(D.TALEN.en.zinnen, {
  'op de steen klimmen': 'climb the rock', 'eraf klimmen': 'climb down', 'in de boom kruipen': 'crawl into the tree', 'eruit kruipen': 'crawl out', 'aan de hoop zitten': 'touch the pile', 'deurtje dichtdoen': 'close the little door', 'schommelen': 'swing', 'afzetten': 'push off',
  'Bezet.': 'Occupied.', 'Dit is geen herberg.': 'This is not an inn.', 'Voeten vegen.': 'Wipe your feet.',
  'Dat zat al los.': 'That was already loose.', 'Dat ook.': 'So was that.', 'Ik blijf er nu af.': 'I\'ll leave it alone now.',
  'Zo. Netjes.': 'There. Tidy.', 'Die had ik toch dichtgedaan?': 'Didn\'t I close that?', 'Hij staat gewoon liever open.': 'I think it just likes being open.',
  'Hij doet zijn best.': 'He\'s doing his best.', 'De vogel vindt hem aardig.': 'The bird seems to like him.',
});
(() => {
  const L = D.land, P = L.PLEK, K = D.kleur, R = D.hash, N = D.noise, ik = () => D.S.ik, klem = (v, a, b) => Math.max(a, Math.min(b, v));
  const altijd = { als: () => true };         // een eigen 'weg': zo telt het ding niet mee in de nummers van bewaarde spellen
  const klink = (n, o, meer = {}) => { try { const i = ik(), a = o ? Math.hypot(o[0] - i.x, o[1] - i.y) : 0; window.Geluid.speel(n, { volume: klem(1 - a / 440, .1, 1) * (meer.volume ?? 1), toon: meer.toon || 1, pan: o ? klem((o[0] - i.x) / 360, -.7, .7) : 0 }); } catch (e) { /* dan stil */ } };
  const geh = () => { const g = L.geheugen(), h = g.noord = g.noord || {}; if (h.dag !== D.S.dag) { h.dag = D.S.dag; h.schroot = 0; } return h; };
  // overdag en alleen als er verder niets loopt. 's Nachts is het dorp voor het sluipen
  const N0 = L.noord = { bezig: null }, vrijaan = S => !N0.bezig && !N0.stil && S.stap[0] !== 'n' && !S.zit && !S.cam && !S.vis && !S.ik.weg && !/^d20/.test(S.stap);
  const palet = l => l.map(K), GROEN = D.GROEN, BAST = palet(['#3a2430', '#54313a', '#6b4038', '#845440', '#a9744a', '#c48f5e']), kies = (t, l) => t[klem(Math.floor(l), 0, t.length - 1)];
  class Vel extends D.Doek { set(x, y, c, a) { super.set(x, y, c, a); return this; } }   // zelfde pixeldoek, maar set mag in een rijtje
  const doe = (b, h, f) => { const p = new Vel(b, h); f(p); return p.rand().klaar(); };
  const samen = (b, h, l) => { const c = D.mk(b, h), g = c.getContext('2d'); for (const [q, x, y] of l) g.drawImage(q, x, y); return c; };
  const spiegel = c => { const n = D.mk(c.width, c.height), g = n.getContext('2d'); g.translate(c.width, 0); g.scale(-1, 1); g.drawImage(c, 0, 0); return n; };
  const pluk = (p, x, y, h, z = 0) => p.rect(x, y - h, 1, h, GROEN[2 + z]).set(x + (z ? 1 : -1), y - h - 1, GROEN[4]);

  // L.doe leest zijn velden een keer. Wat onderweg verandert (hoe zwaar hij telt, hoe hoog het pijltje hangt), hangen we er hierna aan
  const doeL = (naam, o, voor, hoog) => Object.defineProperties(L.doe(naam, o), { voor: { get: voor }, hoog: { get: hoog } }), WEG = 999;

  // ================= 1. de uitkijksteen: plat van boven, een trede ervoor
  const steen = () => doe(86, 48, p => { const G = palet(['#3c4060', '#50567a', '#676e8a', '#858da0', '#a3abb5', '#bfc7c8', '#d9dfd8']), cx = 43;
    for (let x = -37; x <= 37; x++) { const u = x / 37, a = Math.abs(u), top = 7 + Math.pow(a, 5) * 10 + (N(x / 9 + 3, 1, 801) - .5) * 4 + u * -2, rand = 19 + Math.sqrt(1 - a * a) * 7 + (N(x / 6, 2, 802) - .5) * 4 - a * 2, onder = 31 + Math.sqrt(Math.max(0, 1 - Math.pow(a, 3))) * 13;
      const vlak = Math.floor((x + 40 + (N(x / 11, 5, 803) - .5) * 6) / 13);
      for (let y = Math.round(top); y <= onder; y++) { let l; if (y < rand) { l = 5.5 - (u + .2) * .9 + (N((x + 60) / 7, y / 3, 804) - .5) * 2.2; if (y < top + 1.5) l += .8; if (y > rand - 1.6) l += .7; } else { const v = (y - rand) / (onder - rand + 1); l = 3.1 - u * 1.4 - v * 1.6 + (R(vlak, 1, 805) - .5) * 1.8 + (N((x + 60) / 4, y / 4, 806) - .5) * 1.3; if (y < rand + 1.5) l -= .7; }
        p.set(cx + x, y, kies(G, l)); }
      // mos dat van links over de rand groeit, met slierten naar beneden
      const slier = R(x >> 1, 7, 807) > .5 ? 3 + R(x >> 1, 8, 807) * 8 : 2, dun = klem((u + .15) * .5, 0, .4); for (let y = Math.round(rand - 5); y < rand + slier; y++) if (N((x + 60) / 9, y / 7, 808) > .4 + dun && p.get(cx + x, y)) p.set(cx + x, y, kies(GROEN, (y < rand - 2 ? 4.4 : y < rand + 1 ? 3.7 : 2.7 - (y - rand) * .12) - u * .8 + (R(x >> 1, y, 810) - .5) * 1.3)); }
    // barsten in de voorkant
    for (const [x0, y0, n, z] of [[32, 28, 11, 1], [56, 27, 13, -1]]) { let x = x0; for (let i = 0; i < n; i++) { p.set(x, y0 + i, G[0]).set(x + 1, y0 + i, G[4]); if (R(i, x0, 809) > .55) x += z; } } });
  const trede = () => doe(26, 16, p => { p.schaduwbol(12, 9, 10, 6, palet(['#454a68', '#5d6480', '#7e869b', '#a3abb5', '#c9d0cc']), 12, .16); for (let x = 4; x < 21; x++) for (let y = 3; y < 7; y++) if (p.get(x, y)) p.set(x, y, R(x >> 1, y, 811) > .75 ? '#a3abb5' : '#c9d0cc'); pluk(p, 2, 15, 4); pluk(p, 22, 15, 3, 1); });
  const [UX, UY] = P.uitkijk, TOP = 26; L.ruim(UX - 46, UY - 58, 92, 88);
  L.zet('uitkijk', steen(), { ...altijd, b: [66, 22], oy: 44, voet: UY - 12 }); L.zet('uitkijk', trede(), { ...altijd, dx: -20, dy: 7, b: [18, 7], schaduw: false }); L.zet('uitkijk', D.T.varen ? D.T.varen(0) : trede(), { ...altijd, dx: 35, dy: 4 });

  // op: hupt erop, boven: zit, af: hupt eraf. Gloop zelf (S.ik) blijft de hele tijd gewoon voor de steen staan, dus hij kan nooit vast komen
  let st = null; const steenaf = () => { const S = D.S; if (S.zit?.land === 'steen') S.zit = 0; st = null; if (N0.bezig === 'steen') N0.bezig = null; };
  N0.steen = () => st; N0.steenaf = () => { if (st?.f === 'boven') { st.f = 'af'; st.t = 0; klink('spuug', P.uitkijk, { volume: .6 }); } };
  const klim = (S) => { if (st) { if (st.f === 'boven') N0.terug ? N0.terug() : N0.steenaf(); return; } const i = S.ik; N0.bezig = 'steen'; st = { f: 'op', t: 0, x: i.x, y: i.y }; S.zit = { x: i.x, y: i.y + 5, land: 'steen' }; i.r = i.y < UY - 10 ? 'onder' : 'boven'; i.links = false; klink('spuug', P.uitkijk, { volume: .6 }); };
  doeL('uitkijk', { dy: 12, r: 40, t: () => st ? 'eraf klimmen' : 'op de steen klimmen', als: S => N0.stil ? false : st ? st.f === 'boven' : vrijaan(S), f: klim }, () => st ? 80 : 6, () => st ? WEG : 62);
  L.tik((dt, S) => { if (!st) return; const i = S.ik; st.t += dt;
    if (Math.hypot(i.x - st.x, i.y - st.y) > 8) return N0.stop();          // het verhaal zette hem ergens anders neer
    // lopen betekent: ik wil eraf. Eerst zoomt het beeld terug, dan hupt hij
    if (i.loopt || !S.zit) { i.x = st.x; i.y = st.y; i.loopt = false; if (st.f === 'boven') N0.terug ? N0.terug() : N0.steenaf(); }
    const u = Math.min(1, st.t / .42), h = st.f === 'boven' ? 1 : st.f === 'op' ? u : 1 - u, x = st.x + (klem(st.x, UX - 14, UX + 14) - st.x) * h, y = st.y + (UY - TOP - st.y) * h - (st.f === 'boven' ? 0 : Math.sin(u * Math.PI) * 16);
    if (S.zit?.land !== 'steen') S.zit = { land: 'steen' }; Object.assign(S.zit, { x, y: y + 5 });
    if (u < 1 || st.f === 'boven') return; i.bol = 1; klink('plat', P.uitkijk, { volume: .7 });
    if (st.f === 'op') { st.f = 'boven'; st.t = 0; i.r = 'onder'; } else { steenaf(); if (!D.vrijNu(i.x, i.y)) [i.x, i.y] = D.motor.zoekVrij(i.x, i.y); } });

  // ================= 2. de holle boom. ogen: 0 niemand thuis, 1 open, 2 naar links, 3 naar rechts, 4 dicht. vogel: 0 weg, 1 kijkt, 2 moppert
  const KOP = ['..ttttt..', '.ttttttt.', 'tkkttkkt.', 'twkttwkt.', 'ttyyyttt.', '.tyoytt..', '.tttttt..'], KOP2 = ['..ttttt..', '.kttttkt.', 'ttktkttt.', 'twkttwkt.', 'ttyyyttt.', '.tkkktt..', '.tyoytt..'], VP = { t: '#a87a50', k: '#241830', w: '#fff0c8', y: '#f4b63c', o: '#c47a30' };
  const boom = () => doe(110, 112, p => { const cx = 54, B = 108;
    for (let j = 0; j <= 62; j++) { const v = j < 9 ? (9 - j) ** 1.5 * .55 : 0, b = 15 + v + (j > 46 ? (j - 46) * .3 : 0) + (N(j / 7, 3, 820) - .5) * 3; for (let x = -Math.round(b); x <= b; x++) { const u = x / b, nerf = N((x + 40) / 2.6 + Math.sin(j / 9) * 1.2, j / 13, 821); if (j < 3 && N((x + 60) / 4, 9, 822) < .4 && Math.abs(u) > .3) continue; p.set(cx + x, B - j, kies(BAST, 3.1 - u * 1.9 + (nerf - .5) * 3.4 - (j > 48 ? (j - 48) * .16 : 0))); } }
    // een afgebroken tak rechts
    for (let i = 0; i < 13; i++) p.rect(cx + 13 + i, B - 39 - (i * .55 | 0), 1, 5 - (i >> 3), BAST[3]).set(cx + 13 + i, B - 39 - (i * .55 | 0), BAST[5]).set(cx + 13 + i, B - 35 - (i * .55 | 0) - (i >> 3), BAST[1]); p.rect(cx + 26, B - 45, 2, 3, '#e0ac74');
    [[54, 17, 17, 14], [33, 26, 17, 13], [76, 26, 17, 13], [54, 31, 20, 14], [19, 39, 14, 10], [91, 39, 14, 10], [36, 43, 15, 10], [73, 43, 15, 10], [54, 45, 13, 8]].forEach((b, i) => p.schaduwbol(b[0], b[1], b[2], b[3], GROEN, 830 + i, .3));
    // het gat onderin, met een dikke lip, en een klein gat erboven
    const gat = (X, Y, a, b, s) => { for (let y = -b - 3; y <= b + 3; y++) for (let x = -a - 3; x <= a + 3; x++) { const q = Math.hypot(x / a, y / b) + (N((x + 30) / 4, (y + 30) / 4, s) - .5) * .22; if (q <= 1) p.set(X + x, Y + y, y < -b * .45 ? '#150f26' : '#1e1630'); else if (q < 1.3) p.set(X + x, Y + y, x + y * .8 < 0 ? BAST[5] : BAST[2]); } }; gat(cx - 1, B - 14, 9, 11, 823); gat(cx + 2, B - 39, 6.5, 6, 824);
    p.rect(cx - 8, B - 3, 15, 2, '#33243a'); for (const [x, h, z] of [[30, 5, 0], [33, 8, 1], [37, 4, 0], [67, 5, 1], [72, 9, 0], [76, 6, 1]]) pluk(p, x, B + 1, h, z); p.rect(cx - 17, B - 26, 4, 2, GROEN[3]).rect(cx - 18, B - 24, 6, 2, GROEN[2]).rect(cx - 16, B - 19, 4, 2, GROEN[3]); });
  const HB = []; let hbasis = null; const holbeeld = (ogen, vogel) => HB[ogen * 3 + vogel] ||= (() => { hbasis ||= boom(); if (!ogen && !vogel) return hbasis; const c = samen(110, 112, [[hbasis, 0, 0]]), g = c.getContext('2d'), v = (k, ...q) => { g.fillStyle = k; g.fillRect(...q); }, y = 92;
    if (ogen === 4) { v('#7a3a72', 47, y + 2, 4, 1); v('#7a3a72', 55, y + 2, 4, 1); } else if (ogen) { const z = ogen === 2 ? 0 : ogen === 3 ? 2 : 1; for (const x of [47, 55]) { v('#ffffff', x, y - 1, 4, 5); v('#2a2140', x + z, y + 1, 2, 2); } v('#4a1f4c', 45, y + 8, 15, 3); v('#6d2c66', 47, y + 7, 11, 1); }
    if (vogel) { const q = new D.Doek(9, 7); q.tekst(0, 0, vogel === 2 ? KOP2 : KOP, VP); g.drawImage(q.klaar(), 52, vogel === 2 ? 66 : 68); } return c; })();
  { const [x, y] = P.holleboom; L.ruim(x - 44, y - 96, 88, 100); }
  const hd = L.zet('holleboom', holbeeld(0, 0), { ...altijd, b: [38, 10], oy: 108, ox: 54, wieg: 1 }), GAT = [P.holleboom[0], P.holleboom[1] + 12];
  let hol = null, piep = 0; const holuit = meteen => { const S = D.S, i = S.ik; if (i.weg === 'holleboom') { i.weg = false; if (!meteen) { [i.x, i.y] = D.motor.zoekVrij(...GAT); i.r = 'onder'; i.links = false; i.bol = 1; klink('plop', GAT, { volume: .7 }); } } hol = null; if (N0.bezig === 'hol') N0.bezig = null; };
  doeL('holleboom', { dy: 8, r: 30, t: () => hol ? 'eruit kruipen' : 'in de boom kruipen', als: S => hol ? true : vrijaan(S), f: S => { if (hol) return hol.t > .25 ? holuit() : 0; const i = S.ik; [i.x, i.y] = D.motor.zoekVrij(...GAT); hol = { t: 0, x: i.x, y: i.y }; N0.bezig = 'hol'; i.weg = 'holleboom'; i.loopt = false; klink('slik', GAT, { volume: .7 }); klink('blader', GAT, { volume: .5 }); } }, () => hol ? 80 : 5, () => hol ? WEG : 64);
  L.tik((dt, S, M) => { const i = S.ik; piep = Math.max(0, piep - dt); if (!hol && !piep) { if (hd.c !== hbasis) hd.c = hbasis; return; }
    if (hol) { hol.t += dt; if (i.weg !== 'holleboom' || Math.hypot(i.x - hol.x, i.y - hol.y) > 8) { holuit(true); return; } if (i.loopt && hol.t > .25) holuit(); else { i.x = hol.x; i.y = hol.y; i.loopt = false; if (!hol.zei && hol.t > 1) { hol.zei = 1; piep = 3; const h = geh(), l = ['Bezet.', 'Dit is geen herberg.', 'Voeten vegen.']; M.roep({ x: P.holleboom[0] + 3, y: P.holleboom[1] - 8 }, l[(h.vogel = (h.vogel ?? -1) + 1) % 3], 2.4); klink('vogel', GAT, { volume: 1, toon: .7 }); } } }
    const t = hol ? hol.t : 0, o = !hol ? 0 : t < .3 || t % 3.4 > 3.25 ? 4 : t > 1 && t < 2.2 ? 1 : [1, 2, 1, 3][Math.floor(t / 1.7) % 4]; hd.c = holbeeld(o, piep > .3 ? piep > 1 && piep < 2.9 && piep % .5 > .22 ? 2 : 1 : 0); });

  // ================= 3. de schroothoop. Er liggen drie dingen los bovenop: een emmer, een pan en een plaat
  const IJ = ['#3c3f58', '#565c78', '#7e869b', '#a3abb5', '#d3dad8'], ROEST = ['#5a3038', '#8a4a38', '#b06a44', '#cf8c58'];
  const LOS = [
    [doe(15, 15, p => { for (let y = 0; y < 10; y++) { const b = 5.4 - y * .18; for (let x = -Math.round(b); x <= b; x++) p.set(7 + x, 3 + y, x < -2 ? IJ[4] : x < 1 ? IJ[3] : x < 4 ? IJ[2] : IJ[1]); } p.rect(2, 2, 11, 2, IJ[2]).rect(4, 2, 7, 1, IJ[0]).rect(2, 7, 11, 1, IJ[1]); }), doe(17, 13, p => { for (let x = 0; x < 11; x++) { const b = 3.4 + x * .16; for (let y = -Math.round(b); y <= b; y++) p.set(3 + x, 6 + y, y < -2 ? IJ[4] : y < 1 ? IJ[3] : y < 3 ? IJ[2] : IJ[1]); } p.rect(13, 2, 2, 9, IJ[2]).rect(13, 3, 2, 7, IJ[0]).rect(7, 2, 1, 9, IJ[1]); })],
    [doe(20, 12, p => { p.rect(2, 3, 9, 5, IJ[1]).rect(3, 8, 7, 1, IJ[0]).rect(2, 3, 9, 1, IJ[3]).rect(2, 4, 2, 3, IJ[2]).rect(11, 4, 7, 2, '#8f5a42').rect(11, 4, 7, 1, '#c98f5a'); }), doe(21, 11, p => { for (let y = -3; y <= 3; y++) for (let x = -5; x <= 5; x++) if (Math.hypot(x / 5.4, y / 3.6) <= 1) p.set(6 + x, 5 + y, Math.hypot(x / 5.4, y / 3.6) > .72 ? (y < 0 ? IJ[4] : IJ[2]) : IJ[y < 0 ? 0 : 1]); p.rect(12, 5, 7, 2, '#8f5a42').rect(12, 5, 7, 1, '#c98f5a'); })],
    [doe(18, 14, p => { for (let y = 0; y < 10; y++) p.rect(2 + (y >> 2), 2 + y, 13, 1, y < 1 ? ROEST[3] : y > 8 ? ROEST[0] : ROEST[R(y >> 1, 1, 841) > .5 ? 2 : 1]); p.rect(5, 4, 2, 2, IJ[4]).rect(12, 9, 2, 2, IJ[4]).rect(9, 6, 4, 1, ROEST[0]); }), doe(20, 9, p => { for (let y = 0; y < 5; y++) p.rect(2 + (4 - y), 2 + y, 12, 1, y < 1 ? ROEST[3] : y > 3 ? ROEST[0] : ROEST[2]); p.rect(8, 3, 2, 1, IJ[4]).rect(13, 4, 2, 1, IJ[4]); })]];
  // waar ze liggen: op de hoop (vanaf het midden onder) en ernaast in het gras
  const OP = [[-8, -35], [9, -31], [-22, -24]], NEER = [[22, 13], [-13, 12], [5, 18]];
  // een houten wagenwiel, half in de hoop en met een hap eruit
  const wiel = doe(28, 28, p => { for (let y = -12; y <= 12; y++) for (let x = -12; x <= 12; x++) { const r = Math.hypot(x, y), a = Math.atan2(y, x); if (a > -.75 && a < -.1 && r > 6) continue; if (r > 8.8 && r < 12.3) p.set(14 + x, 14 + y, r > 11.4 ? '#6b4038' : x + y < -4 ? '#dba66c' : x + y < 6 ? '#b67e54' : '#8f5a42'); else if (r < 3) p.set(14 + x, 14 + y, r < 1.3 ? '#3a2430' : '#8f5a42'); else if (r <= 8.8 && (Math.abs(x) < 1 || Math.abs(y) < 1 || Math.abs(Math.abs(x) - Math.abs(y)) < 1)) p.set(14 + x, 14 + y, '#a86f4a'); } });
  const staaf = (x0, y0, x1, y1, k) => doe(66, 52, p => { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)); for (let i = 0; i <= n; i++) { const x = Math.round(x0 + (x1 - x0) * i / n), y = Math.round(y0 + (y1 - y0) * i / n); p.rect(x, y, 3, 2, k[1]).set(x, y, k[3]).set(x + 2, y + 1, k[0]); } });
  const hoop = doe(66, 52, p => { for (let y = 0; y < 26; y++) { const b = 10 + Math.pow(y / 25, .75) * 19; for (let x = -Math.round(b); x <= b; x++) { const X = 33 + x + (y >> 2) * 3, vx = Math.floor(X / 7), vy = Math.floor((y + (vx & 1) * 3) / 5), q = R(vx, vy, 842), u = X % 7, w = (y + (vx & 1) * 3) % 5, l = 2.6 - x / b * 1.1 + (w === 0 ? 1 : w === 4 ? -1.6 : 0) + (u === 0 ? -.9 : 0) + (q - .5) * 1.3, t = q > .66 ? ROEST : q > .5 ? ['#54313a', '#7d4c40', '#a86f4a', '#d29c66'] : IJ; p.set(33 + x, 24 + y, t[klem(Math.floor(l), 0, t.length - 1)]); } } });
  const ketel = doe(20, 18, p => { p.schaduwbol(9, 10, 7, 6, palet(['#2c2a40', '#3f4058', '#565c78', '#7e869b']), 3, 0); p.rect(3, 5, 12, 2, IJ[2]).rect(4, 6, 10, 1, '#1e1630').rect(15, 8, 3, 2, IJ[1]); }), spa = doe(14, 34, p => { p.rect(6, 12, 2, 20, '#a86f4a').rect(6, 12, 1, 20, '#dba66c').rect(3, 2, 8, 10, IJ[2]).rect(3, 2, 2, 10, IJ[4]).rect(9, 3, 2, 9, IJ[1]).rect(4, 11, 6, 2, IJ[1]); });
  const voetje = doe(66, 12, p => { for (const [x, h, z] of [[3, 4, 0], [6, 6, 1], [11, 3, 0], [52, 4, 1], [57, 7, 0], [61, 4, 1]]) pluk(p, x, 11, h, z); });
  const HOOP = [0, 1, 2, 3].map(n => samen(70, 60, [[staaf(40, 2, 48, 30, IJ), 2, 6], [spa, 15, 12], [staaf(52, 12, 44, 34, ROEST), 2, 6], [hoop, 2, 6], [wiel, 43, 27], [ketel, 24, 36], [staaf(5, 40, 27, 47, IJ), 2, 6], ...(n < 3 ? [[LOS[2][0], 4, 33]] : []), ...(n < 2 ? [[LOS[1][0], 34, 22]] : []), ...(n < 1 ? [[LOS[0][0], 20, 18]] : []), [voetje, 2, 47]]));
  { const [x, y] = P.schroot; L.ruim(x - 40, y - 46, 80, 66); }
  const sd = L.zet('schroot', HOOP[0], { ...altijd, b: [54, 14], oy: 56 }), leeg = D.mk(1, 1), LD = LOS.map((l, i) => L.zet('schroot', leeg, { als: () => D.S.gebied && D.S.stap && (geh().schroot || 0) > i, dx: NEER[i][0], dy: NEER[i][1], ox: l[1].width >> 1, oy: l[1].height - 2, plat: 1, schaduw: false }));
  let val = null, zinnen = ['Dat zat al los.', 'Dat ook.', 'Ik blijf er nu af.'];
  doeL('schroot', { dy: 4, r: 42, t: 'aan de hoop zitten', als: S => vrijaan(S) && !val && (geh().schroot || 0) < 3, f: () => { const h = geh(), i = h.schroot || 0; h.schroot = i + 1; val = { i, t: 0 }; ik().bol = 1; klink('kraak', P.schroot, { volume: .6, toon: 1.5 }); } }, () => 3, () => 62);
  L.tik((dt, S, M) => { const h = geh(), n = h.schroot || 0; if (sd.c !== HOOP[n]) sd.c = HOOP[n]; const [X, Y] = P.schroot;
    if (val) { const v = val, was = v.t; v.t += dt; const lang = .55, na = .28; if (was < lang && v.t >= lang) { klink('puin', P.schroot, { volume: 1, toon: 1.2 }); klink('smidslag', P.schroot, { volume: .8, toon: [1.5, 1.9, .8][v.i] }); S.fx.push({ stof: 1, x: X + NEER[v.i][0], y: Y + NEER[v.i][1], t: 0 }); } if (was < lang + na && v.t >= lang + na) klink('smidslag', P.schroot, { volume: .4, toon: 2.2 }); if (v.t > 1.2) { val = null; if (!D.praatNu()) M.denk([zinnen[v.i]]); } }
    for (let i = 0; i < 3; i++) { const d = LD[i], v = val?.i === i ? val : null, [a, b] = NEER[i]; let x = a, y = b, c = LOS[i][1], hop = 0; if (v && v.t < .55) { const u = v.t / .55; x = OP[i][0] + (a - OP[i][0]) * u; y = OP[i][1] + (b - OP[i][1]) * u * u; hop = Math.sin(u * Math.PI) * 9; if (u < .45) c = LOS[i][0]; } else if (v && v.t < .83) hop = Math.sin((v.t - .55) / .28 * Math.PI) * 4; d.c = c; d.x = Math.round(X + x - (c.width >> 1)); d.y = Math.round(Y + y - c.height + 2 - hop); verzet(d, v && v.t < .83 ? Y + 3 : 2.5); } });
  // iets dat van diepte wisselt, moet ook in de rij van D.wereld.dingen op zijn plek
  var verzet = (d, voet) => { if (d.voet === voet) return; d.voet = voet; const l = D.wereld.dingen, i = l.indexOf(d); if (i < 0) return; l.splice(i, 1); let a = 0, b = l.length; while (a < b) { const m = a + b >> 1; if (l[m].voet <= voet) a = m + 1; else b = m; } l.splice(a, 0, d); };

  // ================= 4. de koets. Links zijn de wielen eraf, dus hij hangt scheef
  const KO = ['#1f4448', '#2f6560', '#3f8074', '#63a48c'], TR = ['#8a5a34', '#c98f4a', '#f0c878'];
  const bak = dicht => { const c = doe(84, 58, p => {
      // kast met een ronde onderkant
      for (let x = 0; x < 52; x++) { const u = (x - 25.5) / 25.5, on = 43 - Math.pow(Math.abs(u), 3) * 11; for (let y = 13; y <= on; y++) p.set(18 + x, y, y > on - 2 ? KO[0] : x < 2 ? KO[3] : x > 48 ? KO[0] : y < 16 ? KO[0] : KO[R(x >> 2, y >> 1, 850) > .86 ? 1 : 2]); }
      // dak, met een randje en een ijzeren rekje voor koffers
      for (let x = -3; x < 55; x++) { const y = 9 + Math.round(Math.pow(Math.abs((x - 25.5) / 29), 4) * 3); p.rect(18 + x, y, 1, 4, '#4a3a4c').set(18 + x, y, '#8a7a8c').set(18 + x, y + 1, '#6a5a6e'); } p.rect(26, 5, 36, 1, IJ[2]); for (const x of [26, 38, 50, 61]) p.rect(x, 5, 1, 4, IJ[2]);
      p.rect(19, 29, 50, 1, TR[1]).rect(19, 30, 50, 1, KO[0]);
      // ramen links en rechts van de deur: donker, met een barst en een gordijntje
      for (const x of [22, 56]) { p.rect(x - 1, 16, 11, 11, TR[0]).rect(x, 17, 9, 9, '#2a2440').rect(x, 17, 9, 2, '#1e1630'); for (let y = 17; y < 26; y++) p.rect(x, y, y < 22 ? 3 : 2, 1, y % 3 ? '#a8505c' : '#8a3c4e'); p.rect(x + 5, 21, 1, 3, '#76b4c4').rect(x + 6, 19, 1, 2, '#76b4c4'); }
      // afgebladderde verf
      for (const [x, y, b] of [[23, 34, 4], [27, 37, 3], [59, 33, 5], [62, 36, 2]]) p.rect(x, y, b, 1, '#8f6a52').rect(x + 1, y + 1, b - 1, 1, '#7d5444');
      // de bok links, met een plank om op te zitten
      p.rect(6, 23, 11, 3, '#a86f4a').rect(6, 23, 11, 1, '#e0ac74').rect(9, 26, 2, 9, '#6b4038').rect(4, 34, 15, 3, '#855340').rect(4, 34, 15, 1, '#c08a58').rect(5, 17, 2, 7, '#855340');
      // onderstel
      p.rect(14, 42, 60, 3, '#6b4038').rect(14, 42, 60, 1, '#a86f4a');
      // deurgat, of het deurtje
      if (dicht) { p.rect(36, 15, 16, 28, KO[1]).rect(37, 16, 14, 26, KO[2]).rect(37, 16, 1, 26, KO[3]).rect(38, 17, 12, 10, TR[0]).rect(39, 18, 10, 8, '#2a2440').rect(39, 18, 10, 1, '#1e1630').rect(45, 19, 1, 4, '#76b4c4').rect(46, 18, 1, 2, '#76b4c4').rect(37, 29, 14, 1, TR[1]).rect(40, 32, 8, 7, KO[1]).rect(40, 32, 8, 1, KO[0]).rect(48, 30, 2, 2, TR[2]); }
      else { p.rect(36, 15, 16, 28, KO[0]).rect(37, 16, 14, 26, '#1e1630').rect(39, 30, 12, 4, '#8a3c4e').rect(39, 30, 12, 1, '#c8606c').rect(39, 34, 12, 5, '#5a2c40').rect(37, 39, 14, 3, '#4a3440'); }
      p.rect(37, 44, 13, 2, '#4b4f68').rect(37, 44, 13, 1, IJ[3]); });
    // scheef: links zakt hij weg
    const s = D.mk(84, 76), g = s.getContext('2d'); for (let x = 0; x < 84; x++) g.drawImage(c, x, 0, 1, 58, x, Math.round((84 - x) * .21), 1, 58); return s; };
  // het open deurtje hangt naar voren, aan de linkerkant van het gat
  const blad = doe(12, 40, p => { for (let x = 0; x < 8; x++) { const y = 2 + Math.round((7 - x) * .8); p.rect(2 + x, y, 1, 27, x < 1 ? KO[3] : x > 6 ? KO[0] : KO[1]); if (x > 1 && x < 6) p.rect(2 + x, y + 3, 1, 8, '#2a2440').set(2 + x, y + 2, TR[0]).set(2 + x, y + 11, TR[0]).set(2 + x, y + 15, TR[1]); } p.rect(3, 23, 1, 2, TR[2]); });
  const kwiel = r => doe(r * 2 + 5, r * 2 + 5, p => { const c = r + 2; for (let y = -r; y <= r; y++) for (let x = -r; x <= r; x++) { const q = Math.hypot(x, y); if (q > r - 3 && q < r + .3) p.set(c + x, c + y, q > r - .9 ? '#54363c' : x + y < 0 ? '#c98f5a' : '#8f5a42'); else if (q < 2.8) p.set(c + x, c + y, q < 1.2 ? TR[2] : '#6b4038'); else if (q <= r - 3 && (Math.abs(x) < 1 || Math.abs(y) < 1 || Math.abs(Math.abs(x) - Math.abs(y)) < 1)) p.set(c + x, c + y, '#a86f4a'); } });
  const as = doe(14, 10, p => { p.rect(2, 3, 9, 4, '#6b4038').rect(2, 3, 9, 1, '#a86f4a').rect(1, 2, 3, 6, IJ[1]).rect(1, 2, 1, 6, IJ[3]); }), onkruid = doe(96, 16, p => { for (const [x, h, z] of [[4, 5, 0], [8, 8, 1], [12, 5, 0], [16, 9, 1], [20, 6, 0], [27, 4, 1], [34, 6, 0], [47, 3, 1], [54, 5, 0], [61, 4, 1], [82, 6, 0], [87, 4, 1]]) pluk(p, x, 15, h, z); p.rect(3, 8, 3, 2, '#fff4d8').set(4, 8, '#f4b63c').rect(86, 9, 3, 2, '#f7a0b0').set(87, 9, '#fff0c8'); });
  const KOETS = [0, 1].map(d => samen(96, 78, [[kwiel(11), 61, 48], [bak(d), 6, 3], [as, 14, 63], ...(d ? [] : [[blad, 33, 32]]), [onkruid, 0, 57]]));
  { const [x, y] = P.koets; L.ruim(x - 48, y - 66, 96, 76); }
  const kd = L.zet('koets', KOETS[0], { ...altijd, b: [76, 18], oy: 72 }); let kw = 0;
  doeL('koets', { dx: -2, dy: 6, r: 32, t: 'deurtje dichtdoen', als: S => vrijaan(S) && !geh().koets, f: (S, M) => { const h = geh(); h.koets = 1; h.koetskeer = (h.koetskeer || 0) + 1; S.ik.r = 'boven'; S.ik.links = false; kd.c = KOETS[1]; klink('deur', P.koets, { volume: .7, toon: 1.3 }); M.denk(['Zo. Netjes.', 'Die had ik toch dichtgedaan?', 'Hij staat gewoon liever open.'], 'landkoets'); } }, () => 3, () => 80);
  // pas weer open als niemand het ziet: ver weg, of als je ergens anders was
  L.tik((dt, S) => { const h = geh(); if (h.koets) { const ver = Math.abs(S.ik.x - P.koets[0]) > 380 || Math.abs(S.ik.y - P.koets[1]) > 250; kw = ver ? kw + dt : 0; if (kw > 4) { h.koets = 0; kw = 0; } } const c = KOETS[h.koets ? 1 : 0]; if (kd.c !== c) kd.c = c; });

  // ================= 5. de schommel: een plank aan een touw, aan de onderste tak
  const [SX, SY] = P.schommel, TAKY = SY - 52, TOUW = 40;
  const takboom = doe(132, 122, p => { const B = 118, vx = 34; // stam, licht naar links gebogen
    for (let j = 0; j <= 66; j++) { const t = j / 66, b = 8 - t * 2.5 + (j < 7 ? (7 - j) * .9 : 0), x0 = vx - Math.sin(t * 2.6) * 4; for (let x = -Math.round(b); x <= b; x++) p.set(x0 + x, B - j, kies(BAST, 3.2 - x / b * 1.9 + (N((x + 30) / 2.2, j / 11, 861) - .5) * 3)); }
    // de lange tak naar rechts, eerst schuin omhoog en dan bijna recht
    for (let i = 0; i <= 78; i++) { const t = i / 78, y = 74 - Math.sin(Math.min(1, t * 1.5) * 1.57) * 9 + (N(i / 9, 4, 862) - .5) * 2, d = 7 - t * 4.4; for (let k = 0; k < d; k++) p.set(vx + 2 + i, y + k, kies(BAST, 4.6 - k / d * 3.4 + (R(i >> 1, k, 863) - .5))); }
    for (let i = 0; i < 12; i++) p.rect(vx + 58 + i, 66 - i, 2, 2, BAST[i & 3 ? 3 : 2]);
    [[34, 18, 17, 14], [15, 28, 14, 11], [55, 26, 17, 13], [35, 34, 19, 13], [18, 42, 14, 10], [52, 43, 15, 10], [74, 37, 14, 10], [36, 48, 13, 8], [70, 49, 12, 8], [98, 53, 13, 8], [111, 60, 11, 7], [88, 55, 10, 7]].forEach((b, i) => p.schaduwbol(b[0], b[1], b[2], b[3], GROEN, 870 + i, .3));
    for (const [x, h, z] of [[20, 5, 0], [23, 8, 1], [44, 6, 0], [47, 4, 1]]) pluk(p, x, B + 1, h, z); });
  // hoek 0 hangt stil. Het touw zit vast op (50, 2)
  const plank = h => doe(100, 54, p => { const X = Math.sin(h) * TOUW, Y = Math.cos(h) * TOUW; for (let i = 0; i <= TOUW; i++) { const x = Math.round(50 + X * i / TOUW), y = Math.round(2 + Y * i / TOUW); p.set(x, y, i % 3 ? '#e8d4a8' : '#b8946a').set(x + 1, y, i % 3 ? '#b8946a' : '#8f6a4a'); }
    for (let i = -9; i <= 9; i++) { const x = Math.round(50 + X + i), y = Math.round(2 + Y - Math.sin(h) * i * .45); p.rect(x, y, 1, 3, '#a86f4a').set(x, y, i < -7 ? '#f3cc92' : '#dba66c').set(x, y + 2, '#6b4038'); } p.rect(Math.round(50 + X + Math.sin(h) * 5) - 1, Math.round(2 + Y + 3), 3, 3, '#c4a27c').rect(Math.round(50 + X + Math.sin(h) * 5), Math.round(6 + Y + 2), 1, 2, '#e8d4a8'); });
  const PL = []; for (let i = -9; i <= 9; i++) PL.push(plank(i / 10)); L.ruim(SX - 82, SY - 112, 130, 124);
  L.zet('schommel', takboom, { ...altijd, dx: -46, dy: 0, ox: 34, oy: 118, voet: SY - 14 }); { const v = [SX - 54, SY - 9, 17, 9]; D.wereld.bots.push(v); }
  const pd = L.zet('schommel', PL[9], { ...altijd, ox: 50, oy: 54, schaduw: false, voet: SY - 13.5 });
  let sw = null; const LOOPY = SY + 6, swuit = () => { const S = D.S; if (S.zit?.land === 'schommel') S.zit = 0; if (sw?.los) S.ik.hop = 0; sw = null; if (N0.bezig === 'schommel') N0.bezig = null; };
  const zitop = (S, h) => { if (S.zit?.land !== 'schommel') S.zit = { land: 'schommel' }; Object.assign(S.zit, { x: SX + Math.sin(h) * TOUW, y: TAKY + Math.cos(h) * TOUW + 7 }); };
  doeL('schommel', { dy: 4, r: 28, t: () => sw ? 'afzetten' : 'schommelen', als: S => sw ? !sw.los : vrijaan(S), f: S => { const i = S.ik; if (!sw) { sw = { a: .22, f: 0, t: 0, x: i.x, y: i.y }; N0.bezig = 'schommel'; i.r = 'rechts'; i.links = false; zitop(S, 0); return klink('kraak', P.schommel, { volume: .6, toon: 1.1 }); }
    const goed = Math.abs(Math.sin(sw.f)) > .6; sw.a = klem(sw.a + (goed ? .16 : .04), 0, .86); i.bol = goed ? .7 : .3; klink(goed ? 'hoedop' : 'kraak', P.schommel, { volume: .5, toon: .9 + sw.a }); if (sw.a > .7) klink('blader', P.schommel, { volume: .5 }); } }, () => sw ? 80 : 4, () => sw ? WEG : 72);
  L.tik((dt, S, M) => { const i = S.ik; if (!sw) { const f = PL[9 + Math.round(Math.sin(S.t * .8) * 1.1)]; if (pd.c !== f) pd.c = f; return; } sw.t += dt; let h;
    if (!sw.los) { if (Math.hypot(i.x - sw.x, i.y - sw.y) > 8) return swuit(); sw.f += dt * 3.3; sw.a = Math.max(.1, sw.a - dt * .02); h = sw.a * Math.sin(sw.f);
      if (i.loopt || !S.zit) { // eraf, met de vaart die hij heeft. Nooit verder dan hij vrij kan staan
        const v = sw.a * Math.cos(sw.f), van = klem(SX + Math.sin(h) * TOUW, SX - 28, SX + 40), z = v < 0 ? -1 : 1, wil = 14 + Math.abs(v) * 52; let naar = van; for (let q = 0; q <= wil; q += 2) if (D.vrijNu(van + z * q, LOOPY)) naar = van + z * q; else if (q > 8) break;
        S.zit = 0; sw = { los: 1, t: 0, van, naar, z, na: h, h0: TOUW * (1 - Math.cos(h)) + 14, op: 7 + Math.abs(v) * 26, x: van, y: LOOPY }; i.x = van; i.y = LOOPY; klink('spuug', P.schommel, { volume: .7 }); } else { zitop(S, h); i.r = 'rechts'; i.links = false; } }
    if (sw.los) { const u = Math.min(1, sw.t / (.36 + sw.op / 110)); if (Math.hypot(i.x - sw.x, i.y - sw.y) > 12) return swuit(); i.x = sw.x = sw.van + (sw.naar - sw.van) * u; i.y = sw.y = LOOPY; i.r = 'rechts'; i.links = sw.z < 0; i.loopt = false; i.hop = Math.round(sw.h0 * (1 - u) + Math.sin(u * Math.PI) * sw.op); h = sw.na * Math.cos(sw.t * 5) * (1 - u * .8);
      if (u >= 1) { swuit(); i.bol = 1; if (!D.vrijNu(i.x, i.y)) [i.x, i.y] = M.zoekVrij(i.x, i.y); klink('plat', P.schommel); S.fx.push({ stof: 1, x: i.x, y: i.y, t: 0 }); } }
    pd.c = PL[9 + klem(Math.round(h * 10), -9, 9)]; });

  // ================= 6. de vogelverschrikker zonder jas. De vogel zit er al jaren op
  const kruis = doe(46, 58, p => { // twee latten, met touw om het kruis
    for (let y = 16; y < 55; y++) p.rect(21, y, 4, 1, '#855340').set(21, y, '#c08a58').set(24, y, '#54313a'); for (let x = 5; x < 41; x++) { const y = 25 + (x > 23 ? (x - 23) * .06 : 0) | 0; p.rect(x, y, 1, 4, '#a86f4a').set(x, y, '#e0ac74').set(x, y + 3, '#6b4038'); if (R(x >> 2, 1, 881) > .7) p.set(x, y + 2, '#855340'); } p.rect(20, 24, 6, 1, '#e8d4a8').rect(20, 27, 6, 1, '#c4a27c').rect(20, 29, 6, 1, '#e8d4a8');
    for (const [x, z] of [[3, 1], [39, 0]]) for (let i = 0; i < 5; i++) p.rect(x + (i & 1), 24 + i, 4, 1, i & 1 ? '#dca544' : '#ffe08a').set(z ? x - 1 : x + 5, 24 + i, i & 1 ? '#f4cd62' : '#b98036');
    // stro onder de kop, en de kop zelf: een oude zak met steken
    for (let i = 0; i < 9; i++) p.rect(18 + i, 20, 1, 3 + (i * 5) % 4, i & 1 ? '#dca544' : '#f4cd62'); p.schaduwbol(22.5, 13, 8, 8.5, palet(['#8f6a48', '#c09a6a', '#e0c090', '#f3dcb0']), 6, .06); p.rect(17, 19, 12, 2, '#8f5a34').rect(17, 19, 5, 1, '#c98f5a');
    for (const x of [18, 25]) p.set(x, 11, '#3b2a3e').set(x + 2, 11, '#3b2a3e').set(x + 1, 12, '#3b2a3e').set(x, 13, '#3b2a3e').set(x + 2, 13, '#3b2a3e'); for (let x = 0; x < 9; x++) p.set(18 + x, 16 + (x > 1 && x < 7 ? 1 : 0), '#7d4c40'); for (const x of [20, 23, 26]) p.set(x, 15, '#7d4c40').set(x, 18, '#7d4c40'); p.rect(20, 5, 1, 3, '#a8804f').rect(23, 4, 1, 4, '#a8804f').rect(25, 6, 1, 2, '#a8804f');
    for (const [x, h, z] of [[15, 5, 0], [18, 7, 1], [27, 6, 0], [31, 4, 1]]) pluk(p, x, 56, h, z); });
  const VG = { d: '#33395a', m: '#4a5480', l: '#7482b0', k: '#1a1430', w: '#fff0c8', y: '#f4b63c', p: '#c47a30' }, vogel = l => { const p = new D.Doek(18, 16); p.tekst(2, 2, l, VG); return p.rand().klaar(); };
  const zij = vogel(['...mmm.....', '..mlwkmy...', '..mmmmmyy..', '..mlmmm....', '.mmllmmm...', 'dmmmmmmm...', 'ddmmmmm....', 'dd.mmm.....', 'd...p.p....']), recht = o => vogel(['...mmmm....', '..mmmmmm...', o ? '..wkmmwk...' : '..mddmdd...', '..mmyymm...', '..llyyll...', '.mmllllmm..', '.dmmllmmd..', '.dmmmmmmd..', '...p..p....']), VB = [zij, spiegel(zij), recht(1), recht(0)];
  const SB = VB.map((v, i) => samen(46, 64, [[kruis, 0, 6], [v, i === 1 ? 29 : 28, 18]])); { const [x, y] = P.vogelschrik; L.ruim(x - 24, y - 60, 48, 70); }
  const vd = L.zet('vogelschrik', SB[0], { ...altijd, b: [12, 6], oy: 61, ox: 23 }); let keek = 0;
  doeL('vogelschrik', { dy: 6, r: 24, t: 'bekijken', als: vrijaan, f: (S, M) => M.denk(['Hij doet zijn best.', 'De vogel vindt hem aardig.'], 'landschrik') }, () => -2, () => 70);
  L.tik((dt, S) => { const i = S.ik, a = Math.hypot(i.x - P.vogelschrik[0] - 14, i.y - P.vogelschrik[1]), bij = !i.weg && a < 58; if (bij && !keek) klink('vogel', P.vogelschrik, { volume: .35, toon: .8 }); keek = bij ? 1 : a > 80 ? 0 : keek; const c = SB[bij ? S.t % 3.1 > 2.95 ? 3 : 2 : !i.weg && a < 130 ? i.x > P.vogelschrik[0] + 14 ? 0 : 1 : R(Math.floor(S.t / 2.7), 3, 882) > .5 ? 0 : 1]; if (vd.c !== c) vd.c = c; });

  // alles netjes stoppen: Gloop is weer zichtbaar, staat op de grond en kan lopen
  N0.stop = () => { if (st) { const i = ik(); steenaf(); N0.dicht?.(); void i; } if (hol) holuit(true); if (sw) { const S = D.S, los = sw.los; swuit(); if (los && !S.kamer && !D.vrijNu(S.ik.x, S.ik.y)) [S.ik.x, S.ik.y] = D.motor.zoekVrij(S.ik.x, S.ik.y); } N0.bezig = null; };
})();
