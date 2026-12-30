// Dag 19: wakker worden als deurstopper, het sleuteltje (mag), wie je vannacht hielp, het touw van Riek, fluisterend vliegeren, en 's avonds de tafel aan het raam (inhoud/bouwklaar/VRIJE-DAG-18.md, deel 7 tot 10). Zinnen: 39-werkdagen9s-en.js. Basis: 59-w14-0basis.js.
// Het vel op de deur, de palen, de roeiboot, Wim die wakker wordt en het raam: 57-dag-18.js. Het vliegeren: 59-vlieger.js. De kast met vier laden: 59-dokter.js, begin 'kast'.
// Nacht 9 overgeslagen? Dan word je gewoon in je hol wakker, hangt er geen vel, vliegert de klas hardop, en zit Wim nog in zijn stoel.
// Stand in S.vrij.negentien: gepraat (Mina heeft uitgelegd), wakker (Wim doet de deur open), vlieger (dat is klaar), sleutel ('terug', 'open' of 'wim': hij plukte het er zelf af). S.d18 is hoe ver de palen en Fenna zijn.
// Blijft: S.keus.kast, kast_laden, wimzwijgt (zijn kast was open: hij zegt nooit meer iets tegen je), palen (het touw hangt), n8_af (touw, ketting, bord of bel van nacht 8 is weg).
(() => {
  if (!D.vrij18 || !D.GESPREK.vrij19 || !D.d18?.kijkin) return;
  const M = D.motor, { S, ik, wie, afst, klank, roep, zoekVrij } = M, R = D.reis, V = D.GESPREK.vrij19, V18 = D.GESPREK.vrij18, BB = D.BOEK.vrij19, DO = D.DOEL.vrij19_EN, KN = D.KNOP19, X = D.d18, VL = D.vlieger, HV = 'haven', HE = 'heuvel', K = 'akkers', KRAT = D.vrij10.plek.KRAT;
  if (D.TAAL !== 'nl') { for (const k of ['touw18', 'vlieger', 'wakker', 'boek', 'wimdicht', 'wimopen', 'raam']) D.GESPREK.n9[k] = V[k]; Object.assign(X.TX, V.touwtekst); Object.assign(VL.TX, D.VLIEGER_EN); }

  const PV = !!D.PROEFVERSIE; /* versie D: vragen, hints en boekje staan in proef/open/99j-dag-19.js */
  const DEUR = { x: 224, y: 352, kamer: HE }, KADE = { x: 706, y: 690, kamer: HV }, WEG = [[318, 436], [346, 440]], GELUK = ['bol', 'joop', 'otter', 'bel'];
  const dag = () => S.stap === 'v19vrij', nacht = () => KE().n9_dag === 18, goed = id => KE()['n9_' + id] === 'goed', klaarmet = () => !!nu().vlieger, bezet = () => !!X.staat().film || VL.aan || D.vel18.aan || D.film18.aan || D.dokter.aan;
  // twee ochtenden na nacht 8 vraagt Kaat waar het derde bewijs is, en dan gaat het eraf
  const wie8 = () => S.vrij?.zestien?.nacht && KE().n8_dag <= 17 && GELUK.includes(KE().n8_schuld) ? KE().n8_schuld : null, bewijs = () => !!wie8() && !KE().n8_af;
  const touwfase = () => nacht() && !KE().palen, soort = () => goed('riek') ? 'goed' : (KE().n9_poeder || []).includes('riek') ? 'slapen' : 'drinken';

  // ---- wie waar staat
  const plek = (id, av) => { if (av) return undefined; const n = nu();
    if (id === 'wim') return nacht() && klaarmet() ? [476, 588, 'onder', 0, HE] : null; if (id === 'ada') return [448, 566, 'onder', 1, HE]; if (id === 'mina') return [366, 562, 'onder', 0, HE];
    if (id === 'kaat') return bewijs() ? [...WEG[0], 'rechts', 0, HE] : touwfase() ? [476, 684, 'onder', 0, K] : undefined; if (id === 'prul' && bewijs()) return [...WEG[1], 'rechts', 1, HE];
    if (id === 'riek' && nacht()) return KE().palen ? [500, 672, 'onder', 0, K] : X.staan() && !PV ? [552, 588, 'onder', 0, K] : [584, 594, 'onder', 0, K]; if (id === 'teun' && nacht()) return [160, 395, 'onder', 0, K];
    if (id === 'joop') return [522, 392, 'onder', 0, HV]; if (id === 'fenna') return X.drijft() ? [820, 692, 'onder', 0, HV] : [666, 691, 'onder', 0, HV];
    if (id === 'vera' && KE().verarecht && !n.zag.d19vera) return [736, 364, 'rechts', 1, HE]; if (id === 'cora') { const d = D.BUREN.dot; return [d.x + 36, d.y + 6, 'rechts', 1, null]; } };

  // versie D: wie klaar is met praten blijft staan zolang jij in dat gebied bent, anders verdwijnt hij voor je neus
  const houd = {}, blijfplek = (id, av) => { const q = plek(id, av), o = S.oord || null; if (!PV || av || !o) return q; if (houd.oord !== o || houd.stap !== S.stap) { for (const k in houd) delete houd[k]; houd.oord = o; houd.stap = S.stap; } const oud = houd[id]; if (oud && (!q || q[4] !== o || id === 'riek')) return oud; if (q && q[4] === o) houd[id] = q; return q; };

  const LIJST = {
    kaat: [['bewijs', bewijs, () => wie8() === 'bel' ? V.bewijsbel : V.bewijs], ['kaattouw', () => touwfase() && !bewijs(), () => V.kaat[soort()]]], prul: [['bewijs', bewijs, () => wie8() === 'bel' ? V.bewijsbel : V.bewijs]],
    riek: [['riekklaar', () => touwfase() && X.staan(), () => V.touw18[X.variant()]]], teun: [['teunklaar', nacht, () => goed('teun') ? V.teungoed : V.teunfout]], fenna: [['fennaklaar', () => nacht() && goed('fenna'), () => V.fennagoed]],
    bol: [['natouw', () => wie8() === 'bol' && !!KE().n8_af, () => V.natouw]], joop: [['naketting', () => wie8() === 'joop' && !!KE().n8_af, () => V.naketting]], mina: [['naotter', () => wie8() === 'otter' && !!KE().n8_af && klaarmet(), () => V.naotter]],
    truus: [['truushand', () => (KE().kast_laden || []).includes('handen'), () => V.truushand]], vera: [['d19vera', () => !!KE().verarecht, () => V18.d19vera]], ada: [['d19ada', () => !!KE().adabord && klaarmet(), () => V18.d19ada]] };
  const naspreek = (k, m) => { if (k === 'bewijs') { KE().n8_af = 1; h.speel(wie8() === 'joop' ? 'sleutel' : 'touw', .5); S.vrij.wijs = null; } if (k === 'riekklaar') { KE().palen = 1; X.touwtril(); klank.hersteld?.(); S.vrij.wijs = null; } if (k === 'kaattouw') { klank.pak(); S.vrij.wijs = 'touw19'; } if (/^na(touw|ketting|otter)$/.test(k)) M.hartje(m); D.bewaar.vast?.(); };

  // ---- vliegeren. Eerst Mina, dan het grote beeld, en daarna gaat de deur van Wim open
  const vliegeren = () => { if (S.zwart) return; h.vast(1); S.wachtOp = () => VL.voorbereid(); M.overgang(() => { h.vast(0); VL.open({ onthoud: S.vlieg ||= {}, hardop: !nacht(), klaar: () => { S.zwart = 0; S.zwartF = null; if (nacht()) { nu().wakker = 1; D.bewaar.vast?.(); X.wakker(); } else { VL.leeg(); buiten(); S.zwart = .5; S.zwartF = null; } }, stop: () => { S.zwart = .5; S.zwartF = null; } }); S.zwart = 0; }); };
  const minap = () => { if (nu().gepraat) return vliegeren(); h.allen(nacht() ? V.vlieger : V.vlieger.slice(4), () => { nu().gepraat = 1; vliegeren(); }); };
  // terug op het gras. Pas nu mag de dag om. Hij merkt het sleuteltje zelf, als jij er niets mee deed
  const buiten = () => { const n = nu(); n.vlieger = 1; delete n.wakker; S.vrij.wijs = null; S.tijd = Math.max(S.tijd, 840); if (S.oord !== HE) R.aan(HE, null); const [x, y] = zoekVrij(420, 588); Object.assign(ik, { x, y, r: 'onder', loopt: false }); S.cam = null; S.fx = []; if (KE().kast === 'open') KE().wimzwijgt = 1; D.bewaar.vast?.(); if (nacht() && !n.sleutel) M.straks(1.4, () => { n.sleutel = 'wim'; klank.pak(); h.allen(V.wimsleutel); }); };

  // ---- het sleuteltje. Binnen slaapt hij, en achter hem staat de kast
  const sleutel = () => { if (S.zwart) return; h.vast(1); S.wachtOp = () => D.dokter.voorbereid(); h.speel('deurkier', .4); M.overgang(() => { h.vast(0); D.dokter.open({ begin: 'kast', dag: 1, onthoud: {}, greep: KE().wim_greep || 'kussen', oogje: () => {}, klaar: u => { KE().kast = u.kast; KE().kast_laden = u.kast_laden; nu().sleutel = u.kast === 'open' ? 'open' : 'terug'; S.vrij.wijs = null; S.zwart = .5; S.zwartF = null; D.bewaar.vast?.(); if (u.kast !== 'open') M.straks(.7, () => h.allen(V.sleutelterug)); } }); S.zwart = 0; }); };
  const magdeur = () => nacht() && !klaarmet() && !nu().wakker, stoep = () => slaapt() ? Object.keys(X.STOEP).filter(id => (KE().wim_moe || []).includes(id)) : [];
  const klasbuiten = () => mod.aan() && dag() && !nu().vlieger && !nu().wakker, slaapt = () => klasbuiten() && nacht();

  const spreek = m => { const id = m.id; if (!dag()) return false; if ((id === 'mina' || id === 'ada') && klasbuiten()) { minap(); return true; } if (id === 'riek' && touwfase()) { if (!X.staan()) { roep(m, V.touwtekst.eerst, 2.2); return true; } X.touwtril(); } return false; };
  const paal = () => X.PAAL[S.d18?.paal0 ? 1 : 0], DR = BB.regel;
  const regels = () => { const n = nu(), z = n.zag, l = []; if (!n.vlieger) l.push(['mina', nacht() ? DR.klas : DR.klashard]); if (bewijs()) l.push(['kaat', DR.bewijs]); if (magdeur() && !n.sleutel) l.push(['deur19', DR.sleutel]);
    if (nacht()) { if (!KE().palen && !bewijs()) l.push(!z.kaattouw ? ['kaat', DR.kaat] : X.staan() ? ['riek', DR.riek] : ['touw19', DR.touw]); if (!z.teunklaar) l.push(['teun', DR.teun]); if (goed('fenna') ? !z.fennaklaar : X.drijft()) l.push(goed('fenna') ? ['fenna', DR.fennagoed] : ['pont19', DR.fenna]); } if (KE().verarecht && !z.d19vera) l.push(['vera', BB.hulp.vera]); return l; };

  const mod = D.dagbasis({
    dag: 19, naam: 'negentien', vorige: D.vrij18, V, BB, DO, vragen: ['vergeten'], wis: ['kast', 'kast_laden', 'wimzwijgt', 'palen', 'n8_af'], LIJST, plek: blijfplek, spreek, na: naspreek, regels, klaar: klaarmet, opvang: D.OPVANG19,
    eerst: () => V.eerst, uur: n => (n.vlieger || n.wakker ? 360 : 0) + (KE().palen ? 50 : 0) + (n.zag.teunklaar ? 20 : 0) + (S.d18?.fenna || n.zag.fennaklaar ? 30 : 0), stil: bezet, bezig: bezet,
    waar: id => id === 'deur19' ? h.inn(HE, [DEUR.x, 296]) : id === 'touw19' ? h.inn(K, [paal()[0], paal()[1] - 34]) : id === 'pont19' ? h.inn(HV, [KADE.x, KADE.y - 40]) : id === 'raam19' ? h.inn(null, [KRAT.x, KRAT.y - 56]) : undefined,
    knop: id => dag() && (id === 'mina' || id === 'ada') && klasbuiten() && nu().gepraat ? KN.vlieger : '', nieuws: id => dag() && id === 'mina' && klasbuiten(),
    doel: () => { const n = nu(); if (n.wakker || nacht() && !n.zag.wakker) return null; if (S.oord === K && n.zag.kaattouw && !KE().palen) return X.staan() ? h.bord(DO.riek, h.waar('riek')) : h.bord(DO.touw, h.waar('touw19'), `${S.d18?.paal0 || S.d18?.paal1 ? 1 : 0}/2`); if (S.oord === HV && X.drijft()) return h.bord(DO.fenna, h.waar('pont19')); return n.vlieger ? h.bord(DO.vrij, null) : h.bord(nacht() ? DO.klas : DO.klashard, h.waar('mina')); },
    avregels: () => nu().zag.raam ? [] : [['raam19', DR.raam]], avdoel: () => nu().zag.raam ? h.bord(DO.bednacht, h.waar('hol')) : h.bord(DO.raam, h.waar('raam19')), slapen: () => KE().n9_dag ? V.slapen : null, slot: () => nacht() ? D.SLOT19 : D.SLOT19_NIET,
    vorig: () => { D.sprong.v18(); if (D.v18zonder) return; const q = D.vrij18.staat(), k = KE(); Object.assign(q, { fase: 'wim', dakaf: 1, vaan: 3, kids: 7, nacht: 1 }); Object.assign(q.zag, { zwaai: 1, verawerk: 1, veraklaar: 1, adawerk: 1, adaklaar: 1 }); S.d17 = { w: 5, rook: { kap: 1, som: 3 } }; Object.assign(k, { verarecht: 1, adabord: 1, n9_dag: 18, n9_riek: 'goed', n9_teun: 'goed', n9_fenna: 'goed', n9_poeder: [], riek_lijn: 'lijf', wim_moe: ['riek', 'fenna'], wim_greep: 'kip', ...D.v18keus }); D.vrij18.weet('duizelig', 'links'); D.vrij18.weet('duizelig', 'naalden'); },
    begin: () => { S.d18 = {}; S.vlieg = {}; X.los(); R.open(HE); if (!nacht()) return; R.aan(HE, null); Object.assign(ik, { x: DEUR.x, y: DEUR.y + 2, r: 'onder', links: false, loopt: false }); S.cam = null; },
    af: () => { X.los(); if (S.gebied?.heuvel) { delete S.gebied.heuvel.stil; S.gebied.heuvel.vel = 0; } },
    bouw: () => { const o = (S.gebied ||= {}).heuvel ||= {}, z = slaapt() || !!nu().wakker; o.pauze = 0; o.stil = dag() && z ? 1 : 0; o.vel = dag() && z ? 1 : 0; o.kap = 'recht'; S.deur ||= {}; R.deur('klas', false); R.deur('wacht', !z); for (let i = S.mensen.length; i--;) if (S.mensen[i].gebied === HE && ['ada', 'wim'].includes(S.mensen[i].id)) S.mensen.splice(i, 1); },
    kansen: k => { const n = nu(); if (S.kamer === HE && magdeur()) { if (!n.zag.vel) k(DEUR, 34, 'vel lezen', leesvel, 55, KN.vel); else if (!n.sleutel) k(DEUR, 34, 'naar binnen', sleutel, 50, KN.sleutel); else k(DEUR, 34, 'vel lezen', leesvel, 12, KN.vel); for (const id of stoep()) k({ x: X.STOEP[id][0], y: X.STOEP[id][1] + 4, kamer: HE }, 18, 'bekijken', () => { klank.pak(); roep(ik, V.stoep[id].map(q => q[1]).join(' '), 3.6); }, 48, KN.stoep); }
      if (touwfase()) X.paalkans(k); if (S.kamer === HV && X.drijft() && !S.d18.trek) k(KADE, 60, 'trekken', () => { ik.r = 'rechts'; ik.links = false; h.allen(V.fennafout, () => { S.d18.trek = 1; S.d18.trekt = 0; ik.bol = .6; klank.pak(); }); }, 44, KN.trek); },
    avkansen: k => { if (!S.kamer && !nu().zag.raam) k(KRAT, PV ? 26 : 40, 'opklimmen', () => X.kijkin(() => { nu().zag.raam = 1; S.vrij.wijs = null; S.tijd = Math.max(S.tijd, 1290); if (!PV) h.weet('vergeten', 'naalden'); D.bewaar.vast?.(); }), 40, KN.raam); },
    tik: dt => { if (!dag()) return; const n = nu(); if (touwfase()) X.paaltik(dt); X.zethaven(dt); boottik();
      if (nacht() && !n.zag.wakker && !S.zwart && !D.praatNu() && !S.straks && S.sinds > 1.6 && S.oord === HE) { const l = stoep(); h.allen([...l.length ? l.flatMap(id => V.stoep[id]) : V.stoep.niets, ...V.sleutel], () => { n.zag.wakker = 1; ik.bol = .6; }); }
      /* Wim wordt wakker. Dit speelt zichzelf, ook na laden */ if (n.wakker && !X.staat().film && !D.praatNu() && !S.zwart && !VL.bezig() && !VL.aan) { while (!VL.voorbereid()); X.wakker(); } else if (S.kamer === HE && klasbuiten()) VL.voorbereid(); }
  });
  const h = mod.h, { nu, KE } = h, leesvel = () => D.vel18.open(() => { nu().zag.vel = 1; });
  // Fenna in de roeiboot: ze dobbert midden op de rivier, tot jij haar terugtrekt
  const boottik = () => { if (S.kamer !== HV || !X.drijft()) return; const m = h.buur('fenna'), u = S.d18.trekt || 0, z = u * u * (3 - 2 * u); Object.assign(m, { x: 820 - 124 * z, y: 692, r: 'onder', loopt: false, route: null }); };
  Object.assign(mod, { kaathier: () => S.oord === HE && !!houd.kaat && !bewijs(), kaattekst: () => V.kaat[soort()], wimstoel: () => mod.aan() && !KE().n9_dag && S.kamer === 'wacht', slaapt, klasbuiten, nacht, touwfase, buiten, bewijs, minap, fluistert: () => slaapt() && S.kamer === HE, ochtend18: () => mod.aan() && nacht() && !nu().zag.wakker, boot: () => mod.aan() && dag() && nacht() && S.kamer === HV && X.drijft() ? h.buur('fenna') : null, buur: h.wien, DEUR, KADE, WEG, KRAT });
  void afst; void wie;
})();
