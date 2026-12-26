// Versie D: hoe het spel aanvoelt. Gloop trekt zacht op en glijdt een klein stukje uit (src/40-spel.js), en de knoppen onderin worden doorzichtig zolang er iemand onder staat
(() => {
  if (!D.boekje) return;
  const { ik, S } = D.motor, Z = D.zicht; D.zachtlopen = { v: 0, t: 0, x: 0, y: 0 };
  // staat dit poppetje rechtsonder in beeld, waar de knoppen zitten?
  const onder = m => { const [cx, cy] = Z.cam || [0, 0], x = (m.x - cx - Z.x) / Z.w, y = (m.y - cy - Z.y) / Z.h; return x > .48 && x < 1 && y > .88 && y < 1.08; }, hier = m => !m.binnen && !m.weg && (m.kamer || null) === S.kamer;
  let was = 0; const oud = D.teken; D.teken = (...a) => { const uit = oud(...a), nu = S.fase === 'spel' && (onder(ik) || [...S.mensen, ...(D.buren?.nu() || [])].some(m => hier(m) && onder(m))) ? 1 : 0; if (nu !== was) document.getElementById('v').classList.toggle('knopweg', !!(was = nu)); return uit; };
  const stijl = document.createElement('style'); stijl.textContent = '#boekknop,#hintknop,#pauzeknop,#kaartknop{transition:opacity .2s}.knopweg :is(#boekknop,#hintknop,#pauzeknop,#kaartknop):not(:hover){opacity:.35}'; document.head.append(stijl);
})();
