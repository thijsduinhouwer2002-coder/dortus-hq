// Het speurspel (inhoud/bouwklaar/SPEURSPEL.md): wie stond waar, de verdachtenpagina in het boekje, en de melding als twee dingen niet bij elkaar passen.
// Teksten: D.WAAR1, D.VERDACHT, D.RAAR in 39-werkdagen6-en.js. In het Nederlands zijn die er nog niet, dan doet dit bestand niets.
// Onthouden in S.vrij.speur = { t: teller, waar: { prul: 3 } wie je vroeg en wanneer, raar: { kip: 4 } welke melding je zag, na: { kip_bol: 1 } waar je naar vroeg }
// Het spel zegt nooit wie het was, en ook niet dat het een van deze zes is.
(() => {
  if (!D.WAAR1) return;
  const M = D.motor, { S, ik, wie, klank, praat } = M, W = D.w1rond, V = D.VERDACHT, R = D.RAAR, B = D.BOEK.vrij, N = D.NAMEN_EN, $ = id => document.getElementById(id), RIJ = ['prul', 'sjaan', 'kaat', 'truus', 'bol', 'gloop'];
  const nu = () => { const n = S.vrij; if (!n) return null; return n.speur ||= { t: 0, waar: {}, raar: {}, na: {} }; }, weet = () => S.vrij.weet.kippen;

  // ---- wat de speler echt gehoord heeft, met het moment erbij. Een kaartje bestaat pas als je het hoorde
  const GEHOORD = { kip: () => { const q = weet(), wie1 = ['bol', 'mina', 'prul'].filter(i => q[i] && i !== nu().kort).sort((a, b) => q[a] - q[b])[0]; /* wie je het eerst hoorde: alleen die zei het zeker met deze woorden */ return { a: q.kaat && 100 + q.kaat, b: wie1 && 100 + q[wie1], tekst: { a: R.kip.a, b: R.kip.b[wie1] } }; }, voor: () => { const q = nu().waar; return { a: q.prul, b: q.sjaan, tekst: { a: R.voor.a, b: R.voor.b } }; },
    // dag 2. Allebei een stil moment: de kaartjes komen meteen, je hoeft niets te kiezen
    klop: () => { const q = S.vrij.twee; return { a: q?.mee && S.stap === 'v2vrij' && S.sinds > 6, b: 1, tekst: { a: R.klop.a, b: R.klop.b } }; }, groet: () => ({ a: S.vrij.twee?.feest, b: 1, tekst: { a: R.groet.a, b: R.groet.b } }),
    // dag 3. De kaas zodra er op een tweede plek iets weg is, de spijkers zodra je het getal hoort
    kaas: () => { const q = S.vrij.drie?.weet; return { a: q && q.scharnier.deur && ['dot', 'hek', 'bord', 'hok'].some(k => q.scharnier[k]) && !q.scharnier.opgelost, b: 1, tekst: { a: R.kaas.a, b: R.kaas.b } }; }, nagels: () => ({ a: S.vrij.drie?.weet.truus.nagels, b: 1, tekst: { a: R.nagels.a, b: R.nagels.b } }) ,
    // dag 4. De zakken moet je zelf aan elkaar leggen. De gewone dag komt pas als je de hand bij Truus hing
    zakken: () => { const q = S.vrij.vier; return { a: q?.zag.ochtend && !q.weet.bol.opgelost && 1, b: q?.weet.bol.hank && 2, tekst: { a: R.zakken?.a, b: R.zakken?.b } }; }, gewoon: () => ({ a: S.vrij.hand === 'truus' && S.vrij.vier?.zag.truus, b: 1, tekst: { a: R.gewoon?.a, b: R.gewoon?.b } }), kisten: () => { const q = S.vrij.vijf?.weet.pakhuis; return { a: q?.hank && !q.opgelost && 1, b: q?.tel && 2, tekst: { a: R.kisten?.a, b: R.kisten?.b } }; }, potten: () => ({ a: S.vrij.vijf?.weet.potten.boek && 2, b: 1, tekst: { a: R.potten?.a, b: R.potten?.b } }) }, STIL = ['klop', 'groet', 'kaas', 'nagels', 'gewoon', 'potten'];
  const open1 = () => Object.keys(GEHOORD).find(id => { const g = GEHOORD[id](); return !nu().raar[id] && g.a && g.b && !(id === 'kip' && weet().verteld); });

  // ---- praten: eerst waar iemand stond, later vragen naar iets vreemds
  /* weet Gloop het antwoord al ('deken.opgelost'), dan vraagt hij er niet meer naar */ const alweet = q => { if (!q) return false; const [v, k] = q.split('.'); return ['twee', 'drie', 'vier', 'vijf'].some(d => S.vrij[d]?.weet?.[v]?.[k]); };
  const naover = id => Object.keys(nu().raar).find(k => R[k]?.na?.[id] && !nu().na[k + '_' + id] && !alweet(R[k].dicht) && !(k === 'kip' && weet().verteld)), stond = id => !!D.WAAR1[id] && !nu().waar[id];
  const spreek = m => { const n = nu(), id = m.id; if (stond(id)) { praat(D.WAAR1[id], () => { n.waar[id] = ++n.t; klank.schrijf?.(); M.meld(D.MELD.boek, 2.5); }); return true; } return false; };
  // wie gisteravond het steentje kreeg, krijgt vandaag een extra vraag. Een gewone, geen aanwijzing
  const extra = id => { const n = nu(), d = M.vdag(); return D.STEEN?.[id] && /^v[3-9]vrij$/.test(S.stap) && n.stenen?.[d - 1] === id && !n.steenna?.[d] ? D.STEEN[id][Object.values(n.steenna || {}).filter(q => q === id).length] : null; };
  const stel = id => { const l = extra(id); if (l) praat(l, () => { (nu().steenna ||= {})[M.vdag()] = id; }); return !!l; };
  const spreekna = m => { const k = naover(m.id); if (!k) return stel(m.id); praat(R[k].na[m.id], () => { nu().na[k + '_' + m.id] = 1; }); return true; };
  const knop = m => !nu() ? '' : stond(m.id) ? 'vragen waar je stond' : naover(m.id) ? D.RAAR_KNOP : extra(m.id) ? D.STEEN_KNOP : '';

  // ---- de melding. raar: { id, stand: 'kies' of 'toon', lijst, wijs, fout, t }
  let raar = null; const vak = document.createElement('div'); vak.id = 'raar'; vak.className = 'perk'; vak.hidden = true; $('boek').parentElement.append(vak);
  const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = D.v(x); return e; };
  // andere dingen die je hoorde, om uit te kiezen. Nooit iets wat over ditzelfde gaat
  const andere = id => { const l = []; if (id !== 'voor') for (const q of RIJ) if (nu().waar[q] && q !== 'prul' && q !== 'sjaan') l.push(`${N[q]}: ${V.zelf[q]}`); if (id === 'voor') for (const q of ['kaat', 'bol', 'truus']) if (nu().waar[q]) l.push(`${N[q]}: ${V.zelf[q]}`); if (id === 'voor') for (const q of ['bol', 'mina', 'prul', 'hok', 'truus']) if (weet()[q] && q !== nu().kort) l.push(B.weet.kippen[q]); if (id === 'kip') for (const q of ['prul', 'sjaan']) if (nu().waar[q]) l.push(`${N[q]}: ${V.zelf[q]}`); l.push(V.eigen); return l.slice(0, 3); };
  const begin = id => { const g = GEHOORD[id](), laatst = g.a > g.b ? 'a' : 'b', vorig = laatst === 'a' ? 'b' : 'a', eerste = !Object.keys(nu().raar).length; raar = { id, t: 0, g, laatst, vorig, stand: 'toon', fout: 0, wijs: -1 }; for (const k of 'wasd') dispatchEvent(new KeyboardEvent('keyup', { key: k }));
    if (!eerste && !STIL.includes(id)) { const l = andere(id); l.splice(1 + D.hash(id.length, l.length, 88) * l.length | 0, 0, g.tekst[vorig]); raar.stand = 'kies'; raar.lijst = l; } nu().raar[id] = ++nu().t; klank.vreemd?.() || klank.feit?.(); S.ballon = []; ik.loopt = false; toon(); };
  const kaart = t => el('div', 'kaartje', t);
  const toon = () => { const q = raar, r = R[q.id]; vak.hidden = !q || q.t < .7; if (q.stand === 'toon') { const rij = el('div', 'rij'); rij.append(kaart(q.g.tekst.a), kaart(q.g.tekst.b)); vak.replaceChildren(el('h2', '', D.RAAR_KOP), rij, el('p', 'vraag', r.vraag), el('p', 'hint', 'E: verder')); return; }
    const l = el('div', 'lijst'); q.lijst.forEach((t, i) => { const b = el('div', 'keus' + (i === q.wijs ? ' nu' : ''), t); b.onclick = () => { q.wijs = i; kiezen(); }; l.append(b); }); vak.replaceChildren(el('h2', '', D.RAAR_KOP), kaart(q.g.tekst[q.laatst]), el('p', 'vraag', q.fout ? D.RAAR_KIES.fout : D.RAAR_KIES.vraag), l, el('p', 'hint', 'W en S: kiezen.  E: die twee kloppen niet samen.')); };
  const kiezen = () => { const q = raar; if (q.wijs < 0) { /* er staat niets vooraf geel: de eerste E wijst alleen aan. Bovenaan staat nooit het goede */ q.wijs = 0; klank.kies?.(); return toon(); } if (q.lijst[q.wijs] === q.g.tekst[q.vorig]) { klank.feit?.(); q.stand = 'toon'; q.t = 1; } else { klank.fout(); if (++q.fout >= 2) { q.stand = 'toon'; q.t = 1; } else q.lijst.splice(q.wijs, 1), q.wijs = -1; } toon(); };
  const dicht = () => { raar = null; vak.hidden = true; };
  addEventListener('keydown', e => { if (!raar || S.fase !== 'spel') return; const k = e.key.toLowerCase(); if (e.ctrlKey || e.metaKey || e.altKey || k === 'm') return; e.preventDefault(); e.stopImmediatePropagation(); if (e.repeat || raar.t < 1.1) return; const op = { w: -1, arrowup: -1, s: 1, arrowdown: 1 }[k];
    if (raar.stand === 'kies' && op) { raar.wijs = raar.wijs < 0 ? op > 0 ? 0 : raar.lijst.length - 1 : (raar.wijs + op + raar.lijst.length) % raar.lijst.length; klank.kies?.(); toon(); } else if (k === 'e' || k === 'enter' || k === ' ') { if (raar.stand === 'kies') kiezen(); else if (raar.t > 1.4) dicht(); } }, true);
  vak.addEventListener('click', () => { if (raar?.stand === 'toon' && raar.t > 1.6) dicht(); });
  // zolang de melding er staat, staat de rest stil. Gloop zijn bovenkant krult om tot een vraagteken
  { const oud = D.stap; D.stap = dt => { if (!raar) return oud(dt); if (S.fase !== 'spel') return dicht(), oud(dt); S.t += dt; raar.t += dt; ik.loopt = false; if (vak.hidden && raar.t >= .7) toon(); }; }
  const KRUL = [[0, 0], [0, -1], [0, -2], [0, -4], [0, -5], [1, -6], [2, -7], [3, -8], [3, -9], [3, -10], [2, -11], [1, -12], [0, -12], [-1, -12], [-2, -11], [-3, -10]];
  { const oud = D.reis.teken; D.reis.teken = (g, cx, cy) => { oud(g, cx, cy); if (!raar) return; const n = Math.min(KRUL.length, raar.t / .6 * KRUL.length), x = Math.round(ik.x) - cx - 1, y = Math.round(ik.y) - cy - 27; for (const [k, r] of [['#7a1f6e', 1], ['#ff80b4', 0]]) { g.fillStyle = k; for (let i = 0; i < n; i++) if (KRUL[i][1] !== -2) g.fillRect(x + KRUL[i][0] - r, y + KRUL[i][1] - r, 2 + r * 2, 1 + r * 2); } }; }
  const tik = overal => { if (raar || S.kamer && !overal || S.zwart || D.praatNu() || W.bezig() || S.straks || !$('boek').hidden || S.sinds < 1) return; const id = open1(); if (id) return begin(id); /* legde je het steentje bij jezelf, dan is het een gedachte */ if (S.sinds > 25 && !S.ballon.length) stel('gloop'); };

  // ---- de bladzijde: zes gezichten, drie vragen. Een vraagteken is: dat heb ik nog niet gevraagd
  const cel = (id, i) => { const w = nu().waar; if (i === 0) return id === 'gloop' || w[id] ? V.zelf[id] : ''; if (i === 1) { const van = { bol: 'kaat', kaat: 'bol', prul: 'sjaan', sjaan: 'prul', truus: 'truus' }[id]; return id === 'gloop' || w[van] && (w[id] || !/^But /.test(V.gezien[id])) ? V.gezien[id] : ''; /* wat botst staat er pas als je ze allebei sprak */ } if (id === 'gloop') return V.redenzelf; if (id === 'kaat') return W.r().mina > 0 || W.r().kaat > 2 ? V.reden.kaat : ''; if (id === 'sjaan') return w.sjaan ? V.reden.sjaan : ''; return id === 'truus' && S.vrij.drie?.weet.truus.nagels ? V.reden.truus : ''; /* pas als je van de elf spijkers hoorde */ };
  const kopje = id => { const c = document.createElement('canvas'); c.width = c.height = 26; c.getContext('2d').drawImage(D.portret(id, null, 0, false), 0, 0); return c; };
  const blad = e => { const t = el('div', 'verdacht'); t.append(el('i'), el('i'), ...V.vraag.map(q => el('b', '', q))); for (const id of RIJ) { t.append(kopje(id), el('span', 'wie', id === 'gloop' ? V.ik : N[id])); for (let i = 0; i < 3; i++) { const x = cel(id, i); t.append(el('span', !x ? 'leeg' : /^But /.test(x) ? 'maar' : '', x || V.leeg)); } }
    const o = Object.keys(nu().raar).sort((a, b) => nu().raar[a] - nu().raar[b]).map(k => el('li', 'weet', R[k].vraag)); e.replaceChildren(el('h2', '', V.kop), t); if (o.length) { const u = el('ul', '', ''); u.append(...o); if (o.length > 2) u.style.columns = 2; /* anders loopt het blad vanaf dag 3 van het scherm */ e.append(el('h2', '', V.odd), u); } D.vrij4?.handregel(e); e.append(el('p', '', 'A en D: omslaan.  E of B: dicht.')); };
  D.speur = { RIJ, kopje, open1, nu, spreek, spreekna, knop, tik, blad, begin, stond, get raar() { return raar; }, dicht };
})();
