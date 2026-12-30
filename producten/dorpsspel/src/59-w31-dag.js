// Dag 31: het oogstfeest. Een middag op het plein, en dan je eigen stoel (inhoud/bouwklaar/VRIJE-DAG-30.md, deel 6). Zinnen: 39-werkdagen9ze-en.js. Scherm: 59-w31-0feest.js. Basis: 59-w14-0basis.js
// Stand in S.vrij.eenendertig: fase 'middag', feest { deel, ligt }. Na het feest komt meteen het slot: hier eindigt het eerste deel.
// Blijft: S.keus.d31_einde (a, b, c), d31_wie, d31_stemmen, d31_blijft (1: hij blijft), d31_lach.
(() => {
  if (!D.vrij30 || !D.feest) return;
  const M = D.motor, { S, ik, wie, w, P, klank, zoekVrij, overgang } = M, V = D.GESPREK.vrij31, DO = D.DOEL.vrij31_EN, KN = D.KNOP31, FE = D.feest, V28 = D.vrij28, V30 = D.vrij30;
  const dag = () => S.stap === 'v31vrij', STOEL = { x: 690, y: 566 }, TAFELS = [[752, 552], [860, 552]];
  // iedereen staat om de tafels, met wat ruimte om erlangs te lopen
  const PLEK = { truus: [728, 520], bol: [756, 518], kaat: [784, 520], mina: [702, 634], prul: [862, 430], sjaan: [812, 518], teun: [892, 528], riek: [840, 520], joop: [914, 560], fenna: [936, 540], wim: [908, 592], ada: [880, 602], dot: [716, 596], hank: [744, 604], nell: [944, 586], otis: [896, 452], ivo: [772, 606], lou: [826, 610], cora: [800, 604], vera: [838, 396] };
  let bezet = 0, oog = null; const weg = () => { if (bezet) FE.weg(); bezet = 0; if (oog && D.inzoom === oog) D.inzoom = null; oog = null; if (ik.weg31) ik.weg = ik.weg31 = false; };
  const geholpen = id => !!(S.vrij.hielp?.[id] || (KE().d28_hielp || '').split(',').includes(id) || id === 'lou' && KE().d27_lied || Object.values(S.vrij).some(q => q?.zag?.[id + 'werkklaar'] || q?.zag?.[id + 'klaar']));
  const dingen_ = () => { const k = KE(), v = S.vrij, l = []; if (k.n24_pot) l.push('jam'); if (v.negen?.weet?.hoepels?.briefje) l.push('bestel'); if (k.mandje) l.push('mandje'); if (v.twaalf?.nacht) l.push('garen'); return l; };
  const veraregel = () => { const a = D.vrij7.antwoord?.(), v = KE().d28_vera; return a === 'goed' || a === 'leeg' && v === 'grot' ? 'klopt' : a === 'fout' ? 'kloptniet' : 'geen'; };
  const feest = () => overgang(() => { bezet = 1; S.zit = 0; S.ballon = []; S.cam = null; S.tijd = 1260; ik.weg = ik.weg31 = true; oog = { x: FE.MID[0], y: FE.MID[1], w: 320 }; D.inzoom = oog; FE.begin({ st: nu().feest, dingen: dingen_(), vera: veraregel(), hielp: geholpen, stoel: 1, stenen: { ...D.speur.nu().stenen }, vast: () => D.bewaar.vast?.(), klaar: () => { nu().nacht = 1; D.bewaar.vast?.(); S.zwart = 0; mod.slaap(); } }); });
  const zit = () => { if (nu().feest.deel || nu().feest.ligt?.length) return feest(); let ja = 0; h.allen([[...V.begin[0].slice(0, 2), V.begin[0][2].map((q, i) => [q[0], 1, q[2], () => { ja = !i; }])]], () => { if (ja) M.straks(.2, () => h.allen(V.stoel, feest)); }); };
  const bordje = () => bezet ? (() => { const q = FE.bord(); return q ? [q, null] : null; })() : [DO.rond, h.inn(null, [STOEL.x, STOEL.y - 30])];
  const kansen = k => { if (bezet) { const q = FE.knop(); return k(ik, 1e7, q ? 'hier' : '', () => FE.doe(), 2e7, q ? FE.label() : undefined); } if (!S.kamer) k(STOEL, 24, 'hier', zit, 26, KN.stoel); };
  // een praatje: eerst zijn eigen zin, daarna iets van jullie samen, en dan weer van voren af aan
  const spreek = m => { const l = [V.hoi[m.id], ...geholpen(m.id) ? [V.hielp[m.id]] : []], z = nu().zag, i = z['p_' + m.id] || 0; if (!l[0]) return false; z['p_' + m.id] = i + 1; h.allen([[m.id, l[i % l.length]]], () => {}); return true; };
  const mod = D.dagbasis({
    dag: 31, naam: 'eenendertig', vorige: V30, V, BB: { vraag: D.BOEK.vrij31.vraag, weet: {} }, DO: { ...DO, bed: D.DOEL.n10_EN.n10Slaap }, vragen: ['stem'], wis: ['d31_einde', 'd31_wie', 'd31_stemmen', 'd31_blijft', 'd31_lach'], LIJST: {}, spreek, plek: id => PLEK[id] ? [...PLEK[id], ['nell', 'mina', 'dot'].includes(id) ? 'rechts' : PLEK[id][1] > 580 ? 'boven' : 'onder', 0, null] : undefined, klaar: () => false, opvang: [],
    leeg: () => ({ nacht: 0, feest: {} }), eerst: () => V.eerst, uur: n => Math.min(660, 540 + n.t * .5), stil: () => !!bezet && !FE.knop() && !bordje(), bezig: () => false, spel: () => !!bezet,
    waar: id => id === 'stoel31' ? h.inn(null, [STOEL.x, STOEL.y - 30]) : undefined, nieuws: () => false, regels: () => [['stoel31', DO.rond.join('. ')]], doel: () => { const q = bordje(); return q ? h.bord(...q) : null; }, avdoel: () => null, slot: () => D.SLOT31,
    vorig: () => { D.sprong.v30(); const q = V30.staat(); Object.assign(q, { fase: 'vrij', nacht: 1, wie: { wie: [], waarmee: [], waarom: '' } }); q.zag.pan = 1; Object.assign(q.bos, { fase: 'kruk', naam: 1 }); KE().d30_klont ||= 'spijt'; KE().d30_wie ||= JSON.stringify(q.wie); },
    begin: () => { weg(); S.tijd = 1020; nu().weet.stem = { a: 1 }; }, af: () => { if (bezet && S.fase !== 'spel') weg(); }, avond: weg, bouw: () => dingen(), kansen, avkansen: kansen,
    voor: () => { if (bezet) { const q = FE.staat(); Object.assign(ik, { x: FE.MID[0] + (q ? Math.max(-140, Math.min(140, q.x - q.cam - 160)) : 0), y: FE.MID[1] + (q?.pr || D.praatNu() ? 70 : 112), loopt: false }); } }
  });
  const h = mod.h, { nu, KE } = h;
  Object.assign(mod, { fasenu: () => bezet ? 'feest' : 'middag', bezet: () => bezet, geholpen, dingenlijst: dingen_, veraregel, feest, zit, STOEL, PLEK });
  { const oud = D.stap; D.stap = dt => { const r = oud(dt); if (bezet && mod.aan() && S.fase === 'spel') FE.stap(dt); return r; }; }
  // ================= de dingen: het plein met lange tafels, het spandoek, het bord, je stoel
  const eens = {}, E = (n, g) => eens[n] || (eens[n] = g()), er = () => S.fase === 'spel' && mod.aan(), B = w.brug;
  const stoel = (r) => E('stoel' + r, () => doe(16, 22, p => { p.rect(1, 0, 14, 12, '#7d4c40').rect(2, 1, 12, 4, '#a86f4a').rect(2, 6, 12, 3, '#a86f4a').rect(1, 12, 14, 4, r ? '#ff8abc' : '#d09a68').rect(1, 12, 14, 1, r ? '#ffb0d0' : '#f0c894').rect(2, 16, 2, 5, '#5a3640').rect(12, 16, 2, 5, '#5a3640'); }));
  let gezet = 0; const dingen = () => { if (gezet) return; gezet = 1; const z = D.dagbasis.erbij, T = V28.plein(); for (const [naam, x, y, c] of T) z(w.dingen, 'v31' + naam, Math.round(x - c().width / 2), y - c().height, y, c, er); const tafel = T.find(q => q[0] === 'tafel')[3];
    TAFELS.forEach(([x, y], i) => z(w.dingen, 'v31tafel' + i, x - 23, y - 26, y, tafel, er)); z(w.dingen, 'v31stoel', STOEL.x - 8, STOEL.y - 22, STOEL.y, () => stoel(1), er); z(w.dingen, 'v31leeg', 922, 552, 574, () => stoel(0), er);
    z(w.dingen, 'v31doek', 762, 330, 367, () => D.doek.spandoek(KE().d28_doek || 'niets'), er); z(w.dingen, 'v31bord', 876, 334, 359, () => D.vrij27.bordc(), er); z(w.dingen, 'v31brug', B.x, B.y, B.voet + .3, () => B.heel, er); };
  const altijd = D.dagen.altijd.teken; D.dagen.altijd.teken = (g, cx, cy) => { altijd(g, cx, cy); if (er() && bezet && !S.kamer) FE.teken(g, cx, cy); };
})();
