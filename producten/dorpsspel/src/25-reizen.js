// Reizen: te voet naar de haven en de akkers, de huizen daar in, en terug.
// De gebieden zelf staan in 16 tot en met 29 (D.gebied.haven en D.gebied.akkers, D.kamers). Dit is alleen de reis ernaartoe.
// Een gebied wordt pas getekend als het pad open is: in kleine stukjes terwijl je loopt, de rest tijdens het zwarte beeld.
// Voor het verhaal: D.reis.open('haven'), D.reis.deur('joop', true of false), D.gebied.haven.doen en .bewoners.
// S.oord is het gebied waar je bent (leeg in het dorp). S.gebied.haven is wat het spel over de haven onthoudt.
// Alles buiten het dorp heeft een veld kamer: 'haven', 'akkers' of de naam van een huis daar. Zo ziet het dorp er niets van.
(() => {
  const w = D.wereld;
  const WEG = {
    haven: { dorp: { aan: [1487, 992, 'boven'], rand: (x, y) => y > 1002 && Math.abs(x - 1490) < 40, uit: [1487, 976] }, daar: { aan: [48, 138, 'rechts'], rand: (x, y) => x < 27 && Math.abs(y - 134) < 40, uit: [40, 118] } },
    akkers: { dorp: { aan: [50, 843, 'rechts'], rand: (x, y) => x < 29 && Math.abs(y - 842) < 34, uit: [40, 824] }, daar: { aan: [1112, 357, 'links'], rand: (x, y) => x > 1133 && Math.abs(y - 356) < 40, uit: [1120, 338] } },
    jaagpad: { dorp: { aan: [914, 982, 'boven'], rand: (x, y) => y > 1002 && Math.abs(x - 914) < 34, uit: [914, 978] }, daar: { aan: [214, 48, 'onder'], rand: (x, y) => y < 27 && Math.abs(x - 214) < 40, uit: [214, 40] } },
    heuvel: { dorp: { aan: [894, 70, 'onder'], rand: (x, y) => y < 52 && Math.abs(x - 894) < 30, uit: [894, 62] }, daar: { aan: [550, 716, 'boven'], rand: (x, y) => y > 740 && Math.abs(x - 550) < 40, uit: [550, 728] } } };
  const VELDWERK = d => S.vrij && d.id === 'bloemzak';                                       // de zakken meel van dag 4 blijven bij de molen
  const LATEN = ['steen', 'stok', 'brood', 'laars', 'vis', 'jam', 'deken', 'behang'];       // dit blijft liggen waar je het liet, de rest komt mee terug
  const TEKST = {
    dicht: { jaagpad: ['Een hekje. Daarachter hoor ik water.', 'Nat gras, en een pad dat weet waar het heen wil.'], get heuvel() { return [D.S.dag < 16 ? 'Er staat Later. Dat is niet nu.' : 'De trap ligt in stukken. Ik ben zacht, maar niet zo zacht.']; }, get akkers() { return [D.S.nieuwbegin && D.S.vdag > 1 ? 'Een hele boom, dwars over het karrenpad. Zonder Kaat ga ik daar niet onderdoor.' : 'Een hele boom, dwars over het karrenpad. Daar kom ik niet omheen.', 'Iemand is begonnen met zagen. En weer gestopt.']; }, haven: ['Met touw vastgebonden. De knoop ziet er boos uit.', 'Daarachter ruikt het naar vis en naar touw.'] },
    verder: { akkers: ['Hier houdt het pad op. Voor vandaag wel.', 'Dat is een eind lopen. Ik blijf bij de molen.'], haven: ['Daar is het bos. Dat is voor een andere keer.'] } };
  const G = {}; let M, S, ik;                  // M is het spel zelf en bestaat pas na 40-spel.js
  const klok = () => S.tijd % 1440, donker = () => klok() >= 1290 || klok() < 360 || S.stap[0] === 'n';
  const mag = b => !b.als || b.als(S, M), pak = (o, k) => (o[k] = o[k] || []);

  // bewoners: { id, naam, x, y, plekken: [[x, y], ...], uit of beeld, als(S, M), nacht: true (ook buiten als het donker is) }
  const beeldVan = b => { let f = b.beeld || D.figuur?.[b.id]; if (typeof f === 'function') f = f(); return f?.onder ? { beeld: f } : f?.beeld?.onder ? f : { uit: f?.huid ? f : b.uiterlijk || b.uit || { huid: '#e2a07c', haar: '#54414e', shirt: '#4c8fb0', broek: '#54414e' } }; };
  const roepOp = n => { for (const b of D.gebied[n].bewoners) { let m = M.wie[b.id]; if (m && m.gebied !== n) { if (!mag(b) || M.NODIG[S.stap] === b.id || m.kamer) continue; m.geleend = [m.x, m.y]; m.gebied = n; Object.assign(m, { x: b.x, y: b.y, binnen: false, kamer: n, route: null }); }
      if (!m) { const f = beeldVan(b); m = M.mens(b.id, b.naam, { ...(f.uit || {}), ...(f.beeld ? { huid: '#e2a07c', haar: '#54414e', shirt: '#4c8fb0', broek: '#54414e' } : {}) }, [b.x, b.y], b.plekken?.length ? b.plekken : [[b.x, b.y]], 0); if (f.beeld) Object.assign(m, { beeld: f.beeld, hoed: f.hoed, eigen: f.hoed }); Object.assign(m, { x: b.x, y: b.y, gebied: n, kamer: n }); M.wie[b.id] = m; S.mensen.push(m); } m.bron = b; } };
  const naarHuis = () => S.mensen.forEach(m => { if (!m.geleend) return; Object.assign(m, { x: m.geleend[0], y: m.geleend[1], geleend: null, gebied: null, kamer: null, route: null, bron: null }); });
  const wandel = dt => { const slaap = donker(); for (const m of S.mensen) { if (!m.gebied) continue; m.kamer = m.gebied; const b = m.bron; if (m.gebied !== S.oord || !b) continue; m.binnen = !mag(b) || slaap && !b.nacht; if (m.binnen || S.kamer !== S.oord) continue; const l = b.plekken?.length ? b.plekken : [[b.x, b.y]]; if ((m.wacht -= dt) > 0) { m.loopt = false; continue; } const p = l[m.plek % l.length]; if (l.length > 1 || Math.hypot(m.x - p[0], m.y - p[1]) > 6) { if (D.loop(m, p[0], p[1], 38, dt)) { m.route = null; m.plek++; m.wacht = 3 + D.hash(S.t * 10, m.x) * 6; m.r = 'onder'; } } else m.loopt = false; } };

  // ---- op reis
  const klaar = {}, R = D.reis = { WEG, G, klaar }; const start = () => { if (M) return; ({ S, ik } = M = D.motor); S.open = S.open || {}; S.deur = S.deur || {}; S.gebied = S.gebied || {}; };
  // naar een gebied (of null: het dorp). Zwart beeld, en dat blijft zwart tot alles klaar is
  R.naar = id => { start(); const van = S.oord; id = id === 'dorp' ? null : id; if (S.zwart || (van || null) === id) return; if (id) { R.zwartduur = 0; S.wachtOp = () => { const t = performance.now(), ok = D.gebied[id].alvast(14); R.zwartduur += performance.now() - t; return ok; }; } M.overgang(() => R.aan(id, van)); };
  let net = false; /* net aangekomen, misschien nog op de rand: dan niet meteen weer terug */ R.aan = (id, van = S.oord) => { start(); net = true; if (id) { D.gebied[id].alvast(Infinity); klaar[id] = true; } const [x, y, r] = id ? WEG[id].daar.aan : (WEG[van] || WEG.haven).dorp.aan; naarHuis(); if (van) meenemen(van); M.naarBuiten(x, y, id); const [a, b] = M.zoekVrij(x, y); Object.assign(ik, { x: a, y: b, r: r === 'links' ? 'rechts' : r, links: r === 'links', loopt: false });
    Object.assign(M.hond, { x: a + (r === 'rechts' ? -16 : r === 'links' ? 16 : 14), y: b + (r === 'boven' ? 6 : 3), route: null, haal: null, wacht: .5, loopt: false }); S.rook = []; S.zit = 0; S.drempel = null;
    if (id) { roepOp(id); if (!pak(S, 'geweest').includes(id)) S.geweest.push(id); } };
  // wat het verhaal nog nodig kan hebben, blijft nooit achter waar je niet meer bent: het ligt naast het pad in het dorp
  // in de vrije dagen raap je geen strandspul op: dan blijft het ook op het strand liggen
  const strandspul = d => !!S.vrij && /^v([5-9]|\d\d)/.test(S.stap) && ['schelp', 'hout', 'steen', 'glas', 'zeester', 'laars', 'veer'].includes(d.id);
  const meenemen = van => { let i = 0; for (const d of S.los) { const g = d.kamer === van || D.kamers[d.kamer]?.gebied === van; if (!g || d.eigen || LATEN.includes(d.id) || VELDWERK(d) || strandspul(d)) continue; const [x, y] = [WEG[van].dorp.aan[0] + (van === 'haven' ? 26 - i % 4 * 17 : 20 + i % 4 * 16), WEG[van].dorp.aan[1] - (van === 'haven' ? 26 : -10) + (i >> 2) * 10]; i++; Object.assign(d, { kamer: null, vl: 0, x, y, doelX: x, doelY: y, bx: x, by: y, naarvrij: 1 }); } };
  R.ochtend = () => { start(); naarHuis(); for (const n of Object.keys(WEG)) meenemen(n); ik.weg = false; S.wachtOp = null; };
  R.los = () => { S.oord = null; vrijleggen(); };
  const vrijleggen = () => S.los.forEach(d => { if (!d.naarvrij || d.kamer || S.kamer) return; delete d.naarvrij; const [x, y] = M.zoekVrij(d.x, d.y); Object.assign(d, { x, y, doelX: x, doelY: y, bx: x, by: y }); });
  R.open = (id, ja = true) => { start(); S.open[id] = ja; w.zetUit(id, ja); };
  R.deur = (id, ja) => { start(); if (ja === undefined) return S.deur[id] ?? !donker(); S.deur[id] = ja; };
  // wijst de pijl naar een uitgang, dan wijst hij erdoorheen: aan de rand van het beeld, en niet als "hier is het" op leeg gras
  R.rand = p => { if (!p || S?.kamer && S.kamer !== S.oord) return p; for (const n of Object.keys(WEG)) { if (S.oord && S.oord !== n) continue; const [x, y] = WEG[n][S.oord ? 'daar' : 'dorp'].uit; if (Math.hypot(p[0] - x, p[1] - y) > 22) continue; const g = S.oord ? D.gebied[n] : w, B = g.W || g.w, H = g.H || g.h, l = [[x, -90, 0], [B - x, 90, 0], [y, 0, -90], [H - y, 0, 90]].sort((a, b) => a[0] - b[0])[0]; return [x + l[1], y + l[2]]; } return p; };
  R.waar = () => D.S.oord || 'dorp';

  // elke tik, ook tijdens een gesprek: paden open of dicht, en vast tekenen als er tijd over is
  R.tik = () => { start(); for (const n of Object.keys(WEG)) { const ja = !!S.open[n]; if (!!w.uitgang[n].open !== ja) w.zetUit(n, ja); }
    if (!S.wachtOp) for (const n of Object.keys(WEG)) if (S.open[n] && !klaar[n]) { klaar[n] = D.gebied[n].alvast(ik.loopt ? 2 : 4); break; } };
  // elke tik dat je rondloopt. Waar betekent: Gloop is net op reis gegaan, niet verder lopen
  R.stap = dt => { start(); if (S.zwart) return false; wandel(dt); if (!S.kamer) { vrijleggen(); let op = false; for (const n of Object.keys(WEG)) if (S.open[n] && WEG[n].dorp.rand(ik.x, ik.y)) { if (net) { op = true; continue; } R.naar(n); return true; } if (!op) net = false; return false; }
    const n = S.oord; if (!n) return false; if (S.kamer !== n) { D.kamers[S.kamer]?.tik?.(dt, S, M); return false; }
    if (!WEG[n].daar.rand(ik.x, ik.y)) net = false; else if (!net) { R.naar(null); return true; } D.gebied[n].tik?.(dt, S, M); return false; };
  const laag = (soort, g, cx, cy) => { if (!S?.kamer) return; const h = S.kamer === S.oord ? D.gebied[S.oord] : D.kamers[S.kamer]; h?.[soort]?.(g, cx, cy, S, M); };
  R.onder = (g, cx, cy) => laag('onder', g, cx, cy); R.teken = (g, cx, cy) => laag('teken', g, cx, cy);

  // ---- wat E doet
  const doen = (k, l) => { for (const d of l || []) if (mag(d)) { d.kamer = S.kamer; k(d, d.r || 26, typeof d.t === 'function' ? d.t(S, M) : d.t, () => d.doe(S, M), d.voor || 0); } };
  R.kansen = k => { start(); const n = S.oord; if (!S.kamer) { if (S.stap[0] === 'n') return; for (const q of Object.keys(WEG)) if (!S.open[q]) { const u = w.uitgang[q]; k(u, 40, 'bekijken', () => M.denk(TEKST.dicht[q]), -8); } return; } if (S.kamer !== n) return doen(k, D.kamers[S.kamer]?.doen); const g = D.gebied[n];
    if (!S.drempel) for (const d of g.deuren) { const id = d.naar, open = R.deur(id); k({ x: d.x, y: d.y + 2, kamer: n }, 24, open ? 'naar binnen' : 'aankloppen', open ? () => { S.wachtOp = () => !D.kamers[id].alvast || D.kamers[id].alvast(14); M.klank.deurdoor?.(); M.overgang(() => R.kamer(id)); } : () => { M.klank.klop(); M.roep({ x: d.x, y: d.y, kamer: n }, 'Gesloten.', 2.5); }, 4); }
    doen(k, g.doen); for (const q of g.randen || []) if (Math.hypot(q.x - WEG[n].daar.uit[0], q.y - WEG[n].daar.uit[1]) > 60) k({ x: q.kom[0], y: q.kom[1], kamer: n }, 30, 'bekijken', () => M.denk(TEKST.verder[n]), -8);
    if (!M.hond.weg && !(S.t - M.hond.stil < .5) && !(!S.kamer && Math.hypot(S.ik.x - M.P.hol.x, S.ik.y - M.P.hol.y) < 34) /* voor je eigen deur gaat de deur voor */) k(M.hond, 24, 'aaien', () => { M.klank.woef(); M.roep(M.hond, '♥'); M.hond.wacht = 1.5; }, -14); };
  R.kamer = id => { const n = S.oord, g = D.gebied[n], d = g?.deuren.find(q => q.naar === id); if (!d) return; const k = D.kamers[id]; k.gebied = n; k.deur.kamer = id; M.BUITEN[id] = [...M.zoekVrij(d.x, d.y + 10), n]; M.kamerIn(id); };
  // de pijl. Een doel buiten het dorp geef je als [x, y, 'haven'] of [x, y, 'akkers']
  R.wijs = d => { start(); const p = d[2], n = S.oord || null, wil = p?.[2] && p[2] !== 'dorp' ? p[2] : null; if (!p) { if (!n || d[4] === 'rust' || /^(v\d|w1v)/.test(S.stap)) return d; /* in de vrije dagen wijst de pijl nooit naar zomaar iets wat ergens ligt */ const l = S.los.filter(q => q.kamer === n && !q.eigen && !LATEN.includes(q.id)).sort((a, b) => Math.hypot(a.x - ik.x, a.y - ik.y) - Math.hypot(b.x - ik.x, b.y - ik.y))[0]; return l ? [d[0], d[1], [l.x, l.y - 18], d[3], d[4]] : d; }
    if (!n && !wil) return d; let q; if (S.kamer && S.kamer !== n) q = [D.kamers[S.kamer].deur.x, D.kamers[S.kamer].deur.y - 14]; else if (wil === n) return d; else q = n ? WEG[n].daar.uit : WEG[wil].dorp.uit; return [d[0], d[1], q, d[3], d[4]]; };
  if (D.gebiedklank) D.gebiedklank.plek = S => S.oord && S.kamer === S.oord ? S.oord : null;
})();
