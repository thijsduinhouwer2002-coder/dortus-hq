// Versie D: dag 16 in dezelfde vorm als dag 2 tot en met 15. Zinnen: 39-zzzzzzzzzzzzzzzzzzzzzzz-dag16-en.js
// De dag zelf (Bobbel zoekt je, het vel, de smederij, de twee lantaarns) blijft in src/59-w16-dag.js, het rekken in 55-dag-15.js en 59-rekken.js, nacht 8 in 55-nacht-8.js en 59-ploeg.js. Test: test/open16.js
(() => {
  const E = D.boekje, V = D.vraag23, V16 = D.vrij16, L = D.DAG16_EN; if (!E || !V || !V16?.over || !L) return;
  const M = D.motor, { S, ik, klank } = M, H = L.hint, leeg = { zag: {}, weet: { wie: {} }, fase: '', pakt: {}, geoefend: 0 }, n = () => S.vrij?.zestien || leeg, z = () => n().zag, dag16 = () => E.vrij() && (/^v16/.test(S.stap) || S.vdag === 16 && /^n8/.test(S.stap)) && !!S.vrij.zestien, vrij = () => dag16() && S.stap === 'v16vrij', pijl = V16.pijl;

  Object.assign(E.PIX, { d16vel: ['.bbbbbbbbbb.', '.bhhhhhhhhb.', '.bhddhdddhb.', '.bhhhhhhhhb.', '.bhdddhddhb.', '.bhhhhhhhhb.', '.bhgghhgghb.', '.bhhhhhhhhb.', '.bbbbbbbbbb.'], d16kaat: ['............', '...hhhhhh...', '.hhwwwwwwhh.', 'hwwwbbbbwwwh', 'hwwbbhbbbwwh', 'hwwwbbbbwwwh', '.hhwwwwwwhh.', '...hhhhhh...', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vraag: wat komt er 's nachts binnen? Pas als je het vel hebt gelezen
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[16] = Object.fromEntries(Object.keys(L.nat).map(k => ['vraag' + k, 'nat16'])); V.BEKEND.nat16 = () => false;
  V.RONDES[16] = id => { const q = V.vraag(16, id); return [z().vel && L.nat[id] ? [q('vraag' + id, { altijd: 1, t: L.knop.vraag16, als: () => true, r: () => L.nat[id] })] : [], ...rest3(id)]; };

  const gratis = id => { if (!vrij()) return null; const e = (V16.LIJST[id] || []).find(q => !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 16, e } : null; };

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V16.klaar(), doel = () => { let p = null; try { p = D.dagen[S.stap].wijst?.((_, q) => ['', '', q])?.[2]; } catch (e) { /* deze stap wijst niets aan */ } return p || null; };
  let plekje = null; const schuil = () => { const q = plekje ||= V16.SCHUIL.slice().sort((a, b) => Math.hypot(a.x - ik.x, a.y - ik.y) - Math.hypot(b.x - ik.x, b.y - ik.y))[0]; return S.oord ? pijl('hol') : [q.x, q.y - 40]; };
  /* wat er bij het hok ligt, komt vannacht van pas */ const pakjes = () => ['meel', 'schaal', 'touw'].filter(k => !n().pakt?.[k]), neem = () => { const l = pakjes().filter(k => k !== 'touw'); return l.length && !S.oord ? [[H.neem, [V16.LIGT[l[0]].x, V16.LIGT[l[0]].y - 30]]] : []; };
  const lijn = () => { const f = n().fase; if (f === 'zoek') return [[H.zoek, schuil()]]; if (f === 'vel') return [[H.vel, pijl('vel')]]; if (f === 'riem') return [[H.smid, pijl('smid')]]; if (f === 'rek') return [[n().geoefend ? H.rek2 : H.rek, null]]; if (f === 'prul') return [[H.prul, pijl('prul')]]; if (f === 'lamp') { const l = V16.over().sort((a, b) => ((b === 'steiger') - (a === 'steiger')) * (S.oord === 'haven' ? 1 : -1)).map(k => [H[k], pijl(k)]); if (gratis('bol') && !S.oord) l.push([H.bol, pijl('bol')]); return l; } if (f === 'klaar') return [[H.klaar, pijl('prul')], ...neem()]; return neem(); };
  const NACHT = { n8Meld: () => [...(pakjes().length === 3 ? neem().map(q => [H.leeg, q[1]]) : []), [H.meld, doel()]], n8Terug: () => [[H.terug, doel()]] };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[H.buiten, deur()]], alleen: () => n().fase !== 'vrij', dag: lijn, binnen: () => [[n().fase === 'roep' ? H.buiten : H.eruit, deur()]], nacht: () => NACHT[S.stap]?.() || [],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol'; return [...(n().nacht ? [] : [[inhol ? H.eruit : H.doek, inhol ? deur() : pijl('doek')]]), inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  V.meld(16, { naam: 'zestien', api: V16, stappen: ['v16vrij', 'v16avond', ...Object.keys(NACHT)], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V16.LIJST).filter(gratis) : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, q.fase, q.geoefend, Object.keys(q.pakt || {}).length, S.d15?.op?.length, q.nacht, S.stap]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf opschrijft
  const schrijf = (vlag, zin, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (E.ding(p)) return; V.brief(16, 'gloop', '', p); klank.schrijf?.(); M.meld(zin, 5); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !vrij() || S.zwart || D.praatNu() || S.straks || V16.bezig) return uit_; if (z().vel) schrijf('b_vel', L.brief.vel, 'd16vel'); if (n().weet.wie?.kaat) schrijf('b_kaat', L.brief.kaat, 'd16kaat'); return uit_; }; }

  // ---- meteen op dag 16 beginnen
  { const oud = D.sprong.v16; D.sprong.v16 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^16/.test(k))); }; }
})();
