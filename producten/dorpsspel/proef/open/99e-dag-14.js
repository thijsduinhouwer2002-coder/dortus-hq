// Versie D: dag 14 in dezelfde vorm als dag 2 tot en met 13. Zinnen: 39-zzzzzzzzzzzzzzzzzzzzz-dag14-en.js
// De dag zelf (de planken, de steiger, het kaartje, het hek, het krat, de geit) blijft in src/59-w14-dag.js, 53-dag-13.js en 59-peddelen.js. Vanaf deze dag zit de haak voor versie D in src/59-w14-0basis.js, voor alle dagen tegelijk. Test: test/open14.js
// Het raadsel van vandaag blijft open. Dat hoort: het antwoord komt pas morgenvroeg.
(() => {
  const E = D.boekje, V = D.vraag23, V14 = D.vrij14, L = D.DAG14_EN; if (!E || !V || !V14?.hoofd || !L) return;
  const M = D.motor, { S, klank } = M, G = D.GESPREK.vrij14, H = L.hint, leeg = { zag: {}, weet: { water: {}, ziek: {} }, fase: '', krat: 0 }, n = () => S.vrij?.veertien || leeg, z = () => n().zag, dag14 = () => E.vrij() && /^v14/.test(S.stap) && !!S.vrij.veertien, vrij = () => dag14() && S.stap === 'v14vrij', pijl = V14.pijl;

  Object.assign(E.PIX, { d14water: ['............', '....hhhh....', '.hhhhhhhhhh.', '..hbbbbbbh..', '............', 'gg..gg..gg..', '..gg..gg..gg', '............', '.gg..gg..gg.', '...gg..gg...'], d14kaart: ['............', 'bbbbbbbbbbbb', 'bwwwwwwbwwwb', 'bwgggwbwbwwb', 'bwwwwwwbwwwb', 'bwggwbwbwbwb', 'bwwwwwbbbwwb', 'bbbbbbbbbbbb', '............'], d14hek: ['bb........bb', 'bb.b.b.b..bb', 'bbhhhhhhhhbb', 'bb.h.h.h..bb', 'bb.h.h.h..bb', 'bbhhhhhhhhbb', 'bb.h.h.h..bb', 'bb........bb'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen: eerst over boten, en na het vel over Joe
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t))), ziek = id => z().ziekjoop && L.ziek[id];
  V.ONDERWERP[14] = Object.fromEntries([...Object.keys(L.boot).map(k => ['vraag' + k, 'boot14']), ...Object.keys(L.ziek).map(k => ['ziek' + k, 'ziek14'])]); V.BEKEND.boot14 = V.BEKEND.ziek14 = () => false;
  V.RONDES[14] = id => { const q = V.vraag(14, id); return [ziek(id) ? [q('ziek' + id, { altijd: 1, t: L.knop.ziek, als: () => true, r: () => L.ziek[id] })] : L.boot[id] ? [q('vraag' + id, { altijd: 1, t: L.knop.vraag14, als: () => true, r: () => L.boot[id] })] : [], ...rest3(id)]; };

  // wat er uit zichzelf komt
  const VANZELF = { fenna: ['pontfenna', 'ziekfenna', 'elfjaar'], joop: ['doorgeven', 'ziekjoop', 'elfjaarjoop'], hank: ['hankwerkklaar'], cora: ['corawerkklaar'] }, gratis = id => { if (!vrij()) return null; for (const k of VANZELF[id] || []) { const e = V14.LIJST[id].find(q => q[0] === k); if (e && !z()[k] && e[1]()) return { k, d: 14, e, door: k === 'ziekfenna' }; } return null; };
  Object.assign(V.KLUS, {
    haal: { wie: 'hank', dag: 14, zag: 'hankwerk', mag: () => V14.LIJST.hank[0][1](), l: () => [['gloop', L.knop.haal], ...G.hankwerk], ja: () => { z().hankwerk = 1; n().krat = 1; }, loopt: () => n().krat === 1, af: () => n().krat === 2, bord: () => [...L.bord.haal, pijl('krat')] },
    pont: { wie: 'cora', dag: 14, zag: 'corawerk', mag: () => V14.LIJST.cora[0][1](), l: () => [['gloop', L.knop.pont], ...G.corawerk], ja: () => { z().corawerk = 1; }, loopt: () => !!z().corawerk && !n().geitin, af: () => !!n().geitin, bord: () => [...L.bord.pont, pijl('geit')] } }); V.KLAAR.push('haal', 'pont');

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V14.klaar();
  const lijn = () => { const f = n().fase, h = V14.hoofd(); if (f === 'klaar') return [[H.wacht, null]]; if (!h) return []; const t = V14.vaart() ? f === 'leg' ? H.terug : H.vaar : { water: H.boot, leg: H.steiger, kaart: H.kaart, hek: H.hek, vel: H.vel, ziek: H.ziek, fenna: H.fenna }[f]; return t ? [[t, pijl(h[0])]] : []; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [], alleen: () => n().fase !== 'vrij' && !['haal', 'pont'].some(k => V.KLUS[k].loopt() || V.KLUS[k].af() && !z()[V.KLUS[k].zag + 'klaar']) /* eerst de hoofdzaak, klusjes daarna */, dag: () => [...lijn(), ...(gratis('joop')?.k === 'elfjaarjoop' ? [[H.joopnog, pijl('joop')]] : [])], binnen: () => [[H.eruit, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol'; return [...(V14.fennaav() ? [[H.avond, pijl('fenna')]] : []), inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  /* het bankje zegt niet alleen nee, maar ook wat je nog kunt doen */ V14.eerst14 = () => 'It\'s too early to sit down. ' + (lijn()[0]?.[0] || H.wacht);

  V.meld(14, { naam: 'veertien', api: V14, stappen: ['v14vrij', 'v14avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? ['fenna', 'joop', 'hank', 'cora'].filter(gratis) : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, q.fase, q.steiger?.varen.heb.length, (q.steiger?.gelegd || []).length, q.krat, q.geitin ? 1 : 0, q.geduwd ? 1 : 0, V14.vaart() ? 1 : 0]; }, voorbank: () => [], antwoord: () => false });

  // in de boot staat het bord er wel, maar de pijl alleen als je om een hint vroeg
  { const T = D.dagen.v14vrij, oud = T.doel; T.doel = t => { const b = oud(t); return vrij() && V14.vaart() && b?.[2] && !S.vrij.v?.hulp ? [b[0], b[1], null, ...b.slice(3)] : b; }; }

  // ---- wat Gloop zelf opschrijft
  const schrijf = (vlag, zin, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (E.ding(p)) return; V.brief(14, 'gloop', '', p); klank.schrijf?.(); M.meld(zin, 5); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !vrij() || S.zwart || D.praatNu() || S.straks || V14.bezig) return uit_; const q = n(); if ((q.steiger?.varen.heb.length || 0) >= 5) schrijf('b_water', L.brief.water, 'd14water'); if (q.tang) schrijf('b_kaart', L.brief.kaart, 'd14kaart'); if (q.geduwd && q.kat) schrijf('b_hek', L.brief.hek, 'd14hek'); return uit_; }; }

  // ---- meteen op dag 14 beginnen
  { const oud = D.sprong.v14; D.sprong.v14 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^14/.test(k))); }; }
})();
