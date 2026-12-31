// Een keer hardop: wat wil Gloop vandaag weten? Zonder bord in beeld (dat staat er alleen bij klusjes, besluit Thijs) wist een testspeler op dag 1 niet waar het over ging. Dag 4 zegt het zelf (92-dag-4.js)
(() => {
  const E = D.boekje, M = D.motor, L = D.VRIJ1_EN?.vandaag; if (!E || !L) return; const { S, ik } = M, W = D.w1rond; let t = 0;
  const oud = D.stap; D.stap = dt => { const uit = oud(dt), l = L[S.stap], v = S.vrij?.v; if (!l || !v || S.fase !== 'spel' || v.kring && S.stap === 'w1vrij' || v.vandaag?.[S.stap]) { t = 0; return uit; }
    if (S.zwart || S.kamer || S.straks?.length || D.praatNu() || W.bezig?.() || S.ballon.length || M.SCHERMEN.some(n => D[n]?.aan) || E.toont?.()) { t = 0; return uit; } if ((t += dt) < 1.2) return uit;
    (v.vandaag ||= {})[S.stap] = 1; t = 0; M.roep(ik, l, 6); return uit; };
  // E bij je eigen deur, net nadat je opstond: dan is "wachten op het bankje tot het avond is" nog geen antwoord
  for (const st of ['v2vrij', 'v3vrij', 'v4vrij']) { const T1 = D.dagen[st], v0 = T1?.vroeg; if (v0) T1.vroeg = () => S.sinds < 60 ? [L.netop] : v0(); }
  // spelen op de toetsen: een muis die toevallig boven een antwoord ligt, kleurt dat antwoord niet ook roze
  const s = document.createElement('style'); s.textContent = 'body.optoets #keuzes button{pointer-events:none}'; document.head.append(s);
  addEventListener('keydown', () => document.body.classList.add('optoets'), true); let mx = -1, my = -1; addEventListener('mousemove', e => { if (e.clientX === mx && e.clientY === my) return; mx = e.clientX; my = e.clientY; document.body.classList.remove('optoets'); }, true);
  addEventListener('mousedown', () => document.body.classList.remove('optoets'), true);
})();
