// Versie 15: keuzes die terugkomen via een ander, en elke avond een gesprekje over de stemming. Teksten in 39-zzzzzzzz-terug-en.js, test in test/terug.js
// Onthouden in S.vrij.v: naam = 'kaat' of 'stil' (noemde je Kate bij Tilda?), plafond = { 1: 'kippen' } welk gesprekje je die avond hoorde
(() => { const E = D.boekje, T = D.TERUG_EN; if (!E || !D.vraag23 || !T) return;
  const M = D.motor, { S, praat } = M, K = D.KAARS1_EN, v = () => S.vrij.v, twee = () => S.vrij.twee, drie = () => S.vrij.drie;
  const later = () => (v().naamdag || 1) < (S.vdag || 1); /* je komt net bij Tilda vandaan: dan weet Kate het pas de volgende dag */
  // ---- dag 1: "Who told you that?"
  const keus = [['kaat', T.naam.kaat], ['stil', T.naam.stil]].map(([k, [t, a]]) => [t, 1, a, () => { v().naam = k; v().naamdag = S.vdag || 1; }]);
  K.na.truus_laatst.splice(0, 1, T.naam.zeg, [...T.naam.wie, keus]);
  // zei Kate het al, dan kan Gloop het ook gewoon vragen. Het briefje laten zien kan nog steeds
  E.vraagnaam = () => ({ k: 'naam', t: T.naam.knop, als: () => !!E.X().zei?.kaat?.['truus.laat'] && !v().truusbuiten, doe: () => { v().truusbuiten = 1; praat([['gloop', T.naam.knop], ...K.na.truus_laatst.slice(1)]); } });

  // ---- dag 2 en 3: Kate en Mina beginnen er een keer zelf over
  const G = D.vraag23.uitzichzelf, bij = (id, l) => { G[id] = [...l.map(q => ({ d: 2, door: 1, ...q })), ...(G[id] || [])]; };
  bij('kaat', [{ k: 'naammina', als: () => !!v().blaam && !v().goed && !twee().zag.naamboos, l: () => (S.vdag || 1) > 2 ? T.kaatmina.map(q => [q[0], q[1].replace(' last night.', ' the other night.')]) : T.kaatmina }, { k: 'naamkaat', als: () => v().naam === 'kaat' && later(), l: () => T.naamkaat }, { k: 'naamstil', als: () => v().naam === 'stil' && later(), l: () => T.naamstil }]);
  bij('mina', [{ k: 'naamboos', als: () => !!v().blaam && !v().goed, l: () => T.minaboos }, { k: 'naamgoed', als: () => !!v().goed, l: () => T.minagoed }]);

  // ---- de avond: stemmen door het plafond, zodra hij in zijn hol komt. Een keer per avond
  const kippen = () => S.vrij.k.kaat > 1 || D.vrij.terug() >= 3, plek = () => !!twee()?.weet.plek.gevonden, loog = () => S.zei?.deken === 'weetniet' && !!drie()?.zag.kaatmiddag, eerlijk = () => !!drie()?.zag.kaatdeken && S.zei?.deken !== 'weetniet';
  const welk = { 1: () => v().blaam && !v().goed ? 'mina' : kippen() ? 'kippen' : 'anders', 2: () => twee().zag.kaatklaar ? 'kool' : twee().zag.bolwerkklaar ? 'bak' : 'anders', 3: () => loog() ? 'gelogen' : drie().deurvast ? 'deur' : eerlijk() ? 'eerlijk' : vaak() ? 'anders' : 'stil' };
  const vaak = () => { const z = Object.keys(drie()?.zag || {}); return z.filter(k => /^(vraagsjaan|sjaan(kaas|laat))$/.test(k)).length > 1 && z.filter(k => /^vraag/.test(k)).length > 2; };
  const AVOND = { w1vavond: 1, v2avond: 2, v3avond: 3 }; let wacht = 0, rust = 0;
  /* wie al op E drukt op weg naar bed, slaat de eerste zin niet over */ const stil = e => { if (S.t < rust && S.fase === 'spel' && D.praatNu() && (e.type !== 'keydown' || /^(e| |enter)$/i.test(e.key))) { e.preventDefault(); e.stopImmediatePropagation(); } }; for (const t of ['keydown', 'pointerdown', 'click']) addEventListener(t, stil, true);
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt), d = S.stap === 'v2avond' && drie() ? 3 /* dan haal je de herberg van gisteren in */ : AVOND[S.stap]; if (S.fase !== 'spel' || !d || S.kamer !== 'hol' || !E.vrij() || v().plafond?.[d]) { wacht = 0; return uit; } if (S.zwart || S.straks || D.praatNu() || (wacht += dt) < .9) return uit;
    const k = welk[d](); (v().plafond ||= {})[d] = k; rust = S.t + 1.6; praat([...(d === 1 ? [T.plafond] : [D.RONDE18_EN.plafond]), ...T['avond' + d][k]]); return uit; }; }
  // bij wie er nog iets te halen valt: die krijgt op dag 2 een uitroepteken, tot je hem sprak
  E.naroep = () => S.stap !== 'v2vrij' ? [] : [...(E.vraagnaam().als() ? ['truus'] : []), ...(v().blaam && !v().goed && !twee().zag.naamboos ? ['mina'] : [])].filter(id => !v().sprak?.['2' + id]);
  E.plafond = welk;
  // 's avonds is zijn hol van verder weg te openen, ook als je er net naast of achter staat
  for (const st in AVOND) { const T1 = D.dagen[st], oud = T1.kansen; T1.kansen = k => oud((o, r, soort, ...a) => k(o, o === M.P.hol && soort === 'naar binnen' ? 64 : r, soort, ...a)); }
})();
