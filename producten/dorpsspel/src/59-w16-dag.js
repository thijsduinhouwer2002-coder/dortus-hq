// Dag 16: Bobbel vindt je, het vel van de zoekploeg, rekken bij Truus, twee lantaarns ophangen, en nacht 8 (inhoud/bouwklaar/VRIJE-DAG-16.md). Zinnen: 39-werkdagen9p-en.js. Basis: 59-w14-0basis.js.
// Rekken en schieten in het dorp: 55-dag-15.js. Het schietscherm: 59-rekken.js. De waslijn en de weg terug: 55-nacht-8.js. Het grote scherm van de nacht: 59-ploeg.js, met twee plekken.
// Stand in S.vrij.zestien: fase 'roep' > 'zoek' > 'vel' > 'riem' > 'rek' > 'prul' > 'lamp' > 'klaar' > 'vrij', geoefend, pakt { meel, schaal, touw }, nacht (1 als nacht 8 gespeeld is). S.d15 houdt bij welke lantaarns hangen (op) en hoe vaak je misschoot (rek).
// S.keus.n8_schuld (bol, joop, otter, bel) blijft: dag 17 leest hem.
(() => {
  if (!D.vrij15 || !D.GESPREK.vrij16 || !D.n8) return;
  const M = D.motor, { S, ik, hond, wie, w, P, afst, klank, roep, naar, praat, krijg, zoekVrij } = M, V = D.GESPREK.vrij16, V15 = D.GESPREK.vrij15, BB = D.BOEK.vrij16, DO = D.DOEL.vrij16_EN, KN = D.KNOP16, V2 = D.vrij2, HV = 'haven', { LAMP } = D.d15, LIJN = D.n8.LIJN;
  if (D.TAAL !== 'nl') { const over = (a, b) => { for (const k in b) if (a[k] && b[k] && typeof a[k] === 'object' && typeof b[k] === 'object' && !Array.isArray(b[k])) over(a[k], b[k]); else a[k] = b[k]; }; over(D.PLOEG, D.PLOEG_EN); Object.assign(D.GESPREK.n8, D.GESPREK.n8_EN); Object.assign(D.LOS.n8, D.LOS.n8_EN); Object.assign(D.DOEL.n8, D.DOEL.n8_EN); Object.assign(D.DOEL, { n8Hoed: DO.doek, n8Meld: D.DOEL.n8_EN.n8Meld, n8Weg: DO.terug }); }
  const POORT = { x: w.hokpoort[0], y: w.hokpoort[1] + 14 }, VELP = { x: 768, y: 334 }, DEUR = { x: 1120, y: 352 }, DOK = { x: 536, y: 366, kamer: HV }, FASE = ['roep', 'zoek', 'vel', 'riem', 'rek', 'prul', 'lamp', 'klaar', 'vrij'];
  Object.assign(LAMP.hok, { x: POORT.x, y: POORT.y, lx: 118, ly: 592 }); if (S.vrij || D.TAAL !== 'nl') Object.assign(LIJN, { x: 1226, y: 330 });

  const na = f => FASE.indexOf(nu().fase) >= FASE.indexOf(f), fase = f => { nu().fase = f; S.vrij.wijs = null; S.sinds = 0; D.bewaar.vast?.(); }, dagt = () => mod.aan() && S.stap === 'v16vrij' && S.fase === 'spel', RK = () => { const z = S.d15 ||= {}; z.op ||= []; z.rek ||= {}; return z; }, over = () => ['hok', 'steiger'].filter(k => !RK().op.includes(k)), laat = () => D.vrij15.schip() && S.vrij.vijftien.mist.dag === 16;

  // ---- Bobbel zoekt. De eerste keer sta je er gewoon, de tweede keer heb je je verstopt
  const SCHUIL = [{ x: 810, y: 540, op: [810, 508], knop: KN.achter }, { x: 848, y: 704, op: [848, 676], knop: KN.achter }, { x: 972, y: 428, op: [972, 412], weg: 1, knop: KN.boom }]; let zk = null;
  const zoek = (sch, l, klaar) => { h.vast(1); const [x, y] = sch ? sch.op : [ik.x, ik.y], p = wie.prul, rand = sch ? 205 : 130, [px, py] = zoekVrij(x - 60, y + rand); if (sch) klank.pak(); zk = { t: 0, x, y, weg: sch?.weg, voor: sch && [sch.x, sch.y + 8], l, klaar }; p.vrijuit = 1; Object.assign(p, { x: px, y: py, kamer: null, binnen: false, route: null, loopt: false, hoed: p.eigen }); Object.assign(hond, { weg: false, x: px + 22, y: py + 6, route: null }); };
  const zoektik = dt => { const z = zk, p = wie.prul; if (!z) return; h.vast(1); Object.assign(ik, { x: z.x, y: z.y, loopt: false, weg: !!z.weg && !z.er, r: 'onder' }); const o = z.t; z.t += dt; if (o < .5 && z.t >= .5) { klank.praat('prul'); roep({ x: Math.max(z.x - 250, Math.min(z.x + 250, p.x)), y: Math.min(p.y - 30, z.y + 120) }, V.zoekroep, 1.8); }
    const [X, Y] = z.voor || [z.x, z.y]; if (z.t < 1.2) { hond.x = p.x + 22; hond.y = p.y + 6; hond.loopt = false; return; }
    if (!z.er) { const dx = X + 24 - z.hx, dy = Y + 8 - z.hy; if (z.hx === undefined) { z.hx = p.x + 22; z.hy = p.y + 6; return; } const d = Math.hypot(dx, dy), s = Math.min(d, 150 * dt); if (d > 1) { z.hx += dx / d * s; z.hy += dy / d * s; } Object.assign(hond, { x: z.hx, y: z.hy, loopt: d > 2, links: dx < 0, route: null, f: (hond.f || 0) + dt * 6 }); if (d <= 2) { z.er = z.t; klank.woef(); M.hartje(hond); } } else Object.assign(hond, { x: z.hx, y: z.hy, loopt: false, links: true });
    const [a, b] = z.pd ||= zoekVrij(X - 34, Y + 20); if (z.t > 2 && !z.bij) { if (D.loop(p, a, b, 92, dt) || Math.hypot(p.x - a, p.y - b) < 5 || z.t > 7) { if (z.t > 7) Object.assign(p, { x: a, y: b }); z.bij = 1; Object.assign(p, { route: null, loopt: false, r: 'rechts', links: false }); } }
    if (z.er && z.bij && z.t > z.er + .5 && !z.klaarpraat) { z.klaarpraat = 1; ik.weg = false; [ik.x, ik.y] = [z.x, z.y] = zoekVrij(X, Y); praat(z.l, () => { zk = null; h.vast(0); ik.weg = false; Object.assign(p, { vrijuit: 0, vb: '' }); z.klaar(); }); } };

  // ---- wie waar staat
  const uit = () => D.vrij15.uitkomst(), plek = (id, av) => { if (av) return { prul: [796, 352, 'onder', 0, null], kaat: [826, 354, 'onder', 1, null], teun: [770, 368, 'onder', 0, null] }[id] || null; const f = nu().fase, vroeg = !na('vel');
    if (id === 'joop') return vroeg ? uit() === 'gezegd' ? [784, 748, 'rechts', 0, null] : uit() === 'gebeld' ? [776, 748, 'rechts', 0, null] : [770, 760, 'onder', 0, null] : [522, 392, 'onder', 0, HV]; if (id === 'fenna') return vroeg ? uit() === 'gezegd' ? [806, 748, 'rechts', 1, null] : uit() === 'gebeld' ? [816, 750, 'rechts', 1, null] : [902, 662, 'onder', 0, null] : [666, 691, 'onder', 0, HV];
    if (id === 'prul') return ['prul', 'lamp', 'klaar'].includes(f) ? [756, 486, 'onder', 0, null] : vroeg ? [866, 962, 'rechts', 1, null] : [806, 350, 'onder', 0, null]; if (id === 'truus') return f === 'riem' ? null : na('rek') && !na('vrij') ? [1092, 420, 'rechts', 1, null] : undefined; if (id === 'bol' && f === 'lamp' && !nu().zag.bolwater) return [1216, 850, 'onder', 0, null]; };

  // ---- het vel, Truus, en Prul met de lantaarns
  const lees = () => { D.d15.toonvel(S.t || .01); klank.schrijf?.(); h.allen(V.vel, () => { D.d15.toonvel(false); nu().zag.vel = 1; klank.woef(); fase('riem'); }); };
  const smederij = () => { if (S.zwart) return; h.vast(1); RK(); D.d15.binnen('smederij', { praat: 1, klaar: () => D.d15.praten(V.tangen, () => { h.vast(0); fase('rek'); wie.truus.vb = ''; Object.assign(ik, { r: 'onder', bol: 1 }); [ik.x, ik.y] = zoekVrij(DEUR.x, DEUR.y + 44); }) }, () => praat(V.riem, () => { h.weet('wie', 'kaat'); D.rekken.verder(); })); };
  const ophangen = k => { const q = LAMP[k]; if (S.zwart || RK().op.includes(k)) return; h.vast(1); D.d15.binnen(k, { stippels: !RK().op.length, klaar: () => { RK().op.push(k); D.d15.praten(k === 'hok' ? V.haakhok : V.haaksteiger, () => { h.vast(0); (k === 'hok' ? ['ladder', 'ei'] : ['otter']).forEach(z => h.weet('wie', z)); M.hartje(k === 'hok' ? wie.kaat : h.buur('joop')); if (!over().length) fase('klaar'); D.bewaar.vast?.(); }); }, weg: () => h.vast(0) }); void q; };

  // ---- wat er open en bloot ligt. Niemand zegt waarvoor
  const LIGT = { meel: { x: POORT.x + 40, y: POORT.y + 4, kamer: null }, schaal: { x: POORT.x - 58, y: POORT.y + 12, kamer: null }, touw: { x: 566, y: 424, kamer: HV } }, plekv = {}, ligt = k => { const q = LIGT[k]; return na('lamp') && !nu().pakt[k] && !S.vrij.zestien.nacht && (q.kamer || null) === (S.kamer || null); }, waarl = k => (plekv[k] ||= S.kamer === LIGT[k].kamer ? zoekVrij(LIGT[k].x, LIGT[k].y) : null) || [LIGT[k].x, LIGT[k].y];
  const pak = k => { nu().pakt[k] = 1; klank.slok(); krijg(k); ik.bol = 1; praat(V.ding[k]); D.bewaar.vast?.(); };

  const LIJST = {
    bol: [['bolwater', () => nu().fase === 'lamp', () => V.bolwater, KN.dok]], prul: [['ophangen', () => nu().fase === 'prul', () => V.ophangen], ['klaar', () => nu().fase === 'klaar', () => V.klaar]],
    joop: [['laatsamen', () => laat() && uit() === 'gezegd', () => V15.samen]], fenna: [['laatsamen', () => laat() && uit() === 'gezegd', () => V15.samen], ['laatslijm', () => laat() && uit() === 'gebeld', () => V15.slijm], ['laatsmeer', () => laat() && uit() === 'los', () => V15.gesmeerd]] };
  const naspreek = k => { if (k === 'ophangen') fase('lamp'); if (k === 'klaar') { M.hartje(wie.prul); fase('vrij'); } if (k === 'bolwater') { h.weet('wie', 'deeg'); M.hartje(wie.bol); } };
  const spreek = m => { const id = m.id, f = nu().fase; if (S.stap === 'v16avond') { if (V.wacht[id]) { klank.praat(id); roep(m, V.wacht[id], 3); } return true; } if (id === 'prul' && f === 'vel') { lees(); return true; } if (id === 'kaat' && f === 'lamp' && over().includes('hok') && !S.kamer) { ophangen('hok'); return true; } if (id === 'joop' && f === 'lamp' && over().includes('steiger') && S.kamer === HV) { ophangen('steiger'); return true; } return false; };

  const zin = q => q[0].replace(/[.]?$/, '. ') + q[1], waarh = { roep: null, zoek: null, vel: 'vel', riem: 'smid', rek: null, prul: 'prul', klaar: 'prul' };
  const regels = () => { const n = nu(), f = n.fase, l = []; if (f === 'lamp') { for (const k of over()) l.push([k, BB.regel[k]]); if (!n.zag.bolwater && over().includes('steiger')) l.push(['bol', BB.regel.bol]); } else if (f !== 'vrij') l.push([waarh[f] || f, zin(DO[f])]); return l; };
  const dichtst = () => { const l = over(); return l.find(k => (LAMP[k].kamer || null) === (S.oord || null)) || l[0]; };

  // staat er ergens "Gloop?" op de lijst, dan zegt het slot dat ook
  const slotnacht = () => { const l = KE().n8_schuld === 'bel' ? D.SLOT16_BEL : D.SLOT16; return KE().n8_twijfel?.length && D.SLOT16_VRAAG && l === D.SLOT16 ? [l[0], D.SLOT16_VRAAG, l[2]] : l; };
  // sta je vlak bij iets wat je mee kunt nemen, dan zegt het bord dat er iets ligt
  const vlakbij = () => (S.kamer || null) === (S.oord || null) && Object.keys(LIGT).some(k => ligt(k) && Math.hypot(waarl(k)[0] - ik.x, waarl(k)[1] - ik.y) < 230) ? DO.ligt[S.kamer || 'null'] : null;

  const mod = D.dagbasis({
    dag: 16, naam: 'zestien', vorige: D.vrij15, V, BB, DO, vragen: ['wie'], wis: ['n8_lijst', 'n8_twijfel', 'n8_schuld', 'n8_zeker', 'truus_weet', 'kaat_hand', 'glas', 'misschoten'], LIJST, plek, spreek, na: naspreek, regels, klaar: () => nu().fase === 'vrij',
    eerst: () => na('lamp') ? V.eerst : V.eerstvel, leeg: () => ({ fase: 'roep', pakt: {}, geoefend: 0 }), uur: n => S.d15?.op?.includes('steiger') ? 610 : 68 * FASE.indexOf(n.fase), /* aan de steiger gaat de zon onder */ bezig: () => !!zk || D.rekken.aan || D.rekken.blijft,
    waar: id => id === 'vel' ? h.inn(null, [VELP.x, VELP.y - 44]) : id === 'smid' ? h.inn(null, [DEUR.x, DEUR.y - 34]) : id === 'hok' ? h.inn(null, [POORT.x, POORT.y - 40]) : id === 'steiger' ? h.inn(HV, [DOK.x, DOK.y - 40]) : id === 'doek' ? h.inn(null, [LIJN.x, LIJN.y - 52]) : undefined,
    knop: id => S.stap !== 'v16vrij' ? '' : id === 'prul' && nu().fase === 'vel' ? KN.vel : id === 'kaat' && nu().fase === 'lamp' && over().includes('hok') || id === 'joop' && nu().fase === 'lamp' && over().includes('steiger') && S.kamer === HV ? KN.lamp : '', nieuws: id => S.stap === 'v16vrij' && id === 'prul' && nu().fase === 'vel',
    doel: () => { const n = nu(), f = n.fase; const lg = (f === 'lamp' || f === 'klaar') && vlakbij(); if (lg && (f === 'klaar' || RK().op.includes(S.kamer ? 'steiger' : 'hok'))) return h.bord([DO[f][0], lg], f === 'lamp' ? h.waar(dichtst()) : h.waar(waarh[f]), f === 'lamp' ? `${RK().op.length}/2` : ''); if (f === 'lamp') return h.bord(RK().rek.mis?.hok && !RK().rek.haanweg && dichtst() === 'hok' ? D.DOEL.n8_EN.haan : DO.lamp, h.waar(dichtst()), `${RK().op.length}/2`); if (f === 'rek') return h.bord(DO.rek, null, `${Math.min(2, n.geoefend)}/2`); return h.bord(DO[f], waarh[f] ? h.waar(waarh[f]) : null); },
    avregels: () => nu().nacht ? [] : [['doek', zin(DO.doek)]], avdoel: () => nu().nacht ? h.bord(DO.bed, h.waar('hol')) : h.bord(DO.doek, h.waar('doek')), slapen: () => nu().nacht ? null : V.slapenniet, slot: () => nu().nacht ? slotnacht() : D.SLOT16_NIET,
    vorig: () => { D.sprong.v15(); if (S.vrij.vijftien.mist?.dag) S.vrij.vijftien.mist.klaar = 1; const q = D.vrij15.staat(); Object.assign(q, { fase: 'vrij', thuis: 1, samen: 1, hek: 1, pont: 'klaar' }); KE().fenna ||= 'gezegd'; KE().kaartje ||= 'pet'; },
    begin: () => { zk = null; delete S.d15; RK(); KE().misschoten = 0; for (const k of ['meel', 'schaal', 'touw']) while (M.tel(k)) M.eruit(k); wie.prul.vrijuit = 0; Object.assign(LIJN, { x: 1226, y: 330 }); },
    af: () => { if (zk) { zk = null; ik.weg = false; } if (wie.prul) wie.prul.vrijuit = 0; for (const id of ['joop', 'fenna']) if (S.vrij?.zestien) D.buren.maak(id).loopt = false; },
    voor: () => { h.buur('joop').hoed = KE().petlaat ? null : 'zeepet'; },
    kansen: k => { const f = nu().fase; if (S.kamer && S.kamer !== S.oord) return; if (f === 'zoek' && !S.kamer) for (const q of SCHUIL) k(q, 34, 'verstoppen', () => zoek(q, V.zoek2, () => fase('vel')), 40, q.knop); if (f === 'vel' && !S.kamer) k(VELP, 46, 'lezen', lees, 40, KN.vel); if (f === 'riem' && !S.kamer) k(DEUR, 36, 'naar binnen', smederij, 40, KN.smid);
      if (f === 'lamp') for (const n of over()) { const q = LAMP[n]; if ((q.kamer || null) === (S.kamer || null)) k({ x: q.x, y: q.y, kamer: q.kamer || null }, 34, 'lantaarn ophangen', () => ophangen(n), 40, KN.lamp); } for (const n in LIGT) if (ligt(n)) { const [x, y] = waarl(n); k({ x, y, kamer: S.kamer }, 26, 'oprapen', () => pak(n), 43, KN[n]); } },
    avkansen: k => { if (S.kamer || nu().nacht) return; k({ x: LIJN.x + 2, y: LIJN.y + 6 }, 44, 'hoofddoek lenen', () => praat(V.knijper, () => D.n8.begin()), 40, KN.doek); },
    tik: dt => { const n = nu(); if (zk) return zoektik(dt); if (n.fase === 'roep' && S.stap === 'v16vrij' && !S.kamer && !S.zwart && !D.praatNu() && !S.straks && S.sinds > .8) zoek(null, V.zoek, () => fase('zoek')); }
  });
  const h = mod.h, { nu, KE } = h;

  D.NACHTLIJST.push({ dag: 16, open: () => !!S.vrij.zestien && !S.vrij.zestien.nacht, tekst: () => `To the forge. ${D.NAMEN_EN.truus}'s headscarf is on the line, and the search party's still waiting.`, ga: () => { naar('v16avond'); S.tijd = 1262; } });
  Object.assign(mod, { smederij, ophangen, SCHUIL, LIGT, waarl, fase, rekt: () => dagt() && na('rek'), geoefend: () => { const n = nu(); n.geoefend++; S.sinds = 0; if (n.fase === 'rek' && n.geoefend >= 2) fase('prul'); }, draagt: () => dagt() && nu().fase === 'lamp' ? over().length : 0, hangt: () => !!S.vrij?.zestien && S.vdag === 16 && S.fase === 'spel',
    velhangt: () => !!S.vrij?.zestien && !S.vrij.zestien.nacht && S.vdag >= 16, lijnhangt: () => S.stap === 'v16avond' && !S.vrij.zestien.nacht, gedaan: () => { const n = nu(); n.nacht = 1; KE().n8_dag = S.vdag; KE().briefjes = 0; for (const z of [KE().n8_schuld === 'bel' ? 'bel' : 'zaak' + KE().n8_schuld, 'briefje', 'recht']) h.weet('wie', z); D.bewaar.vast?.(); },
    nachtregels: () => S.stap === 'n8Terug' ? [['hol', zin(DO.terug)]] : [['vel', zin(D.DOEL.n8Meld)]], herladen: () => { zk = null; for (const m of S.mensen) if (!m.gebied) Object.assign(m, { binnen: true, route: null, loopt: false }); } });

  // ---- het tweede vel hangt in de herberg, en het licht danst achter het raam van de smederij
  const T = D.dagen, al = T.altijd.teken; T.altijd.teken = (g, cx, cy) => { al(g, cx, cy); if (S.fase !== 'spel' || !S.vrij?.zestien) return; if (S.kamer === 'herberg') { const k = D.kamers.herberg; g.drawImage(D.d15.KL, Math.round(k.x0 + 228 - cx), Math.round(k.y0 + 22 - cy)); return; }
    if (!mod.aan()) return; if (S.stap === 'v16vrij' && nu().fase === 'riem' && !S.kamer) { g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = .55; g.drawImage(D.d15.gloed(), Math.round(1090 - cx - 32 + Math.sin(S.t * 5.3) * 7), Math.round(326 - cy - 32 + Math.sin(S.t * 7.9) * 5)); g.restore(); }
    if (S.stap === 'v16vrij' && nu().fase === 'prul' && !S.kamer) { const c = D.SPUL.lantaarn.c, m = wie.prul; for (const [i, dx] of [[0, -13], [1, 3]]) g.drawImage(c, Math.round(m.x - cx) + dx, Math.round(m.y - cy) - 20 - i); }
    for (const n in LIGT) if (S.stap === 'v16vrij' && ligt(n)) { const [x, y] = waarl(n), c = D.SPUL[n].c; g.drawImage(c, Math.round(x - cx - c.width / 2), Math.round(y - cy - c.height + 2)); D.nd8.glim(g, x - cx, y - cy - 9, S.t + x * .13); } };
})();
