// Alleen in versie B van de gratis proef (python3 build.py uit.html proef hoed): de vermomming is op dag 1 al even te zien.
// Na de kring slaapt Otis aan het dambord, met de pet op de lege kruk. Kom je langs, dan waait de pet op je hoofd en ziet Piffle je voor Otis aan. Dat gebeurt vanzelf, je kunt het niet missen als je langs het bord loopt.
// De eerste proef (inhoud/bouwklaar/PROEF-HOED-DAG-1.md) had hier een knop bij de kruk. Niemand vond die, dus die zei niets. Bewaard: S.vrij.zag.pet
(() => {
  if (!D.dagen.w1vrij || !D.BOUW.otis) return;
  const M = D.motor, { S, ik, wie, kijk, klank, praat, zoekVrij } = M, T = D.dagen.w1vrij, KRUK = { x: 949, y: 432 }, BIJ = 190;
  const Z = { piffle: [['prul', 'Good morning, Otis.'], ['gloop', '...'], ['prul', 'If you see that slime, don\'t talk to it.'], ['gloop', 'Good idea.'], ['prul', 'Finally. Somebody sensible.']], otis: [['otis', 'That\'s my cap.']] };
  const otis = () => D.buren.maak('otis'), kan = () => S.stap === 'w1vrij' && S.fase === 'spel' && S.vrij && !S.vrij.zag.pet && !S.kamer && !S.oord; let q = null, rust = 0;
  const geluid = n => { try { window.Geluid?.speel?.(n, { volume: .8 }); } catch (e) { /* geluid mag ontbreken */ } };
  // pas als Piffle los is uit het podium en nergens in gesprek, en de speler even niets anders doet
  const magnu = () => kan() && !S.zwart && !D.praatNu() && !D.hoortNu?.() && !D.speur?.raar && !S.mee && !S.zit && !M.SCHERMEN.some(n => D[n]?.aan) && document.getElementById('boek').hidden && D.w1rond.r().prul === 3 && !D.w1rond.bezig() && Math.hypot(ik.x - KRUK.x, ik.y - KRUK.y) < BIJ;
  // slapen aan het bord: kin op de borst, ogen dicht
  { const oud = D.BOUW.otis.rust; D.BOUW.otis.rust = (h, t, m) => { oud(h, t, m); if (!kan() || !m || m.id !== 'otis' || q?.wakker) return; for (const k of ['stap', 'wit', 'mood', 'kijk', 'adem']) delete h[k]; Object.assign(h, { zit: 1, y: 1, arm: 'stok', dicht: 1, knik: Math.sin(t * 1.6) > -.3 ? 1 : 0 }); }; }
  const praatmet = (l, dan) => { const was = wie.otis; wie.otis = otis(); praat(l, () => { if (was) wie.otis = was; else delete wie.otis; dan?.(); }); };
  const start = () => { ik.loopt = false; const m = wie.prul; q = { f: 'waait', t: 0, x: ik.x, y: ik.y, van: S.staat?.prul && [...S.staat.prul] }; geluid('windstoot');
    if (m.binnen || m.kamer || Math.hypot(m.x - ik.x, m.y - ik.y) > 300) { const [x, y] = zoekVrij(ik.x - 230, ik.y - 40); Object.assign(m, { x, y, binnen: false, kamer: null, route: null }); } };
  const klaar = () => { ik.hoed = null; S.vrij.zag.pet = 1; const m = wie.prul; if (q?.van) D.zet('prul', ...q.van); else D.zet('prul', null); m.wacht = 0; q = null; D.teller?.meld('pet gezien'); };
  { const oud = T.kansen; T.kansen = k => { if (q) { k(ik, 1e7, '', () => {}, 2e7); return; } oud(k); }; }
  { const oud = T.zwijgt; T.zwijgt = m => !!q || !!oud?.(m); }
  { const oud = D.buren.nu; D.buren.nu = () => { const l = oud(); if (kan()) for (const m of l) if (m.id === 'otis') m.hoed = q?.f === 'uit' ? m.eigen : null; return l; }; }
  { const oud = D.stap; D.stap = dt => { if (!q && S.stap === 'w1vrij' && ik.hoed === 'platpet') ik.hoed = null; /* afgesloten met de pet op: die ligt gewoon weer op de kruk */ if (q && !kan()) { ik.hoed = null; q = null; }
      if (S.vrij && !kan() && D.buren.lijst.otis && !D.buren.lijst.otis.hoed) D.buren.lijst.otis.hoed = D.buren.lijst.otis.eigen; const uit = oud(dt);
      if (!q) { rust = magnu() ? rust + dt : 0; if (rust > .8) { rust = 0; start(); } return uit; }
      if (S.zwart) return uit; q.t += dt; const m = wie.prul, op = q.f !== 'waait' && q.f !== 'terug' && q.f !== 'uit'; Object.assign(ik, { x: q.x, y: q.y, loopt: false, hoed: op ? 'platpet' : null }); if (D.praatNu()) return uit;
      if (q.f === 'waait') { if (q.t > 1.1) { q.f = 'komt'; q.t = 0; geluid('hoedop'); ik.bol = .6; const links = m.x < q.x; q.bij = zoekVrij(q.x + (links ? -30 : 30), q.y + 2); D.zet('prul', ...q.bij, links ? 'rechts' : 'rechts', links ? 0 : 1, 96); } }
      else if (q.f === 'komt') { const ver = Math.hypot(m.x - q.x, m.y - q.y); if (q.t > .9 && (ver < 40 || q.t > 6)) { if (ver >= 60) Object.assign(m, { x: q.bij[0], y: q.bij[1], route: null }); kijk(ik, m.x - ik.x, 0); kijk(m, ik.x - m.x, 0); q.f = 'praat'; praat(Z.piffle, () => { q.f = 'gaat'; q.t = 0; if (q.van) D.zet('prul', ...q.van); }); } }
      else if (q.f === 'gaat') { if (q.t > 1.3) { q.wakker = 1; q.f = 'wordt'; q.t = 0; kijk(ik, KRUK.x - 41 - ik.x, 0); } }
      else if (q.f === 'wordt') { if (q.t > .6) { q.f = 'otis'; praatmet(Z.otis, () => { q.f = 'terug'; q.t = 0; geluid('hoedaf'); }); } }
      else if (q.f === 'terug') { if (q.t > .6) { q.f = 'uit'; q.t = 0; } } else if (q.f === 'uit' && q.t > .3) klaar(); return uit; }; }
  // de pet op de kruk en in de lucht, en wat er boven een slapend hoofd hangt
  { const oud = D.reis.teken; D.reis.teken = (g, cx, cy) => { oud(g, cx, cy); if (!kan()) return; const h = D.HOEDLOS.platpet || D.hoeden.platpet, o = otis();
      let px = KRUK.x, py = KRUK.y - 7, draai = 0; if (q?.f === 'waait') { const u = Math.min(1, q.t / 1.1), v = u * u * (3 - 2 * u); px += (q.x - px) * v; py += (q.y - 26 - py) * v - Math.sin(u * Math.PI) * 46; draai = Math.sin(u * Math.PI * 2) * .5; } else if (q?.f === 'terug') { const u = Math.min(1, q.t / .6); px = q.x + (o.x - q.x) * u; py = q.y - 26 + (o.y - 36 - q.y + 26) * u - Math.sin(u * Math.PI) * 24; }
      if (!q || q.f === 'waait' || q.f === 'terug') { g.save(); g.translate(Math.round(px - cx), Math.round(py - (h.height >> 1) - cy)); if (draai) g.rotate(draai); g.drawImage(h, -(h.width >> 1), -(h.height >> 1)); g.restore(); }
      if (q?.f === 'waait') { g.fillStyle = '#fff6dc'; g.globalAlpha = .5; for (let i = 0; i < 6; i++) { const x = ((q.t * 420 + i * 97) % 340) - 170, y = Math.sin(q.t * 5 + i * 2) * 4 + i * 13 - 50; g.fillRect(Math.round(q.x + x - cx), Math.round(q.y + y - cy), 14, 1); } g.globalAlpha = 1; }
      if (q?.wakker) return; for (let i = 0; i < 2; i++) { const u = (S.t * .35 + i * .5) % 1, x = Math.round(o.x + 6 + u * 9 + Math.sin(u * 6) * 2 - cx), y = Math.round(o.y - 34 - u * 14 - cy), b = u > .5 ? 4 : 3; g.globalAlpha = 1 - u * .8; g.fillStyle = '#2a1628'; g.fillRect(x - 1, y - 1, b + 2, b + 2); g.fillStyle = '#fff6dc'; g.fillRect(x, y, b, 1); for (let j = 1; j < b - 1; j++) g.fillRect(x + b - 1 - j, y + j, 1, 1); g.fillRect(x, y + b - 1, b, 1); } g.globalAlpha = 1; }; }
})();
