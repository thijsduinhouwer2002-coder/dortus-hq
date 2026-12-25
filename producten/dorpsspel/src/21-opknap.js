// Het dorp knapt op: van gesloopt naar bewoond. Leest alleen wat er al is (w.kapot, w.daken, S.schoon, S.dag en welke wijken open zijn).
// D.opknap.stand(plek) geeft 0 gesloopt, 1 opgeruimd, 2 heel, 3 bewoond. Spullen komen erbij met D.opknap.erbij({ plek, van, tot, c, x, y }).
// Alles hangt in D.wereld.dingen met een eigen 'weg', dus het spel tekent het vanzelf. Het spel roept alleen D.opknap.tik(dt, S, M) aan.
D.opknap = (() => {
  const w = D.wereld, P = {}, lijst = [], dak = i => w.daken[i].weg, ding = i => w.kapot[i].gemaakt, S = () => D.S || {}, film = () => S().fase === 'film';
  const geheugen = () => { const s = S(); s.gebied = s.gebied || {}; return s.gebied.dorp = s.gebied.dorp || { dag: {} }; };
  // wat er heel moet zijn voordat een plek 'heel' heet. Zonder eigen reparatie telt hoeveel van de acht er heel is.
  const aantal = () => w.kapot.filter(k => k.gemaakt).length + w.daken.filter(d => d.weg).length;
  const KLAAR = { bakker: () => dak(0), raadhuis: () => dak(1), smid: () => dak(2), altijd: () => dak(3), plein: () => ding(0) && ding(1) && ding(2) && ding(3), herberg: () => aantal() >= 3, kaat: () => aantal() >= 4, omstandig: () => aantal() >= 5, maandag: () => aantal() >= 6, vijver: () => aantal() >= 6, hol: () => aantal() >= 2, rand: () => aantal() >= 8 };
  const HOOGST = { altijd: 2, omstandig: 2, maandag: 2 };                                  // de drie dichte panden blijven dicht
  const wijk = id => !!(D.wijken && D.wijken.open(S(), id));
  const reken = p => { const s = S(), max = HOOGST[p] ?? 3; if (D.opknap.vast != null) return Math.min(max, D.opknap.vast);
    if (film()) { const q = s.sloop; if (q) return q[p] ? 0 : max; return dak(0) ? max : 0; }                                                     // in de intro is het dorp eerst heel en bewoond, daarna kapot
    if (!s.schoon && !KLAAR[p]()) return 0; if (!KLAAR[p]()) return 1; const d = geheugen().dag[p]; return Math.min(max, d !== undefined && s.dag > d ? 3 : 2); };
  const stand = p => P[p] ?? (P[p] = reken(p));
  // o: plek, van en tot (standen waarin het er staat, tot en met), of als: () => ja of nee, c (plaatje, of functie van de tijd), x, y (voet, midden onder), voet, plat, wieg, schaduw
  // plaatjes die pas na het laden getekend worden, in stukjes van een paar milliseconden, of meteen als ze in beeld komen. c heeft al wel zijn maat.
  const later = [], lui = (c, f) => { c.maak = () => { if (!f) return; const q = f; f = null; q(); }; later.push(c.maak); return c; };
  const beetje = () => { const t = performance.now(); while (later.length && performance.now() - t < 3) later.shift()(); if (later.length) setTimeout(beetje, 12); }; setTimeout(beetje, 60);
  const erbij = o => { const c0 = typeof o.c === 'function' ? o.c(0) : o.c, ox = o.ox ?? c0.width >> 1, oy = o.oy ?? c0.height - 2, d = { x: o.x - ox, y: o.y - oy, voet: o.plat ? 2 : o.voet ?? o.y, wieg: o.wieg || 0, naam: o.naam || 'opknap' }, st = { o, d, aan: false, wacht: 0, maak: () => { c0.maak?.(); slag?.maak(); } }; let slag = null;
    if (typeof o.c === 'function') Object.defineProperty(d, 'c', { get: () => o.c(S().t || 0), enumerable: true }); else d.c = o.c;
    const weg = { get: () => !st.aan, set: () => { }, enumerable: true, configurable: true }; Object.defineProperty(d, 'weg', weg); lijst.push(st);
    if (!o.plat && o.schaduw !== false) { const s = slag = D.mk(c0.width + 26, 22); lui(s, () => { c0.maak?.(); const q = s.getContext('2d'); q.setTransform(1, 0, -.62, .42, 16, 18); q.drawImage(c0, -ox, -oy); q.setTransform(1, 0, 0, 1, 0, 0); q.globalCompositeOperation = 'source-in'; q.fillStyle = 'rgba(27,42,99,.3)'; q.fillRect(0, 0, s.width, s.height); }); const e = { c: s, x: o.x - 16, y: o.y - 18, voet: 2, wieg: 0, naam: 'opknapslag' }; Object.defineProperty(e, 'weg', weg); w.dingen.push(e); }
    w.dingen.push(d); w.dingen.sort((a, b) => a.voet - b.voet); return d; };
  const hoort = o => (o.van === undefined || stand(o.plek) >= o.van) && (o.tot === undefined || stand(o.plek) <= o.tot) && (!o.als || o.als());
  // Verandert er iets terwijl de speler ernaar kijkt, dan loopt het als een golf van Gloop af: wat dichtbij is eerst, en wat op dezelfde plek staat tegelijk.
  // Buiten beeld, in een kamer, in het zwart, na een nacht of na een sprong staat alles er meteen goed.
  let eerst = true, dag, px = 0, py = 0, stil = 0;
  const lijf = (l, M) => { const o = l.o, b = (l.d.c.width >> 1) + 7, raak = m => m && !m.binnen && !m.kamer && !m.weg && Math.abs(m.x - o.x) < b && m.y > o.y - 10 && m.y < o.y + 7; return raak(M.ik) || raak(M.hond) || S().mensen.some(raak); };
  // is er iets neergezet waar al een kip of een los ding lag, dan schuift dat opzij. Anders kun je er nooit meer bij
  let schuif = 0;
  const opzij = (s, M) => { for (const d of s.los) { if (d.kamer || d.eigen || d.dak || d.soort === 'kool' || d.vl > 0 || D.vrijNu(d.x, d.y)) continue; const [x, y] = M.zoekVrij(d.x, d.y); if (Math.hypot(x - d.x, y - d.y) < 4 || Math.hypot(x - d.x, y - d.y) > 90) continue; Object.assign(d, { x, y, doelX: x, doelY: y, bx: x, by: y }); } };
  const tik = (dt, s = S(), M) => { const f = film(), g = f ? null : geheugen();
    // wat tegelijk met een nieuwe dag heel blijkt, was gisteren al klaar (opgeslagen spel, of 'verder bij dag 3')
    if (g) { const d = s.dag !== dag && s.dag > 1 ? s.dag - 1 : s.dag; for (const p in KLAAR) if (g.dag[p] === undefined && KLAAR[p]()) g.dag[p] = d; }
    for (const p in KLAAR) P[p] = reken(p);
    const ik = M && M.ik, zie = !eerst && ik && s.fase === 'spel' && !s.kamer && !s.oord && !s.zwart && s.dag === dag && Math.abs(ik.x - px) + Math.abs(ik.y - py) < 40 && D.opknap.vast == null;
    dag = s.dag; if (ik) { px = ik.x; py = ik.y; } stil -= dt;
    const cx = ik ? Math.max(320, Math.min(w.W - 320, s.cam ? s.cam[0] : ik.x)) : 0, cy = ik ? Math.max(180, Math.min(w.H - 180, s.cam ? s.cam[1] : ik.y - (s.camy || 0))) : 0;
    for (const l of lijst) { const wil = hoort(l.o); if (wil === l.aan) { l.wacht = 0; continue; }
      const o = l.o, beeld = Math.abs(o.x - cx) < 390 && o.y > cy - 200 && o.y < cy + 290;
      if (zie && beeld) { l.wacht = l.wacht || .4 + Math.hypot(o.x - ik.x, o.y - ik.y) / 150; l.wacht -= dt; if (l.wacht > 0) continue;
        if (!o.plat && wil && lijf(l, M)) { l.wacht = .2; continue; }                          // staat er iemand, dan wacht het tot die weg is
        l.maak(); if (!o.plat && !s.fx.some(q => q.opknap && q.t < .25 && Math.abs(q.x - o.x) + Math.abs(q.y - o.y) < 34)) s.fx.push({ stof: 1, opknap: 1, x: o.x, y: o.y, t: 0 });
        if (!o.plat && wil && stil <= 0) { stil = .3; (M.klank.timmer || M.klank.klop)(); } }   // je hoort dat er iemand aan het klussen is
      else if (wil && beeld) l.maak();
      if (wil && !o.plat) schuif = .3;
      l.aan = wil; l.wacht = 0; }
    if (schuif > 0 && M && s.fase === 'spel' && !s.kamer && !s.oord && (schuif -= dt) <= 0) opzij(s, M); eerst = false; };
  return { stand, erbij, lui, tik, wijk, aantal, KLAAR, lijst, vast: null };
})();
