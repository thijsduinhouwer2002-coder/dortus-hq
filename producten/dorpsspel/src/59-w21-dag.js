// Dag 21: de dag na het dictee. Tien blaadjes voor Ada, niets moet, en 's avonds een stoel naast de deur van de herberg (inhoud/bouwklaar/VRIJE-DAG-20.md, deel 6 tot 8). Zinnen: 39-werkdagen9u-en.js. Basis: 59-w14-0basis.js.
// Stand in S.vrij.eentwintig: fase 'blad' > 'ada' > 'vrij', streng, stomp, groet {wie: 1}, stoel (je zit of zat), n en z (hoe ver de avond is), er {wie: 1} (wie er al buiten is).
// Is nacht 10 nog open, dan is het gewoon weer een dag met een dictee om negen uur: fase is dan meteen 'vrij' en er is geen stoel en geen leeg vak.
// Blijft: S.keus.n10_blaadjes ('terug' of 'gehouden').
(() => {
  if (!D.vrij20 || !D.GESPREK.vrij21) return;
  const M = D.motor, { S, ik, wie, w, afst, klank, roep, zoekVrij, hartje } = M, R = D.reis, V = D.GESPREK.vrij21, BB = D.BOEK.vrij21, DO = D.DOEL.vrij21_EN, KN = D.KNOP21, HE = 'heuvel', PV = !!D.PROEFVERSIE;
  const nacht = () => !!S.vrij?.twintig?.nacht, dag = () => S.stap === 'v21vrij', f = () => nu().fase, lijst = k => Array.isArray(KE()[k]) ? KE()[k] : [], fase = q => { nu().fase = q; S.vrij.wijs = null; S.sinds = 0; D.bewaar.vast?.(); };
  const STOEP = { x: 574, y: 324, kamer: HE }, ADA = [618, 340], BUN = [660, 354] /* rechts van Ada: anders valt het knopje 'talk to Bun' over haar heen */, STOEL = { x: 830, y: 896 }, DEUR = [810, 877];
  // waar ze 's avonds gaan zitten: Tilda op de drempel, Bun op zijn kussen, Kate en Mina bij de tafel, Ada op de rand van het pad
  const KOM = { truus: [806, 882], bol: [782, 903], mina: [822, 921], kaat: [856, 902], ada: [752, 915] };
  let stil = 0, dan = null; // een stilte in het gesprek met Ada, gaat niet mee in de bewaring

  const plek = (id, av) => { if (!nacht()) return av ? null : id === 'joop' ? [522, 392, 'onder', 0, 'haven'] : id === 'fenna' ? [666, 691, 'onder', 0, 'haven'] : undefined;
    if (av) { if (id === 'sjaan' && !nu().stoel) return [812, 884, 'onder', 0, null]; if (id === 'ada' && nu().er?.ada) return [...KOM.ada, 'onder', 0, null]; return null; }
    if (id === 'ada') return f() === 'blad' ? null : [...ADA, 'onder', 0, HE]; if (id === 'bol' && f() === 'ada' && !nu().bolweg) return [...BUN, 'rechts', 1, HE];
    if (id === 'kaat') return [786, 572, 'onder', 0, null]; if (id === 'prul') return [842, 574, 'onder', 0, null]; if (id === 'joop') return [522, 392, 'onder', 0, 'haven']; if (id === 'fenna') return [666, 691, 'onder', 0, 'haven']; };

  const er = k => !!nu().zag[k], LIJST = { kaat: [['nul', nacht, () => V.nul], ['zienstaan', () => nacht() && er('nul') && f() === 'vrij', () => V.zienstaan]], prul: [['geenlicht', nacht, () => V.geenlicht]], bol: [['luik', () => nacht() && KE().n8_schuld === 'bol' && f() !== 'ada', () => V.luik]], mina: [['gezeten', () => nacht() && (KE().n10_gezeten || 0) >= 1, () => V.gezeten]] };

  // ---- de blaadjes: op de stoep van de school, of houden
  const leg = keus => { KE().n10_blaadjes = keus; h.vast(1); if (keus === 'terug') klank.pak(); M.straks(.8, () => M.overgang(() => { h.vast(0); const [x, y] = zoekVrij(598, 372); Object.assign(ik, { x, y, r: 'boven', loopt: false }); fase('ada'); })); };
  const stoep = () => h.allen([[...V.leg.voor[0], [['(Leave them on the step.)', 1, V.leg.ja[0][1], () => leg('terug')], ['(Keep them.)', 1, V.leg.nee[0][1], () => leg('gehouden')]]]]);

  // ---- Ada. Bun komt langs, dan het potlood, dan een stilte, dan wat ze hoopte
  const streng = () => { nu().streng = 1; h.allen(V.streng); }, naast = () => { const [x, y] = zoekVrij(ADA[0] - 26, ADA[1] + 4); Object.assign(ik, { x, y, r: 'onder', links: false, loopt: false }); S.zit = { x, y }; klank.pak(); };
  const hoop = () => { const q = V.hoop[0]; h.allen([[q[0], q[1], q[2].map((k, i) => i === 2 ? [k[0], k[1], k[2], naast] : k)]], () => { hartje(h.buur('ada')); nu().bolweg = S.oord !== HE; nu().zag.hoop = 1; fase('vrij'); }); };
  const metada = () => { if (nu().stomp) return hoop(); h.allen([...V.stomp, ...(KE().n10_blaadjes === 'gehouden' ? V.gehouden : V.terug)], () => { nu().stomp = 1; stil = 1.7; dan = hoop; h.vast(1); }); };
  const spreek = m => { if (!nacht()) return false; if (dag() && f() === 'ada') { if (m.id === 'ada') { nu().streng ? metada() : streng(); return true; } if (m.id === 'bol') { nu().streng ? h.allen(V.strengdoor) : streng(); return true; } } if (!dag()) { if (m.id === 'sjaan' && !nu().stoel) { stoel(); return true; } const t = { ...V.blijf, truus: '...', mina: 'Shh.' }[m.id]; if (t) roep(m, m.id === 'kaat' && nu().n > 8 ? V.nogvijf[0][1] : t, 2.6); return true; } return false; };

  // ---- goedemorgen. Wie je vannacht aanwees groet kort, wie een vraagteken kreeg heeft daar iets over te zeggen
  const groet = () => { if (S.ballon.length || S.sinds < .8 || h.binnen()) return; const g = nu().groet; for (const m of [...S.mensen, ...D.buren.nu()]) { if (g[m.id] || m.binnen || (m.kamer || null) !== S.kamer || afst(m, ik) > 74) continue; g[m.id] = 1; if (m.id === 'wim' && KE().kast === 'open') continue; const t = nacht() && lijst('n10_gewezen').includes(m.id) ? V.groet[m.id] : nacht() && lijst('n10_misschien').includes(m.id) ? V.vraagteken[m.id] : V.morgen[m.id]; if (!t) continue; M.kijk(m, ik.x - m.x, ik.y - m.y); klank.praat(m.id); roep(m, t, 3); return; } };

  // ================= de avond bij de deur
  const zit = () => { S.zit = { x: STOEL.x, y: STOEL.y - 9 }; Object.assign(ik, { x: STOEL.x, y: STOEL.y + 1, r: 'onder', links: false, loopt: false }); klank.pak(); }, stoel = () => { h.vast(0); h.allen(V.stoel, () => { zit(); hartje(wie.sjaan); Object.assign(nu(), { stoel: 1, n: 0, z: 0 }); S.tijd = Math.max(S.tijd, 1275); D.bewaar.vast?.(); }); };
  // zittend: de knieen eruit, en iets lager. Het gewone beeld komt vanzelf terug
  const STAAT = new WeakMap(), ZIT = new WeakMap(), zitten = (m, aan) => { if (!m?.beeld) return; if (!aan) { if (STAAT.has(m)) { m.beeld = STAAT.get(m); STAAT.delete(m); m.hop = 0; } return; } m.hop = -6; if (STAAT.has(m)) return; const b = m.beeld; let u = ZIT.get(m); if (!u) { const s = c => { const hh = c.height, kn = hh - 13, q = D.mk(c.width, hh), g = q.getContext('2d'); g.drawImage(c, 0, 0, c.width, kn, 0, 0, c.width, kn); g.drawImage(c, 0, hh - 7, c.width, 7, 0, kn, c.width, 7); return q; }; u = Object.create(b); for (const r of ['onder', 'boven', 'rechts']) Object.defineProperty(u, r, { value: b[r].map(s), writable: true }); ZIT.set(m, u); } STAAT.set(m, b); m.beeld = u; };
  const recht = (m, x, y, v, dt) => { const a = x - m.x, b = y - m.y, l = Math.hypot(a, b), q = Math.min(l, v * dt); m.route = null; if (l < 1.2) { m.x = x; m.y = y; m.loopt = false; return true; } m.x += a / l * q; m.y += b / l * q; M.kijk(m, a, b); m.loopt = true; m.f = (m.f || 0) + dt * v / 5; return false; };
  const VIA = { bol: [[802, 902]], mina: [[812, 903]], kaat: [[814, 903], [838, 912]], ada: [] }, via = {}, daar = {}, WEG = ['truus', 'bol', 'mina', 'kaat'];
  const opstaan = () => { for (const id of [...WEG, 'ada']) { const m = id === 'ada' ? h.buur('ada') : wie[id]; if (!m) continue; zitten(m, false); if (m.vrij21) { m.vrijuit = 0; m.vrij21 = 0; m.vb = ''; } delete via[id]; delete daar[id]; } };
  const kom = (id, direct) => { const m = id === 'ada' ? h.buur('ada') : wie[id]; nu().er[id] = 1; if (id === 'ada') h.zetbuur('ada'); else { m.vrijuit = m.vrij21 = 1; D.meteen(id, ...DEUR, 'onder', 0, null); } via[id] = direct ? 99 : 0; if (direct) Object.assign(m, { x: KOM[id][0], y: KOM[id][1] }); else if (id === 'ada') { [m.x, m.y] = [700, 940]; } else klank.deurdoor?.(); };
  const avond = dt => { const n = nu(); if (!nacht() || S.kamer) return; if (n.er) for (const id in n.er) { const m = id === 'ada' ? h.buur('ada') : wie[id]; if (via[id] == null) kom(id, 1); /* na het laden zitten ze er al */ m.binnen = false; m.wacht = 9; const p = VIA[id]?.[via[id]] || null; if (daar[id]) { Object.assign(m, { x: KOM[id][0], y: KOM[id][1], loopt: false, r: 'onder', links: false }); if (id !== 'kaat' || n.n > 8) zitten(m, true); continue; } if (p) { if (recht(m, ...p, 50, dt)) via[id]++; } else if (recht(m, ...KOM[id], 50, dt)) { daar[id] = 1; klank.stap?.('zacht'); } }
    if (!n.stoel || D.praatNu() || S.zwart || S.straks) return; const bij = !!S.zit || Math.hypot(ik.x - STOEL.x, ik.y - STOEL.y) < 60; if (!bij) return; n.z += dt; const na = (t, g) => { if (n.z > t) { n.z = 0; n.n++; g(); } };
    // steeds: iemand komt eraan, dan wordt er iets gezegd, dan is het even stil
    [() => na(1.6, () => kom('truus')), () => daar.truus && na(2, () => h.allen(V.stoep)), () => na(3, () => kom('bol')), () => daar.bol && na(1, () => h.allen(V.erbij.bol, () => hartje(wie.bol))), () => na(3.5, () => { kom('mina'); kom('kaat'); }), () => daar.kaat && daar.mina && na(1, () => h.allen([...V.erbij.kaat, ...V.erbij.mina])), () => na(3.5, () => kom('ada')), () => daar.ada && na(1, () => h.allen(V.erbij.ada, () => hartje(h.buur('ada')))), () => na(4, () => { roep(wie.kaat, V.nogvijf[0][1], 3.4); D.bewaar.vast?.(); }), () => {}][n.n]?.(); };

  const zin = q => q[0].replace(/[.]?$/, '. ') + q[1];
  const mod = D.dagbasis({
    dag: 21, naam: 'eentwintig', vorige: D.vrij20, V, BB, DO: { ...DO, bed: D.DOEL.n10_EN.n10Slaap }, vragen: [], wis: ['n10_blaadjes'], LIJST, plek, spreek, klaar: () => f() === 'vrij',
    leeg: () => ({ fase: S.vrij?.twintig?.nacht ? 'blad' : 'vrij', groet: {}, er: {}, n: 0, z: 0 }), eerst: () => V.eerst, uur: n => ({ blad: 20, ada: 70, vrij: 180 })[n.fase] || 0,
    bezig: () => stil > 0, waar: id => id === 'blad21' ? h.inn(HE, [STOEP.x, STOEP.y - 26]) : id === 'stoel21' ? h.inn(null, [STOEL.x, STOEL.y - 46]) : undefined, nieuws: id => nacht() && (dag() ? id === 'ada' && f() === 'ada' : id === 'sjaan' && !nu().stoel),
    regels: () => f() === 'blad' ? [['blad21', zin(DO.blaadjes)]] : f() === 'ada' ? [['ada', zin(DO.ada)]] : [...nacht() && !er('nul') ? [['kaat', zin(DO.kaat)]] : [], ...nacht() && !er('geenlicht') ? [['prul', zin(DO.prul)]] : []],
    doel: () => f() === 'blad' ? h.bord(DO.blaadjes, h.waar('blad21')) : f() === 'ada' ? h.bord(DO.ada, h.waar('ada')) : null,
    avregels: () => nacht() && !nu().stoel ? [['stoel21', zin(DO.stoel)]] : [], avdoel: () => !nacht() ? null : !nu().stoel ? h.bord(DO.stoel, h.waar('stoel21')) : S.zit ? h.bord(DO.zit, null) : null,
    slapen: () => nacht() ? null : V.slapenniet, slot: () => !nacht() ? D.SLOT21_NIET : nu().stoel ? D.SLOT21 : D.SLOT21_BINNEN,
    vorig: () => { D.sprong.v20(); D.bel.dicht?.(); const q = D.vrij20.staat(), k = KE(); Object.assign(q, { fase: 'vrij', nacht: 1, plak: [0, 0, 1] }); Object.assign(q.zag, { ham: 1, ada20: 1 }); Object.assign(k, { klok_brand: 0, briefje: 1, n10_dag: 20, n10_ham: 'gedeeld', n10_gewezen: [], n10_misschien: [] }); },
    begin: () => { stil = 0; dan = null; opstaan(); while (M.tel('propje')) M.eruit('propje'); }, af: () => { stil = 0; dan = null; if (wie.truus?.vrij21 || STAAT.has(wie.bol)) opstaan(); if (S.stap !== 'v21avond') opstaan(); },
    avond: () => { if (!nacht()) return; [ik.x, ik.y] = zoekVrij(812, 926); ik.r = 'boven'; S.cam = null; }, bouw: () => { if (!dag() && !wie.truus?.vrij21 && !nu().er?.truus) for (const id of WEG) zitten(wie[id], false); R.deur('klas', false); dingen(); },
    kansen: k => { if (f() === 'blad') k(STOEP, 40, 'de blaadjes', stoep, 40, KN.blad); },
    avkansen: k => { if (!nacht() || S.kamer || S.zit) return; if (!nu().stoel) k(STOEL, 34, 'de stoel', stoel, 42, KN.stoel); else k(STOEL, 26, 'gaan zitten', zit, 30, KN.zit); },
    tik: dt => { if (stil > 0) { ik.loopt = false; if (!D.praatNu() && (stil -= dt) <= 0) { stil = 0; h.vast(0); const g = dan; dan = null; g?.(); } return; } if (dag()) { if (f() === 'ada' && !nu().streng && S.kamer === HE && !D.praatNu() && !S.zwart && S.sinds > .9 && afst(ik, { x: ADA[0], y: ADA[1] }) < 90) return streng(); if (f() !== 'ada' && nu().zag.hoop && S.oord !== HE) nu().bolweg = 1; if (!D.praatNu() && !S.zwart && !S.straks) groet(); } else avond(dt); }
  });
  const h = mod.h, { nu, KE } = h;
  Object.assign(mod, { nacht, fasenu: f, leegvak: () => !!S.vrij?.eentwintig && nacht(), leg, stoep, stoel, zit, STOEL, STOEP, KOM, er: () => ({ ...daar }) });

  // ================= de dingen: de stoel, het kussen van Bun, een stapeltje blaadjes, en licht uit de open deur
  const E = {}, eens = (n, g) => E[n] || (E[n] = g());
  const stoelc = () => eens('stoel', () => doe(24, 42, p => { const b = '#a86f4a', l = '#e0ac74', d = '#6b4038'; for (let y = 1; y < 28; y++) { const s = y < 14 ? 1 : 0; p.rect(3 + s, y, 3, 1, b).rect(3 + s, y, 1, 1, l).rect(17 + s, y, 3, 1, b).rect(19 + s, y, 1, 1, d); } for (const y of [3, 9, 15]) p.rect(6 + (y < 14 ? 1 : 0), y, 11, 3, b).rect(6 + (y < 14 ? 1 : 0), y, 11, 1, l); p.rect(2, 26, 20, 5, '#c98f5a').rect(2, 26, 20, 1, '#f3cf94').rect(2, 30, 20, 1, d).rect(3, 31, 3, 9, b).rect(3, 31, 1, 9, l).rect(18, 31, 3, 7, b).rect(20, 31, 1, 7, d).rect(6, 34, 12, 2, d); })); // rechts is een poot korter
  const kussen = () => eens('kussen', () => doe(26, 10, p => { p.rect(2, 3, 22, 5, '#5a8a9c').rect(3, 2, 20, 1, '#8cc0c4').rect(3, 3, 14, 1, '#b8e0d8').rect(3, 8, 20, 1, '#3a5a74'); for (let x = 5; x < 23; x += 5) p.rect(x, 4, 1, 4, '#8cc0c4'); }));
  const stapel = () => eens('stapel', () => doe(16, 10, p => { p.rect(1, 6, 13, 2, '#c9b8c4').rect(2, 4, 13, 2, '#e8dcd8').rect(1, 2, 13, 2, '#fffaf0'); for (const [x, y, b] of [[3, 3, 6], [4, 5, 7], [3, 7, 5]]) p.rect(x, y, b, 1, '#9a8aa8'); }));
  const SCHIJN = () => eens('schijn', () => { const c = D.mk(150, 84), g = c.getContext('2d'), v = g.createRadialGradient(75, 4, 4, 75, 4, 84); v.addColorStop(0, 'rgba(255,178,92,.3)'); v.addColorStop(.5, 'rgba(255,150,80,.2)'); v.addColorStop(1, 'rgba(255,140,80,0)'); g.fillStyle = v; g.beginPath(); g.moveTo(66, 0); g.lineTo(84, 0); g.lineTo(138, 84); g.lineTo(12, 84); g.fill(); return c; });
  let gezet = 0; const avnu = () => mod.aan() && !dag() && nacht(), dingen = () => { if (gezet) return; gezet = 1; const zet = D.dagbasis.erbij; zet(w.dingen, 'v21stoel', STOEL.x - 12, STOEL.y - 39, STOEL.y - 1, stoelc, avnu); zet(w.dingen, 'v21kussen', KOM.bol[0] - 13, KOM.bol[1] - 7, KOM.bol[1] - .5, kussen, () => avnu() && !!daar.bol); const l = D.gebied?.heuvel?.dingen; if (l) zet(l, 'v21stapel', 571, 304, 314, stapel, () => mod.aan() && dag() && f() === 'blad' && KE().n10_blaadjes === 'terug'); };
  const altijd = D.dagen.altijd.teken; D.dagen.altijd.teken = (g, cx, cy) => { altijd(g, cx, cy); if (S.kamer || !mod.aan() || !avnu()) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = .34 + .05 * Math.sin(S.t * 5.3) * Math.sin(S.t * 2.1); g.drawImage(SCHIJN(), 810 - 75 - cx, 868 - cy); g.restore(); };
})();
