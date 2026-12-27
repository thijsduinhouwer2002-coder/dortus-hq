// Versie 15: keuzes die terugkomen via een ander, en elke avond een gesprekje over de stemming. Teksten in 39-zzzzzzzz-terug-en.js, test in test/terug.js
// Onthouden in S.vrij.v: naam = 'kaat' of 'stil' (noemde je Kate bij Tilda?), plafond = { 1: 'kippen' } welk gesprekje je die avond hoorde
(() => { const E = D.boekje, T = D.TERUG_EN; if (!E || !D.vraag23 || !T) return;
  const M = D.motor, { S, praat } = M, K = D.KAARS1_EN, v = () => S.vrij.v, twee = () => S.vrij.twee, drie = () => S.vrij.drie;
  // ---- dag 1: "Who told you that?"
  const keus = [['kaat', T.naam.kaat], ['stil', T.naam.stil]].map(([k, [t, a]]) => [t, 1, a, () => { v().naam = k; }]);
  K.na.truus_laatst.splice(0, 1, T.naam.zeg, [...T.naam.wie, keus]);
  // zei Kate het al, dan kan Gloop het ook gewoon vragen. Het briefje laten zien kan nog steeds
  E.vraagnaam = () => ({ k: 'naam', t: T.naam.knop, als: () => !!E.X().zei?.kaat?.['truus.laat'] && !v().truusbuiten, doe: () => { v().truusbuiten = 1; praat([['gloop', T.naam.knop], ...K.na.truus_laatst.slice(1)]); } });

  // ---- dag 2 en 3: Kate en Mina beginnen er een keer zelf over
  const G = D.vraag23.uitzichzelf, bij = (id, l) => { G[id] = [...l.map(q => ({ d: 2, door: 1, ...q })), ...(G[id] || [])]; };
  bij('kaat', [{ k: 'naamkaat', als: () => v().naam === 'kaat', l: () => T.naamkaat }, { k: 'naamstil', als: () => v().naam === 'stil', l: () => T.naamstil }]);
  bij('mina', [{ k: 'naamboos', als: () => !!v().blaam && !v().goed, l: () => T.minaboos }, { k: 'naamgoed', als: () => !!v().goed, l: () => T.minagoed }]);

  // ---- de avond: stemmen door het plafond, zodra hij in zijn hol komt. Een keer per avond
  const kippen = () => S.vrij.k.kaat > 1 || D.vrij.terug() >= 3, plek = () => !!twee()?.weet.plek.gevonden, loog = () => S.zei?.deken === 'weetniet' && !!drie()?.zag.kaatmiddag, eerlijk = () => !!drie()?.zag.kaatdeken && S.zei?.deken !== 'weetniet';
  const welk = { 1: () => v().blaam && !v().goed ? 'mina' : kippen() ? 'kippen' : 'anders', 2: () => twee().zag.kaatklaar ? 'kool' : twee().zag.bolwerkklaar ? 'bak' : 'anders', 3: () => loog() ? 'gelogen' : drie().deurvast ? 'deur' : eerlijk() ? 'eerlijk' : 'anders' };
  const AVOND = { w1vavond: 1, v2avond: 2, v3avond: 3 }; let wacht = 0;
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt), d = AVOND[S.stap]; if (S.fase !== 'spel' || !d || S.kamer !== 'hol' || !E.vrij() || v().plafond?.[d]) { wacht = 0; return uit; } if (S.zwart || S.straks || D.praatNu() || (wacht += dt) < .9) return uit;
    const k = welk[d](); (v().plafond ||= {})[d] = k; praat([...(d === 1 ? [T.plafond] : []), ...T['avond' + d][k]]); return uit; }; }
  E.plafond = welk;
})();
