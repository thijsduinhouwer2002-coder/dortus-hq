// Versie D: iemand betrappen ("that's not true!"), zelf zeggen wie de kippen losliet, en wat er gebeurt als je Mina aanwijst. Bouwlijst: DAG-1-VRIJ.md, deel B, C en H4.
// Onthouden in S.vrij.v: mis = { bol: 2 } missers (twee is genoeg tot het avond is, behalve bij Kate en Piffle), paar: Kate is betrapt over het hok, binnen: Mina zit achter het raam door jou, goed: weer goedgemaakt, kaatlaat, truusbuiten
(() => {
  const E = D.boekje; if (!E) return;
  const M = D.motor, { S, ik, wie, w, P, klank, praat, roep, kijk } = M, W = D.w1rond, V = D.vrij, H = D.w1hulp, N = D.NAMEN_EN, Z = D.VRIJ1_EN, K = D.KAARS1_EN, OK = D.ONTKNOPING.kippen, R = D.RAAR, v = () => S.vrij.v, X = E.X;
  const PAAR = [['kip.kaat', 'kip.feest'], ['voor.prul', 'voor.sjaan'], ['kaat.was', 'kaat.laat'], ['truus.laatst', 'truus.laat'], ['sjaan.vat', 'otis.vat']], tegen = k => PAAR.flatMap(p => p[0] === k ? [p[1]] : p[1] === k ? [p[0]] : []), past = (a, b) => a.find(k => tegen(k).some(q => b.includes(q)));
  E.botst = tags => !!past(tags, E.bladen().flatMap(b => b.k || []));
  const NOOIT = /^(kaat|prul|teun|ivo)$/ /* bij hen kun je altijd nog met iets goeds komen */, genoegzin = id => /^w1/.test(S.stap) && Z.genoeg[id] || D.DAG23_EN.genoeg[id] || D.DAG23_EN.genoeg.ander;
  const avond = () => S.stap === 'w1vavond', genoeg = id => !avond() && !NOOIT.test(id) && (v().mis?.[id] || 0) > 1 && v().misop?.[id] === E.ontwikkeling(id); /* hoorde of deed je sindsdien iets nieuws, dan mag het weer */

  // ---- midden in een gesprek iets anders laten zeggen, en daarna door waar je was. Stond er een vraag op het scherm, dan komt die terug
  const tussen = l => { const g = D.praatNu(); if (!g) return; const [id, , keus] = g.regels[g.i], rest = g.bladen.slice(g.blad + 1).join(' '), staart = rest ? [[id, rest, keus]] : g.keus ? [[id, g.tekst, g.keus]] : []; g.regels.splice(g.i + 1, 0, ...l, ...staart); door(g); };
  /* los: wat er na het oude gesprek zou gebeuren vervalt, want dat gesprek is niet afgemaakt */ const afbreken = (l, dan, los) => { const g = D.praatNu(), oud = g.klaar; g.regels.splice(g.i + 1, Infinity, ...l); g.klaar = () => { if (!los) oud?.(); if (!D.praatNu()) dan?.(); }; door(g); };
  const door = g => { g.blad = g.bladen.length - 1; g.keus = null; g.n = 999; g.slot = 0; D.doeE(); };

  const antwoord = (z, b, toon) => { const id = z.w, q = v(), tags = E.kenmerken(id, z.heel), roept = Z.gloop.roep; q.riep = 1; if (D.vraag23?.aan() && D.vraag23.antwoord(z, b, tags, tussen, afbreken, toon)) return; const k = past(tags, b.k || []);
    if (S.stap === 'w1kring' && id === 'kaat' && k) return tussen([roept, ...D.GESPREK.vrijer1.kaatnogniet]);
    if (k) { klank.feit?.(); D.speur.nu(); }
    if (k === 'kip.kaat') { const A = OK.aanwijzing[b.w]; q.paar = 1; V.weet('kippen', b.w); D.speur.nu().raar.kip ||= ++D.speur.nu().t; minakomt(); return afbreken([roept, ['gloop', A.zeg], Z.goedpaar.stil, ['kaat', A.goed], ...Z.goedpaar.na], () => wieware(Z.wie.vraag)); }
    if (k === 'kip.feest') return tussen([roept, ...(R.kip.na[id] || [])]);
    if (k === 'voor.prul' || k === 'voor.sjaan' && id === 'sjaan') { D.speur.nu().na['voor_' + id] = 1; return tussen([roept, ...(b.w === 'prul' && id === 'prul' ? R.voor.na.prul.slice(1) : R.voor.na[id])]); }
    if (k === 'kaat.was') { q.kaatlaat = 1; /* "Where else would I be?" komt niet meer na haar bekentenis */ const g = D.praatNu(); g.bladen = g.bladen.slice(0, g.blad + 1); if (/^Where else/.test(g.regels[g.i + 1]?.[1])) g.regels.splice(g.i + 1, 1); return tussen([roept, K.na.kaat_laat.zeg[b.w] || K.na.kaat_laat.zeg.truus, ...K.na.kaat_laat.regels]); }
    if (k === 'kaat.laat' && b.k.includes('kaat.was')) return tussen([roept, ...K.na.getuige[id]]);
    if (k === 'truus.laatst' || k === 'kaat.laat' && b.k.includes('truus.laat')) { const al = q.truusbuiten; q.truusbuiten = 1; return tussen([roept, ...(al ? [K.na.truus_nogeens] : K.na.truus_laatst)]); }
    if (k === 'truus.laat') return tussen([roept, ...K.na.kaat_truus]); if (k === 'sjaan.vat') { q.vatbetrapt = 1; return tussen([roept, ...K.na.sjaan_vat]); } if (k === 'otis.vat') return tussen([roept, ...K.na.otis_vat]);
    // het goede briefje, maar bij een andere zin van dezelfde persoon: telt niet als misser
    const zei = Object.keys(X().zei?.[id] || {}); if (Z.netniet[id] && past(zei, b.k || [])) return tussen([roept, [id, Z.netniet[id]]]);
    /* deze antwoorden gaan over het hok, dus alleen als ze het net over haar kippen had */ if (id === 'kaat' && /hen|chicken/i.test(z.heel) && bron(b) && OK.aanwijzing[bron(b)].fout) return tussen([roept, [id, foutzin(b)]]);
    if (!Z.klopt[id]) { const n = q.misander = (q.misander || 0) + 1; return tussen([roept, [id, Z.klopt.ander[(n - 1) % 2]]]); }
    if ((q.mis?.[id] || 0) > 1 && !NOOIT.test(id)) q.mis[id] = 0; const n = (q.mis ||= {})[id] = (q.mis[id] || 0) + 1; (q.misop ||= {})[id] = E.ontwikkeling(id); klank.fout?.(); tussen([roept, [id, n < 3 ? Z.klopt[id][n - 1] : genoegzin(id)], ...(n === 2 && !NOOIT.test(id) ? [[id, genoegzin(id)]] : [])]); };
  // wat er tegen Kate past, en bij welk van haar antwoorden het hoort
  const bron = b => (b.k || []).includes('hok') ? 'hok' : (b.k || []).includes('wie') ? b.w : (b.k || []).includes('kaars') ? 'kaars' : /huge back/.test(b.t) ? 'rug' : '', bewijst = b => /^(hok|sjaan|truus)$/.test(bron(b));
  // Sals tweede zin gaat over eieren, dus dan begint Kate niet over stro
  const foutzin = b => /eggs in a party/.test(b.t) ? Z.fouteieren : OK.aanwijzing[bron(b)].fout;
  E.roep = o => { const z = E.nu(); if (!z || z.w === 'gloop' || E.toont() || !E.vrij()) return; if (!E.bladen().length) { klank.kies?.(); M.meld(Z.gloop.leeg, 3); return; } if (genoeg(z.w)) return tussen([[z.w, genoegzin(z.w)]]); E.laatzien(z.w, o?.t || D.praatNu().tekst, b => { if (b) toonkaart(b, () => antwoord(z, b, !!o)); }, o?.vraag); };
  // het briefje komt groot in beeld
  const kaart = document.createElement('div'); kaart.id = 'bewijskaart'; kaart.hidden = true; document.getElementById('praat').before(kaart); let kaartT = 0;
  const toonkaart = (b, dan) => { const t = document.createElement('span'); t.textContent = b.p ? b.t : `"${b.t}"`; kaart.replaceChildren(E.plaat(b), t); kaart.hidden = false; kaartT = 4.5; dan(); };
  { const s = document.createElement('style'); s.textContent = '#bewijskaart{position:absolute;z-index:3;right:6%;top:9%;max-width:46%;display:flex;gap:calc(var(--u)*7);align-items:center;background:#fffaf0;color:#3a2230;border:calc(var(--u)*2) solid #d8336c;padding:calc(var(--u)*6) calc(var(--u)*8);font:calc(var(--u)*15)/1.1 J15,monospace}#bewijskaart[hidden]{display:none}#bewijskaart canvas{flex:none;width:calc(var(--u)*36);height:calc(var(--u)*36);object-fit:contain;image-rendering:pixelated}'; document.head.append(s); }

  // ---- wie liet het hok open? Een gezicht, en bij Kate zelf ook een briefje
  const ZES = ['prul', 'sjaan', 'kaat', 'truus', 'bol', 'mina'], kent = id => id === 'kaat' || !!X().kent?.[id] || !!X().zei?.[id], gezicht = (id, t, ant, doe) => Object.assign([t, 1, ant, doe], { wie: id });
  const wieware = vraag => { let dan = null; const F = Z.fout, q = v(), ander = id => gezicht(id, N[id], [['gloop', Z.wie.zeg.ander(N[id])], ['kaat', F[id].kaat]]);
    praat([[...vraag, [...ZES.filter(kent).map(id => id === 'kaat' ? gezicht(id, N.kaat, [['gloop', Z.wie.zeg.kaat], Z.wie.bewijs, ...(E.bladen().some(bewijst) ? [] : [['gloop', Z.gloop.bewijs]])], () => { if (E.bladen().some(bewijst)) dan = bewijs; }) : id === 'mina' ? gezicht(id, N.mina, q.binnen ? [Z.mina.nogeens] : [], () => { if (!q.binnen) dan = beschuldig; }) : ander(id)), gezicht('gloop', D.VERDACHT.ik, [['gloop', Z.wie.zeg.gloop], ['kaat', F.gloop.kaat]]), Z.wie.weetniet]]], () => { if (dan) dan(); else if (!q.binnen) minaterug(); }); };
  const bewijs = () => E.laatzien('kaat', Z.wie.bewijs[1], b => { if (!b) return praat([Z.wie.niets], minaterug); if (!bewijst(b)) { const A = OK.aanwijzing[bron(b)]; klank.fout?.(); return praat([['kaat', A?.fout ? foutzin(b) : OK.fout.wie], Z.wie.bewijs], bewijs); } klank.feit?.(); toonkaart(b, () => slot(OK.aanwijzing[bron(b)])); }, 'What will I show her?');
  const slot = A => { const q = v(), was = q.binnen, [s0, s1, s2] = OK.slot, voor = [['gloop', A.zeg], ['kaat', A.goed], OK.vragen[1].dus[0]], na = [...(X().zei?.kaat?.['truus.laat'] ? K.slot.slice(0, 1) : K.slot) /* over Tilda zei ze het al */, s2], klaar = () => { S.vrij.weet.kippen.opgelost ||= 99; V.weet('kippen', 'verteld'); q.stil = 0; M.hartje(wie.kaat); if (was) q.goed = 1; minaterug(); };
    if (!was) return praat([...voor, s0, s1, ...na], klaar); const g = Z.mina.goed.map(r => r[2] === 'KEUZES' ? [r[0], r[1], s1[2]] : r); praat([...voor, ...g.slice(0, 3)], () => { minauit(); M.straks(.9, () => praat([...g.slice(3), ...na], klaar)); }); };

  // ---- Mina. Ze staat bij de vijver, dus ze komt aanlopen zodra Kate betrapt is. Zit ze binnen door jou, dan zie je haar achter het raam
  const DEUR = [202, 545], RAAM = { x: 229, y: 545, hoog: 26 }, bijhek = () => [...M.zoekVrij(wie.kaat.x + 40, wie.kaat.y + 14), 'rechts', 1];
  const minakomt = () => { const m = wie.mina; if (v().binnen || avond()) return; if (M.afst(m, wie.kaat) > 260) D.meteen('mina', ...M.zoekVrij(wie.kaat.x + 330, wie.kaat.y - 30), 'rechts', 1, null); D.zet('mina', ...bijhek(), 96); }, minaterug = () => { if (v().binnen || avond() || S.stap !== 'w1vrij') return; D.zet('mina', ...(W.r().mina === 3 ? V.PLEK : W.PLEK).mina, 72); };
  const minain = () => { v().binnen = v().blaam = 1; /* blaam blijft, ook als ze de dag erna weer buiten is */ Object.assign(wie.mina, { binnen: true, route: null, loopt: false, x: DEUR[0], y: DEUR[1] }); D.zet('mina', null); H.fx('deuropen', .6); }, minauit = () => { v().binnen = 0; H.fx('deuropen', .6); D.meteen('mina', ...DEUR, 'onder', 0, null); if (S.stap === 'w1vrij') D.zet('mina', ...bijhek(), 70); };
  const beschuldig = () => { const l = Z.mina.beschuldig, n = l.findIndex(r => r[1] === 'Now.') + 1; if (M.afst(wie.mina, wie.kaat) > 120 && !avond()) D.meteen('mina', ...bijhek(), null); praat(l.slice(0, n), () => { D.zet('mina', ...DEUR, 'boven', 0, 62); loopt = 6; M.straks(1.1, () => praat(l.slice(n), () => { if (!v().binnen) minain(); })); }); };
  let loopt = 0;
  // haar gezicht achter het raam: het bovenste stuk van haar portret, klein, in een donker ruitje
  const RUIT = D.mk(16, 14), ruit = () => { const g = RUIT.getContext('2d'); g.imageSmoothingEnabled = false; g.fillStyle = '#4a2c34'; g.fillRect(0, 0, 16, 14); g.fillStyle = '#ffe2a0'; g.fillRect(1, 1, 14, 12); g.drawImage(D.portret('mina', null, 0, false), 3, 0, 20, 20, 2, 1, 12, 12); g.fillStyle = '#4a2c34'; g.fillRect(0, 13, 16, 1); };
  H.extra(RUIT, RAAM.x - 8, RAAM.y - 26, RAAM.y + 2, () => !(S.fase === 'spel' && /^w1(vrij|vavond|kring)$/.test(S.stap) && S.vrij?.v?.binnen)); w.dingen.sort((a, b) => a.voet - b.voet);
  const bijraam = () => { const q = v(), l = Z.mina.weer; if (q.raam) { klank.praat('mina'); roep(RAAM, l[(q.raam++ - 1) % l.length], 3.5); return; } q.raam = 1; praat(Z.mina.praat); };
  for (const st of ['w1vrij', 'w1vavond']) { const T = D.dagen[st], ok = T.kansen; T.kansen = k => { ok((o, ...a) => { if (o === wie.mina && S.vrij?.v?.binnen) return; k(o, ...a); }); if (E.vrij() && v().binnen && !S.kamer && !S.oord && !S.zwart) k(RAAM, 40, 'praten', bijraam, 20, 'talk to Mina'); }; }
  // de vergadering, als ze dan nog binnen zit
  { const oud = D.vrijer.kring; D.vrijer.kring = () => { const l = oud(); if (!E.vrij() || !v().binnen) return l; const i = l.findIndex(r => r[0] === 'kaat' && /I have a child/.test(r[1])), uit = l.filter(r => !(r.als === 'kaat.mina')); uit.splice(i < 0 ? 2 : i, 0, ...Z.mina.kring); return uit; }; }

  { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (kaartT > 0 && ((kaartT -= dt) <= 0 || !D.praatNu())) { kaartT = 0; kaart.hidden = true; } if (S.fase !== 'spel') { kaart.hidden = true; return uit; }
      const q = S.vrij?.v; if (!q) return uit; if (!/^w1/.test(S.stap)) { if (q.binnen) { q.binnen = 0; if (wie.mina.x === DEUR[0]) wie.mina.binnen = false; } return uit; } const m = wie.mina;
      if (loopt > 0) { loopt -= dt; if (Math.hypot(m.x - DEUR[0], m.y - DEUR[1]) < 9 || loopt <= 0) { loopt = 0; minain(); } } else if (q.binnen && !m.binnen) { Object.assign(m, { binnen: true, route: null, loopt: false, x: DEUR[0], y: DEUR[1] }); D.zet('mina', null); }
      if (q.binnen && !S.kamer && !S.oord && !D.praatNu() && !S.ballon.length && !q.langs && M.afst(RAAM, ik) < 110 && loopt <= 0) { q.langs = 1; klank.praat('mina'); roep(RAAM, Z.mina.langs, 4); }
      if (q.binnen) ruit(); if (q.tijd > 0 && !q.riep && !q.halfuur && !D.praatNu() && !S.kamer && (q.speelt = (q.speelt || 0) + dt) > 1800 && !S.ballon.length) { q.halfuur = 1; roep(ik, Z.gloop.halfuur, 5); }
      if (avond() && q.mis && !q.misweg) { q.mis = {}; q.misweg = 1; } return uit; }; }
  Object.assign(E, { genoeg, wieware, tussen, minain, minauit, minaterug, bewijst, RAAM, gezichtkeus: gezicht, kent, ZES });
})();
