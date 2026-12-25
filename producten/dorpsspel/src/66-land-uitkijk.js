// De uitkijksteen: vanaf de platte kei langs de weg naar de heuvel zie je het hele dorp liggen, met de namen erbij.
// De steen en hoe Gloop erop hupt staan in 24-4-land-noord.js (D.land.noord). Dit bestand maakt het beeld en ruimt op als er iets anders begint.
// Hoe: terwijl Gloop omhoog hupt, tekent het spel het dorp een keer in stukken van 640 bij 360 (de gewone D.teken, met een vaste camera). Samen is dat de
// kaart, met iedereen op zijn plek en in het licht van dat uur. Daarna is het een plaatje dat rustig kleiner wordt. D.teken zelf blijft zoals hij is.
// Een naam verschuiven doe je in NAMEN: [tekst, x, y in het dorp]. De pijlen staan aan de rand van het beeld.
(() => {
  const M = D.motor, { S, ik } = M, w = D.wereld, L = D.land, N0 = L.noord, W = D.W, H = D.H, v = document.getElementById('v'), klem = (q, a, b) => Math.max(a, Math.min(b, q));
  Object.assign(D.TALEN.en.zinnen, { 'Plein': 'Square', 'Bakkerij': 'Bakery', 'Smederij': 'Forge', 'Herberg': 'Inn', 'Kaat': D.NAMEN_EN.kaat, 'Vijver': 'Pond', 'Dichte winkel': 'Closed shop', 'Raadhuis': 'Town hall', 'Akkers': 'Fields', 'Haven': 'Harbour', 'Heuvel': 'Hill', 'Grot': 'Cave' });
  const NAMEN = [['Plein', 810, 470], ['Bakkerij', 504, 252], ['Smederij', 1120, 262], ['Herberg', 810, 782], ['Kaat', 200, 462], ['Vijver', 1170, 650], ['Dichte winkel', 1310, 442], ['Raadhuis', 806, 196]],
    PIJLEN = [['Akkers', 'links', 20, 842], ['Haven', 'onder', 1484, 1000], ['Heuvel', 'boven', 894, 24], ['Grot', 'boven', 1490, 262]];

  // ---- het beeld en de namen, boven op het spel en onder de vensters
  const stijl = document.createElement('style'); stijl.textContent = `#uitkijk{position:absolute;inset:0;pointer-events:none;overflow:hidden}#uitkijk canvas{position:absolute;left:0;top:0;width:100%;height:100%;image-rendering:auto}
#v.uitkijk #hud,#v.uitkijk #tip,#v.uitkijk #ballonnen,#v.uitkijk #kaart,#v.uitkijk #meld{opacity:0;pointer-events:none}
#uitkijk .naam{--p:var(--u);position:absolute;font:calc(var(--p)*15)/.9 J15,monospace;color:#4a2412;white-space:nowrap;border-width:calc(var(--p)*3);padding:0 calc(var(--p)*2) calc(var(--p)*1);opacity:0;transition:opacity .25s;display:flex;align-items:center;gap:calc(var(--p)*3)}#uitkijk .naam.weg{color:#a02c50}#uitkijk .naam.onder,#uitkijk .naam.boven{flex-direction:column;gap:calc(var(--p)*1)}
#uitkijk .naam canvas{position:static;width:calc(var(--p)*9);height:calc(var(--p)*9);image-rendering:pixelated;flex:none}#uitkijk .naam.zie{opacity:1}
#uitkijk .hint{--p:var(--u);position:absolute;left:50%;bottom:calc(var(--p)*6);transform:translateX(-50%);font:calc(var(--p)*15)/1 J15,monospace;background:#1c0d22d9;color:#fff0cc;padding:calc(var(--p)*1) calc(var(--p)*4) calc(var(--p)*2);display:flex;gap:calc(var(--p)*4);align-items:center;opacity:0;transition:opacity .25s;white-space:nowrap}#uitkijk .hint.zie{opacity:1}#uitkijk .hint kbd{font:inherit;line-height:1;background:#fff0cc;color:#2a1420;padding:0 calc(var(--p)*3) var(--p)}`; document.head.append(stijl);
  const laag = document.createElement('div'), doek = document.createElement('canvas'), dg = doek.getContext('2d', { alpha: false }); laag.id = 'uitkijk'; laag.hidden = true; laag.append(doek); document.getElementById('hud').before(laag);
  // het beeld is breder dan hoog: boven en onder valt er een randje bos af
  const VOL = [0, 26, w.W, w.W * H / W];
  const pijltje = kant => { const p = new D.Doek(9, 9); for (let i = 0; i < 5; i++) for (let k = -i; k <= i; k++) { const [x, y] = kant === 'links' ? [i + 1, 4 + k] : kant === 'boven' ? [4 + k, i + 1] : [4 + k, 7 - i]; p.set(x, y, '#a02c50'); } for (let i = 6; i < 9; i++) for (let k = -1; k <= 1; k++) p.set(...(kant === 'links' ? [i, 4 + k] : kant === 'boven' ? [4 + k, i] : [4 + k, 8 - i]), '#a02c50'); return p.klaar(); };
  // de tekst staat hier in het Nederlands: 99-taal.js vertaalt aan het eind de hele bladzijde in een keer
  const borden = [], bord = (t, x, y, kant) => { const e = document.createElement('div'); e.className = 'naam perk' + (kant ? ' weg ' + kant : ''); const s = document.createElement('span'); s.textContent = t; e.append(s); if (kant) { const p = pijltje(kant); kant === 'onder' ? e.append(p) : e.prepend(p); } e.plek = [(x - VOL[0]) / VOL[2], (y - VOL[1]) / VOL[3]]; laag.append(e); borden.push(e); };
  NAMEN.forEach(q => bord(q[0], q[1], q[2])); PIJLEN.forEach(q => bord(q[0], q[2], q[3], q[1]));
  const hint = document.createElement('div'); hint.className = 'hint'; { const k = document.createElement('kbd'), s = document.createElement('span'); k.textContent = 'E'; s.textContent = 'eraf klimmen'; hint.append(k, s); } laag.append(hint);
  // op hele schermpixels, anders lopen er lijntjes door het perkament. Wat aan de rand hangt, blijft helemaal in beeld
  const binnen = () => { const B = laag.clientWidth, H2 = laag.clientHeight, m = 4; for (const e of borden) { const b = e.offsetWidth, h = e.offsetHeight; e.style.left = Math.round(klem(e.plek[0] * B - b / 2, m, B - b - m)) + 'px'; e.style.top = Math.round(klem(e.plek[1] * H2 - h / 2, m, H2 - h - m)) + 'px'; } };

  // ---- het dorp in stukken op een groot doek. 's Avonds zijn de randen van elk stuk donkerder, dan nemen we alleen het midden en dus meer stukken
  let beeld = null, bg = null, lijst = [], u = null; const bron = document.getElementById('s');
  const knip = () => { const t = S.tijd % 1440, laat = t > 1110 || t < 400, sx = laat ? 320 : W, sy = laat ? 180 : H, l = []; for (let y = 0; y < w.H; y += sy) for (let x = 0; x < w.W; x += sx) l.push([x, y, Math.min(sx, w.W - x), Math.min(sy, w.H - y)]);
    // het stuk met de steen als laatste: dan staat Gloop er al bovenop
    const [a, b] = L.PLEK.uitkijk, ver = q => a > q[0] - 24 && a < q[0] + q[2] + 24 && b - 30 > q[1] - 24 && b - 30 < q[1] + q[3] + 24 ? 0 : 1; return l.sort((p, q) => ver(q) - ver(p)).map(q => [...q, ver(q)]); };
  const stuk = q => { const cx = klem(q[0] + q[2] / 2, W / 2, w.W - W / 2), cy = klem(q[1] + q[3] / 2, H / 2, w.H - H / 2), z = D.zicht, was = { ...z }, oud = { cam: S.cam, ballon: S.ballon, zuinig: S.zuinig, blik: S.blik, wijs: S.wijs }, { doel, tekens } = D, A = D.gebied?.akkers, af = A?.af;
    try { N0.stil = 1; /* de akkers ernaast hoeven er niet bij: dat bos maken kost veel tijd */ if (A) A.af = false; Object.assign(S, { cam: [cx, cy], ballon: [], zuinig: 1, blik: null, wijs: 0 }); D.doel = () => ['', '']; D.tekens = () => []; teken0(); const [X, Y] = z.cam; bg.drawImage(bron, q[0] - X, q[1] - Y, q[2], q[3], q[0], q[1], q[2], q[3]); } finally { N0.stil = 0; if (A) A.af = af; Object.assign(S, oud); D.doel = doel; D.tekens = tekens; for (const k in z) if (!(k in was)) delete z[k]; Object.assign(z, was); } };

  // ---- u: f 'maak' (stukken tekenen), 'uit' (het beeld wordt groter), 'kijk', 'in' (terug). p: 0 is het gewone beeld, 1 is het hele dorp
  const klaarleggen = () => { if (beeld) return; beeld = D.mk(w.W, w.H); bg = beeld.getContext('2d', { alpha: false }); bg.fillRect(0, 0, w.W, w.H); }; L.tik(() => { if (!beeld && Math.hypot(ik.x - L.PLEK.uitkijk[0], ik.y - L.PLEK.uitkijk[1]) < 200) klaarleggen(); });
  const open = () => { if (u) return; klaarleggen(); lijst = knip(); u = { f: 'maak', p: 0, t: 0 }; };
  const terug = () => { if (!u) return N0.steenaf(); if (u.f === 'in') return; if (u.f === 'maak') { u = null; lijst = []; return N0.steenaf(); } u.f = 'in'; borden.forEach(e => e.classList.remove('zie')); hint.classList.remove('zie'); try { window.Geluid.speel('windstoot', { volume: .25, toon: 1.5 }); } catch (e) { /* dan stil */ } };
  const dicht = () => { u = null; lijst = []; laag.hidden = true; v.classList.remove('uitkijk'); borden.forEach(e => e.classList.remove('zie')); hint.classList.remove('zie'); };
  N0.terug = terug; N0.dicht = dicht; N0.uit = () => u;

  const stap0 = D.stap; D.stap = dt => { const uit = stap0(dt); if (N0.bezig) {
      // begint er iets anders, dan is het hier klaar
      if (S.fase !== 'spel' || S.kamer || S.zwart || S.cam || D.praatNu() || D.mengNu() || !document.getElementById('boek').hidden || M.SCHERMEN.some(n => D[n]?.aan)) { N0.stop(); return uit; } }
    const st = N0.steen(); if (st?.f === 'op' && !u) open(); if (u) { u.t += dt; if (!st) dicht(); else if (u.f === 'maak' && !lijst.length && st.f === 'boven' && st.t > .25) { u.f = 'uit'; laag.hidden = false; v.classList.add('uitkijk'); binnen(); try { window.Geluid.speel('windstoot', { volume: .35, toon: 1.2 }); } catch (e) { /* dan stil */ } }
      else if (u.f === 'uit') { u.p = Math.min(1, u.p + dt / 1.7); if (u.p > .86 && !u.zie) { u.zie = 1; borden.forEach((e, i) => { e.style.transitionDelay = i * .04 + 's'; e.classList.add('zie'); }); } if (u.p >= 1) { u.f = 'kijk'; hint.classList.add('zie'); } }
      else if (u.f === 'in') { if (u.zie) { u.zie = 0; borden.forEach(e => { e.style.transitionDelay = '0s'; }); } u.p = Math.max(0, u.p - dt / 1.1); if (u.p <= 0) { dicht(); N0.steenaf(); } } } return uit; };

  // waar Gloop is: een roze stip met een witte rand, en een ring die rustig groter wordt
  const stip = (g, x, y, n, t, a) => { const r = 4 * n, q = t % 1.8 / 1.8, rond = (R0, k) => { g.fillStyle = k; g.beginPath(); g.arc(x, y, R0, 0, 7); g.fill(); }; g.globalAlpha = a * (1 - q); g.strokeStyle = '#ffffff'; g.lineWidth = n * 1.2; g.beginPath(); g.arc(x, y, r + q * 9 * n, 0, 7); g.stroke(); g.globalAlpha = a; rond(r + n * 1.6, '#4a1030'); rond(r + n * .8, '#ffffff'); rond(r - n * .3, '#e0509c'); g.globalAlpha = 1; };
  const teken0 = D.teken; D.teken = () => {
    if (u?.f === 'maak' && lijst.length) { const st = N0.steen(), op = st?.f === 'boven', n = Math.ceil(lijst.length / 14) + (op ? 2 : 0); for (let i = 0; i < n && lijst.length && (lijst[0][4] || op); i++) stuk(lijst.shift()); }
    teken0(); if (!u || u.f === 'maak') return;
    const z = D.zicht, r = window.devicePixelRatio || 1, B = Math.round(v.clientWidth * r), HH = Math.round(v.clientHeight * r); if (doek.width !== B || doek.height !== HH) { doek.width = B; doek.height = HH; binnen(); }
    // rustig beginnen en rustig stoppen, en de uitsnede groeit steeds met dezelfde verhouding: zo voelt het als een camera
    const p = u.p, e = p * p * p * (p * (p * 6 - 15) + 10), b0 = z.w, x0 = z.cam[0] + z.x, y0 = z.cam[1] + z.y, b = b0 * Math.pow(VOL[2] / b0, e), k = (b - b0) / (VOL[2] - b0), x = x0 + (VOL[0] - x0) * k, y = y0 + (VOL[1] - y0) * k, h = b * H / W, s = B / b;
    dg.imageSmoothingEnabled = s < 1.7; dg.imageSmoothingQuality = 'high'; dg.drawImage(beeld, x, y, b, h, 0, 0, B, HH); const zie = klem((e - .75) * 4, 0, 1); if (zie) stip(dg, (S.zit.x - x) * s, (S.zit.y - 16 - y) * s, B / 640, u.t, zie);
    doek.style.opacity = klem(p / .1, 0, 1); };

  // in dit beeld doen de andere toetsen niets anders dan teruggaan
  addEventListener('keydown', e => { if (!u || u.f === 'maak' || S.fase !== 'spel' || e.ctrlKey || e.metaKey || e.altKey) return; if (/^([0-9qrb]|escape)$/i.test(e.key)) { e.preventDefault(); e.stopImmediatePropagation(); if (!e.repeat) terug(); } }, true);
})();
