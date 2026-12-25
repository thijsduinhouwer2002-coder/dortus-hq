// Kleine momenten die nergens anders bij horen: Bobbel op het pad (dag 1), het strikje bij de keukendeur van Kaat (dag 2), de eend op het bankje (dag 4).
(() => {
  const M = D.motor, { S, ik, hond, klank, roep, praat, afst, kijk } = M, T = D.dagen, G = D.GESPREK;
  // een gesprek begint: een melding die nog in beeld staat gaat weg, anders leest het door elkaar
  { const oud = D.teken, meld = document.getElementById('meld'); let sprak = false; D.teken = () => { const nu = !!D.praatNu(); if (nu && !sprak && meld && S.fase === 'spel') meld.hidden = true; sprak = nu; oud(); }; }

  // ---- dag 1: Bobbel komt je op het pad tegemoet, en je zegt hem gedag
  { const t = T.w1dorp, { kansen, tik } = t, vrij = () => !S.kamer && S.w1b?.gezien && !S.w1b.hond && !hond.weg;
    t.kansen = k => { kansen(k); if (vrij() && afst(hond, ik) < 60) k(hond, 46, 'groeten', () => { S.w1b.hond = 1; hond.wacht = 2.4; hond.route = null; hond.links = ik.x < hond.x; kijk(ik, hond.x - ik.x, hond.y - ik.y); klank.woef(); praat(G.w1.hond, () => { klank.woef(); hond.wacht = 1.2; M.hartje(hond); }); }, 30, 'goedemorgen zeggen'); };
    t.tik = dt => { if (vrij() && afst(hond, ik) < 44) hond.wacht = Math.max(hond.wacht, .3); tik(dt); }; }

  // ---- dag 2: het strikje van Mina hangt aan een spijker naast de keukendeur
  { const A = D.gebied.akkers, STRIK = { x: 822, y: 306, kamer: 'akkers', hoog: 24 }, c = new D.Doek(13, 12);
    c.tekst(1, 1, ['....n......', 'rR..n...Rr.', 'rrRRkkRRrr.', 'rrrrkkrrrr.', 'rr.rkkr.rr.', '...r..r....', '..rr..rr...', '..r....r...'], { n: '#e4d6c8', r: '#c8404e', R: '#ff8a94', k: '#8e2c44' }).rand();
    const beeld = c.klaar(), ding = { c: beeld, x: STRIK.x - 6, y: STRIK.y - 28, voet: 300, wieg: 0, dobber: 0, naam: 'w2strik' };
    Object.defineProperty(ding, 'weg', { get: () => !(S.nieuwbegin && S.vdag === 2 && /^w2/.test(S.stap)) });
    let lijst = null; const zorg = () => { if (S.oord !== 'akkers' || lijst === A.dingen && A.dingen.includes(ding)) return; lijst = A.dingen; const i = lijst.findIndex(d => d.voet > ding.voet); lijst.splice(i < 0 ? lijst.length : i, 0, ding); };
    for (const st of ['w2kippen', 'w2eieren', 'w2kolen', 'w2soep', 'w2thuis']) { const t = T[st], { kansen, tik } = t; t.kansen = k => { kansen?.(k); if (S.oord === 'akkers' && !S.w2?.strik && !(st === 'w2soep' && S.w2?.f !== 'start')) k(STRIK, 26, 'bekijken', () => { S.w2.strik = 1; ik.r = 'boven'; praat(G.w2.strik); }, 20, 'strikje bekijken'); }; t.tik = dt => { zorg(); tik(dt); }; } }

  // ---- dag 4: Prul wijst naar de eend op het bankje, dus daar zit hij. Als het avond wordt zwemt hij weer
  { const BANK = [520, 367, 9], thuis = [737, 519]; for (const st of ['w4bol', 'w4koek', 'w4goot', 'w4ijzer', 'w4rust', 'w4schaduw']) { const t = T[st], { tik } = t; t.tik = dt => { tik(dt); const e = S.los.find(d => d.id === 'eend' && !d.kamer), avond = /rust|schaduw/.test(st); if (!e || e.vl) return; if (!avond && S.eendbank !== S.dag) { S.eendbank = S.dag; Object.assign(e, { x: BANK[0], y: BANK[1], doelX: BANK[0], doelY: BANK[1], hoog: BANK[2], links: false, loopt: false }); } else if (!avond && e.hoog) Object.assign(e, { x: BANK[0], y: BANK[1], loopt: false, links: ik.x < BANK[0] }); else if (avond && e.hoog && afst(e, ik) > 200) { Object.assign(e, { x: thuis[0], y: thuis[1], doelX: thuis[0], doelY: thuis[1] }); delete e.hoog; } }; } }

  // en als hij de regenton leegdrinkt, zie je hem vollopen en breder worden. Daarna loopt het er weer uit
  { const oud = D.gloop.nu, mem = new WeakMap(); D.gloop.nu = (r, f) => { const c = oud(r, f), q = S.w4; if (S.stap !== 'w4goot' || !q || S.kamer || S.fase !== 'spel' || q.f !== 'ton' && q.f !== 'water') return c; const vol = Math.ceil(Math.max(0, Math.min(1, q.f === 'ton' ? q.p : q.t / 2.4)) * 7); if (!vol) return c;
      let m = mem.get(c); if (!m) mem.set(c, m = {}); if (m[vol]) return m[vol]; const t = D.mk(c.width, c.height), a = t.getContext('2d', { willReadFrequently: true }); a.drawImage(c, 0, 0); const b = a.getImageData(0, 0, t.width, t.height), p = b.data, top = c.height - 4 - vol * 2.1;
      for (let i = 0; i < p.length; i += 4) { const y = i / 4 / t.width | 0, s = p[i] + p[i + 1] + p[i + 2]; if (p[i + 3] < 200 || y < top || s < 230 || p[i] > 235 && p[i + 1] > 235) continue; const k = y < top + 1 ? [226, 250, 255] : D.mix([24, 92, 176], [132, 224, 250], Math.max(0, Math.min(1, s / 765 * 1.7 - .35))); [p[i], p[i + 1], p[i + 2]] = k; } a.putImageData(b, 0, 0);
      const br = Math.round(c.width * (1 + vol * .055) / 2) * 2, o = D.mk(br, c.height), g = o.getContext('2d'); g.imageSmoothingEnabled = false; g.drawImage(t, 0, 0, br, c.height); return m[vol] = o; }; }
})();
