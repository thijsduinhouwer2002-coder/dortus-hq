// Versie D: water dat na de kolen over is, kun je altijd en overal uitspugen met Q. Het houdt niets tegen, maar het hoort ook niet te blijven zitten (Thijs, 27 december)
(() => {
  if (!D.boekje) return;
  const M = D.motor, { S, ik, klank } = M;
  const weg = () => (S.w2?.water || 0) > 0 && !S.zwart && !S.zit ? { id: 'w2water', t: 'spit out the water', l: 'spit out the water', zwijg: 1, f: () => { S.w2.water = 0; ik.bol = .9; klank.plons?.(); klank.spuug?.(); } } : null;
  for (const st of Object.keys(D.dagen).filter(n => /^v([2-9]|[12]\d)/.test(n))) { const T = D.dagen[st]; if (!T || typeof T !== 'object') continue; const oud = T.spuug; T.spuug = (b, x) => oud?.call(T, b, x) || (S.vrij ? weg() : null); }
})();
