// Stenen vogelbad langs de weg van de bakkerij naar Kaat. Drie mussen badderen. Kom je dichtbij, dan vliegen ze op, en als je weg bent komen ze terug.
Object.assign(D.land.PLEK, { vogelbad: [402, 490] });
(() => {
  const L = D.land, [X, Y] = L.PLEK.vogelbad, ST = ['#5a5870', '#777a90', '#9b9eae', '#c3c6ca', '#e6e4d8'], NIKS = D.mk(1, 1), ALS = () => true;
  Object.assign(D.TALEN.en.zinnen, { 'water erbij spugen': 'spit some water in', 'Nu is het weer vol. Een beetje roze.': 'There, full again. A little pink.', 'Ze vinden het lekker, denk ik.': 'I think they like it.' });
  const bad = roze => doe(36, 36, p => {
    for (let y = -4; y <= 4; y++) for (let x = -14; x <= 14; x++) { const q = Math.hypot(x / 14.4, y / 4.6); if (q <= 1) p.set(18 + x, 9 + y, q > .8 ? (y < 0 ? ST[3] : x < 4 ? ST[4] : ST[2]) : y < -1 ? '#3b7fa8' : roze && (x * 3 + y * 7 + 90) % 11 < 3 ? '#d98cc0' : '#5fb0c2'); }
    p.rect(10, 9, 6, 1, '#c8ecec').rect(19, 11, 4, 1, '#8fd4d8');
    for (let y = 0; y < 5; y++) { const b = 13 - y * 2; p.rect(18 - b, 13 + y, b * 2, 1, ST[2]).rect(18 - b, 13 + y, Math.max(2, b >> 1), 1, ST[3]).rect(18 + b - 4, 13 + y, 4, 1, ST[1]); }
    p.rect(15, 18, 7, 11, ST[2]).rect(15, 18, 2, 11, ST[3]).rect(20, 18, 2, 11, ST[1]).rect(14, 22, 9, 2, ST[3]).rect(14, 24, 9, 1, ST[0]);
    p.rect(10, 29, 17, 4, ST[1]).rect(10, 29, 17, 1, ST[3]).rect(10, 32, 17, 1, ST[0]).rect(10, 30, 3, 2, ST[2]); p.rect(12, 28, 3, 2, '#5a9e50').rect(12, 28, 1, 1, '#7dbb52').rect(21, 14, 3, 1, '#5a9e50').rect(23, 31, 3, 1, '#3f7d50'); });
  const B = [bad(false), bad(true)]; L.ruim(X - 18, Y - 14, 36, 20); const d = L.zet('vogelbad', B[0], { als: ALS, b: [18, 7] });
  // de mus: zitten, bukken, spetteren, vliegen met vleugels op en neer
  const pal = { b: '#8a5a40', d: '#5c3a34', l: '#c89468', w: '#f3e6d4', k: '#2a2038', s: '#e0a040' };
  const VORM = { zit: ['....bb..', '...bbkb.', '..bbbwws', 'ddbbdww.', '.ddddw..', '...k.k..'], buk: ['........', '..bb....', 'dbbbbb..', '.dddbbkb', '..wwwbws', '...k.k..'], spet: ['.w....w.', '...bbkb.', 'd.bbbwws', '.ddbdww.', 'dddddw.w', 'w..k.k..'], op: ['.d.d....', '.dbd.bb.', '..bdbbkb', 'ddbbbwws', '...www..', '........'], neer: ['........', '.....bb.', '..bbbbkb', 'ddbbbwws', '..dww...', '..d.....'] };
  const beeld = Object.fromEntries(Object.entries(VORM).map(([k, l]) => { const c = doe(10, 8, p => p.tekst(1, 1, l, pal)), s = D.mk(10, 8), g = s.getContext('2d'); g.translate(10, 0); g.scale(-1, 1); g.drawImage(c, 0, 0); return [k, [c, s]]; }));
  const mus = [[-9, -23, 0], [7, -22, 1], [0, -28, 0]].map(([x, y, li], i) => { const m = L.zet('vogelbad', beeld.zit[li], { als: ALS, schaduw: false, voet: Y + (i < 2 ? .4 : -.4) }); return Object.assign(m, { tx: X + x - 5, ty: Y + y - 5, x: X + x - 5, y: Y + y - 5, li, u: 0, t: i * 1.7, i }); });
  let stil = 0, vol = 0;
  L.doe('vogelbad', { t: 'water erbij spugen', dy: 4, r: 28, voor: -8, als: s => s.stap[0] !== 'n' && !vol, f: (s, M) => { vol = 90; d.c = B[1]; s.ik.bol = 1; try { window.Geluid.speel('plonsklein', { ruimte: 'dorp', volume: .6 }); } catch (e) { /* dan zonder */ } M.denk(['Nu is het weer vol. Een beetje roze.', 'Ze vinden het lekker, denk ik.']); } });
  // u: 0 op de rand, 1 helemaal weg
  L.tik((dt, s) => {
    const ik = s.ik, a = Math.hypot(ik.x - X, ik.y - Y); if (a > 520) return; if (vol > 0 && (vol -= dt) <= 0) { vol = 0; d.c = B[0]; }
    const nacht = s.stap[0] === 'n'; stil = a < 58 ? 5 : Math.max(0, stil - dt); const weg = nacht || stil > 0 && (a < 58 || mus[0].u > 0);
    for (const m of mus) { m.t += dt; const was = m.u; m.u = Math.max(0, Math.min(1, m.u + (weg ? dt / 1.1 : a > 74 ? -dt / 1.5 : 0) * (1 + m.i * .18))); if (!was && m.u && !m.i && !nacht) try { window.Geluid.speel('fladder', { ruimte: 'dorp', volume: .5 }); } catch (e) { /* dan zonder */ }
      if (m.u >= 1) { m.c = NIKS; continue; } if (m.u > 0) { const kant = [-1, 1, -1][m.i]; m.x = Math.round(m.tx + kant * m.u * (90 + m.i * 24)); m.y = Math.round(m.ty - Math.pow(m.u, .8) * 130 + Math.sin(m.t * 9) * 2); m.c = beeld[(m.t * 11 | 0) & 1 ? 'op' : 'neer'][(weg ? kant < 0 : kant > 0) ? 1 : 0]; continue; }
      m.x = m.tx; m.y = m.ty; const q = (m.t + m.i * 2.3) % 6; m.c = beeld[q < 3.2 ? 'zit' : q < 4 ? 'buk' : q < 5.1 ? (q * 9 | 0) & 1 ? 'spet' : 'buk' : 'zit'][m.li]; } });
})();
