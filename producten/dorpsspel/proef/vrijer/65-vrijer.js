// De vrijere dag 1 (inhoud/bouwklaar/VRIJE-DAG-1-PROEF.md). Alleen in versie C van de gratis proef: python3 build.py uit.html proef hoed vrijer
// Na het gesprek op het plein is alles meteen open. De speler begint zelf een spoor door iemand aan te spreken, en luidt zelf de bel voor de kring.
// S.vrij.v = { kring: 1 als de kring geweest is, luidt: 1 als Piffle zelf geluid heeft, kaatv/tzag: die eerste gesprekken zijn geweest, spoor: { prul: 1 } welke begonnen zijn en in welke volgorde,
//   nu: het spoor op het bord, bord: 'spoor' of 'klus', tijd: seconden vrij gelopen, stil: seconden niets nieuws gehoord, hint: hoeveel hints er al waren, klus: seconden bezig met dezelfde klus, pijl: 1 als de speler erom vroeg, menu: wat iemand te bespreken had toen je er was, petn: hoe vaak de pet op was, petaf: 1 als Piffle het zei }
(() => {
  const M = D.motor, { S, ik, wie, afst, kijk, klank, roep, praat, naar, tel, zoekVrij, P } = M, T = D.dagen.w1vrij, W = D.w1rond, V = D.vrij, Z = D.GESPREK.vrijer1, OUD = D.GESPREK.vrij, B = D.BOEK.vrij, N = D.NAMEN_EN, HINT = D.HINT1_EN, H = D.w1hulp;
  B.weet.kippen.kaat = D.BOEK.vrijer1.weet.kippen.kaat; const BK = D.BOEK.vrijer1, $ = id => document.getElementById(id);
  const n = () => S.vrij, v = () => S.vrij.v ||= { kring: 0, spoor: {}, nu: null, bord: 'spoor', tijd: 0, stil: 0, hint: 0, klus: 0, menu: {}, petn: 0 }, aan = () => S.stap === 'w1vrij' && !!S.vrij, waar = id => n().speur?.waar?.[id], kip = () => n().weet.kippen;
  const BEL = [...zoekVrij(872, 478), 'rechts', 0], KRUK = { x: 949, y: 432 }, RUST = 900, ZELF = 765 /* pas als het avond wordt: de bel is van de speler */, SPOREN = ['kippen', 'prul', 'truus'], X2 = D.VRIJER2_EN, X3 = D.VRIJER3_EN, SALBIJ = [...zoekVrij(816, 482), 'rechts', 0], GEZICHT = { kippen: 'kaat', prul: 'prul', truus: 'truus' };
  const meet = t => D.teller?.meld(t);

  // ---- begin, en na de kring
  const begin = () => { Object.assign(W.r(), { prul: 3 }); W.beeld(); S.hoofd = 1; delete S.vrij; V.begin(); v(); };
  const nakring = () => { const q = v(), k = n().k.truus; delete wie.otis; q.kring = 1; q.salweg = 1; q.luidt = 0; q.stil = 0; q.hint = 0; q.menu = {}; naar('w1vrij'); W.beeld(); V.iedereen(); if (!k) { D.zet('truus', 854, 506, 'rechts', 0, 66); H.X().tr = 0; } };
  const kring = () => { const q = v(), /* wat je voor de vergadering al deed, telt mee in wat ze zeggen */ l = D.GESPREK.w1.kring.flatMap(z => z[0] === 'kaat' && /henhouse was closed/.test(z[1]) ? kip().verteld ? X2.kringtoe : n().k.kaat > 1 ? X2.kringterug : n().k.kaat && V.terug() >= 3 ? X2.kringterugnieuw : [q.kaatv ? Z.kringkaat : z] : n().k.truus > 1 && z[0] === 'truus' ? [/work for me/.test(z[1]) ? X3.kringtruus.al : X2.kringtruusslot] : /* met de pet op hoorde je waar Piffle stond: dan kun je het hier aan iedereen vragen */ z[0] === 'sjaan' && z[2] && q.petaf ? [[z[0], z[1], [X3.kringprul, ...z[2]]]] : [z]); if (q.petaf) wie.otis = D.buren.maak('otis'); return q.luidt ? [...Z.belvanzelf, ...l] : l; };
  // help je Tilda voor de vergadering, dan is zij de eerste die over de stemming begint
  { const klaarT = OUD.truusklaar; Object.defineProperty(D.GESPREK.w1, 'hamerweg', { configurable: true, get: () => S.vrij?.v && !v().kring ? X2.truusklaar : klaarT }); }
  const luid = () => { klank.bel(); M.straks(.7, () => { klank.bel(); W.kring(); D.zet('truus', ...H.VEEG.truus.slice(0, 4), 110); }); };
  const plek = id => { if (!aan()) return null; const q = v(); if (q.luidt && !q.kring && W.KR[id]) return W.KR[id]; return id === 'prul' ? BEL : id === 'sjaan' && salhier() ? SALBIJ : null; };
  // Sal staat bij het begin naast Piffle, zodat hun verhalen meteen botsen. Ken je ze allebei en ben je verderop, dan loopt ze terug naar haar herberg
  const salhier = () => aan() && !v().salweg && !v().kring;

  // ---- sporen: begonnen, af, en wat je er het laatst over hoorde
  const begonnen = id => id === 'kippen' ? Object.keys(kip()).length > 0 || !!v().kip : id === 'prul' ? !!(waar('prul') || waar('sjaan')) : !!(v().tzag || n().k.truus), kaars = () => !!(v().kaars || n().weet.kaars.kaat);
  const af = id => id === 'kippen' ? !!kip().verteld : id === 'prul' ? !!v().petaf : id === 'truus' ? !!n().weet.plein.truus : false;
  const regels = id => { const q = n().weet; if (id === 'kippen') return Object.keys(q.kippen).filter(k => B.weet.kippen[k] && k !== n().speur?.kort && (!q.kippen.verteld || k !== 'opgelost')).sort((a, b) => q.kippen[a] - q.kippen[b]).map(k => B.weet.kippen[k]);
    if (id === 'prul') return [...['prul', 'sjaan'].filter(waar).sort((a, b) => waar(a) - waar(b)).map(k => BK.weet.prul[k]), ...(af('prul') ? [BK.weet.prul.opgelost] : [])]; if (id === 'truus') return [BK.weet.truus.zag, ...(af('truus') ? [BK.weet.truus.opgelost] : [])]; return [BK.weet.kaars.zelf, ...(q.kaars.kaat ? [BK.weet.kaars.kaat] : [])]; };
  // zolang niemand zei dat er kippen los zijn, gaat de vraag over wat je wel hoorde
  const kipweet = () => kip().kaat || v().kip || v().kring, vraag = id => id === 'kippen' && !kipweet() ? ['bol', 'mina', 'prul'].some(k => kip()[k]) ? 'What was a chicken doing at the party?' : kip().sjaan || kip().truus ? 'Why was Kate late for the party?' : 'Why is Kate\'s basket in the henhouse?' : BK.vraag[id === 'prul' && waar('prul') && waar('sjaan') ? 'prulbeide' : id];
  const alles = () => SPOREN.every(af), klaar = () => v().kring && alles();

  // ---- praten. Heeft iemand meer dan een ding te vertellen, dan kiest de speler
  const KNOP = { bol: 'What happened to your table?', kaat: 'What are you counting?', mina: 'Who are you talking to?', sjaan: 'What\'s wrong with that stool?' };
  // ze staan naast elkaar, dus de een hoort wat de ander zegt
  const botst = id => { if (salhier() && waar('prul') && waar('sjaan')) { const m = id === 'prul' ? 'sjaan' : 'prul'; klank.praat(m); roep(wie[m], id === 'prul' ? X2.salbij : X2.prulbij, 3.5); v().botst = 1.6; } };
  const over = id => { const l = [], q = v(), r = W.r()[id], K = V.KIP[id];
    if (D.speur.stond(id)) l.push(['waar', 'Where were you that night?', los => praat(D.WAAR1[id].slice(los ? 0 : 1), () => { const s = D.speur.nu(); s.waar[id] = ++s.t; klank.schrijf?.(); botst(id); })]);
    if (K && !n().zag[id] && !kip().verteld) { const [f, k] = K, weet = S.zei[f] === 'ja', kort = ['bol', 'mina', 'prul'].filter(a => n().zag[a]).length > 1 && OUD[id + 'kipgenoeg']; const t = OUD[k + (weet ? 'weet' : '')], g = t[0][0] === 'gloop' && t[0][1].length < 37; /* past Gloops eerste zin op de knop, dan zegt hij hem niet nog eens */ const lang = { bol: weet ? 'Did you see a chicken too?' : 'Tell me about the party.', mina: 'How was the party?', prul: 'Did you see a chicken too?', truus: 'Was Kate late for the party?', sjaan: 'Was Kate late for the party?' }; l.push(['feest', kort ? 'Did you see a chicken too?' : g ? t[0][1] : id === 'mina' && weet ? 'Did you see a chicken too?' : lang[id], los => { if (kort) D.speur.nu().kort = id; praat(kort || t.slice((g || id === 'mina' && !weet) && !los ? 1 : 0), () => { n().zag[id] = 1; V.vlag(f, id); }); }]); }
    if (D.speur.naover(id)) l.push(['odd' + D.speur.naover(id), D.RAAR_KNOP, () => D.speur.spreekna(wie[id])]);
    if (r === 0 && KNOP[id] && !(id === 'sjaan' && salhier()) /* haar kruk staat bij de herberg */) l.push(['klus', KNOP[id], () => id === 'mina' && l.length > 1 ? praat([['mina', 'My lantern.'], ...D.GESPREK.w1.rond.mina.slice(1)], () => { W.r().mina = 1; }) : W.spreekrond(wie[id])]);
    if (id === 'kaat' && (q.kaatv || q.kring) && !n().k.kaat) l.push(['kip', 'Are your chickens back yet?', () => praat(kip().verteld ? OUD.kaatna : OUD.kaat, () => { n().k.kaat = 1; if (!kip().verteld) V.weet('kippen', 'kaat'); })]); return l; };
  const teken = id => over(id).map(q => q[0]).join();
  const bark = m => { const l = D.PRAAT[m.id].filter(t => !/laughed at my joke/.test(t) /* vandaag niet: Kate is boos */); m.vz = ((m.vz ?? -1) + 1) % l.length; return l[m.vz]; };
  // boven een keuze: eerste keer de eerste zin, daarna de tweede. Gewone praatjes passen daar niet, die vragen vaak zelf iets
  const opening = m => { const q = v().open ||= {}, l = D.VRAAGKOP1_EN[m.id], i = q[m.id] || m.id === 'truus' /* zij staat buiten en hamert dan niet */ ? 1 : 0; q[m.id] = 1; return l[i]; };
  const kies = (id, zin, l, weg) => { let doe = null; praat([[id, zin, [...l.map(q => [q[1], 1, q[3] || '', () => { doe = q[2]; }]), weg]]], () => doe?.()); };
  // Piffle bij de bel, tot de kring geweest is
  const belmenu = () => { const q = v(), eerst = !q.bel; q.bel = 1; const l = over('prul').filter(z => z[0] !== 'klus'), z = (eerst ? Z.bel : Z.belnog).at(-1), nog = z[2].find(k => k[3] === 'bel.nog'); q.menu.prul = teken('prul'); let doe = null; praat([...(eerst ? Z.bel.slice(0, -1) : []), ['prul', z[1], [...l.map(k => [k[1], 1, '', () => { doe = k[0] === 'waar' ? () => praat(D.WAAR1.prul.slice(1), () => { const s = D.speur.nu(); s.waar.prul = ++s.t; klank.schrijf?.(); botst('prul'); }) : k[2]; }]), [nog[0], 1, nog[2]], /* onderaan, zodat niemand hem per ongeluk luidt */ [z[2][0][0], 1, z[2][0][2], () => { doe = luid; }]]]], () => doe?.()); };
  const spreek = m => { const id = m.id, q = v(), r = W.r()[id]; if (S.mee) return true; if (id !== 'truus' && r === undefined) return oud.spreek(m); kijk(m, ik.x - m.x, ik.y - m.y);
    if (r === 2 || r === 1 && W.basis.knop(m)) return W.spreekrond(m);
    if (id === 'prul' && !q.kring) return q.luidt ? W.kring() : belmenu(), true;
    if (id === 'kaat' && !q.kaatv && !q.kring && !V.opgelost()) return praat(Z.kaatvoor, () => { q.kaatv = 1; V.weet('kippen', 'kaat'); }), true;
    if (id === 'truus' && !q.tzag && !n().k.truus) return praat(Z.truuszag, () => { q.tzag = 1; }), true;
    if (id === 'kaat' && V.opgelost()) return D.ontknoop.start('kippen', { heb: V.heb0(), terug: V.terug() >= 3 || n().k.kaat > 1, klaar: () => { V.weet('kippen', 'verteld'); M.hartje(m); } }), true;
    if (id === 'kaat' && n().k.kaat === 1 && V.terug() >= 3) return V.kipklaar(), true;
    const l = over(id); q.menu[id] = teken(id); if (l.length === 1) return l[0][2](1), true; if (l.length) return kies(id, opening(m), l, ['Never mind.', 1, '']), true;
    if (r === 1) return W.spreekrond(m); klank.praat(id); roep(m, id === 'kaat' && n().k.kaat === 1 ? `${3 - V.terug()} to go. They don't like running.` : bark(m), 4); m.wacht = 3; return true; };
  const nieuws = id => { const q = v(), r = W.r()[id]; if (q.luidt && !q.kring) return id === 'prul'; /* ze staan met z'n vijven te wachten: een teken is genoeg */ if (r === 2) return true; if (id === 'prul' && !q.kring) return !q.bel; if (id === 'kaat' && (V.opgelost() || !q.kring && !q.kaatv || n().k.kaat === 1 && V.terug() >= 3)) return true; if (id === 'truus' && !n().k.truus && !q.tzag) return true;
    // een teken alleen bij wie iets weet voor de vraag op het bord. Anders heeft iedereen er een, en wordt het afvinken
    const past = k => k === 'waar' ? /sjaan|prul/.test(id) && (!q.nu || q.nu === 'prul') : k === 'feest' ? q.nu === 'kippen' : k !== 'klus'; const t = over(id).map(z => z[0]).filter(past).join(); return !!t && t !== q.menu[id] && !(q.menu[id] && t.split(',').every(k => q.menu[id].split(',').includes(k))); };

  // ---- het bord
  // er kunnen er meer tegelijk lopen: de laatste die je begon staat op het bord
  const klussen = () => [...W.WIE.filter(id => W.r()[id] === 1), ...(n().k.kaat === 1 && V.terug() < 3 ? ['kip'] : [])], klus = () => { const l = klussen(), q = v(); if (l.includes(q.welke)) return q.welke; return l.at(-1) || ''; };
  const doel = t => { if (!aan() || W.bezig()) return D.LEEG; const q = v(), b = klus();
    if (b && q.bord === 'klus') { const w = q.klus > 90; if (b === 'kip') { const l = V.weg(), d = l.length && M.dichtst(l); return [...KIPPEN, !w ? null : tel('kip') || !d ? [V.HEK.x, V.HEK.y - 26] : [d.x, d.y - 20], V.terug() + '/3', 'c-kip', 'kaat', 1]; } return [W.LEES[b][0], W.LEES[b][1], w ? W.plekvan(b) : null, b === 'kaat' ? W.r().kar + tel('pompoen') + '/3' : '', 'c-' + b, b, 1]; }
    if (q.bank || klaar()) return [/* 's ochtends is het nog niet laat */ q.tijd > RUST * .7 ? D.DOEL.vrijer1_EN.laat[0] : 'Call it a day?', D.DOEL.vrijer1_EN.laat[1], [P.bank.x, P.bank.y - 26], '', 'c-laat', null, 1];
    if (!q.kring && (q.luidt && (!q.nu || af(q.nu)) || alles())) return q.luidt ? [...D.DOEL.w1.kring, [W.KRINGPLEK.x, W.KRINGPLEK.y - 26], '', 'c-kring', 'prul', 1] : [...X3.belbord, q.pijl ? pijlplek() : null, '', 'c-bel', 'prul', 1];
    if (!q.nu) return [...D.DOEL.vrijer1_EN.geen, q.pijl ? pijlplek() : null, '', 'c-geen', null, 1]; const l = regels(q.nu); return [vraag(q.nu), l.at(-1) || '', q.pijl && !af(q.nu) ? pijlplek() : null, '', 'c-' + q.nu + l.length, GEZICHT[q.nu], 1]; };

  // ---- hints, voor het spoor op het bord
  const sleutel = () => { const q = v(), s = q.nu && !af(q.nu) ? q.nu : null; if (!s) return !q.kring && (V.opgelost() || af('prul')) ? 'bel' : 'geen'; if (s === 'kippen') return !kipweet() ? 'kaat' : V.opgelost() ? 'kippenklaar' : !n().zag.mina ? 'kippen' : !kip().hok ? 'kippenmina' : 'kippenrest'; if (s === 'prul') return waar('prul') && waar('sjaan') ? 'prul' : waar('prul') ? 'prulalleen' : 'sjaanalleen'; return 'truus'; };
  const rest = () => ['sjaan', 'bol', 'truus', 'prul'].find(id => !n().zag[id]) || 'kaat', hint = i => { const k = sleutel(); if (!k) return ''; if (k === 'kaat') return D.RAAR.kip.verder; if (k === 'kippenrest') return i ? `I could ask ${N[rest()]} about the party.` : HINT.kippen.vaag; return k === 'geen' && i && salhier() ? X2.hint.plek : HINT[k][i ? 'plek' : 'vaag']; };
  const kop = id => [wie[id].x, wie[id].y - 44], pijlplek = () => { const k = sleutel(); return { geen: () => kop('sjaan'), bel: () => kop('prul'), sjaanalleen: () => kop('prul'), kippenklaar: () => kop('kaat'), kaat: () => kop('kaat'), kippen: () => kop('mina'), kippenmina: () => [V.MANDP.x, V.MANDP.y - 18], kippenrest: () => kop(rest()), prulalleen: () => kop('sjaan'), prul: () => [KRUK.x, KRUK.y - 24], truus: () => wie.truus.binnen ? [1120, 318] : kop('truus') }[k]?.() || null; };
  let peil = '', peilt = 0; const vinger = () => { const q = n(); return JSON.stringify([Object.keys(q.weet.kippen), q.weet.plein, q.weet.kaars, q.speur?.waar, q.speur?.na, q.v.kaatv, q.v.tzag, q.v.kip, q.v.kaars, q.v.kring, q.v.petaf, q.zag]); }, klusstand = () => JSON.stringify([klus(), W.r(), V.terug(), S.buik.length]);
  let kstand = '';
  const loop = dt => { const q = v(); if (D.praatNu() || S.kamer || S.zwart || S.zit || S.oord || W.bezig() || D.speur.raar || D.pet?.bezig()) return; q.tijd += dt;
    if ((peilt -= dt) <= 0) { peilt = .4; const p = vinger(); if (p !== peil) { if (peil) { q.stil = 0; q.hint = 0; q.pijl = 0; } peil = p; }
      for (const id of SPOREN) if (!q.spoor[id] && begonnen(id)) { q.spoor[id] = Object.keys(q.spoor).length + 1; meet('eerste spoor: ' + id); if (!q.nu || af(q.nu)) { q.nu = id; } if (Object.keys(q.spoor).length > 1 || q.nu !== id) M.meld(`New in your notebook: ${vraag(id)}`, 4); }
      if (kaars() && !q.kaarsm) { q.kaarsm = 1; M.meld(`For another day: ${vraag('kaars')}`, 4); }
      if (!q.salweg && waar('prul') && waar('sjaan') && afst(wie.sjaan, ik) > 240) { q.salweg = 1; D.zet('sjaan', ...W.PLEK.sjaan, 56); }
      if (q.nu && af(q.nu) && (q.klaart = (q.klaart || 0) + .4) > 15) { q.klaart = 0; q.nu = SPOREN.filter(id => q.spoor[id] && !af(id)).sort((a, b) => q.spoor[b] - q.spoor[a])[0] || null; }
      const l = klussen(), vers = q.klussen ? l.find(k => !q.klussen.includes(k)) : null; if (vers) q.welke = vers; q.klussen = l; const k = klusstand(); if (k !== kstand) { /* een nieuwe klus komt op het bord. Daarna blijft staan wat je zelf koos */ if (kstand && vers) q.bord = 'klus'; q.klus = 0; kstand = k; } }
    bijbel(dt);
    // loop je van het plein weg terwijl hun verhalen botsen, dan denkt Gloop aan de pet
    if (!q.petn && !q.petz && waar('prul') && waar('sjaan') && afst(KRUK, ik) > 150 && !S.ballon.length && !S.straks && (q.petw = (q.petw || 0) + dt) > 3) { q.petz = 1; roep(ik, X3.petsneller[q.groet ? 0 : 1], 5); }
    if (klus() && q.bord === 'klus') { q.klus += dt; return; } if (klaar()) return; q.stil += dt;
    if (q.hint < 2 && q.stil > (sleutel() === 'prul' ? [75, 150] : [180, 300])[q.hint] && !S.ballon.length) { const t = hint(q.hint++); if (t) { roep(ik, t, 5.5); meet(`hint ${q.hint}: ${sleutel()}`); } } if (q.stil > 420 && q.hint === 2) { q.hint = 3; if (sleutel()) M.meld('Stuck? Your notebook can show you the way. Press B.', 6); }
    if ((q.tijd > ZELF || alles() && q.stil > 90 /* er valt niets meer te doen */) && !q.kring && !q.luidt) { q.luidt = 1; klank.bel(); M.straks(.7, () => klank.bel()); meet('Piffle luidde zelf'); roep(wie.prul, X2.belavond, 4); M.meld('The bell is ringing in the square.', 6); V.iedereen(); }
    if (q.tijd > RUST && !q.laat && q.kring) { q.laat = 1; M.meld(D.DOEL.vrijer1_EN.laat.join(' '), 7); } };
  // Piffle bij de bel: hij groet de pet op de kruk alsof het Otis is, en hij klaagt af en toe over de kou. Alleen als je in de buurt bent
  const bijbel = dt => { const q = v(), m = wie.prul; if (q.botst > 0) q.botst -= dt; if (q.kring || q.luidt || S.ballon.length || S.straks || q.botst > 0 || afst(m, ik) > 190) return; q.bij = (q.bij || 0) + dt; const k = (waar('prul') ? 1 : 0) + (waar('sjaan') ? 1 : 0);
    if (!q.petn && k && (q.groet || 0) < k && q.bij > 2.5) { q.groet = k; q.bij = 0; kijk(m, KRUK.x - m.x, 0); klank.praat('prul'); roep(m, X2.petgroet, 3); if (!q.denk) { q.denk = 1; M.straks(3.2, () => { if (!D.praatNu() && !D.pet?.bezig()) roep(ik, X2.petdenk, 4); }); } return; }
    if (q.bij > ((q.kou ?? -1) < 3 ? 75 : 200)) { q.bij = 0; klank.praat('prul'); roep(m, X2.kou[(q.kou = (q.kou ?? -1) + 1) % X2.kou.length], 4); } };
  const uur = () => S.vrij && S.stap === 'w1vrij' ? 540 + Math.min(1, v().tijd / RUST) * 510 : 540;

  // ---- het boekje, eerste bladzijde: links jouw vragen, rechts wat je daarover hoorde. E zet de vraag op het bord
  const opbord = () => { const q = v(), b = klus(); return b && q.bord === 'klus' ? 'k_' + b : q.nu; }, KIPPEN = ['Bring the chickens back', 'Swallow them, and let them go in Kate\'s henhouse.'], lees = b => b === 'kip' ? KIPPEN : W.LEES[b];
  const rijen = () => { const q = v(), l = SPOREN.filter(id => q.spoor[id] || begonnen(id)).sort((a, b) => (q.spoor[a] || 9) - (q.spoor[b] || 9)).map(id => [id, vraag(id)]); for (const b of klussen()) l.push(['k_' + b, lees(b)[0]]); if ((sleutel() || klus() && q.bord === 'klus') && !(q.luidt && !q.kring)) l.push(['wijs', 'Show me where to go']); /* de pijl komt alleen als je erom vraagt */ if (q.kring) l.push(['bank', 'Call it a day. (Sit on the bench.)']); return l; };
  const blad = (e, l, i, klik) => { const el = (t, c, x) => { const k = document.createElement(t); if (c) k.className = c; if (x !== undefined) k.textContent = x; return k; }, q = v(), id = l[i]?.[0], rij = el('div', 'oddrij'), links = el('div'), rechts = el('div'), u = el('ul');
    l.forEach(([k, t], j) => { const li = el('li', 'kan' + (j === i ? ' nu' : '') + (af(k) ? ' af' : ''), t + (k === opbord() ? '  (on the board)' : '')); li.onclick = () => klik(j); u.append(li); }); links.append(u); if (!l.length) links.append(el('p', '', 'Nothing yet. I should ask around.'));
    if (SPOREN.includes(id)) { const r = el('ul'); for (const t of regels(id)) r.append(el('li', 'weet', t)); rechts.append(el('h3', '', af(id) ? 'Answered' : 'What I heard'), r); }
    if (kaars()) /* hoort bij een latere dag, dus je kunt hem niet kiezen */ links.append(el('h3', '', 'For another day'), el('p', 'later', vraag('kaars')), ...regels('kaars').map(t => el('p', 'later', t))); rij.append(links, rechts); $('boek').classList.add('breed'); for (const k of ['vol', 'twee', 'ruim']) $('boek').classList.remove(k); if (/^k_/.test(id)) rechts.append(el('h3', '', 'What I promised'), el('p', '', D.v(lees(id.slice(2))[1])));
    e.replaceChildren(el('h2', '', 'What I want to know'), rij, ...(q.kring ? [el('p', '', D.DOEL.vrij.groot[1].replace('{n}', 31 - M.vdag()))] : []) /* voor de vergadering weet je nog niets van de stemming */, el('p', '', `${l.length ? 'W and S: choose.  E: put it on the board.  ' : ''}A and D: turn the page.  B: close.`)); };
  const gekozen = id => { const q = v(); if (/^k_/.test(id)) { q.welke = id.slice(2); q.bord = 'klus'; q.klus = 0; q.bank = 0; return; } if (id === 'wijs') { if (klus() && q.bord === 'klus') { q.klus = 91; H.X().zoekt = 99; return; } q.pijl = 1; meet('pijl: ' + sleutel()); return; } if (id === 'bank') { q.bank = 1; q.bord = 'spoor'; return; } q.bank = 0; if (q.nu !== id) { q.stil = 0; q.hint = 0; } q.nu = id; q.pijl = 0; q.klaart = 0; q.bord = 'spoor'; meet('koos een spoor in het boekje'); };

  const oud = { ...T };
  T.spreek = spreek; T.voor = m => nieuws(m.id); T.doel = doel; T.knop = m => m.id === 'kaat' && v().kring && V.opgelost() ? 'uitleggen hoe het zat' : W.basis.knop(m);
  T.kansen = k => { oud.kansen(salhier() ? (o, ...a) => { if (o !== W.DING.sjaan) k(o, ...a); } : k); if (S.kamer || W.bezig() || S.zwart) return; const q = v(); if (q.luidt && !q.kring) k(W.KRINGPLEK, 50, 'in de kring', () => W.kring(), 60, 'in de kring gaan staan');
    if (!begonnen('kippen')) for (const d of V.weg()) if (afst(d, ik) < 34) { k(d, 34, 'bekijken', () => praat(q.kring ? [['gloop', `That's one of the three ${N.kaat} is missing.`]] : Z.kiplos, () => { q.kip = 1; }), 40, 'look at the chicken'); break; }
    if (!q.kaars) k({ x: 1040, y: 306, hoog: 20 }, 44, 'bekijken', () => praat(D.GESPREK.w1.grot, () => { q.kaars = 1; }), 40, 'look at the candle'); };
  T.tik = dt => { oud.tik(dt); if (aan()) loop(dt); };
  // de bel op een paaltje, naast Piffle
  const PAAL = doe(14, 30, p => { p.rect(6, 6, 3, 22, '#8f5a42').rect(6, 6, 1, 22, '#c98f5a').rect(1, 5, 12, 2, '#a86f4a').rect(1, 5, 12, 1, '#e0ac74').rect(3, 28, 9, 1, '#5a3530').rect(9, 8, 4, 1, '#f3cc92').rect(8, 9, 6, 5, '#e8b440').rect(8, 9, 2, 5, '#ffe08a').rect(7, 14, 7, 1, '#a8702c').rect(10, 15, 2, 1, '#5a3530'); });
  H.extra(PAAL, BEL[0] - 26, BEL[1] - 28, BEL[1] + 1, () => !(S.nieuwbegin && S.fase === 'spel' && /^w1(vrij|kring)$/.test(S.stap))); M.w.dingen.sort((a, b) => a.voet - b.voet);
  // nog een pompoen in zijn buik als hij gaat zitten: die gaat naar de kar van Kate. 's Avonds vertelt Sal wie er overdag bij haar timmerde
  const naarbed = () => { const r = W.r(), k = tel('pompoen'); if (!k) return; for (let i = 0; i < k; i++) M.eruit('pompoen'); r.kar = Math.min(3, r.kar + k); v().pomp = 1; W.beeld(); };
  { const A = D.dagen.w1vavond, o = A.tik; A.tik = dt => { o(dt); const q = S.vrij?.v; if (!q || S.kamer || S.zwart || S.ballon.length || D.praatNu()) return; if (q.pomp) { q.pomp = 0; roep(ik, X3.pompoen, 4.5); } else if (!q.inn && afst(wie.sjaan, ik) < 170) { q.inn = 1; klank.praat('sjaan'); roep(wie.sjaan, X3.herberg[1], 5); } }; }
  D.vrijer = { naarbed, aan, begin, nakring, kring, plek, nieuws, uur, rijen, blad, kies: gekozen, v, af, sleutel, over, luid, truuswacht: () => n() && !n().k.truus && !v().tzag, magzitten: () => !!v().kring, magopen: () => Object.keys(v().spoor).length > 0, salhier };
})();
