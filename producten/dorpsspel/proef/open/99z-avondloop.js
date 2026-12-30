// Versie D: weinig loopwerk 's avonds, voor alle dagen tegelijk (ook de dagen die nog komen). De grens: 12 seconden leeg lopen achter elkaar, 30 op een hele avond. Test: test/avondloop.js
// 1. Op de akkers mag je op een hooibaal wachten tot het donker is. Je hoeft niet eerst terug naar het bankje bij het bord.
// 2. Loop je 's avonds de rand over naar de plek waar je moet zijn (of terug naar huis), dan kom je vlak bij die plek uit in plaats van aan de rand.
// 3. Begint de avond op het bankje en moet je naar een ander gebied, dan sta je daar meteen: je koos het net zelf (of het is de enige plek).
// 4. Wachtte je op de hooibaal, dan begint de avond ook vlak bij die plek.
(() => {
  const V = D.vraag23, R = D.reis, T = D.dagen; if (!V || !R || !D.boekje) return;
  const M = D.motor, { S, ik, hond, P } = M, AVOND = /^v\d+(avond|nacht)$|^n6Slaap$|^n8Terug$|^n10Terug$/ /* de weg terug na nacht 6, 8 en 10 */, NAAST = 105, W = R.WEG.akkers, K = 'akkers';
  const avond = () => !!S.vrij && S.fase === 'spel' && AVOND.test(S.stap);

  // waar het verhaal je vanavond wil hebben: [x, y, gebied], ook in het donkere beeld
  const doel = ook => { const z = S.zwart, f = S.zwartF, w = S.straks; S.zwart = 0; if (ook) S.straks = null; let p = null; try { p = DOEL[S.stap]?.((_, q) => ['', '', q])?.[2]; } catch (e) { /* deze avond wijst niets aan */ } S.zwart = z; S.zwartF = f; S.straks = w; return p || null; }, DOEL = {};
  // de laatste stappen loop je zelf: zet hem op zijn eigen pad, een klein stukje ervoor
  const zetbij = p => { const [x, y] = M.zoekVrij(p[0], p[1] + 56), l = M.kiesHier().pad(ik.x, ik.y, x, y); if (!l?.length) return false; const r = [[ik.x, ik.y], ...l]; let over = NAAST, i = r.length - 1; for (; i > 0; i--) { const d = Math.hypot(r[i][0] - r[i - 1][0], r[i][1] - r[i - 1][1]); if (d >= over) break; over -= d; } if (!i) return false;
    const a = r[i], b = r[i - 1], u = over / Math.hypot(a[0] - b[0], a[1] - b[1]); [ik.x, ik.y] = M.zoekVrij(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u); ik.loopt = false; M.kijk(ik, x - ik.x, y - ik.y); Object.assign(hond, { x: ik.x - 16, y: ik.y + 4, route: null, haal: null, loopt: false }); return true; };
  // op de akkers staat er geen gebied bij: dan is het een plek daar, of de uitgang als je ergens anders moet zijn
  const uitgang = p => { const u = R.WEG[S.oord]?.daar.uit; return !!u && Math.hypot(p[0] - u[0], p[1] - u[1]) < 30; }, inoord = p => !!p && (S.oord ? (!p[2] || p[2] === S.oord) && !uitgang(p) : !p[2]);
  const erheen = () => { const p = doel(); if (inoord(p)) zetbij(p); else if (!S.oord) zetbij([P.hol.x, P.hol.y - 34]); };

  // alleen als het doel aan de andere kant ligt. Wie 's avonds zomaar gaat wandelen, wandelt gewoon
  const moet = naar => { if (!avond()) return false; const p = doel(); return naar ? p?.[2] === naar : !!S.oord && !!p && !inoord(p); };
  { const a = W.dorp.rand, b = W.daar.rand; W.dorp.rand = (x, y) => a(x, y) || x < 34 && Math.abs(y - 842) < 40 && moet(K); W.daar.rand = (x, y) => b(x, y) || x > 1114 && Math.abs(y - 356) < 44 && ik.loopt && ik.r === 'rechts' && !ik.links /* niet meteen terug als je net aankomt */ && moet(null); }
  /* de haven is breed en leeg in de mist: wie naar huis loopt, is halverwege het pad al weg */ { const h = R.WEG.haven.daar, a = h.rand; let diep = false; /* wie net binnenkomt en even naar links stapt, wil nog niet weg */ h.rand = (x, y) => { if (ik.x > 400) diep = true; else if (ik.x < 70) diep = false; return a(x, y) || diep && x < 340 && S.oord === 'haven' && ik.loopt && ik.links && moet(null); }; }
  let reist = 0; { const oud = R.naar; R.naar = id => { const was = S.zwartF; reist = avond() && moet(id === 'dorp' ? null : id) ? 1 : 0; oud(id); if (reist && S.zwartF && S.zwartF !== was) { const f = S.zwartF; S.zwartF = () => { f(); erheen(); }; } }; }

  // een avond die in een ander gebied speelt: niet eerst het hele dorp door
  let was = '', t0 = 0; const mee = dt => { if (!avond() || S.kamer || S.zwart || D.praatNu() || S.straks) { if (S.stap !== was && !avond()) was = ''; return; } if (S.stap === was) return; const p = doel(); if (!p) return; if (!p[2]) { if ((t0 += dt) > 1) { was = S.stap; t0 = 0; } return; } if (M.afst(P.bank, ik) > 90) { was = S.stap; return; } was = S.stap; t0 = 0; M.overgang(() => { R.aan(p[2], null); const q = doel(); if (inoord(q)) zetbij(q); }); };

  // ---- de hooibalen op de akkers: overdag, op de dagen dat je daar bezig bent
  const BAAL = [{ x: 535, y: 474, hoog: 26, kamer: K }, { x: 141, y: 346, hoog: 26, kamer: K }], DAG = { v8vrij: () => D.vrij8, v9vrij: () => D.vrij9, v10vrij: () => D.vrij10, v11vrij: () => D.vrij11?.staat().fase === 'klaar' && D.vrij11, v12vrij: () => D.vrij12, v13vrij: () => D.vrij13?.staat().fase === 'klaar' && D.vrij13, v14vrij: () => D.vrij14?.klaar() && D.vrij14, v15vrij: () => D.vrij15?.klaar() && D.vrij15, v16vrij: () => D.vrij16?.klaar() && D.vrij16, v17vrij: () => D.vrij17?.klaar() && D.vrij17, v18vrij: () => D.vrij18?.klaar() && D.vrij18, v19vrij: () => D.vrij19?.klaar() && D.vrij19, v20vrij: () => D.vrij20?.klaar() && D.vrij20, v21vrij: () => D.vrij21?.klaar() && D.vrij21, v22vrij: () => D.vrij22?.klaar() && D.vrij22, v23vrij: () => D.vrij23?.klaar() && D.vrij23, v24vrij: () => D.vrij24?.klaar() && D.vrij24, v25vrij: () => D.vrij25?.klaar() && D.vrij25, v26vrij: () => D.vrij26?.klaar() && D.vrij26, v27vrij: () => D.vrij27?.klaar() && D.vrij27, v28vrij: () => D.vrij28?.klaar() && D.vrij28, v29vrij: () => D.vrij29?.klaar() && D.vrij29, v30vrij: () => D.vrij30?.klaar() && D.vrij30 };
  const mag = () => !!S.vrij && S.fase === 'spel' && S.oord === K && S.kamer === K && (DAG[S.stap]?.() || null), dichtst = () => BAAL.slice().sort((a, b) => M.afst(a, ik) - M.afst(b, ik))[0]; let stil = 0;
  const wacht = (api, b) => D.vrij2.bankje(() => { S.zit = 0; if (S.oord) R.aan(null, S.oord); api.avond(); const p = doel(1); if (!p || p[2] && S.straks /* er komt nog een vraag waar je heen wilt: die gaat ervan uit dat je in het dorp staat */) return; if (p[2]) R.aan(p[2], null); const q = doel(1); if (inoord(q)) zetbij(q); }, b);
  for (const st in DAG) { const q = T[st]; if (!q) continue; const oud = q.kansen; q.kansen = k => { oud(k); const api = !S.zwart && mag(); if (!api || api.bezig || api.spel) return; for (const b of BAAL) k(b, 30, 'zitten', () => wacht(api, b), stil > 1 ? 6 : -200, 'zitten tot het avond is'); }; }
  { const oud = D.stap; D.stap = dt => { stil = D.praatNu() ? 0 : stil + dt; const uit = oud(dt); mee(dt); return uit; }; }
  D.avondloop = { erheen: oord => M.overgang(() => { R.aan(oord, S.oord); const p = doel(1); if (inoord(p)) zetbij(p); }), zin: 'I could sit on the hay bale until it\'s dark.', inoord, punt: () => { const b = mag() && dichtst(); return b ? [b.x, b.y - 26] : null; }, BAAL, DAG, doel, AVOND, GRENS: { stuk: 12, avond: 30 } };
  for (const st of M.STAPPEN) if (AVOND.test(st) && T[st]) { const q = T[st]; DOEL[st] = q.wijst || q.doel; }
})();
