// Versie 14: de dagen aan elkaar. Dag 1 (werk in de smidse) is de reden voor dag 3 (het scharnier). Teksten in 39-zzzzzzz-oorzaak-en.js.
// Onthouden in S.vrij.v: ivoriep (hij riep het toen je langsliep) en ivobaan (je sprak hem erover)
(() => { if (!D.boekje || !D.vrij3 || !D.OORZAAK_EN) return; const M = D.motor, { S, ik } = M, E = D.boekje, T = D.OORZAAK_EN, { roep, praat, kijk, afst } = M;
  const v = () => S.vrij?.v, baan = () => !!v()?.kring || S.vrij?.k?.truus > 1, dag1 = () => S.stap === 'w1vrij' && !!v() && E.aan();
  const ivo = () => D.buren.nu().find(m => m.id === 'ivo' && !m.binnen), nog = () => dag1() && baan() && !v().ivobaan;
  // aanspreken: dit gaat voor zijn gewone praatje, maar pas als je kennis met hem maakte
  { const oud = D.dagen.w1vrij.kansen; D.dagen.w1vrij.kansen = k => { oud(k); if (!nog() || S.kamer || S.oord || S.zwart) return; const m = ivo(); if (!m || m.zegt || !kent()) return;
    k(m, 40, 'praten', () => { m.wijst = 0; kijk(m, ik.x - m.x, ik.y - m.y); E.metbuur(m, () => praat(v().ivoriep ? T.ivona : T.ivo, () => { v().ivobaan = 1; })); }, 30); }; }
  const kent = () => !!(H().klets?.ivo || H().buren?.ivo > 1), H = () => S.w1b || {};
  // langslopen: een keer, en nooit door een gesprek heen
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase !== 'spel' || !nog() || v().ivoriep || S.kamer || S.oord || S.zwart || S.straks || D.praatNu() || S.ballon.length || !kent()) return uit; const m = ivo(); if (m && afst(m, ik) < 80) { v().ivoriep = 1; kijk(m, ik.x - m.x, ik.y - m.y); roep(m, T.roept, 5); } return uit; }; }
  // dag 3
  const G = D.GESPREK.vrij3, erbij = (naam, f) => { const oud = G[naam]; Object.defineProperty(G, naam, { configurable: true, enumerable: true, get: () => f(oud) }); };
  erbij('deurkijk', l => E.aan() && S.vrij?.twee?.weet?.plek?.gevonden ? [...l, ...T.deur] : l);
  erbij('ivobekent', l => E.aan() && baan() ? l.flatMap(z => /there's no work/.test(z[1]) ? [z, ...T.bekent] : [z]) : l);
})();
