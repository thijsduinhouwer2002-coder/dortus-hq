// Dag 24: de pot die overbleef, "Who lives over there?", Tilda en plank vier, en 's avonds acht kaarsen (inhoud/bouwklaar/VRIJE-DAG-24.md, deel 1 tot 4). Zinnen: 39-werkdagen9x-en.js. Kaarsen: 59-w23-kaarsen.js. Basis: 59-w14-0basis.js
// Stand in S.vrij.vierentwintig: fase 'pot' > 'slik' > 'ruik' > 'vrij', kaars (1: gemaakt), warm (1: gezien wat er scheef zit), weet.overkant.
// Alles hangt aan nacht 11. Is die nog open, dan is het een gewone dag en legt Tilda alleen planken recht. SAL ZEGT "HE", GLOOP NIET: het spel wijst er nooit zelf op, je moet er zelf over gaan nadenken bij de kapotte brug.
(() => {
  if (!D.vrij23 || !D.dompelen) return;
  const M = D.motor, { S, ik, wie, w, P, klank, roep, zoekVrij, hartje, overgang } = M, R = D.reis, V = D.GESPREK.vrij24, BB = D.BOEK.vrij24, DO = D.DOEL.vrij24_EN, KN = D.KNOP24, HV = 'haven', KS = D.dompelen, RW = D.RAAR.warm;
  const nacht = () => !!S.vrij?.drieentwintig?.nacht, dag = () => S.stap === 'v24vrij', avond = () => S.stap === 'v24avond', f = () => nu().fase, fase = q => { nu().fase = q; S.vrij.wijs = null; S.sinds = 0; D.bewaar.vast?.(); };
  const BUN = [P.hol.x + 52, P.hol.y + 8], POT = { x: P.hol.x + 26, y: P.hol.y + 22 }, TAFEL = [848, 911], TILDA = [1530, 610], KIJK = { x: 1553, y: 592 }, STOEL = { x: 830, y: 908 } /* naast het tafeltje, niet erop */;
  let bezet = 0, oog = null; const kijkop = (x, y, b) => { oog = { x, y, w: b }; D.inzoom = oog; }, kijkaf = () => { if (oog && D.inzoom === oog) D.inzoom = null; oog = null; }, weg = () => { KS.weg(); kijkaf(); bezet = 0; if (ik.weg24) ik.weg = ik.weg24 = false; };

  const plek = (id, av) => { if (av) { if (id !== 'sjaan' || !nacht() || nu().kaars && !bezet) return null; return bezet ? [...KS.SAL, 'boven', 0, null] : [842, 906, 'onder', 0, null]; }
    if (id === 'truus') return [...TILDA, 'rechts', 0, null]; if (id === 'fenna') return [666, 691, 'onder', 0, HV]; if (id === 'joop') return [522, 392, 'onder', 0, HV]; if (!nacht()) return; if (id === 'bol' && f() !== 'vrij') return [...BUN, 'rechts', 1, null]; if (id === 'sjaan') return [...TAFEL, 'onder', 0, null]; };

  // ================= de ochtend: de pot
  const pot = () => { const r = V.pot[0]; let k = ''; h.allen([[r[0], r[1], r[2].map(q => [q[0], q[1], q[2], () => { k = q[3]; KE().n24_zei = k; }])]], () => h.allen([...k === 'twintig' ? V.pottwintig : [], ...V.potgeef], () => { hartje(wie.bol); klank.pak(); fase('slik'); })); };
  const slik = () => { klank.slok(); ik.bol = 1; S.fx.push({ slok: 'jam', x: POT.x, y: POT.y, t: 0 }); fase('ruik'); }, ruik = () => h.allen([...V.potruik, ...V.muts], () => { KE().n24_pot = 1; nu().zag.pot = 1; fase('vrij'); });

  // ================= nadenken, bij de kapotte brug. Alleen als je er zelf naartoe gaat
  const gehoord = () => Object.keys(nu().weet.overkant || {}).filter(k => RW.b[k]).sort((a, b) => nu().weet.overkant[a] - nu().weet.overkant[b]), kan = () => nacht() && !nu().warm && gehoord().includes('sjaan') && gehoord().length > 1;
  const kijk = () => { ik.r = 'rechts'; ik.links = false; ik.loopt = false; if (!kan()) return roep(ik, nu().warm ? V.stil : V.ver, 3.6); const l = gehoord(), kies = l.length > 5 ? l.filter(k => k !== 'sjaan').slice(-4).concat('sjaan').sort((a, b) => l.indexOf(a) - l.indexOf(b)) : l; let goed = 0;
    h.allen([['gloop', RW.a], ['gloop', RW.vraag, kies.map(k => [RW.b[k], 1, k === 'sjaan' ? RW.goed[0][1] : RW.fout[k], () => { goed = k === 'sjaan'; }])]], () => { if (!goed) return; nu().warm = 1; klank.feit?.(); h.weet('overkant', 'hij'); D.bewaar.vast?.(); }); };

  // ================= de kaarsen
  const naarkaars = () => { S.zit = { x: STOEL.x, y: STOEL.y - 9 }; Object.assign(ik, { x: STOEL.x, y: STOEL.y + 1, r: 'onder', links: false, loopt: false }); klank.pak(); h.allen(V.kaars, () => { h.vast(1); overgang(() => { h.vast(0); S.zit = 0; bezet = 1; ik.weg = ik.weg24 = true; Object.assign(ik, { x: KS.MID[0], y: KS.MID[1] }); S.ballon = []; S.cam = null;
    KS.begin({ sal: () => !!nu().weet.overkant?.sjaan, zeisal: () => { h.weet('overkant', 'zelf'); h.weet('overkant', 'sjaan'); }, groot: (x, y) => kijkop(x, y, 84), gewoon: () => kijkop(...KS.MID, 236), klaar: () => { nu().kaars = 1; D.bewaar.vast?.(); overgang(() => { weg(); const [x, y] = zoekVrij(STOEL.x, STOEL.y + 16); Object.assign(ik, { x, y, r: 'onder', loopt: false }); S.cam = null; }); } }); kijkop(...KS.MID, 236); M.straks(.9, () => h.allen(V.dompel)); }); }); };

  const LIJST = { truus: [['brug', nacht, () => V.brug], ['brugrecht', () => !nacht(), () => V.brugrecht]] };
  const spreek = m => { if (dag() && nacht() && m.id === 'bol' && f() !== 'vrij') { if (f() === 'pot') pot(); return true; } if (avond() && m.id === 'sjaan' && nacht() && !nu().kaars) { naarkaars(); return true; } return false; };
  const na = k => { if (k === 'brug') { h.speel('timmer', .7); h.speel('timmer', .7, { wacht: .35 }); wie.truus.hop = 3; } };
  const zin = q => q[0].replace(/[.]?$/, '. ') + q[1], open = () => nacht() && !nu().kaars;
  const mod = D.dagbasis({
    dag: 24, naam: 'vierentwintig', vorige: D.vrij23, V, BB: { vraag: BB.vraag, weet: BB.weet }, DO: { ...DO, bed: D.DOEL.n10_EN.n10Slaap }, vragen: ['overkant'], wis: ['n24_zei', 'n24_pot'], LIJST, plek, spreek, na, klaar: () => f() === 'vrij',
    leeg: () => ({ fase: nacht() ? 'pot' : 'vrij', kaars: 0 }), eerst: () => V.eerst, uur: n => Math.min(330, n.t * .9), stil: () => !!bezet && !['dip', 'blauw'].includes(KS.staat()?.fase), spel: () => !!bezet,
    waar: id => id === 'brug24' ? h.inn(null, [KIJK.x + 4, KIJK.y - 40]) : id === 'stoel24' ? h.inn(null, [STOEL.x, STOEL.y - 40]) : undefined, nieuws: id => dag() ? id === 'bol' && nacht() && f() === 'pot' : id === 'sjaan' && open() && !bezet,
    regels: () => f() !== 'vrij' ? [['bol', zin(DO.pot)]] : [...nacht() && !nu().warm ? [['sjaan', zin(DO.wie)]] : [], ...!nu().zag.brug && !nu().zag.brugrecht ? [['truus', zin(DO.brug)]] : []],
    doel: () => f() === 'pot' ? h.bord(DO.pot, h.waar('bol')) : f() === 'vrij' ? null : h.bord(DO.slik, null),
    avregels: () => open() ? [['stoel24', zin(DO.stoel)]] : [], avdoel: () => { if (!bezet) return open() ? h.bord(DO.stoel, h.waar('stoel24')) : null; const q = KS.staat(); return q?.fase === 'dip' ? h.bord([`${(q.druip > 0 ? DO.druipt : DO.kaars)[0]} (${q.laag} of 3 coats)`, q.druip > 0 ? DO.druipt[1] : 'S: down. W: up.'], null) : q?.fase === 'blauw' ? h.bord(DO.blauw, null) : null; },
    slapen: () => !nacht() ? null : open() ? [['gloop', V.kaarsnog]] : !gehoord().length ? V.slapenniet : null, slot: () => !nacht() ? D.SLOT24_OPEN : nu().kaars ? D.SLOT24 : D.SLOT24_NIET,
    vorig: () => { D.sprong.v23(); const q = D.vrij23.staat(); Object.assign(q, { fase: 'vrij', bok: 2, deel: 'klaar', nacht: 1, klopte: 1, water: D.n11.nieuw() }); Object.assign(q.zag, { meel: 1, meelnog: 1, man: 1, piep: 1 }); KE().n23_open = 1; D.vrij23.weet('klopt', 'bol'); D.vrij23.weet('klopt', 'hier'); },
    begin: weg, af: () => { if (bezet && (S.fase !== 'spel' || !avond())) weg(); }, avond: () => { weg(); if (!nacht()) return; [ik.x, ik.y] = zoekVrij(812, 926); ik.r = 'boven'; S.cam = null; }, bouw: () => dingen(),
    kansen: k => { if (S.kamer) return; if (f() === 'slik') return k(ik, 90, 'hier', slik, 60, KN.slik); if (f() === 'ruik') return k(ik, 1e7, 'hier', ruik, 60, KN.ruik); if (nacht()) k(KIJK, 20, 'hier', kijk, 30, KN.kijk); },
    avkansen: k => { const q = KS.staat(); if (bezet) return k(ik, 1e7, 'hier', () => { if (q.laag && !q.zag.lepel && !q.y && !(q.druip > 0)) return KS.lepel(); KS.zak(q.wil ? 0 : 1); }, 2e7, q.laag && !q.zag.lepel && !q.y && !(q.druip > 0) ? KN.lepel : q.wil ? KN.op : KN.neer); if (S.kamer) return; if (open()) k(STOEL, 32, 'zitten', naarkaars, 42, KN.stoel); if (nacht()) k(KIJK, 20, 'hier', kijk, 30, KN.kijk); },
    voor: () => { if (dag() && nacht() && f() !== 'vrij') { ik.hoed = 'bakker'; wie.bol.hoed = null; } if (bezet) { Object.assign(ik, { x: oog?.x ?? KS.MID[0], y: Math.max(oog?.y ?? KS.MID[1], KS.MID[1]), loopt: false }); const d = M.hond; if (d) Object.assign(d, { x: KS.HOND[0], y: KS.HOND[1], kamer: null }); } },
    tik: () => {}
  });
  const h = mod.h, { nu, KE } = h;
  Object.assign(mod, { nacht, fasenu: f, fase, kan, gehoord, kijk, weet: (a, b) => h.weet(a, b), waar: id => h.waar(id), bezet: () => !!bezet, kaars: naarkaars, KIJK, STOEL });
  D.NACHTLIJST.push({ dag: 24, open: () => !!S.vrij.vierentwintig && nacht() && !S.vrij.vierentwintig.kaars, tekst: () => `To the inn. ${D.NAMEN_EN.sjaan} has wax on the fire.`, ga: () => { M.naar('v24avond'); S.tijd = 1262; [ik.x, ik.y] = zoekVrij(812, 926); S.cam = null; } });
  { const oud = D.stap; D.stap = dt => { const r = oud(dt); if (mod.aan() && S.fase === 'spel' && bezet) KS.stap(dt); return r; }; }

  // ================= de dingen: de pot, de melksnor, de doek van Sal, plank vier, de stoel, en alles achter de herberg
  const eens = {}, E = (n, g) => eens[n] || (eens[n] = g()), er = () => S.fase === 'spel' && mod.aan();
  const potc = () => E('pot', () => doe(12, 16, p => { p.rect(2, 5, 8, 9, '#c22f52').rect(2, 5, 2, 9, '#f0708c').rect(9, 5, 1, 9, '#8a1c3c').rect(2, 14, 8, 1, '#8a1c3c'); for (const [x, y] of [[5, 7], [7, 9], [5, 11], [7, 12]]) p.rect(x, y, 1, 1, '#ffd0a8'); p.rect(1, 2, 10, 3, '#fff6e4').rect(1, 4, 10, 1, '#e0c8b0').rect(2, 1, 8, 1, '#ffffff').rect(2, 5, 8, 1, '#e8a060').rect(4, 2, 1, 2, '#e88a8a').rect(7, 2, 1, 2, '#e88a8a'); }));
  const plankc = () => E('plank', () => doe(8, 41, p => { p.rect(0, 1, 7, 32, '#d09a68').rect(0, 1, 7, 1, '#f6d6a0').rect(6, 1, 1, 32, '#7d4c40').rect(0, 33, 7, 2, '#7d4c40').rect(2, 5, 1, 1, '#5a3640').rect(2, 28, 1, 1, '#5a3640'); })), doekc = () => E('doek', () => doe(9, 5, p => p.rect(0, 1, 8, 3, '#f4f0ff').rect(1, 0, 6, 1, '#ffffff').rect(0, 4, 8, 1, '#a9a0c8')));
  const stoelc = () => E('stoel', () => doe(20, 30, p => { p.rect(2, 1, 3, 28, '#a86f4a').rect(15, 1, 3, 28, '#6b4038').rect(2, 3, 16, 3, '#c08a58').rect(2, 9, 16, 3, '#c08a58').rect(1, 16, 18, 4, '#e0ac74').rect(1, 20, 18, 2, '#855340'); }));
  let gezet = 0; const dingen = () => { if (gezet) return; gezet = 1; potc(); plankc(); doekc(); const z = D.dagbasis.erbij; z(w.dingen, 'v24pot', POT.x - 6, POT.y - 14, POT.y, potc, () => er() && dag() && f() === 'slik'); z(w.dingen, 'v24plank', w.brug.x + 40, w.brug.y + 9, w.brug.voet + .2, plankc, () => er() && !!nu().zag.brug); z(w.dingen, 'v24stoel', STOEL.x - 10, STOEL.y - 29, STOEL.y - 1, stoelc, () => er() && avond()); z(w.dingen, 'v24kaars', KS.OX, KS.OY, KS.VOET, KS.beeld, () => er() && !!bezet);
    const d = z(w.dingen, 'v24doek', 0, 918, 927, doekc, () => er() && dag() && nacht() && !wie.sjaan.loopt); Object.defineProperty(d, 'x', { get: () => 846 + (nu().weet?.overkant?.sjaan ? 5 : Math.sin(S.t * 5) * 8), set: () => {} }); };
  const altijd = D.dagen.altijd.teken; D.dagen.altijd.teken = (g, cx, cy) => { altijd(g, cx, cy); if (!er() || S.kamer || !dag() || !nacht() || f() === 'vrij') return; const m = wie.bol, x = Math.round(m.x - cx), y = Math.round(m.y - (m.hop || 0) - cy); g.fillStyle = '#fffdf4'; g.fillRect(x - 4, y - 18, 6, 1); g.fillRect(x - 5, y - 17, 2, 1); g.fillRect(x + 1, y - 17, 2, 1); };
})();
