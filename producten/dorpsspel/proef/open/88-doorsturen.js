// Versie D: mensen sturen je soms door. Hooguit een tip tegelijk: loop je er nog achteraan, dan krijg je geen tweede. Elke tip hoor je een keer, en alleen zolang hij klopt. Geen pijl, geen doel op het bord
// Zinnen: 39-zzzzzz-doorsturen-en.js. Onthouden in S.w1b.tip = { nu, dag, op, had: { bol: 1 } }. Test: test/doorsturen.js
(() => {
  const E = D.boekje, V3 = D.vrij3, V = D.vrij, L = D.DOORSTUUR_EN; if (!E || !V3?.LIJST || !L) return;
  const M = D.motor, { S, wie } = M, G = D.GESPREK, X = E.X, v = () => S.vrij?.v || {}, zei = (id, k) => !!X()?.zei?.[id]?.[k], twee = () => S.vrij.twee, d = () => twee().weet.deken, s = () => V3.nu().weet.scharnier, dicht = () => V3.klaar() || !!s().schuur, sprak = k => !!v().sprak?.[k];
  // af = je bent er al geweest of weet het al: dan zegt niemand het meer, en is de volgende tip aan de beurt
  const TIP = {
    bol: { dag: 1, af: () => !!(S.vrij.weet.kippen.kaat || S.vrij.weet.kippen.verteld || v().kaatv || v().kring || V.terug() >= 3) }, kaat: { dag: 1, af: () => zei('prul', 'voor.prul') || zei('prul', 'kip.feest') || !!S.vrij.speur?.waar?.prul }, mina: { dag: 1, af: () => !!v().lamp?.dot },
    sjaan: { dag: 1, af: () => !!(v().kring || v().tzag || zei('truus', 'truus.laatst') || S.vrij.speur?.waar?.truus) }, prul: { dag: 1, af: () => !!v().kring || zei('otis', 'otis.vat') },
    kool: { dag: 2, af: () => !!twee().zag.teun }, bolmeel: { dag: 2, af: () => sprak('2kaat') }, riekknoop: { dag: 2, af: () => !!d().zak }, minakat: { dag: 2, af: () => !!d().kat }, truusknoop: { dag: 2, af: () => !!(d().zak || d().riek) }, prulvroeg: { dag: 2, af: () => sprak('2bol') },
    dot: { dag: 3, af: () => dicht() || !!s().hek }, dothok: { dag: 3, af: () => dicht() || !!s().hok }, truus: { dag: 3, af: () => dicht() || !!s().hamer } };
  const af = k => TIP[k].dag === 2 && !!d().opgelost || TIP[k].af(), staat = () => X().tip ||= { had: {} }, open = () => { const t = staat(); return !!t.nu && t.dag === (S.vdag || 1) && !af(t.nu); };
  const mag = k => E.vrij() && !!L[k] && !staat().had[k] && !af(k) && !open(), tip = (...l) => { const k = l.find(mag); return k ? L[k] : []; };
  // pas als de zin echt klinkt telt hij als gehoord. Kate van de kolen telt ook, al belooft ze die altijd
  const EERST = Object.keys(TIP).map(k => [k, (k === 'kool' ? L.kool.klaar : L[k])[0]]), hoor = D.gezegd; D.gezegd = (id, t) => { if (E.vrij()) for (const [k, r] of EERST) if (r[0] === id && t && r[1].startsWith(t.slice(0, 24)) && t.length > 20) Object.assign(staat(), { nu: k, dag: S.vdag || 1 }).had[k] = 1; for (const k in L.roddel) if (E.vrij() && L.roddel[k][0][0] === id && L.roddel[k][0][1].startsWith(t.slice(0, 24))) staat().had[k + '_r'] = 1; return hoor?.(id, t); };
  // na een vraag op dag 2 (80-dag-2-en-3.js)
  const NA = { bolmeel: 'bolmeel', riek: 'riekknoop', mina: 'minakat', truusknoop: 'truusknoop', prulvroeg: 'prulvroeg' };
  D.doorstuur = { tip, open, TIP, af, na: (dag, k) => dag !== 2 ? [] : L.roddel[k] ? staat().had[k + '_r'] ? [] : L.roddel[k] : NA[k] ? tip(NA[k]) : [] };
  // na het bedankje voor een klusje
  const erbij = (o, k, ...l) => { const oud = o[k]; Object.defineProperty(o, k, { configurable: true, enumerable: true, get: () => S.vrij?.v && E.vrij() ? [...oud, ...tip(...l)] : oud }); };
  for (const id of ['bol', 'kaat', 'mina', 'sjaan', 'prul']) erbij(G.w1.rond, id + 'klaar', id); erbij(G.vrij3, 'dotwerkklaar', 'dot', 'dothok'); erbij(G.vrij3, 'truusbordklaar', 'truus');
  // de veren bij Bun, waar hij het over heeft
  const VEER = [[-26, 20], [14, 28], [34, 16], [-44, 10], [2, 40], [-14, 32], [48, 30], [-40, 34]], onder = D.reis.onder; D.reis.onder = (g, cx, cy) => { onder(g, cx, cy); if (!E.vrij() || S.vdag > 1 || S.kamer || S.oord || S.vrij.weet.kippen.verteld) return; const [bx, by] = D.w1rond.PLEK.bol; VEER.forEach(([x, y], i) => { const a = Math.round(bx + x - cx), b = Math.round(by + y - cy); if (a < -8 || b < -8 || a > D.W + 8 || b > D.H + 8) return; const w = i % 2; g.fillStyle = '#9a8a7a'; g.fillRect(a, b + 1, 8, 1); g.fillStyle = '#fffaf0'; g.fillRect(a + 1, b, 7, 1); g.fillRect(a + 2 + w, b - 1, 5, 1); g.fillRect(a + 4 + w, b - 2, 3, 1); g.fillStyle = '#e0a878'; g.fillRect(a - 1, b + 1, 2, 1); }); };
})();
