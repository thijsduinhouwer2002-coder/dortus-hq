// Dag 15: de bel van vijf uur, nacht 7 (de mistwacht), en daarna een dag waarop niets hoeft (inhoud/bouwklaar/VRIJE-DAG-14.md, deel 6 en 7). Zinnen: 39-werkdagen9n-en.js. Basis: 59-w14-0basis.js.
// D.mistwacht: nodig(dag), begin(dag), bezig(), gezien(), terug(). Vanaf dag 15 klinkt elke ochtend om vijf uur de bel, tot je een keer opstond. Stand: S.vrij.vijftien.mist = { dag, gehad, klaar }.
// Stand van de dag in S.vrij.vijftien: fase 'haven' > 'vrij', of 'niet' > 'vrij' als je doorsliep. thuis (de helpers zijn weer in het dorp), hek (1 na het moment aan het hek), pont ('mee' | 'terug' | 'klaar'), samen.
// S.keus.fenna (gezegd, gebeld, los) en S.keus.kaartje (pet, tafel) komen uit de nacht en bepalen wat Joe en Fenna vandaag doen.
(() => {
  if (!D.vrij14 || !D.GESPREK.vrij15 || !D.sprong.n7) return;
  const M = D.motor, { S, ik, wie, afst, klank, roep, overgang, naar, praat } = M, V = D.GESPREK.vrij15, BB = D.BOEK.vrij15, DO = D.DOEL.vrij15_EN, KN = D.KNOP15, V2 = D.vrij2, H = D.gebied.haven, HV = 'haven', R = D.reis;
  const { speel, erbij } = D.dagbasis, { BANKH, HANKP } = D.vrij14.plek, HEKP = { x: 698, y: 688, kamer: HV }, BANKZIT = { x: 635, y: 512 }, BOOM = [1028, 742]; // de boom ligt aan de overkant over het pad
  if (D.TAAL !== 'nl') { const M_ = D.MIST; for (const k in D.MIST_EN) M_[k] = D.MIST_EN[k] && typeof D.MIST_EN[k] === 'object' && !Array.isArray(D.MIST_EN[k]) ? { ...M_[k], ...D.MIST_EN[k] } : D.MIST_EN[k]; Object.assign(D.DOEL, Object.fromEntries(Object.entries(D.DOEL.n7_EN).filter(([k]) => /^n7/.test(k)))); }

  const mist = () => S.vrij?.vijftien?.mist, uit = () => ['gezegd', 'gebeld', 'los'].includes(KE().fenna) ? KE().fenna : 'los', schip = () => !!mist()?.klaar && mist().dag === S.vdag && /^v\d+(vrij|avond)$/.test(S.stap);

  // ---- wie waar staat. Verhuizen doen ze pas als je het niet ziet
  const pl = {}, inbeeld = q => q && Math.abs(q[0] - ik.x) < 300 && Math.abs(q[1] - ik.y) < 170, rustig = (id, q) => { const o = pl[id]; if (!o || S.kamer !== HV || S.zwart || !inbeeld(o) && !inbeeld(q) || Math.hypot(o[0] - q[0], o[1] - q[1]) < 1) pl[id] = q; return pl[id]; };
  const samen = av => uit() === 'gezegd' && (av || !nu().samen), aanhek = () => uit() === 'gebeld' && !nu().hek, tussen = () => 21 + 15 * Math.max(0, Math.min(1, 1 - nu().t / 240)), hekt = { t: 0 };
  const joopp = av => !schip() ? av ? null : [703, 108, 'rechts', 0, HV] : samen(av) ? [Math.round(790 - (av ? 10 : tussen())), 502, 'onder', 0, HV] : aanhek() ? hekt.t > 1.4 ? [698, 684, 'rechts', 0, HV] : [684, 700, 'rechts', 0, HV] : av ? nu().hek ? [698, 684, 'rechts', 0, HV] : null : [703, 108, 'rechts', 0, HV];
  const fennap = av => !schip() ? [666, 691, 'onder', 0, HV] : samen(av) ? [Math.round(790 + (av ? 10 : tussen())), 502, 'onder', 0, HV] : aanhek() ? [738, 684, 'rechts', hekt.t > 2.7, HV] : uit() === 'los' && !nu().zag.gesmeerd ? [692, 678, 'rechts', 0, HV] : [684, 706, 'onder', 0, HV];
  const HELPERS = { kaat: [602, 484, 'onder'], prul: [628, 502, 'rechts', 1], bol: [540, 516, 'rechts'], sjaan: [702, 510, 'rechts'], mina: [536, 470, 'rechts'], truus: [672, 474, 'rechts'] };
  const plek = (id, av) => { const n = nu(); if (id === 'joop' || id === 'fenna') { const q = id === 'joop' ? joopp(av) : fennap(av); return q && (samen(av) || aanhek() ? pl[id] = q : rustig(id, q)); } if (av) return id === 'bol' ? [652, 523, 'rechts', 1, HV] : null; if (id === 'hank') return [...HANKP, 'rechts', 0, HV]; if (id === 'wim' && schip()) return [566, 640, 'rechts', 0, HV];
    if (HELPERS[id] && schip() && !n.thuis) return [...HELPERS[id].slice(0, 3), HELPERS[id][3] || 0, HV]; if (id === 'teun' && !n.zag.klep) return [1036, 698, 'rechts', 1, null]; if (id === 'prul') return [810, 426, 'onder', 0, null] /* voor het raadhuis, tussen zijn twee borden */; };
  // Joe en Fenna op de rand van de steiger, en Bun op de bank: de knieen eruit, dan zitten ze
  const STAAT = new Map() /* niet op het poppetje zelf: dat zou half in een bewaring komen */, zit = (m, ja) => { if (!m) return; const o = STAAT.get(m.id); if (!ja) { if (o) { if (m.beeld === D.d14.zitbeeld({ id: m.id, beeld: o })) m.beeld = o; STAAT.delete(m.id); } return; } if (!o) STAAT.set(m.id, m.beeld); m.beeld = D.d14.zitbeeld({ id: m.id, beeld: STAAT.get(m.id) }); };

  // ---- gesprekken
  const kade = () => schip() && nu().fase === 'haven', opkade = [['haven', kade, () => V.haven]], strand = () => { const j = buur('joop'); return j.kamer === HV && Math.abs(j.y - 108) < 30; };
  const LIJST = {
    kaat: opkade, bol: opkade, mina: opkade, truus: opkade, prul: [...opkade, ['stemming', () => nu().thuis, () => V.stemming]], teun: [['klep', () => 1, () => V.klep]],
    joop: [['samen', () => schip() && samen() && !nu().zag.samen, () => V.samen], ['nietjoop', () => !schip(), () => V.nietjoop], ['joopthuis', () => schip() && strand() && nu().zag.gekets, () => V.joopthuis, KN.thuis]],
    fenna: [['niet', () => nu().fase === 'niet', () => V.niet], ['samen', () => schip() && samen() && !nu().zag.samen, () => V.samen], ['slijm', () => schip() && uit() === 'gebeld', () => V.slijm], ['gesmeerd', () => schip() && uit() === 'los', () => V.gesmeerd]] };
  const naspreek = k => { const n = nu(); if (k === 'haven' || k === 'niet') n.fase = 'vrij'; if (k === 'samen') { M.hartje(buur('fenna')); M.hartje(buur('joop')); M.straks(.8, () => overgang(() => { n.samen = 1; pl.joop = pl.fenna = null; n.t = Math.max(n.t, 1); S.tijd += 45; D.bewaar.vast?.(); })); } if (k === 'klep') M.hartje(wie.teun); if (k === 'gesmeerd') KE().hek = 'gesmeerd'; D.bewaar.vast?.(); };
  const pontmag = () => { const n = nu(); return !n.pont && !samen() && !aanhek() && !volgend('fenna'); }, ketsmag = () => strand() && !volgend('joop');
  const ketsen = () => { S.kets ||= {}; overgang(() => D.ketsen.open({ uitkomst: schip() ? uit() : 'niet', onthoud: S.kets, demo: !S.kets.uitleg, klaar: g => { S.zwart = .49; S.zwartF = null; if (g > 0) { if (!nu().zag.gekets) M.hartje(buur('joop')); nu().zag.gekets = 1; } nu().ketszag = 1; D.bewaar.vast?.(); } })); };
  const spreek = m => { const id = m.id, n = nu(); if (S.stap === 'v15avond') { if (id === 'bol' && !n.zag.bankje) { zitten(); return true; } if (id === 'fenna' && volgend_('fenna')) return true; return false; }
    if (id === 'sjaan' && m.kamer === HV) { klank.praat('sjaan'); roep(m, D.LOS.n7.geit, 3); return true; } if (id === 'joop' && ketsmag()) { ketsen(); return true; } if (id === 'joop' && aanhek() && schip()) { klank.praat('joop'); roep(m, '...', 1.5); return true; }
    if (id === 'fenna' && pontmag()) { allen(V.pont.slice(0, 1), () => { n.pont = 'mee'; pl.fenna = null; D.bewaar.vast?.(); }); return true; } return false; };
  const volgend_ = id => { const n = nu(); if (id === 'fenna' && aanhek() && schip() && !n.zag.slijm) { allen(V.slijm, () => { n.zag.slijm = 1; D.bewaar.vast?.(); }); return true; } return false; };

  // ---- het moment aan het hek: het piept, ze kijkt om, en hij geeft haar de beker
  const durft = () => KE().kaartje === 'tafel' || nu().zag.klep || nu().zag.stemming || S.stap === 'v15avond', hektik = dt => { const n = nu(); if (!aanhek() || !schip() || S.kamer !== HV) { hekt.t = 0; return; } if (!hekt.t && n.zag.slijm && durft() && !D.praatNu() && !S.straks && !S.zwart && afst(ik, HEKP) < 130) hekt.t = .01; if (!hekt.t) return; const o = hekt.t; hekt.t += dt; const bij = q => o < q && hekt.t >= q;
    if (bij(1.8)) { KE().hek ||= 'piept'; speel('hek', 1); D.gebiedklank?.los?.hek?.({ x: 709, y: 682, kamer: HV }); roep({ x: 709, y: 660, kamer: HV }, D.v('piiep'), 1.6); } if (bij(3)) M.hartje(buur('fenna')); if (bij(4.6)) speel('glas', .5); if (bij(5.6)) M.hartje(buur('joop')); if (hekt.t > 7) { n.hek = 1; hekt.t = 0; opzij = 1; D.bewaar.vast?.(); } };

  const hekkans = k => { if (S.kamer !== HV) return; if (schip() && aanhek() && !nu().zag.slijm) k(HEKP, 44, 'praten', () => volgend_('fenna'), 41); else if (S.stap === 'v15vrij' && pontmag() && buur('fenna').x > 694) k(HEKP, 34, 'praten', () => spreek(buur('fenna')), 41, KN.pont); };

  // ---- de pont: Fenna vaart mee. De eerste zin voor vertrek, de rest aan de overkant
  const ponttik = () => { const n = nu(), h = (S.gebied ||= {}).haven ||= {}, p = H.pontstaat?.(); h.pont = n.pont ? 1 : 0; if (!p || S.kamer !== HV || S.stap !== 'v15vrij') { if (!n.pont) h.pontkant = 0; return; } if (n.pont === 'mee' || n.pont === 'terug') { const f = buur('fenna'); Object.assign(f, { x: p.x + 19, y: 674, r: p.vaart ? 'boven' : 'onder', links: false, loopt: false }); if (D.praatNu() || p.vaart) return; if (n.pont === 'mee' && p.kant === 1 && Math.abs(ik.x - p.x) < 60) allen(V.pont.slice(1), () => { n.pont = 'terug'; }); else if (n.pont === 'terug' && p.kant === 0) { n.pont = 'klaar'; pl.fenna = [f.x, f.y, 'onder', 0, HV]; D.bewaar.vast?.(); } } };

  // ---- de avond: Bun zit al op de bank, en schuift niet op
  const zitten = () => { S.zit = { ...BANKZIT }; Object.assign(ik, { x: BANKZIT.x, y: BANKZIT.y, r: 'onder', links: false, loopt: false }); klank.pak(); allen(V.bankje, () => { nu().zag.bankje = 1; S.zit = 0; [ik.x, ik.y] = M.zoekVrij(BANKZIT.x, BANKZIT.y + 16); M.hartje(wie.bol); D.bewaar.vast?.(); }); };

  const zinnetje = q => q[0].replace(/[.]?$/, '. ') + q[1], hoofd = () => { const n = nu(); if (n.fase === 'haven') return ['kade', DO.haven]; if (n.fase === 'niet') return ['fenna', DO.niet]; if (!n.ketszag && ketsmag()) return ['joop', DO.ketsen]; return null; };
  const regels = () => { const n = nu(), l = [], h = hoofd(), r = BB.regel; if (h) l.push([h[0], zinnetje(h[1])]); if (n.fase !== 'vrij') return l; if (schip()) { if (samen()) l.push(['fenna', r.samen]); else if (aanhek()) l.push(['fenna', r.slijm]); else if (uit() === 'los' && !n.zag.gesmeerd) l.push(['fenna', r.gesmeerd]); if (volgend('joop')?.[0] === 'joopthuis') l.push(['joop', r.thuis]); } if (h?.[0] !== 'joop' && !n.zag.gekets && ketsmag()) l.push(['joop', r.ketsen]); if (pontmag()) l.push(['fenna', r.pont]); if (!n.zag.klep) l.push(['teun', r.klep]); if (n.thuis && !n.zag.stemming) l.push(['prul', r.stemming]); return l; };

  const mod = D.dagbasis({
    dag: 15, naam: 'vijftien', vorige: D.vrij14, V, BB, DO, vragen: ['bel'], banken: [BANKH, V2.LAND.BANK], wis: ['fenna', 'kaartje', 'petlaat', 'beker', 'hek'], LIJST, plek, spreek, na: naspreek, regels, klaar: () => nu().fase === 'vrij',
    banktekst: 'Done for today? Sit on a bench until it\'s dark.', eerst: () => V.eerst, leeg: () => ({ fase: 'haven', mist: {} }), uur: n => Math.min(420, n.t * .8), waar: id => id === 'kade' ? inn(HV, [602, 434]) : undefined,
    bezig: () => hekt.t > 0, knop: id => id === 'joop' && S.stap === 'v15vrij' && ketsmag() ? KN.kets : id === 'fenna' && S.stap === 'v15vrij' && pontmag() ? KN.pont : '', nieuws: id => S.stap === 'v15avond' && (id === 'bol' && !nu().zag.bankje || id === 'fenna' && schip() && aanhek() && !nu().zag.slijm),
    doel: () => { const h = hoofd(); return h ? bord(h[1], h_.waar(h[0])) : bord(DO.vrij, null); },
    avregels: () => nu().zag.bankje ? [] : [['bol', zinnetje(DO.bank)]], avdoel: () => S.oord === HV && !nu().zag.bankje ? bord(DO.bank, h_.waar('bol')) : bord(DO.bed, h_.waar('hol')),
    blijf: () => S.oord === HV, avond: oord => { hekt.t = 0; pl.joop = pl.fenna = null; if (S.gebied?.haven) S.gebied.haven.pontkant = 0; if (oord === HV) { S.zit = { ...BANKZIT }; Object.assign(ik, { x: BANKZIT.x, y: BANKZIT.y, r: 'onder', links: false }); } },
    slapen: () => V.slapen, slot: () => mist()?.klaar ? D.SLOT15 : D.SLOT15_NIET,
    vorig: () => { D.sprong.v14(); const q = D.vrij14.staat(); q.fase = 'vrij'; q.steiger.varen.heb = ['palen', 'tok', 'glok', 'rammel', 'tink']; Object.assign(q, { tang: 1, geduwd: 1, kat: 1, wind: 1 }); Object.assign(q.zag, { ziekjoop: 1, ziekfenna: 1, elfjaar: 1, elfjaarjoop: 1, slapen: 1, vel: 1 }); Object.assign(q.weet, { ziek: { fenna: 3, joop: 4, tang: 1, duw: 2, open: 5 } }); KE().kaartgat = 'anker'; },
    begin: () => { hekt.t = 0; pl.joop = pl.fenna = null; delete S.kets; delete S.vrij.speur?.raar?.roeiboot; const n = nu(); n.fase = schip() ? 'haven' : 'niet'; n.thuis = schip() ? 0 : 1; const h = (S.gebied ||= {}).haven ||= {}; (h.herstel ||= {}).steiger = 2; h.pont = 0; h.pontkant = 0; delete S.vrij.veertien?.weet?.ziek?.open; },
    af: () => { hekt.t = opzij = 0; zit(buur('joop')); zit(buur('fenna')); zit(wie.bol); },
    bouw: () => { if (!H.dingen || laatst === H.dingen) return; laatst = H.dingen; const c = D.T.valboom(); erbij(H.dingen, 'v15boom', BOOM[0] - (c.width >> 1), BOOM[1] - c.height, BOOM[1], c, () => S.fase === 'spel' && !!S.vrij?.vijftien); if (H.bots) { H.bots.push([BOOM[0] - 12, BOOM[1] - c.height + 12, 24, c.height - 14]); H.herken?.(); } },
    voor: dt => { const j = buur('joop'), av = S.stap === 'v15avond', s = schip() && samen(av); zit(j, s); zit(buur('fenna'), s); zit(wie.bol, av); j.hoed = schip() && KE().petlaat ? null : 'zeepet'; /* ze staat op het dek van de pont */ if (schip() && aanhek()) Object.assign(buur('fenna'), { x: 738, y: 684, loopt: false }); if (opzij) { /* hij stapt uit de opening van het hek */ opzij = Math.max(0, opzij - dt / 1.1); pl.joop = [668 + 30 * opzij, 708 - 24 * opzij, opzij ? 'onder' : 'rechts', 0, HV]; if (opzij) Object.assign(j, { x: pl.joop[0], y: pl.joop[1], r: 'rechts', links: true, loopt: true, vb: '' }); } },
    kansen: k => hekkans(k), avkansen: k => hekkans(k),
    tik: dt => { const n = nu(); hektik(dt); if (n.fase === 'vrij' && !n.thuis && S.kamer !== HV) n.thuis = 1; if (S.kamer !== HV || D.praatNu()) return; if (schip()) { if ((mek -= dt) < 0) { mek = 7 + D.hash(S.t | 0, 1, 5) * 9; const d = { x: 572, y: 506, kamer: HV }; if (afst(d, ik) < 300) { roep(d, D.v('Mèh.'), 1.3); D.gebiedklank?.los?.geit?.(d); } } const f = buur('fenna'); if (uit() === 'los' && !n.zag.gesmeerd && (fluit -= dt) < 0) { fluit = 5.5; if (afst(f, ik) < 260) { roep(f, '♪ ♫', 1.7); speel('fluit', .4); } } } if (S.stap === 'v15avond' && S.zit && !n.zag.bankje && S.sinds > 1.6 && !S.straks && !S.zwart) zitten(); }
  });
  const h_ = mod.h, { nu, KE, weet, buur, allen, bord, inn, volgend } = h_; let mek = 2, fluit = 2, laatst = null, opzij = 0;
  Object.assign(mod, { schip, borden: () => mod.aan() && S.stap === 'v15vrij' && nu().thuis ? nu().zag.stemming ? 2 : 1 : 0, klep: () => mod.aan() && S.stap === 'v15vrij' && !S.kamer, hekt, uitkomst: uit });
  { const oud = D.stap; D.stap = dt => { const r = oud(dt); if (mod.aan() && S.fase === 'spel') ponttik(); return r; }; }

  // ================= de bel van vijf uur
  { const i = M.STAPPEN.indexOf('v15vrij'); M.STAPPEN.splice(i, 0, 'v15bel'); M.UUR.v15bel = 1735; Object.defineProperty(M.DAGVAN, 'v15bel', { enumerable: true, configurable: true, get: () => mist()?.dag || 15 }); D.DOEL.v15bel = ['', '']; }
  let bt = 0, gevraagd = 0; const ding = (v = .6) => { try { if (!D.n7.isstil()) { D.mist.klank.start(); D.mist.klank.speel('bel', { hard: v, pan: .3, dof: .6 }); } } catch (e) { /* dan stil */ } };
  const wacht = D.mistwacht = {
    nodig: dag => dag >= 15 && !!S.vrij?.vijftien && !mist()?.klaar && mist()?.gehad !== dag, bezig: () => !!mist()?.dag && !mist().klaar && /^(n7|v15bel)/.test(S.stap),
    begin: dag => { S.vrij.vijftien.mist = { dag, gehad: dag }; V2.wakkerin(dag, 'v15bel'); S.tijd = 1735; bt = gevraagd = 0; },
    gezien: () => { h_.weet('bel', 'lamp'); h_.weet('bel', 'niets'); },
    terug: () => { const m = mist(); m.klaar = 1; ik.hoed = null; ik.weg = false; if (S.oord) R.aan(null, S.oord); for (const q of ['joop', 'fenna']) delete S.deur[q]; delete wie.fenna; D['vrij' + m.dag].ochtend(); } };
  const op = () => { D.sprong.n7(); wie.fenna = buur('fenna'); M.hond.weg = true; }, slaapdoor = () => overgang(() => D['vrij' + mist().dag].ochtend());
  D.dagen.v15bel = { nietpakken: true, nietslapen: () => true, overal: true, zwijgt: () => true, doel: () => D.LEEG, kansen: k => k(ik, 1e7, '', () => {}, 2e7), tik: dt => { if (S.zwart || D.praatNu()) return; const o = bt; bt += dt; for (const q of [.8, 2.2, 3.6]) if (o < q && bt >= q) { ding(.35 + q * .1); roep({ x: 404, y: 96, kamer: 'hol' }, 'ding', 1.1); } if (bt > 4.6 && !gevraagd) { gevraagd = 1; let dan = slaapdoor; praat([['gloop', V.bel, [[V.knop[1], 1, null, () => { dan = () => overgang(op); }], [V.knop[0], 1, null]]]], () => dan()); } } };
  // Fenna hoort in de nacht in de roeiboot, ook na het laden
  { const oud = D.stap; D.stap = dt => { if (S.vrij?.vijftien) { if (/^n7/.test(S.stap)) wie.fenna ||= buur('fenna'); else if (wie.fenna === D.buren.maak('fenna') && !D.praatNu()) delete wie.fenna; } return oud(dt); }; }

  // ---- de beker in zijn hand, en daarna in de hare
  { const oud = R.teken; R.teken = (g, cx, cy) => { oud(g, cx, cy); if (!mod.aan() || S.fase !== 'spel' || S.kamer !== HV || !schip() || uit() !== 'gebeld' || S.stap === 'v15vrij' && nu().hek && !inbeeld(pl.fenna)) return; const m = buur(hekt.t > 4.6 || nu().hek ? 'fenna' : 'joop'); if (m.kamer === HV) g.drawImage(D.n7.BEKER, Math.round(m.x) - cx + (m.links ? -15 : 4), Math.round(m.y) - cy - 15); }; }
})();
