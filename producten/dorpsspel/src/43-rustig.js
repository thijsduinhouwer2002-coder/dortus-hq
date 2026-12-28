// Gereedschap voor de rustige werkdagen (dag 1 tot en met 4). Het verhaal zelf staat in 46-w1 tot en met 46-w4.
//   D.zet('truus', x, y, 'onder', links, snelheid)   iemand loopt erheen en blijft daar staan, ook in een huis of gebied. D.zet('truus', null): weer vrij rondlopen. D.zetLos(): iedereen vrij
//   D.meteen('truus', x, y, 'onder', links, kamer)   staat er meteen (binnen: false)
//   D.loopmee('truus', [[x, y], ...], klaar)          loopt voorop, kijkt om en wacht als Gloop meer dan 110 achter raakt. klaar als allebei er zijn
//   D.rustig(tellen, dan)                             even niets: het bord is leeg. dan() komt pas als er niet gepraat wordt
//   D.LEEG                                            geef dit terug uit doel(): er staat geen bord en geen pijl
//   D.kaart('lopen', 'WASD', 'lopen', () => klaar)   uitlegkaart, één keer in het hele spel, blijft staan tot de laatste functie waar is (hooguit één tegelijk, de rest wacht)
//   D.hoofd()                                         het grote doel: klein, vast in beeld. S.hoofd = 1 zet het aan
(() => {
  const M = D.motor, { S, ik, wie, afst, kijk } = M;
  D.LEEG = ['', '', null, undefined, 'leeg'];
  D.zet = (id, x, y, r, links, v) => { S.staat ||= {}; wie[id].staatniet = 0; wie[id].route = null; if (x === null || x === undefined) delete S.staat[id]; else S.staat[id] = [x, y, r || 'onder', links ? 1 : 0, v || 44]; };
  D.zetLos = () => { S.staat = {}; S.mee = null; };
  D.meteen = (id, x, y, r = 'onder', links = false, kamer = S.kamer) => { Object.assign(wie[id], { x, y, r, links: !!links, binnen: false, kamer: kamer || null, route: null, loopt: false, val: 0, wacht: 0 }); D.zet(id, x, y, r, links); };
  let meeklaar = null, rustklaar = null;
  D.loopmee = (id, plekken, klaar) => { S.mee = { id, plekken: plekken.map(p => p.slice()), i: 0 }; meeklaar = klaar; D.zet(id, wie[id].x, wie[id].y, wie[id].r, wie[id].links); };
  D.rustig = (t, dan) => { S.rustig = t; rustklaar = dan; };
  // na het laden zijn functies weg: het stuk zelf moet in zijn tik() zien dat er niets meer loopt en opnieuw beginnen
  D.meeloopt = () => !!(S.mee && meeklaar); D.rustloopt = () => S.rustig > 0 && !!rustklaar;
  D.hoofd = () => { if (!S.hoofd || S.fase !== 'spel') return ''; const n = Math.max(0, 31 - D.toondag()); return D.DOEL.groot[0].replace(/Nog \{n\} dagen\./, n > 1 ? `Nog ${n} dagen.` : n ? 'Nog één dag.' : 'Vandaag is het feest.'); };
  // de dag die de speler ziet. Dag 1 tot en met 3 (w1, w2, w3) tellen gewoon. Alles daarna heet in de bestanden een dag minder dan op het scherm
  D.toondag = () => S.nieuwbegin && !S.vrij && !/^w[123]/.test(S.stap) && !['nTruus', 'nHoed', 'nHerberg', 'nBol', 'nTerug'].includes(S.stap) && !(S.stap === 'nSlaap' && S.nacht !== 2) ? M.vdag() + 1 : M.vdag();
  const kaarten = []; D.kaart = (id, toets, tekst, klaar) => { if (S.geleerd['k_' + id] || kaarten.some(k => k.id === id)) return; kaarten.push({ id, toets, tekst, klaar, t: 0 }); };
  D.kaartNu = () => { const k = kaarten[0]; return k && !(k.id === 'plattegrond' && (S.kamer || M.SCHERMEN.some(n => D[n]?.aan))) /* over de kaart van het dorp heb je binnen niets */ ? k : null; };
  const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase !== 'spel' || D.praatNu() || S.zwart || M.SCHERMEN.some(n => D[n]?.aan)) return uit;
    const k = kaarten[0]; if (k) { k.t += dt; if (k.t > .6 && k.klaar()) { S.geleerd['k_' + k.id] = 1; kaarten.shift(); } }
    if (S.rustig > 0 && (S.rustig -= dt) <= 0) { S.rustig = 0; const f = rustklaar; rustklaar = null; f?.(); return uit; }
    const q = S.mee; if (q) { const m = wie[q.id], p = q.plekken[q.i], ver = afst(m, ik) > 110 && !q.plekken.slice(q.i).some(p => Math.hypot(ik.x - p[0], ik.y - p[1]) < Math.hypot(m.x - p[0], m.y - p[1])); if (!p) { if (afst(m, ik) < 64) { S.mee = null; const f = meeklaar; meeklaar = null; f?.(); } return uit; }
      if (ver) { D.zet(q.id, m.x, m.y, m.r, m.links); kijk(m, ik.x - m.x, ik.y - m.y); S.staat[q.id][2] = m.r; S.staat[q.id][3] = m.links ? 1 : 0; } else { const s = S.staat[q.id]; if (!s || s[0] !== p[0] || s[1] !== p[1]) D.zet(q.id, p[0], p[1], p[2] || 'onder', p[3], 50); if (Math.hypot(m.x - p[0], m.y - p[1]) < 5 || m.staatniet) q.i++; } }
    return uit; };
})();
