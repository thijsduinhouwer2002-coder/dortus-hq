// Versie D: een vraag per gesprek, op dag 1, 2 en 3 (inhoud/bouwklaar/EEN-VRAAG-DAG-1-3.md).
// Iemand heeft een of twee rondes van hooguit drie vragen. Je kiest er een, de andere vervallen voorgoed. De volgende ronde komt pas na een ontwikkeling: je hoorde of zag iets nieuws, je hielp iemand, of het werd avond.
// Een vraag = { k: naam, t: knop, als: () => mag hij al, doe: klaar => het gesprek }. De rondes per dag staan in 74-bord.js (dag 1) en 80-dag-2-en-3.js.
// Onthouden in S.w1b.vr['1'].bol = { op: hoe het dorp ervoor stond toen je vroeg, al: { feest: 1 } gesteld, weg: { lamp: 1 } vervallen }, S.w1b.een = 1 (een bewoner zei al dat je maar een ding mag vragen)
(() => {
  const E = D.boekje; if (!E) return;
  const M = D.motor, { S } = M, X = E.X, Z = D.EENVRAAG_EN;
  const staat = (d, id) => ((X().vr ||= {})[d] ||= {})[id] ||= { al: {}, weg: {} }, gehad = (d, id, k) => { const s = X().vr?.[d]?.[id]; return !!(s?.al[k] || s?.weg[k]); };
  // welke vragen er nu open staan. nieuw = 1 zodra het een volgende ronde is
  const open = (d, id, rondes, max = 3) => { const s = staat(d, id); /* blijft: de grote vraag van de dag ("Did you bring my blanket back?") vervalt niet als je iets anders vroeg. Hij schuift door naar het volgende gesprek */
    const kan = r => r.filter(q => q && !s.al[q.k] && !s.weg[q.k] && (!q.als || q.als())), over = kan(rondes.flat()).filter(q => q.blijft);
    if (s.op !== undefined) { if (s.op === E.ontwikkeling(id)) return over; delete s.op; s.nieuw = 1; } for (const r of rondes) { const l = kan(r).filter(q => !q.blijft); if (l.length) return [...l.slice(0, max - over.length), ...over]; } return over; };
  // een vraag stellen: de andere vervallen, en deze ronde is voorbij zodra het gesprek klaar is
  const stel = (d, id, q, l) => { const s = staat(d, id); s.al[q.k] = 1; for (const a of l) if (a !== q && !a.blijft) s.weg[a.k] = 1; X().een = 1; s.nieuw = 0; const klaar = () => { s.op = E.ontwikkeling(id); }; s.op = null; /* nooit dezelfde rij terug, ook niet als het gesprek halverwege stopt */ q.doe(); const g = D.praatNu(); if (!g) return klaar(); g.vraag = q.t; /* komt boven een kort briefje, anders weet je later niet meer waar het over ging */ const oud = g.klaar; g.klaar = (...a) => { oud?.(...a); klaar(); }; };
  // rijen voor een lijstje: [naam, knop, doen]
  const rijen = (d, id, rondes, max) => { const l = open(d, id, rondes, max); return l.map(q => [q.k, q.t, () => stel(d, id, q, l)]); };
  // de zin boven de knoppen. De allereerste keer hoort de speler dat hij maar een ding mag vragen
  const kop = (id, l, anders) => l.length > 1 && !X().een ? (X().een = 1, !/^w1/.test(S.stap) && Z.eenvraag[id + '23'] || Z.eenvraag[id] || Z.eenvraag.ander) : anders;
  E.vraag = { open, stel, rijen, kop, staat, gehad };
  E.dag1 = () => E.vrij() && /^w1/.test(S.stap);
})();
