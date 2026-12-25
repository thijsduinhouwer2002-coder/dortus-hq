// Een raadsel oplossen in een gesprek. De ander stelt een vraag, en jij kiest uit de aanwijzingen die je zelf gevonden hebt. De teksten staan in D.ONTKNOPING, daar staan ook de regels.
// D.ontknoop.start(id, { heb: [aanwijzingen die je kent], terug: true als de tweede 'later'-zin geldt, klaar: () => {}, later: () => {} }).  S.bewezen[id] = welke vragen al beantwoord zijn
(() => {
  const S = D.S, M = D.motor, O = id => D.ONTKNOPING[id], bewezen = id => ((S.bewezen ||= {})[id] ||= []);
  // klaar om te beginnen: bij elke vraag minstens een aanwijzing die klopt
  const kan = (id, heb) => O(id).vragen.every(v => heb.some(a => O(id).aanwijzing[a]?.past === v.id));
  // hooguit vier knoppen, met minstens een goede. De goede staat steeds ergens anders
  const kies = (id, v, heb, weg, nr) => { const A = O(id).aanwijzing, over = heb.filter(a => A[a] && !weg.includes(a)), goed = over.filter(a => A[a].past === v.id), mis = over.filter(a => A[a].past !== v.id), m = mis.slice(0, Math.max(2, 4 - goed.length)), l = [...goed.slice(0, 4 - m.length), ...m], d = l.length ? (nr * 2 + weg.length + 1) % l.length : 0; return [...l.slice(d), ...l.slice(0, d)]; };
  const start = (id, o) => { const q = O(id), A = q.aanwijzing, B = bewezen(id), heb = o.heb; S.bewezen[id + 'begin'] ||= 0;
    const vraag = weg => { const nr = q.vragen.findIndex(v => !B.includes(v.id)), v = q.vragen[nr]; if (!v) return M.praat(q.slot, o.klaar); let uit = '';
      const knoppen = kies(id, v, heb, weg, nr).map(a => { const w = A[a], goed = w.past === v.id; return [w.knop, 1, [['gloop', w.zeg], [v.vraag[0], goed ? w.goed : w.fout || q.fout[v.id]], ...(goed ? v.dus : [])], () => { uit = goed ? 'goed' : a; }]; }), [knop, wie, zin, bezig, terug] = q.later;
      knoppen.push([knop, 1, [[wie, zin], [v.vraag[0], o.terug ? terug : bezig]], () => { uit = 'later'; }]);
      M.praat([[...v.vraag, knoppen]], () => { if (uit === 'later') return o.later?.(); if (uit === 'goed') { B.push(v.id); return vraag([]); } vraag([...weg, uit]); }); };
    if (S.bewezen[id + 'begin']) return vraag([]); S.bewezen[id + 'begin'] = 1; M.praat(q.begin, () => vraag([])); };
  D.ontknoop = { start, kan, kies };
})();
