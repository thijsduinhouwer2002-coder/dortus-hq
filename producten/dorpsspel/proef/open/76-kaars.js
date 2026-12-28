// Versie D: wie stak de kaars aan? (DAG-1-VRIJ.md, deel H). Wakker worden bij de stomp, de stilte op het plein, de vraag op het bankje en het licht bij de grot.
// Nergens zegt iemand dat Gloop weggelokt is, en nergens is te zien bij welk huis het licht verdwijnt.
// Onthouden: S.w1b.zag.kaars (de stomp gezien, dan staat de vraag in het dagboek), S.w1b.bank = { 1: { wie: 'truus', brief: 'tekst' } } wie je die avond verdacht, S.vrij.licht = 1 (het licht gezien, dag 2 leest dat)
(() => {
  const E = D.boekje; if (!E) return;
  const M = D.motor, { S, ik, wie, w, P, klank, praat, roep, kijk } = M, H = D.w1hulp, W = D.w1rond, N = D.NAMEN_EN, Z = D.VRIJ1_EN, K = D.KAARS1_EN, X = E.X, $ = id => document.getElementById(id);

  // ---- de stomp, meteen als hij wakker is
  const wakker = () => { const x = X(); if (S.stap !== 'w1grot' || S.kamer !== 'grot' || x.stomp || x.slaapt > 0 || ik.weg || S.zwart || D.praatNu() || (sinds += 1) < 40) return; x.stomp = x.vet = 1; kijk(ik, -1, 0); praat(K.stomp, () => { (x.zag ||= {}).kaars = 1; M.noteer('w1kaars', 1); }); }; let sinds = 0;

  // ---- de stilte op het plein: na Gloops vraag zegt drie tellen niemand iets, en Kate kijkt even naar Mina
  let stil = 0, was = null; const plein = dt => { const g = D.praatNu(), r = g?.regels[g.i]; if (!r || S.stap !== 'w1plein') { if (stil) { stil = 0; $('praat').style.visibility = ''; } return; }
    if (r === K.plein[2] && was !== g) { was = g; stil = 3; $('praat').style.visibility = 'hidden'; kijk(wie.kaat, wie.mina.x - wie.kaat.x, wie.mina.y - wie.kaat.y); } if (stil > 0) { g.n = 0; if ((stil -= dt) <= 0) { stil = 0; $('praat').style.visibility = ''; } } };

  // ---- op het bankje: wie stak die kaars aan? Overslaan mag, en niemand reageert
  const MENSEN = ['prul', 'sjaan', 'kaat', 'truus', 'bol', 'mina'], bank = dan => { const B = K.bank; let na = dan; const zet = (id, brief) => { (X().bank ||= {})[S.vdag || 1] = { wie: id, ...(brief ? { brief } : {}) }; if (MENSEN.includes(id)) (D.speur.nu().stenen ||= {})[1] = id; /* op dag 2 en 3 vraagt het steentje bij je bed het (46-w2-vrij.js), en die weet dan wie je gisteren koos */ klank.feit?.(); dan(); }, reden = id => () => { if (!E.bladen().length) return zet(id); E.laatzien('gloop', id === 'ander' ? B.ander : id === 'gloop' ? D.VERDACHT.ik : N[id], b => zet(id, b?.t), B.bewijs, B.geenbewijs); };
    praat([...(E.beloofd().length ? [D.RONDE18_EN.nogbeloofd] : []), ['gloop', B.vraag, [...MENSEN.map(id => E.gezichtkeus(id, N[id], null, () => { na = reden(id); })), [B.ander, 1, null, () => { na = reden('ander'); }], [B.weetniet, 1, null, () => { na = () => zet('weetniet'); }], [B.over, 1, null]]]], () => na()); };
  { const T = D.dagen.w1vrij, ok = T.kansen; T.kansen = k => ok((o, a, b, f, ...rest) => k(o, a, b, o === P.bank && E.vrij() ? () => bank(f) : f, ...rest)); }

  // ---- het licht bij de grot, vanaf het bankje. Een klein licht komt aan, gaat naar binnen, is drie tellen weg, en loopt terug achter het lege huis langs, het dorp in. Het dooft tussen de lantaarns, niet bij een deur
  const PAD = { grot: [P.grot.x, P.grot.y], cam: [P.grot.x - 90, P.grot.y + 90], heen: [[1405, 440], [1470, 446], [1490, 410], [1490, 284]], terug: [[1490, 284], [1490, 420], [1466, 446], [1405, 440], [1336, 450], [1250, 466], [1212, 520], [1150, 556]] }, licht = { x: 0, y: 0, r: 0, flik: 1 }; let aan = 0; Object.defineProperty(licht, 'uit', { get: () => !aan, set: () => {}, enumerable: true }); w.lampen.push(licht);
  const LANTAARN = doe(7, 9, p => p.rect(2, 0, 3, 1, '#6b4038').rect(1, 1, 5, 1, '#8f5a42').rect(1, 2, 5, 5, '#ffd860').rect(2, 3, 3, 3, '#fff6d0').rect(1, 7, 5, 1, '#8f5a42')), ding = H.extra(LANTAARN, 0, 0, 0, () => !aan), langs = (l, u) => { let tot = 0; const s = []; for (let i = 1; i < l.length; i++) tot += s[i] = Math.hypot(l[i][0] - l[i - 1][0], l[i][1] - l[i - 1][1]); let q = u * tot; for (let i = 1; i < l.length; i++) { if (q <= s[i]) { const f = q / s[i]; return [l[i - 1][0] + (l[i][0] - l[i - 1][0]) * f, l[i - 1][1] + (l[i][1] - l[i - 1][1]) * f]; } q -= s[i]; } return l.at(-1); };
  const zetlicht = ([x, y], r) => { aan = r > 0; licht.x = x; licht.y = y - 6; licht.r = r; ding.x = Math.round(x) - 3; ding.y = Math.round(y) - 12; ding.voet = y; };
  const zie = () => { S.vrij.licht = 1; const thuis = [ik.x, ik.y - 10]; H.speel({ duur: 15.5, van: thuis, cam: t => t < 13.6 ? H.gauw(thuis, PAD.cam, t / 2.2) : H.gauw(PAD.cam, thuis, (t - 13.6) / 1.9), klaar: () => { aan = 0; roep(ik, K.licht, 5); }, elk: f => { const t = f.t; ik.r = 'boven';
      if (t < 1.2) aan = 0; else if (t < 4) zetlicht(langs(PAD.heen, (t - 1.2) / 2.8), 46); else if (t < 7.2) aan = 0; else if (t < 13) zetlicht(langs(PAD.terug, (t - 7.2) / 5.8), 46 * Math.min(1, (13 - t) / .5)); else aan = 0; } }); };
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase !== 'spel' || !E.dag1()) { aan = 0; return uit; } wakker(); plein(dt); if (S.stap !== 'w1vavond') { aan = 0; return uit; }
      if (!S.vrij?.licht && !S.zwart && !S.kamer && !D.praatNu() && !H.isfilm() && S.sinds > 1.2) zie(); else if (S.vrij?.licht && !H.isfilm() && !X().lichtweg && !D.praatNu() && Math.hypot(ik.x - PAD.grot[0], ik.y - PAD.grot[1]) < 130) { X().lichtweg = 1; roep(ik, K.lichtweg, 4.5); } return uit; }; }
  Object.assign(E, { bank, zie });
})();
