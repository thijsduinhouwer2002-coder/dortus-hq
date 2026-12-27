// Versie D: Gloop mag nergens vast komen te zitten. Staat hij in iets (een krat schoof over hem heen, er kwam iets bij) en komt hij met de pijltjes niet los, dan zet het spel hem op de dichtstbijzijnde vrije plek
(() => {
  if (!D.boekje) return;
  const M = D.motor, { S, ik } = M, neer = new Set(), LOOP = /^(w|a|s|d|arrow(up|down|left|right))$/; let x = 0, y = 0, t = 0;
  addEventListener('keydown', e => { const k = e.key.toLowerCase(); if (LOOP.test(k)) neer.add(k); }, true); addEventListener('keyup', e => neer.delete(e.key.toLowerCase()), true); addEventListener('blur', () => neer.clear());
  const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (!neer.size || S.fase !== 'spel' || S.zwart || S.zit || ik.weg || D.praatNu() || Math.hypot(ik.x - x, ik.y - y) > .5 || D.vrijNu(ik.x, ik.y)) { t = 0; x = ik.x; y = ik.y; return uit; } if ((t += dt) > .4) { t = 0; [ik.x, ik.y] = M.zoekVrij(ik.x, ik.y); } return uit; };
  // iets neerleggen kan ook met een klik op de knop bij je buik
  const knop = document.getElementById('neer'); knop.addEventListener('click', () => { if (knop.classList.contains('knopje') && !D.praatNu()) D.doeQ(); });
  const stijl = document.createElement('style'); stijl.textContent = '#neer.knopje{background:#7d4048;color:#fff0cc;text-shadow:none;padding:calc(var(--p)*2) calc(var(--p)*6) calc(var(--p)*3);box-shadow:0 0 0 var(--p) #2a1420,inset 0 var(--p) 0 #a86068,inset 0 calc(var(--p)*-1) 0 #5a2a34;cursor:pointer;pointer-events:auto}#naam:empty,#neer:empty{display:none}'; document.head.append(stijl);
})();
