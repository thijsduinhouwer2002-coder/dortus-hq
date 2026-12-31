// Versie D: water dat na de kolen over is, kun je altijd en overal uitspugen met Q. Het houdt niets tegen, maar het hoort ook niet te blijven zitten (Thijs, 27 december)
(() => {
  if (!D.boekje) return;
  const M = D.motor, { S, ik, klank } = M;
  /* Q werkt altijd. De knop staat er alleen even: de eerste keer dat hij water binnen heeft, en nog een keer als het water nergens meer voor nodig is (Thijs, 31 december: hij bleef de hele tijd in beeld) */
  let had = 0, klus = 0, tot = 0; const toon = () => { const w = (S.w2?.water || 0) > 0, k = !!D.vrij2?.KLUS?.kool?.(); if (w && !had && !S.geleerd.waterq || w && klus && !k) { tot = S.t + 9; S.geleerd.waterq = 1; } if (!w || tot > S.t + 9) tot = 0; had = w; klus = k; return S.t < tot; };
  const weg = () => (S.w2?.water || 0) > 0 && !S.zwart && !S.zit ? { id: 'w2water', t: toon() ? 'spit out the water' : null, l: 'spit out the water', zwijg: 1, f: () => { S.w2.water = 0; ik.bol = .9; klank.plons?.(); klank.spuug?.(); } } : null;
  for (const st of Object.keys(D.dagen).filter(n => /^v([2-9]|[12]\d)/.test(n))) { const T = D.dagen[st]; if (!T || typeof T !== 'object') continue; const oud = T.spuug; T.spuug = (b, x) => oud?.call(T, b, x) || (S.vrij ? weg() : null); }
})();
