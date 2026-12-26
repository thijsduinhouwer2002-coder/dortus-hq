// PROEF, staat niet in het gewone spel: een hoed op dag 1, twintig seconden (inhoud/bouwklaar/PROEF-HOED-DAG-1.md). Aan met `python3 build.py uit.html hoed`.
// Na de kring slaapt Otis aan zijn dambord. Zijn pet ligt op de lege kruk. E bij de kruk: Gloop zit erop met de pet op, en Piffle ziet hem voor Otis aan. Een keer, zonder melding.
// Werkt het niet beter dan zonder, dan kan dit bestand in zijn geheel weg. Bewaard: S.vrij.zag.pet
(() => {
  if (!D.PROEFHOED || !D.dagen.w1vrij || !D.BOUW.otis) return;
  const M = D.motor, { S, ik, wie, P, kijk, klank, praat, zoekVrij } = M, T = D.dagen.w1vrij, KRUK = { x: 949, y: 432, hoog: 26 }, KOM = [[1010, 452], [972, 452]], WEG = [1064, 470];
  const Z = { piffle: [['prul', 'Good morning, Otis.'], ['gloop', '...'], ['prul', 'If you see that slime, don\'t talk to it.'], ['gloop', 'Good idea.'], ['prul', 'Finally. Somebody sensible.']], otis: [['otis', 'That\'s my cap.']], stoel: [['otis', 'And that\'s my chair. Bad move.']] };
  const otis = () => D.buren.maak('otis'), kan = () => S.stap === 'w1vrij' && S.fase === 'spel' && S.vrij && !S.vrij.zag.pet && !S.kamer && !S.oord; let q = null;
  // pas als Piffle los is uit het podium en nergens in gesprek: anders loopt hij langs terwijl hij nog vastzit
  const vrijeprul = () => D.w1rond.r().prul === 3 && !D.w1rond.bezig() && !D.hoortNu?.()?.wie?.includes('prul');
  // slapen aan het bord: kin op de borst, ogen dicht
  { const oud = D.BOUW.otis.rust; D.BOUW.otis.rust = (h, t, m) => { oud(h, t, m); if (!kan() || !m || m.id !== 'otis' || q?.wakker) return; for (const k of ['stap', 'wit', 'mood', 'kijk', 'adem']) delete h[k]; Object.assign(h, { zit: 1, y: 1, arm: 'stok', dicht: 1, knik: Math.sin(t * 1.6) > -.3 ? 1 : 0 }); }; }
  const praatmet = (l, dan) => { const was = wie.otis; wie.otis = otis(); praat(l, () => { if (was) wie.otis = was; else delete wie.otis; dan?.(); }); };
  const start = () => { const m = wie.prul; q = { f: 'komt', t: 0, i: 0, van: S.staat?.prul && [...S.staat.prul] }; ik.loopt = false; ik.bol = 1; klank.slok?.(); try { window.Geluid?.speel?.('hoedop', { volume: .8 }); } catch (e) { /* geluid mag ontbreken */ } ik.hoed = 'platpet'; D.zet('prul', null); Object.assign(m, { x: 1120, y: 470, binnen: false, kamer: null, route: null }); };
  const lopen = (m, [x, y], dt) => { const a = x - m.x, b = y - m.y, l = Math.hypot(a, b), s = Math.min(l, 58 * dt); m.wacht = 9; if (l < 1) { m.loopt = false; return true; } m.x += a / l * s; m.y += b / l * s; m.loopt = true; m.f = (m.f || 0) + dt * 9; kijk(m, a, b); return false; };
  const af = () => { ik.hoed = null; S.zit = 0; [ik.x, ik.y] = zoekVrij(958, 452); ik.r = 'onder'; S.vrij.zag.pet = 1; const m = wie.prul; if (q?.van) { D.zet('prul', ...q.van); } m.wacht = 0; q = null; };
  const oudk = T.kansen; T.kansen = k => { if (q) { k(ik, 1e7, '', () => {}, 2e7); return; } oudk(k); if (kan() && vrijeprul() && !S.zwart && !D.praatNu()) k(KRUK, 38, 'gaan zitten', start, 40, 'climb up'); };
  { const oud = T.zwijgt; T.zwijgt = m => !!q || !!oud?.(m); }
  { const oud = D.buren.nu; D.buren.nu = () => { const l = oud(); if (kan()) for (const m of l) if (m.id === 'otis') m.hoed = q?.wakker === 2 ? m.eigen : null; return l; }; }
  { const oud = D.stap; D.stap = dt => { if (!q && S.stap === 'w1vrij' && ik.hoed === 'platpet') ik.hoed = null; /* afgesloten met de pet op: die ligt gewoon weer op de kruk */ if (q && !kan()) { ik.hoed = null; q = null; } if (S.vrij && !kan() && D.buren.lijst.otis && !D.buren.lijst.otis.hoed) D.buren.lijst.otis.hoed = D.buren.lijst.otis.eigen; const uit = oud(dt); if (!q || S.zwart) return uit; q.t += dt; const m = wie.prul;
      Object.assign(ik, { x: KRUK.x, y: KRUK.y, r: 'rechts', links: true, loopt: false, hoed: q.wakker === 2 ? null : 'platpet' }); if (D.praatNu()) { m.wacht = 9; m.loopt = false; return uit; }
      if (q.f === 'komt') { if (q.t < .5) { m.wacht = 9; return uit; } if (lopen(m, KOM[q.i], dt) && ++q.i >= KOM.length) { q.f = 'praat'; m.r = 'rechts'; m.links = true; praat(Z.piffle, () => { q.f = 'gaat'; q.t = 0; }); } }
      else if (q.f === 'gaat') { if (lopen(m, WEG, dt) || q.t > 1.6) { q.f = 'wordt'; q.t = 0; q.wakker = 1; } }
      else if (q.f === 'wordt') { lopen(m, WEG, dt); if (q.t > .7) { q.f = 'pet'; praatmet(Z.otis, () => { q.wakker = 2; try { window.Geluid?.speel?.('hoedaf', { volume: .9 }); } catch (e) { /* idem */ } q.f = 'stoel'; q.t = 0; }); } }
      else if (q.f === 'stoel' && q.t > .5) { q.f = 'uit'; praatmet(Z.stoel, af); } return uit; }; }
  // de pet op de kruk, en wat er boven een slapend hoofd hangt
  { const oud = D.reis.teken; D.reis.teken = (g, cx, cy) => { oud(g, cx, cy); if (!kan()) return; if (!q) { const h = D.HOEDLOS.platpet || D.hoeden.platpet; g.drawImage(h, Math.round(KRUK.x - (h.width >> 1) - cx), Math.round(KRUK.y - 13 - h.height + 6 - cy)); } if (q?.wakker) return; const o = otis(); for (let i = 0; i < 2; i++) { const u = (S.t * .35 + i * .5) % 1, x = Math.round(o.x + 6 + u * 9 + Math.sin(u * 6) * 2 - cx), y = Math.round(o.y - 34 - u * 14 - cy), b = u > .5 ? 4 : 3; g.globalAlpha = 1 - u * .8; g.fillStyle = '#2a1628'; g.fillRect(x - 1, y - 1, b + 2, b + 2); g.fillStyle = '#fff6dc'; g.fillRect(x, y, b, 1); for (let j = 1; j < b - 1; j++) g.fillRect(x + b - 1 - j, y + j, 1, 1); g.fillRect(x, y + b - 1, b, 1); } g.globalAlpha = 1; }; }
})();
