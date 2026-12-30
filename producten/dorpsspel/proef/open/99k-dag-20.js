// Versie D: dag 20 in dezelfde vorm als dag 2 tot en met 19. Zinnen: 39-(27 z's)-dag20-en.js
// De dag zelf (de klok, het propje, Ada, de affiches) blijft in src/59-w20-dag.js, de nacht in 58-nacht-10.js en 59-dictee.js. Test: test/open20.js
(() => {
  const E = D.boekje, V = D.vraag23, V20 = D.vrij20, L = D.DAG20_EN; if (!E || !V || !V20?.LIJST || !L) return;
  const M = D.motor, { S, klank } = M, H = L.hint, leeg = { zag: {}, weet: {}, plak: [0, 0, 0] }, n = () => S.vrij?.twintig || leeg, z = () => n().zag, NACHTEN = ['n10Hoed', 'n10Binnen', 'n10Terug', 'n10Slaap'], innacht = () => NACHTEN.includes(S.stap), dag20 = () => E.vrij() && (/^v20/.test(S.stap) || innacht()) && !!S.vrij.twintig, vrij = () => dag20() && S.stap === 'v20vrij', pijl = V20.pijl, f = () => n().fase;

  Object.assign(E.PIX, { d20brief: ['.wwwwwwwwww.', '.wbwbbwbbww.', '.wwwwwwwwww.', '.wbbwbbbwww.', '.wwwwwwwwww.', '.wbbbbwbwww.', '.wwwwwwwwww.', '.wwbbbwwwpp.', '..wwwwwwwp..'], d20plakker: ['............', 'wwwwwwwwww..', 'wbbwbbwbww..', '............', '..wwwwwwwwww', '..wbwbbwbbww', '............', 'wwwwwwwwww..', 'wbbbwbbwww..'], d20letter: ['.rr.r...bbb.', 'r...r..b..b.', 'r...r..b..b.', '.rrrr...bbb.', '....rr....b.', '.rr.r.r...b.', 'r..rr..b..b.', '.rr.....bb..', '............'], d20bladen: ['ww.ww..ww.ww', 'ww.ww..ww.ww', '............', 'ww..wrrw..ww', 'ww..wrww..ww', '....wwrw....', 'ww.ww..ww.ww', 'ww.ww..ww.ww', 'dddddddddddd'], d20licht: ['............', '........oo..', '........oo..', '............', 'gggggggggggg', '............', '.b...b...b..', 'bbb.bbb.bbb.', 'bbb.bbb.bbb.'], d20bord: ['dddddddddddd', 'dddddddddddd', 'ddddhhhhdddd', 'ddddhhhhdddd', 'ddddhhhhdddd', 'ddhhhhhhhhdd', 'dddddddddddd', '.bb......bb.', '.bb......bb.'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[20] = { ...Object.fromEntries([...Object.keys(L.klok).map(k => ['klok' + k, 'klok20']), ...Object.keys(L.dictee).map(k => ['dictee' + k, 'dictee20'])]), toon20: 'toon20' }; V.BEKEND.klok20 = V.BEKEND.dictee20 = V.BEKEND.toon20 = () => false;
  V.RONDES[20] = id => { const q = V.vraag(20, id), l = []; if (f() === 'lees' && id !== 'ada' && !n().tegen) l.push(q('toon20', { altijd: 1, blijft: 1, t: L.knop.toon20, als: () => true, r: () => { n().tegen = 1; return D.GESPREK.vrij20.tegen.een; } })); for (const k of ['klok', 'dictee']) if (L[k][id] && !(id === 'ada' && !z().ada20)) l.push(q(k + id, { altijd: 1, blijft: 1, t: L.knop[k + '20'], als: () => true, r: () => L[k][id] })); return [l, ...rest3(id)]; };
  // wat er uit zichzelf komt
  const gratis = id => { if (!vrij()) return null; const e = (V20.LIJST[id] || []).find(q => !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 20, e } : null; };

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V20.klaar(), doel = () => { let p = null; try { p = D.dagen[S.stap].doel?.((_, q) => ['', '', q])?.[2]; } catch (e) { /* deze stap wijst niets aan */ } return p || null; };
  const lijn = () => { if (f() === 'lees') return [[S.kamer === 'klas' ? H.klashier : H.klas, pijl('ada')]]; if (f() === 'strook') return [[H.affiche, pijl('aff20')]]; if (f() !== 'vrij') return []; return [...(z().ham ? [] : [[V20.open() ? H.ham : H.dicht, V20.open() ? pijl('prul') : pijl('dicht20')]]), [V20.open() ? H.keus : H.dicht, V20.open() ? null : pijl('dicht20')]]; };
  const NACHT = { n10Hoed: () => [[S.kamer === 'toren' ? H.hoed : H.toren, S.kamer === 'toren' ? null : doel()]], n10Binnen: () => [[H.herberg, S.oord ? doel() : [560, 624]]], n10Terug: () => [[D.n10.A7.hangt ? H.kijk : H.terug, S.kamer === 'toren' ? null : doel()]], n10Slaap: () => [[S.kamer === 'hol' ? D.DAG23_EN.hint.bedhier : H.thuis, pijl('hol')]] };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[H.eruit, deur()]], dag: lijn, binnen: () => f() === 'omloop' && S.kamer === 'toren' ? [[H.spuug, null]] : f() === 'lees' && S.kamer === 'klas' ? lijn() : [[H.eruit, deur()]], nacht: () => NACHT[S.stap]?.() || [],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol'; return [...(n().nacht ? [] : [inhol ? [H.eruit, deur()] : V20.open() ? [H.toren, pijl('toren20')] : [H.dicht, pijl('dicht20')]]), inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  V.meld(20, { naam: 'twintig', api: V20, stappen: ['v20vrij', 'v20avond', ...NACHTEN], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V20.LIJST).filter(gratis) : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, q.fase, q.plak?.join(), q.nacht, q.tegen, S.stap, S.n10?.deel, S.n10?.plek]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf opschrijft. Het propje, de twaalf tellen, het licht en de lichte plek krijgen geen melding: dat blijft stil
  const schrijf = (vlag, zin, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (E.ding(p)) return; V.brief(20, 'gloop', '', p); if (!zin) return; klank.schrijf?.(); M.meld(zin, 5); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !dag20() || S.zwart || D.praatNu() || S.straks || V20.bezig) return uit_; if (n().weet.hand?.briefje) schrijf('b_brief', '', 'd20brief'); if (n().weet.hand?.zeker) { n().zag.ada20 = 1; schrijf('b_plakker', L.brief.plakker, 'd20plakker'); } if (n().weet.hand?.dicht) schrijf('b_letter', L.brief.letter, 'd20letter'); if (n().nacht) { schrijf('b_bladen', '', 'd20bladen'); schrijf('b_licht', '', 'd20licht'); if (S.n10?.plek) schrijf('b_bord', '', 'd20bord'); } return uit_; }; }

  // ---- meteen op dag 20 beginnen
  { const oud = D.sprong.v20; D.sprong.v20 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^20/.test(k))); }; }
})();
