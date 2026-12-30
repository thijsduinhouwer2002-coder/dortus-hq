// Dag 25: iemand heeft plank vier eraf gezaagd, en jij wordt de brug. Daarna nacht 12, in het donker, op je rug (inhoud/bouwklaar/VRIJE-DAG-24.md, deel 5 tot 7, en N12.md). Zinnen: 39-werkdagen9y-en.js. Het dragen: 59-w24-dragen.js. Basis: 59-w14-0basis.js
// Stand in S.vrij.vijfentwintig: fase 'snee' > 'rek' > 'draag' > 'vrij', tot (hoeveel mensen er al over zijn), droeg {wie: 1}, plank (vier ligt er weer), deel (waar je in de nacht was), nacht (1: tot het licht gebleven).
// Blijft: S.keus.n12_prul ('gedragen', 'gevallen', 'gesproken') en n12_kaars ('uit'). De nacht gaat pas open na de kaarsen van dag 24 en het dragen van vandaag. Over de vierde zegt niemand iets, ook Gloop niet.
(() => {
  if (!D.vrij24 || !D.dragen) return;
  const M = D.motor, { S, ik, wie, w, P, klank, roep, zoekVrij, overgang } = M, R = D.reis, V = D.GESPREK.vrij25, BB = D.BOEK.vrij25, DO = D.DOEL.vrij25_EN, DN = D.DOEL.n12_EN, KN = D.KNOP25, HV = 'haven', DR = D.dragen, V24 = D.vrij24;
  const mee = () => !!S.vrij?.drieentwintig?.nacht, dag = () => S.stap === 'v25vrij', avond = () => S.stap === 'v25avond', f = () => nu().fase, fase = q => { nu().fase = q; S.vrij.wijs = null; S.sinds = 0; D.bewaar.vast?.(); }, open = () => !!S.vrij?.vijfentwintig && mee() && !!S.vrij.vierentwintig?.kaars && nu().tot >= 4 && !nu().nacht;
  const TIL = [P.hol.x + 46, P.hol.y + 10], PRU = [P.hol.x + 76, P.hol.y + 6], TILB = [1534, 610], KIJK = V24.KIJK, LIG = { x: 1553, y: 594 };
  let bezet = 0, oog = null; const weg = () => { if (bezet || DR.staat()) DR.weg(); bezet = 0; if (oog && D.inzoom === oog) D.inzoom = null; oog = null; if (ik.weg25) ik.weg = ik.weg25 = false; };

  const plek = (id, av) => { if (av) return id === 'truus' && open() && !bezet ? [...TILB, 'rechts', 0, null] : null; if (id === 'fenna') return [666, 691, 'onder', 0, HV]; if (id === 'joop') return [522, 392, 'onder', 0, HV]; if (!mee()) return id === 'truus' ? [...TILB, 'rechts', 0, null] : undefined; if (id === 'truus') return f() === 'snee' ? [...TIL, 'rechts', 1, null] : [...TILB, 'rechts', 0, null]; if (id === 'prul' && f() === 'snee') return [...PRU, 'rechts', 1, null]; };

  const scene = (soort, o) => { h.vast(1); overgang(() => { h.vast(0); bezet = 1; S.zit = 0; S.ballon = []; S.cam = null; ik.weg = ik.weg25 = true; oog = { x: DR.MID[0], y: DR.MID[1], w: 320 }; D.inzoom = oog; DR.begin(soort, o); }); };
  const klaarsc = dan => overgang(() => { weg(); const [x, y] = zoekVrij(LIG.x - 14, LIG.y + 2); Object.assign(ik, { x, y, r: 'rechts', links: false, loopt: false }); S.cam = null; dan?.(); });
  const draag = () => scene('dag', { past: nu().plank === 2, tot: nu().tot, palen: nu().palen, plank: () => { nu().plank = 1; }, gepast: () => { nu().plank = 2; fase('draag'); }, wie: (id, n) => { nu().tot = n; nu().droeg[id] = 1; nu().palen = DR.staat().palen.map(p => p.x); D.bewaar.vast?.(); }, klaar: () => klaarsc(() => { nu().tot = Math.max(4, nu().tot); fase('vrij'); }) });
  const rek = () => h.allen(V.rek, draag);
  const lig = () => scene('nacht', { deel: nu().deel || 0, palen: nu().palen, deelt: i => { nu().deel = i; D.bewaar.vast?.(); }, zet: (k, v) => { KE()[k] = v; }, klaar: () => { nu().nacht = 1; nu().deel = 0; D.bewaar.vast?.(); overgang(() => { weg(); mod.slaap(); }); } });

  const LIJST = { truus: [['recht', () => !mee(), () => D.GESPREK.vrij24.brugrecht]] };
  const snee = () => h.allen(V.snee, () => { h.weet('zaag', 'snee'); h.weet('zaag', 'prul'); nu().zag.snee = 1; fase('rek'); });
  const spreek = m => { if (dag() && mee() && m.id === 'truus') { if (f() === 'snee') { snee(); return true; } if (f() === 'rek' || f() === 'draag') { nu().zag.rek || nu().plank ? draag() : (nu().zag.rek = 1, rek()); return true; } } if (dag() && m.id === 'prul' && f() === 'snee' && mee()) { snee(); return true; } if (avond() && m.id === 'truus' && open()) { if (nu().zag.avond) lig(); else h.allen(V.avond, () => { nu().zag.avond = 1; }); return true; } return false; };
  const zin = q => q[0].replace(/[.]?$/, '. ') + q[1], bezig = () => f() === 'rek' || f() === 'draag';
  const mod = D.dagbasis({
    dag: 25, naam: 'vijfentwintig', vorige: V24, V, BB: { vraag: BB.vraag, weet: BB.weet }, DO: { ...DO, bed: D.DOEL.n10_EN.n10Slaap }, vragen: ['zaag'], wis: ['n12_prul', 'n12_kaars'], opvang: D.OPVANG25, LIJST, plek, spreek, klaar: () => f() === 'vrij',
    leeg: () => ({ fase: mee() ? 'snee' : 'vrij', tot: 0, droeg: {}, plank: 0, palen: [], deel: 0 }), eerst: () => f() === 'snee' ? V.eerst : V.eerstbrug, uur: n => Math.min(360, n.t * .8 + n.tot * 25), stil: () => { const q = bezet && DR.staat(); return !!bezet && !(q && (DR.knop() || !q.nacht && (q.doel || q.rekmag))); }, spel: () => !!bezet,
    waar: id => id === 'brug25' ? h.inn(null, [LIG.x + 4, LIG.y - 40]) : undefined, nieuws: id => bezet ? false : dag() ? id === 'truus' && mee() && (f() === 'snee' || bezig()) : id === 'truus' && open() && !nu().zag.avond,
    regels: () => f() === 'snee' ? [['truus', zin(DO.snee)]] : bezig() ? [['truus', zin(DO.brug)]] : [], doel: () => { if (bezet) return bordje(); return f() === 'snee' ? h.bord(DO.snee, h.waar('truus')) : bezig() ? h.bord(DO.brug, h.waar('truus')) : null; },
    avregels: () => open() ? [['brug25', zin(DO.brugavond)]] : [], avdoel: () => bezet ? D.LEEG : open() ? nu().zag.avond ? h.bord(DN.lig, h.waar('brug25')) : h.bord(DO.avond, h.waar('truus')) : null,
    slapen: () => open() ? V.slapenniet : null, slot: () => nu().nacht ? D.SLOT25 : D.SLOT25_NIET,
    vorig: () => { D.sprong.v24(); const q = V24.staat(); Object.assign(q, { fase: 'vrij', kaars: 1, warm: 1 }); Object.assign(q.zag, { pot: 1, brug: 1 }); for (const k of ['zelf', 'prul', 'sjaan', 'hij']) V24.weet('overkant', k); KE().n24_pot = 1; },
    begin: weg, af: () => { if (bezet) weg(); }, avond: () => { weg(); if (!open()) return; [ik.x, ik.y] = zoekVrij(1500, 604); ik.r = 'rechts'; S.cam = null; }, bouw: () => dingen(),
    kansen: k => { if (bezet) return blok(k); if (S.kamer) return; denk(k); }, avkansen: k => { if (bezet) return blok(k); if (S.kamer) return; if (open() && nu().zag.avond) k(LIG, 24, 'hier', lig, 40, KN.lig); else denk(k); },
    voor: () => { if (bezet) Object.assign(ik, { x: DR.MID[0], y: DR.MID[1] + 44, loopt: false }) /* iets lager, dan staat de knop in het water en niet over haar gezicht */; }, tik: () => {}
  });
  const h = mod.h, { nu, KE } = h;
  // de antwoorden van gisteren mogen vandaag nog
  const denk = k => { if (V24.nacht() && S.vrij.vierentwintig && !S.vrij.vierentwintig.warm && V24.kan()) k(KIJK, 20, 'hier', V24.kijk, 30, D.KNOP24.kijk); };
  const blok = k => { const q = DR.knop(); return k(ik, 1e7, q ? 'hier' : '', () => {}, 2e7, q ? KN[q] : undefined); }, bordje = () => { const q = DR.staat(); if (!q || q.nacht) return null; return q.rekmag ? h.bord(DO.rek, null) : q.doel === 'mina' ? h.bord([DO.mina[0], `${DO.mina[1]} ${Math.min(4, q.tel || 0)} of 4.`], null) : q.doel ? h.bord(DO[q.doel], null) : null; };
  Object.assign(mod, { dingen: () => dingen(), mee, fasenu: f, fase, open, bezet: () => !!bezet, draag, lig, LIG, waar: id => h.waar(id), weet: (a, b) => h.weet(a, b) });
  D.NACHTLIJST.push({ dag: 25, open, tekst: () => 'To the broken bridge. Somebody saws there at night.', ga: () => { M.naar('v25avond'); S.tijd = 1262; [ik.x, ik.y] = zoekVrij(1500, 604); S.cam = null; } });
  { const oud = D.stap; D.stap = dt => { const r = oud(dt); if (mod.aan() && S.fase === 'spel' && bezet) DR.stap(dt); return r; }; }

  // ================= de dingen: het stompje, plank vier, de palen, en de plank in haar handen
  const eens = {}, E = (n, g) => eens[n] || (eens[n] = g()), er = () => S.fase === 'spel' && mod.aan() && mee();
  const plankc = () => E('plank', () => doe(8, 41, p => { p.rect(0, 1, 7, 32, '#d09a68').rect(0, 1, 7, 1, '#f6d6a0').rect(6, 1, 1, 32, '#7d4c40').rect(0, 33, 7, 2, '#7d4c40'); })), stomp = () => E('stomp', () => doe(8, 41, p => { p.rect(0, 1, 2, 32, '#d09a68').rect(2, 1, 1, 32, '#fff0cc').rect(0, 33, 3, 2, '#7d4c40'); })), paalc = () => E('paal', () => doe(5, 14, p => { p.rect(0, 1, 5, 12, '#7d4c40').rect(0, 1, 2, 12, '#b07a54').rect(0, 0, 5, 2, '#e0ac74').rect(0, 12, 5, 1, '#cfeaf0'); })), houd = () => E('houd', () => doe(22, 9, p => { p.rect(0, 1, 20, 6, '#d09a68').rect(0, 1, 20, 1, '#f6d6a0').rect(0, 7, 20, 1, '#7d4c40').rect(20, 1, 1, 6, '#fff6dc'); }));
  const ook = () => er() || S.fase === 'spel' && mee() && !!S.vrij.vijfentwintig.nacht && !!D.vrij26?.aan() /* de brug blijft liggen */;
  let gezet = 0; const dingen = () => { if (gezet) return; gezet = 1; plankc(); stomp(); paalc(); houd(); const z = D.dagbasis.erbij, B = w.brug; z(w.dingen, 'v25plank', B.x + 40, B.y + 9, B.voet + .2, plankc, () => ook() && !!nu().plank); z(w.dingen, 'v25stomp', B.x + 40, B.y + 9, B.voet + .2, stomp, () => er() && !nu().plank); [52, 61, 70].forEach((x, i) => z(w.dingen, 'v25paal' + i, B.x + x, B.y + 22, B.voet + .3, paalc, () => ook() && nu().palen.length > i)); z(w.dingen, 'v25houd', TIL[0] - 23, TIL[1] - 17, TIL[1] + 1, houd, () => er() && dag() && f() === 'snee' && !wie.truus.binnen); };
  const altijd = D.dagen.altijd.teken; D.dagen.altijd.teken = (g, cx, cy) => { altijd(g, cx, cy); if (bezet && er() && !S.kamer) DR.teken(g, cx, cy); };
  // op de knop staat dezelfde toets als op het bordje. E blijft ook werken
  { const oud = D.teken; D.teken = () => { oud(); if (!bezet) return; const q = DR.knop(), t = { rek: 'Shift', vast: 'Space', los: 'Space' }[q], k = t && document.querySelector('#tip kbd'); if (k && k.textContent !== t) k.textContent = t; }; }
})();
