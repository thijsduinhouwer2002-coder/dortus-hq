// Versie D, dag 4 en 5: wat je die dag vond hoort bij wie je verdenkt. Zinnen: 39-zzzzzzzzzzzz-reden-en.js. Test: test/open5.js en test/dag4.js
// Terugdraaien: dit bestand weghalen. De haken in 46-w2-vrij.js, 50-v5-dag.js en 70-dagboek.js doen zonder dit bestand niets
// 1. Buns boek op dag 5: wie de bakkerij uit wil zonder het te lezen, leest het bij de deur. Wie er nooit was, wordt geroepen bij het bankje
// 2. Na 'Who do I suspect tonight?' kies je een briefje van vandaag als reden. Overslaan mag, en niemand zegt of het klopt. Onthouden: D.speur.nu().redenen[dag]
(() => {
  const E = D.boekje, V = D.vraag23, V5 = D.vrij5, L = D.REDEN_EN; if (!E || !V || !V5 || !L) return;
  const M = D.motor, { S, ik, praat } = M, T = D.dagen, N = D.NAMEN_EN, n = () => S.vrij?.vijf, vrij = () => E.vrij() && S.stap === 'v5vrij' && !!n(), ongelezen = () => vrij() && !n().weet.potten.boek;

  // ---- 1. het boek van Bun
  let bezig = 0; const lees = () => { if (bezig) return; bezig = 1; praat(L.boek, () => { bezig = 0; V5.lees(); }); };
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.kamer !== 'bakkerij' || D.praatNu()) { if (!D.praatNu()) bezig = 0; return uit; } if (ongelezen() && n().zag.oven && !S.zwart && !S.straks && !V5.bezig) { const d = M.kiesHier().deur; if (Math.abs(ik.x - d.x) < 26 && d.y - ik.y < 24) lees(); } return uit; }; }
  { const ok = T.v5vrij.kansen; T.v5vrij.kansen = k => ok((o, a, b, f, ...r) => k(o, a, b, o === V5.plek.BANK && ongelezen() ? () => { S.vrij.wijs = null; V5.zegen({ id: 'bol' }, V5.LIJST.bol.find(q => q[0] === 'bolroep')); } : f, ...r)); }
  { const oud = V.boek5; V.boek5 = eerst => { oud(eerst); if (eerst && !E.ding('potten')) { E.noteer('potten'); M.meld(L.opgeschreven, 5); } }; }

  // ---- 2. waarom denk ik dat?
  const zin = b => b.p ? b.t : `"${b.t}"`;
  D.reden = (id, dan) => { const d = M.vdag(), l = E.bladen().filter(b => (b.d || 1) === d), zet = b => { if (b) (D.speur.nu().redenen ||= {})[d] = zin(b); dan(); }; if (!E.vrij() || (d < 4 || d > 6) || id === 'niemand' || !l.length) return dan();
    const hand = l.find(b => b.p === 'hand'); if (hand && S.vrij.hand === id) return zet(hand); /* net zelf gekozen van wie die hand was: niet twee keer hetzelfde vragen */
    M.straks(.1, () => E.laatzien('gloop', id === 'gloop' ? D.VERDACHT.ik : N[id], zet, L.vraag, L.weetniet, d)); };
  D.redenvan = d => D.speur.nu().redenen?.[d];
})();
