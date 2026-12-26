// Versie D: het bord is leeg tot jij iets kiest, "I'll do it" of "Maybe later", de weg vragen aan mensen, het pauzescherm, en wat iedereen op dag 1 te vertellen heeft (DAG-1-VRIJ.md, deel E en H).
// Een pijl is er alleen in het pauzescherm, onder "I'm stuck", en gaat uit zodra er iets veranderd is.
// Onthouden: S.w1b.pin = 'k_kaat' (klus), 'z_3' (briefje) of 'e_0' (eigen regel), S.vrij.v.straks = { bol: 1 } (Maybe later), S.vrij.v.hulp = 1 (pijl gevraagd), S.vrij.v.lamp = { kaat: 1 } (gevraagd waar je was bij de lampen)
(() => {
  const E = D.boekje; if (!E) return;
  const M = D.motor, { S, ik, wie, w, P, klank, praat, roep, kijk } = M, W = D.w1rond, VR = D.vrijer, V = D.vrij, H = D.w1hulp, G = D.GESPREK, N = D.NAMEN_EN, Z = D.VRIJ1_EN, K = D.KAARS1_EN, O = D.OPEN_EN, $ = id => document.getElementById(id);
  const { ZES, X } = E, v = () => S.vrij.v, aan = E.vrij, avond = () => S.stap === 'w1vavond', el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; };

  // ---- klussen op het bord
  const KIPPEN = ['Bring the chickens back', 'Swallow them, and let them go in Kate\'s henhouse.'], lees = b => b === 'kip' ? KIPPEN : W.LEES[b];
  // ---- het bord: alleen wat je zelf vastprikte
  const LEEG = p => ['', '', p, '', 'c-geenbord', null, 1], hulpplek = () => { const q = v(), k = X().pin?.slice(0, 2) === 'k_' ? X().pin.slice(2) : ''; if (q.luidt && !q.kring) return [W.KRINGPLEK.x, W.KRINGPLEK.y - 26]; if (k === 'mina' && q.binnen) return [E.RAAM.x, E.RAAM.y - 30]; if (k) return klusplek(k); if (kaatklaar()) return [wie.kaat.x, wie.kaat.y - 44]; if (!q.kring && VR.alles()) return [wie.prul.x, wie.prul.y - 44]; return !VR.klaar() && VR.pijlplek() || [P.bank.x, P.bank.y - 26]; };
  const klusplek = b => { if (b !== 'kip') return W.plekvan(b); const l = V.weg(), d = l.length && M.dichtst(l); return M.tel('kip') || !d ? [V.HEK.x, V.HEK.y - 26] : [d.x, d.y - 20]; };
  const doel = () => { if (W.bezig()) return D.LEEG; const q = v(), p = X().pin || '', pijl = q.hulp ? hulpplek() : null, k = p.slice(2); if (avond()) return LEEG(q.hulp ? [P.hol.x, P.hol.y - 34] : null);
    if (p[0] === 'k') { const t = lees(k); return [t[0], t[1], pijl, k === 'kip' ? V.terug() + '/3' : k === 'kaat' ? W.r().kar + M.tel('pompoen') + '/3' : '', 'c-' + p, k === 'kip' ? 'kaat' : k, 1]; }
    if (p[0] === 'z') { const b = E.bladen().find(b => 'z_' + b.id === p); return b ? [b.p ? b.t : `"${b.t}"`, '', pijl, '', 'c-' + p, b.p ? null : b.w, 1] : LEEG(pijl); } if (p[0] === 'e' && E.eigen()[k]) return [E.eigen()[k], '', pijl, '', 'c-' + p, null, 1]; return LEEG(pijl); };
  for (const st of ['w1vrij', 'w1vavond']) { const T = D.dagen[st], oud = T.doel; T.doel = t => aan() && !S.kamer ? doel() : oud(t); }
  { const oud = D.hoofd; D.hoofd = () => aan() ? '' : oud(); }

  // je hoorde Kate en je hoorde iemand over de kip: dan is Kate de volgende stap
  function kaatklaar() { const z = X().zei || {}; return !S.vrij.weet.kippen.verteld && !!(v().paar || z.kaat?.['kip.kaat'] && ['bol', 'mina', 'prul'].some(id => z[id]?.['kip.feest'])); }

  // ---- een klus: "I'll do it" of "Maybe later". Doe je hem, dan komt hij op het bord
  const neem = id => { const q = v(); X().pin = 'k_' + id; q.hulp = 0; (q.straks ||= {})[id] = 0; }, straks = id => { (v().straks ||= {})[id] = 1; };
  const vraag = (id, wieis, lang, ja) => { const kort = v().straks?.[id], l = kort ? [[wieis, O.nogeens[id]]] : [...lang.slice(0, -1), ...(lang.at(-1)[2] ? [lang.at(-1), O.klusvraag[id]] : [lang.at(-1)])], z = l.at(-1); praat([...l.slice(0, -1), [z[0], z[1], [[Z.knop.doe, 1, '', () => { ja(); neem(id); }], [Z.knop.later, 1, Z.later[wieis], () => straks(id)]]]]); };
  const klus = id => { kijk(wie[id], ik.x - wie[id].x, ik.y - wie[id].y); vraag(id, id, G.w1.rond[id], () => { W.r()[id] = 1; }); };
  const kippen = () => { const over = S.vrij.weet.kippen.verteld, t = over ? G.vrij.kaatna : G.vrij.kaat; vraag('kip', 'kaat', t, () => { S.vrij.k.kaat = 1; if (!over) V.weet('kippen', 'kaat'); }); };

  // ---- de weg vragen, aan wie je maar wilt
  const W1 = Z.weg, PLEKKEN = { plein: ['The square', 810, 470], raadhuis: ['The town hall', 810, 300], bakkerij: ['The bakery', 504, 366], smederij: ['The forge', 1120, 368], herberg: ['The inn', 810, 896], winkel: ['The shop', 636, 610], vijver: ['The pond', 1110, 640], dicht: ['The closed shop', 1310, 530], grot: ['The cave', 1490, 290], hol: ['My own hole', 810, 984], akkers: ['The fields', 60, 842], haven: ['The harbor', 1484, 980], heuvel: ['The hill', 894, 60] }, BIJ = { kaat: [240, 580], otis: [930, 440], nell: [786, 170], cora: [1116, 880] };
  const wijs = (m, x, y, plek) => { const dicht = Math.hypot(x - m.x, y - m.y) < 90; kijk(m, x - m.x, y - m.y); Object.assign(m, { wijst: dicht ? 0 : 3.4, wx: x, wy: y, wacht: 4 }); klank.praat(m.id); roep(m, dicht ? W1.plek.hier : `${W1.begin[m.id]} ${W1.plek[plek]}`, 5); };
  const vlakbij = (x, y) => { const l = { ...Object.fromEntries(Object.entries(PLEKKEN).map(([k, q]) => [k, [q[1], q[2]]])), ...BIJ }; return Object.keys(l).sort((a, b) => Math.hypot(l[a][0] - x, l[a][1] - y) - Math.hypot(l[b][0] - x, l[b][1] - y))[0]; };
  const kent = E.kent, kies = (m, zin, rij) => { let f = null; const was = wie[m.id]; wie[m.id] = m; praat([[m.id, zin, [...rij.map(([t, doe]) => [t, 1, '', () => { f = doe; }]), [W1.mis, 1, '']]]], () => { if (was) wie[m.id] = was; else delete wie[m.id]; f?.(); }); };
  const plekkeuze = (m, n = 0) => { const l = Object.keys(PLEKKEN).filter(k => k !== 'dicht'), deel = l.slice(n, n + 5); kies(m, W1.begin[m.id], [...deel.map(k => [PLEKKEN[k][0], () => wijs(m, PLEKKEN[k][1], PLEKKEN[k][2], k)]), [O.weg.meer, () => plekkeuze(m, n + 5 < l.length ? n + 5 : 0)]]); };
  const wiekeuze = m => kies(m, W1.begin[m.id], ZES.filter(id => id !== m.id && kent(id)).map(id => [N[id], () => { if (id === 'mina' && v().binnen) return m.id === 'kaat' ? roep(m, Z.mina.klusdicht[1], 4) : wijs(m, 240, 580, 'kaat'); const q = wie[id], [x, y] = q.binnen && id === 'truus' ? [1120, 368] : [q.x, q.y]; wijs(m, x, y, vlakbij(x, y)); }]));
  const weg = m => kies(m, Z.weg.begin[m.id], [[O.weg.wie, () => wiekeuze(m)], [O.weg.plek, () => plekkeuze(m)]]), WEG = m => ['weg', W1.vraag, () => (ZES.some(id => id !== m.id && kent(id)) ? weg(m) : plekkeuze(m))];

  // ---- wat iedereen op dag 1 kan vertellen. De vraag waar je stond toen het plein brak is er alleen nog bij Piffle en Sal
  const extra = [], zag = id => !!(v().lamp ||= {})[id], lamp = (id, los) => praat([...(los ? [['gloop', K.vraag]] : []), ...K.waar[id]], () => { v().lamp[id] = 1; if (id === 'truus') { S.vrij.zag.truus = 1; V.vlag('zelf', 'truus'); } });
  const meer = m => { const id = m.id, l = []; if (K.waar[id] && !zag(id)) l.push(['lamp', K.vraag, los => lamp(id, los)]); if (id === 'dot' && !zag('dot')) l.push(['lamp', K.dot.knop, los => praat([...(los ? [['gloop', K.dot.knop]] : []), ...K.dot.regels], () => { v().lamp.dot = 1; })]); return l; };
  const nogeens = m => { const l = E.opnieuw(m.id); return l ? [['opnieuw', Z.knop.opnieuw, () => praat(l)]] : []; };
  const rijen = m => { const id = m.id, oud = ZES.includes(id) ? VR.over(id).filter(q => !/^odd/.test(q[0]) && !(q[0] === 'waar' && !/^(prul|sjaan)$/.test(id)) && !(q[0] === 'feest' && id === 'truus') && !(avond() && /^(klus|kip)$/.test(q[0]))).map(q => q[0] === 'klus' ? ['klus', q[1], () => klus(id)] : q[0] === 'kip' ? ['kip', q[1], kippen] : q) : [];
    const kaat = id === 'kaat' && v().paar && !S.vrij.weet.kippen.verteld ? [['wie', O.kaat.kop, () => E.wieware(v().binnen ? ['kaat', Z.mina.kop[(v().kop = (v().kop || 0) + 1) > 1 ? 1 : 0]] : Z.wie.weer)]] : [];
    // twee keer mis geschoten: over die nacht wil diegene het vandaag niet meer hebben. Bij Kate en Piffle kan het altijd
    const l = [...kaat, ...oud.filter(q => q[0] === 'waar'), ...meer(m), ...oud.filter(q => q[0] !== 'waar'), ...nogeens(m)]; return [...l.map(q => /^(waar|lamp|feest|opnieuw)$/.test(q[0]) && E.genoeg(id) ? [q[0], q[1], () => praat([[id, Z.genoeg[id]]])] : q), ...extra.map(f => f(m)).filter(Boolean)]; };
  const kop = m => m.id === 'mina' && v().goed ? Z.mina.na[(v().minakop = (v().minakop || 0) + 1) > 1 ? 1 : 0] : VR.opening(m);
  const spreek = m => { const id = m.id, q = v(), r = W.r()[id]; if (S.mee) return true; if (!ZES.includes(id)) return undefined; kijk(m, ik.x - m.x, ik.y - m.y);
    // wat er al liep gaat voor: iets inleveren, de bel, een eerste gesprek
    if (!avond() && (r === 2 || r === 1 && W.basis.knop(m) || id === 'prul' && !q.kring && q.luidt || id === 'kaat' && !q.kaatv && !q.kring && !S.vrij.weet.kippen.verteld || id === 'truus' && !q.tzag && !S.vrij.k.truus) || id === 'kaat' && S.vrij.k.kaat === 1 && V.terug() >= 3) return undefined;
    // wie je ten onrechte aanwees, zegt daar de eerstvolgende keer iets over. Niet pas 's avonds: dan zitten Bun, Tilda en Piffle binnen
    if (q.wees?.[id] === 1 && Z.fout[id]?.avond) { q.wees[id] = 2; return praat([[id, Z.fout[id].avond]]), true; }
    const l = rijen(m), bel = id === 'prul' && !q.kring && !avond();
    if (bel) { const eersteK = !q.bel, z = (eersteK ? G.vrijer1.bel : G.vrijer1.belnog).at(-1), nog = z[2].find(k => k[3] === 'bel.nog'); q.bel = 1; let doe = null; return praat([...(eersteK ? G.vrijer1.bel.slice(0, -1) : []), ['prul', z[1], [...[...l, WEG(m)].map(k => [k[1], 1, k[3] || '', () => { doe = k[2]; }]), [nog[0], 1, nog[2]], [z[2][0][0], 1, z[2][0][2], () => { doe = VR.luid; }]]]], () => doe?.()), true; }
    const kan = l.length === 1 && !/^(opnieuw|wie|instaan)$/.test(l[0][0]) && !q.straks?.[l[0][0] === 'klus' ? id : l[0][0]] && !(q.sprak ||= {})[id + l[0][0]]; if (kan) { q.sprak[id + l[0][0]] = 1; return l[0][2](1), true; }
    // vraag je iemand voor wie je nog iets doet, dan komt die klus weer op het bord
    const open = r === 1 && !avond() ? id : S.vrij.k.kaat === 1 && id === 'kaat' && !avond() ? 'kip' : ''; if (open && !X().pin) X().pin = 'k_' + open;
    const nog = open === 'kip' ? `${3 - V.terug()} to go. They don't like running.` : open ? D.NOG_EN[id] : null, vers = l.some(k => k[0] !== 'opnieuw'), zin = nog ? typeof nog === 'function' ? nog(3 - W.r().kar) : nog : vers ? kop(m) : VR.bark(m); m.wacht = 3; VR.menu(id, zin, [...l, WEG(m)], [Z.weg.mis, 1, '']); return true; };
  // een uitroepteken alleen bij wie uit zichzelf iets kwijt wil: niet bij elke vraag die je nog kunt stellen
  const nieuws = id => { if (!S.vrij?.v) return false; const q = v(), r = W.r()[id]; if (avond() || q.binnen && id === 'mina') return false; if (q.luidt && !q.kring) return id === 'prul'; if (r === 2) return true; if (id === 'prul') return !q.kring && !q.bel; if (id === 'kaat') return !q.kring && !q.kaatv && !S.vrij.weet.kippen.verteld || S.vrij.k.kaat === 1 && V.terug() >= 3; return id === 'truus' && !S.vrij.k.truus && !q.tzag; };
  { const T = D.dagen.w1vrij, os = T.spreek, ov = T.voor, ok = T.kansen; T.spreek = m => { const uit = aan() && spreek(m); return uit === undefined || uit === false ? os(m) : uit; }; T.voor = m => aan() ? nieuws(m.id) : ov(m);
    // buren die je al gedag zei: vragen kan altijd. Otis en Dot weten iets
    T.kansen = k => { ok(k); if (!aan() || S.kamer || S.oord || S.zwart || W.bezig()) return; for (const m of D.buren.nu()) if (!m.zegt && (X().klets?.[m.id] || (X().buren?.[m.id] || 0) > 1) && Z.weg.begin[m.id]) k(m, 40, 'praten', () => { kijk(m, ik.x - m.x, ik.y - m.y); const l = [...meer(m), ...nogeens(m), ...extra.map(f => f(m)).filter(Boolean)]; l.length ? kies(m, Z.weg.begin[m.id] && buurkop(m), [...l, WEG(m)].map(q => [q[1], () => metbuur(m, () => q[2](1))])) : weg(m); }, 20, O.weg.knop);
      // het mandje en de kaars kun je opnieuw bekijken zolang je ze niet opschreef
      if (S.vrij.weet.kippen.hok && !E.ding('mandje') && !S.vrij.weet.kippen.verteld) k(V.MANDP, 50, 'bekijken', () => praat(G.vrij.hok), 30, 'in het hok kijken'); if (v().kaars && !E.ding('kaars')) k({ x: P.grot.x, y: P.grot.y + 14, hoog: 20 }, 44, 'bekijken', () => praat(K.stomp), 40, 'look at the candle'); }; }
  VR.nieuws = nieuws;
  // een buur staat niet in de lijst met mensen: zolang het gesprek duurt wel
  const buurkop = m => { const l = m.buur?.zegt; return m.id === 'otis' ? 'Hm?' : 'Yes?'; }, metbuur = (m, doe) => { const was = wie[m.id]; wie[m.id] = m; doe(); const g = D.praatNu(); if (g) { const oud = g.klaar; g.klaar = () => { if (was) wie[m.id] = was; else delete wie[m.id]; oud?.(); }; } else if (was) wie[m.id] = was; else delete wie[m.id]; };
  // "That's odd" is er op dag 1 niet meer. Stil onthouden wat er botste, zodat dag 2 en verder kloppen
  { const oud = D.speur.tik; D.speur.tik = (...a) => { if (!aan()) return oud(...a); const id = D.speur.open1(); if (id === 'kip' || id === 'voor') D.speur.nu().raar[id] = ++D.speur.nu().t; }; }

  // ---- het pauzescherm, met "I'm stuck". Kan altijd, ook in de grot, in de smidse en 's avonds
  const pauze = el('div'), kader = el('div', 'perk'), knop = el('button', '', O.pauze.knop), door = el('button', '', O.pauze.verder), vast = el('button', '', Z.knop.vast); knop.id = 'pauzeknop'; pauze.id = 'pauzevak'; pauze.hidden = true; kader.append(el('h2', '', O.pauze.kop), door, vast); pauze.append(kader); $('boek').before(pauze); knop.id = 'pauzeknop'; $('boekknop').after(knop);
  let kiest = 0; const toon = () => { door.classList.toggle('nu', !kiest); vast.classList.toggle('nu', !!kiest); }, mag = () => S.fase === 'spel' && !!S.w1b && /^w1/.test(S.stap) && !S.zwart && !S.cam && !S.film && !D.praatNu() && !D.pet?.bezig() && !W.bezig() && $('begin').hidden && !M.SCHERMEN.some(n => D[n]?.aan) && !D.plattegrond?.aan();
  const dicht = () => { pauze.hidden = true; }, open = () => { if (!mag()) return; $('boek').hidden = true; for (const k of ['w', 'a', 's', 'd']) dispatchEvent(new KeyboardEvent('keyup', { key: k })); ik.loopt = false; kiest = 0; toon(); pauze.hidden = false; };
  const hulp = () => { dicht(); if (!aan() || S.stap !== 'w1vrij' && !avond()) return D.geduld.vraag(); const q = v(); q.hulp = 1; H.X().zoekt = 99; vinger = kijkvinger(); const t = avond() ? O.hulp.bed : q.luidt && !q.kring ? O.hulp.kring : X().pin?.[0] === 'k' ? O.hulp.klus : kaatklaar() ? O.hulp.kaat : VR.klaar() ? O.hulp.bank : VR.hint(1); if (t) { S.ballon = S.ballon.filter(b => b.o !== ik); roep(ik, t, 5); } };
  knop.onclick = e => { e.target.blur(); if (pauze.hidden) open(); else dicht(); }; door.onclick = dicht; vast.onclick = hulp;
  addEventListener('keydown', e => { if (e.ctrlKey || e.metaKey || e.altKey) return; const k = e.key.toLowerCase(), op = !pauze.hidden; if (!op) { if ((k === 'p' || k === 'escape') && $('boek').hidden && mag()) { e.preventDefault(); e.stopImmediatePropagation(); open(); } return; } e.preventDefault(); e.stopImmediatePropagation(); if (e.repeat) return; if (/^(p|escape)$/.test(k)) dicht(); else if (/^(w|s|arrowup|arrowdown)$/.test(k)) { kiest = +!kiest; klank.kies?.(); toon(); } else if (/^(e|enter| )$/.test(k)) kiest ? hulp() : dicht(); }, true);

  { const s = document.createElement('style'); s.textContent = `#pauzevak{--p:var(--u);position:absolute;inset:0;z-index:5;background:#1c0d22b8;display:grid;place-content:center;font:calc(var(--p)*15)/1.1 J15,monospace}#pauzevak[hidden]{display:none}#pauzevak>div{padding:calc(var(--p)*8) calc(var(--p)*20) calc(var(--p)*12);display:flex;flex-direction:column;gap:calc(var(--p)*6);text-align:center}#pauzevak button{text-align:center}#pauzevak button.nu{border-image-source:var(--f-knopa)}`; document.head.append(s); }

  // ---- elke tel: een pijl gaat uit zodra er iets veranderd is, en een klus die klaar is gaat van het bord
  let vinger = '', t = 0; const kijkvinger = () => JSON.stringify([S.stap, S.vrij.weet, S.vrij.zag, S.vrij.k, W.r(), V.terug(), X().zei, v().kring, v().luidt, v().petaf, v().paar, S.buik.length]);
  { const oud = D.stap; D.stap = dt => { if (!pauze.hidden) { if (S.fase === 'spel') { S.t += dt; return; } dicht(); } const uit = oud(dt); if (S.fase !== 'spel') return uit; knop.hidden = !mag(); if (!aan()) return uit; if ((t -= dt) > 0) return uit; t = .3; const q = v(), x = X(); H.X().open = 1; /* het boek gaat nooit vanzelf open */
      // de avond heeft geen pijl en geen bord. Loopt iemand lang rond, dan denkt Gloop een keer aan zijn bed
      if (avond() && S.vrij.licht && !S.kamer && !D.praatNu() && !q.bedzin && (q.bedt = (q.bedt || 0) + .3) > 40 && !S.ballon.length) { q.bedzin = 1; roep(ik, O.hulp.bed, 5); }
      if (q.hulp && kijkvinger() !== vinger) q.hulp = 0; if (x.pin?.[0] === 'k' && (avond() || !VR.klussen().includes(x.pin.slice(2)) && !D.praatNu())) x.pin = null;
      // hints van Gloop alleen bij een klus of briefje dat je zelf vastprikte: na drie en na vijf minuten
      if (x.pin !== q.pinwas) { q.pinwas = x.pin; q.pint = 0; q.pinh = 0; } else if (x.pin && x.pin[0] !== 'e' && !avond() && !S.kamer && !D.praatNu()) { q.pint += .3; if ((q.pint > 180 && q.pinh < 1 || q.pint > 300 && q.pinh < 2) && !S.ballon.length) { q.pinh++; const h = x.pin[0] === 'k' ? D.v(lees(x.pin.slice(2))[1]) : kaatklaar() ? O.hulp.kaat : VR.hint(q.pinh - 1); if (h) roep(ik, h, 5); } } return uit; }; }
  Object.assign(E, { klus, nieuws, spreek, extra, rijen, menu: kies, metbuur, hulp, kaatklaar, pauze: () => !pauze.hidden, gepind: () => { if (S.vrij?.v) v().hulp = 0; } });
})();
