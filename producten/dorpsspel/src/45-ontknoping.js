// Een raadsel oplossen in een gesprek. De ander stelt een vraag, en jij kiest uit de aanwijzingen die je zelf gevonden hebt. De teksten staan in D.ONTKNOPING, daar staan ook de regels.
// D.ontknoop.start(id, { heb: [aanwijzingen die je kent], terug: true als de tweede 'later'-zin geldt, klaar: () => {}, later: () => {} }).  S.bewezen[id] = welke vragen al beantwoord zijn
(() => {
  const S = D.S, M = D.motor, O = id => D.ONTKNOPING[id], bewezen = id => ((S.bewezen ||= {})[id] ||= []);
  // klaar om te beginnen: bij elke vraag minstens een aanwijzing die klopt
  const kan = (id, heb) => O(id).vragen.every(v => heb.some(a => O(id).aanwijzing[a]?.past === v.id));
  // hooguit vier knoppen, met minstens een goede. De goede staat steeds ergens anders
  const kies = (id, v, heb, weg, nr) => { const A = O(id).aanwijzing, over = heb.filter(a => A[a] && !weg.includes(a)), goed = over.filter(a => A[a].past === v.id), mis = over.filter(a => A[a].past !== v.id), m = mis.slice(0, Math.max(2, 4 - goed.length)), l = [...goed.slice(0, 4 - m.length), ...m], d = l.length ? (nr * 2 + weg.length + 1) % l.length : 0; return [...l.slice(d), ...l.slice(0, d)]; };
  // Elke aanwijzing zeg je hooguit een keer. Wat je al zei staat in S.bewezen[id + 'gezegd'] en komt niet terug, ook niet bij de volgende vraag.
  // Zei je iets te vroeg dat pas bij de volgende vraag klopt, dan haalt Gloop het daar zelf weer aan. Na een fout antwoord kies je meteen verder, zonder dat de vraag opnieuw gesteld wordt
  const start = (id, o) => { const q = O(id), A = q.aanwijzing, B = bewezen(id), heb = o.heb, gezegd = (S.bewezen[id + 'gezegd'] ||= []); S.bewezen[id + 'begin'] ||= 0;
    const stap = zin => { const nr = q.vragen.findIndex(v => !B.includes(v.id)), v = q.vragen[nr]; if (!v) return M.praat(q.slot, o.klaar); const klaar = () => { B.push(v.id); stap(); };
      const al = gezegd.find(a => A[a]?.past === v.id); if (al) return M.praat([v.vraag, ['gloop', A[al].terug?.zeg || A[al].knop + '.'], [v.vraag[0], A[al].terug?.goed || A[al].goed], ...v.dus], klaar);
      let uit = ''; const weg = [...gezegd, ...heb.filter(a => B.includes(A[a]?.past))], [knop, wie, laat, bezig, terug] = q.later;
      const knoppen = kies(id, v, heb, weg, nr).map(a => { const w = A[a], goed = w.past === v.id; return [w.knop, 1, [['gloop', w.zeg], ...(goed ? [[v.vraag[0], w.goed], ...v.dus] : [])], () => { uit = a; gezegd.push(a); }]; });
      knoppen.push([knop, 1, [[wie, laat], [v.vraag[0], o.terug ? terug : bezig]], () => { uit = 'later'; }]);
      M.praat([[...(zin ? [v.vraag[0], zin] : v.vraag), knoppen]], () => { if (uit === 'later') return o.later?.(); if (A[uit].past === v.id) return klaar(); stap(A[uit].fout || q.fout[v.id]); }); };
    if (S.bewezen[id + 'begin']) return stap(); S.bewezen[id + 'begin'] = 1; M.praat(q.begin, () => stap()); };
  D.ontknoop = { start, kan, kies };
})();
