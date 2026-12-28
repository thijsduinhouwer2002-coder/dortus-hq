// Versie C van de gratis proef (vrijere dag 1). Otis slaapt met zijn hoofd op het bord, zijn pet ligt op de lege kruk. Je gaat er zelf zitten, en Piffle ziet je voor Otis aan.
// Weet je nog niet wat Piffle en Sal allebei zeiden, dan zegt hij alleen dat je niet met dat slijm moet praten. Weet je het wel, dan kun je hem vragen waar hij echt stond. De pet komt terug tot hij het gezegd heeft.
(() => {
  if (!D.dagen.w1vrij || !D.BOUW.otis) return;
  const M = D.motor, { S, ik, wie, kijk, klank, praat, zoekVrij } = M, T = D.dagen.w1vrij, KRUK = { x: 949, y: 432, hoog: 24 }, Z = D.GESPREK.vrijer1;
  const otis = () => D.buren.maak('otis'), v = () => S.vrij.v, kan = () => S.stap === 'w1vrij' && S.fase === 'spel' && S.vrij?.v && (!v().petaf || !!q) && !S.kamer && !S.oord; let q = null, rust = 0;
  const geluid = n => { try { window.Geluid?.speel?.(n, { volume: .8 }); } catch (e) { /* geluid mag ontbreken */ } };
  { const oud = D.BOUW.otis.rust; D.BOUW.otis.rust = (h, t, m) => { oud(h, t, m); if (!kan() || !m || m.id !== 'otis' || q?.wakker || rust > 0) return; for (const k of ['stap', 'wit', 'mood', 'kijk', 'adem']) delete h[k]; Object.assign(h, { zit: 1, y: 2, x: 2, leun: 3, arm: 'stok', dicht: 1, knik: Math.sin(t * 1.6) > -.3 ? 4 : 3 }); }; }
  const praatmet = (l, dan) => { const was = wie.otis; wie.otis = otis(); praat(l, () => { if (was) wie.otis = was; else delete wie.otis; dan?.(); }); };
  const weet = () => { const w = S.vrij.speur?.waar || {}; return w.prul && w.sjaan; };
  // Piffle praat. Weet je allebei de verhalen, dan kies je zelf wat je zegt, tot hij het verteld heeft
  const gesprek = dan => { if (!weet()) return praat([...Z.petbegin, ...Z.petniets], dan); const over = ['slijm', 'waar', 'stil'], T1 = { waar: Z.petwaar, slijm: Z.petslijm, stil: Z.petstil };
    const vraag = nog => { let koos = 'waar'; const z = nog ? Z.petkeusnog[0] : Z.petkeus[0]; praat([...(nog ? [] : Z.petbegin), [z[0], z[1], over.map(id => { const k = z[2].find(q => q[3] === 'pet.' + id); return [k[0], 1, T1[id], () => { koos = id; }]; })]], () => { over.splice(over.indexOf(koos), 1); if (koos !== 'waar') return vraag(1); v().petaf = 1; klank.feit?.(); dan(); }); }; vraag(0); };
  const start = () => { ik.loopt = false; S.ballon = []; q = { f: 'zit', t: 0, x: KRUK.x, y: KRUK.y + 1, vx: ik.x, vy: ik.y }; geluid('hoedop'); ik.bol = .6; D.teller?.meld(v().petn ? 'pet nog eens op' : 'eerste keer vermomd'); };
  const klaar = () => { ik.hoed = null; [ik.x, ik.y] = zoekVrij(q.vx, q.vy); v().petn++; S.vrij.zag.pet = 1; D.zet('prul', ...(D.vrijer.plek('prul') || D.vrij.PLEK.prul)); wie.prul.wacht = 0; q = null; rust = 25; if (v().petn === 1 && D.RONDE18_EN) M.meld(D.RONDE18_EN.pet, 7); };
  { const oud = T.kansen; T.kansen = k => { if (q) { k(ik, 1e7, '', () => {}, 2e7); return; } oud(k); if (kan() && rust <= 0 && !S.zwart && !D.w1rond.bezig()) k(KRUK, 36, 'zitten', start, 70, 'put on the cap'); }; }
  { const oud = T.zwijgt; T.zwijgt = m => !!q || !!oud?.(m); }
  { const oud = D.buren.nu; D.buren.nu = () => { const l = oud(); if (kan()) for (const m of l) if (m.id === 'otis') m.hoed = q?.f === 'uit' || rust > 0 && !q ? m.eigen : null; return l; }; }
  { const oud = D.stap; D.stap = dt => { if (!q && S.stap === 'w1vrij' && ik.hoed === 'platpet') ik.hoed = null; if (q && !kan()) { ik.hoed = null; q = null; }
      if (S.vrij && !kan() && D.buren.lijst.otis && !D.buren.lijst.otis.hoed) D.buren.lijst.otis.hoed = D.buren.lijst.otis.eigen; const uit = oud(dt); if (!q) { if (rust > 0 && !D.praatNu()) rust -= dt; return uit; }
      if (S.zwart) return uit; q.t += dt; const m = wie.prul, op = q.f !== 'terug' && q.f !== 'uit'; Object.assign(ik, { x: q.x, y: q.y, loopt: false, hoed: op ? 'platpet' : null }); if (D.praatNu()) return uit;
      if (q.f === 'zit') { kijk(ik, -1, 0); if (q.t > .8) { q.f = 'komt'; q.t = 0; if (m.binnen || m.kamer || Math.hypot(m.x - q.x, m.y - q.y) > 260) { const [x, y] = zoekVrij(q.x - 200, q.y + 60); Object.assign(m, { x, y, binnen: false, kamer: null, route: null }); } q.bij = zoekVrij(q.x + 30, q.y + 8); D.zet('prul', ...q.bij, 'rechts', 1, 84); } }
      else if (q.f === 'komt') { const ver = Math.hypot(m.x - q.bij[0], m.y - q.bij[1]); if (ver < 6 || q.t > 7) { if (ver >= 40) Object.assign(m, { x: q.bij[0], y: q.bij[1], route: null }); kijk(ik, m.x - ik.x, 0); kijk(m, ik.x - m.x, 0); q.f = 'praat'; gesprek(() => { q.f = 'gaat'; q.t = 0; D.zet('prul', ...(D.vrijer.plek('prul') || D.vrij.PLEK.prul)); }); } }
      else if (q.f === 'gaat') { if (q.t > 1.6) { q.wakker = 1; q.f = 'wordt'; q.t = 0; kijk(ik, -1, 0); } }
      else if (q.f === 'wordt') { if (q.t > .6) { q.f = 'otis'; praatmet(v().petn ? Z.petotisnog : Z.petotis, () => { q.f = 'terug'; q.t = 0; geluid('hoedaf'); }); } }
      else if (q.f === 'terug') { if (q.t > .6) { q.f = 'uit'; q.t = 0; } } else if (q.f === 'uit' && q.t > .3) klaar(); return uit; }; }
  D.pet = { bezig: () => !!q, start, KRUK };
  // de pet op de kruk en in de lucht, en wat er boven een slapend hoofd hangt
  { const oud = D.reis.teken; D.reis.teken = (g, cx, cy) => { oud(g, cx, cy); if (!kan()) return; const h = D.HOEDLOS.platpet || D.hoeden.platpet, o = otis();
      let px = KRUK.x, py = KRUK.y - 7, draai = 0; if (q?.f === 'waait') { const u = Math.min(1, q.t / 1.1), v = u * u * (3 - 2 * u); px += (q.x - px) * v; py += (q.y - 26 - py) * v - Math.sin(u * Math.PI) * 46; draai = Math.sin(u * Math.PI * 2) * .5; } else if (q?.f === 'terug') { const u = Math.min(1, q.t / .6); px = q.x + (o.x - q.x) * u; py = q.y - 26 + (o.y - 36 - q.y + 26) * u - Math.sin(u * Math.PI) * 24; }
      if (!q && rust <= 0 || q?.f === 'terug') { g.save(); g.translate(Math.round(px - cx), Math.round(py - (h.height >> 1) - cy)); if (draai) g.rotate(draai); g.drawImage(h, -(h.width >> 1), -(h.height >> 1)); g.restore(); }
      if (q?.f === 'waait') { g.fillStyle = '#fff6dc'; g.globalAlpha = .5; for (let i = 0; i < 6; i++) { const x = ((q.t * 420 + i * 97) % 340) - 170, y = Math.sin(q.t * 5 + i * 2) * 4 + i * 13 - 50; g.fillRect(Math.round(q.x + x - cx), Math.round(q.y + y - cy), 14, 1); } g.globalAlpha = 1; }
      if (q?.wakker || rust > 0) return; for (let i = 0; i < 2; i++) { const u = (S.t * .35 + i * .5) % 1, x = Math.round(o.x + 6 + u * 9 + Math.sin(u * 6) * 2 - cx), y = Math.round(o.y - 34 - u * 14 - cy), b = u > .5 ? 4 : 3; g.globalAlpha = 1 - u * .8; g.fillStyle = '#2a1628'; g.fillRect(x - 1, y - 1, b + 2, b + 2); g.fillStyle = '#fff6dc'; g.fillRect(x, y, b, 1); for (let j = 1; j < b - 1; j++) g.fillRect(x + b - 1 - j, y + j, 1, 1); g.fillRect(x, y + b - 1, b, 1); } g.globalAlpha = 1; }; }
})();
