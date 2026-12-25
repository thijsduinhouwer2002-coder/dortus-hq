// Scène 3. Zomer. Kaat hangt de was op, met haar rug naar de vijver. Mina valt erin, en Gloop drinkt de vijver leeg. De speler houdt daarvoor E ingedrukt.
D.SCENES.vijver = F => { const { S, w, wie, zet, loop, beeld, bij, zeg, fx, kijk } = F, B = D.INTROBEELD, MX = 1178, MY = 652, gl = { x: 940, y: 668, z: 0, b: 8, h: 15, oog: 0, vol: 0 }; let ding, was, laken, mina = null, eend, vol = 0, hup = null, om = 0, stil = 0, kindje, vis = [0, 1, 2].map(i => i * 2.1);
  const mk = n => { const m = kindje.onder[0], c = D.mk(m.width, m.height + 12), g = c.getContext('2d'), h = Math.min(m.height, n); g.drawImage(m, 0, 0, m.width, h, 0, 12, m.width, h); return c; }, stand = {};
  // in het water zie je van Mina alleen haar hoofd en een hand. Hoe lager het water, hoe meer
  const hoofd = n => stand[n] ||= mk(n);
  return { duur: 14,
    begin() { S.tijd = 800; F.G('muziek', 'dag'); F.G('omgeving', 'dag'); kindje = B.kort(wie.mina); was = F.ding({ c: D.T.was(), x: 1108, y: 546, voet: 578 }); const dk = D.mk(19, 17), q = dk.getContext('2d'), vol0 = D.T.dekenplat(); q.drawImage(vol0, 14, 9, 19, 17, 0, 0, 19, 17); laken = F.ding({ c: dk, x: 1131, y: 554, voet: 578.5 }); zet('kaat', 1142, 584, 'boven'); ding = F.ding({ voet: gl.y }); eend = { x: 1222, y: 640 }; eend.d = F.ding({ c: D.SPUL.eend.c, x: 0, y: 0, voet: 640 }); beeld(1.6, 1154, 610, 1160, 620, 2.2, 1.9); },
    plan: [[1.1, () => { mina = { n: 25, t: 0, diep: 0 }; fx('plons', 1); S.fx.push({ plons: 1, x: MX, y: MY, t: 0 }); }],
      [1.9, () => { kijk(wie.kaat, 0, 1); wie.kaat.hop = 4; }], [2.05, () => { wie.kaat.hop = 0; zeg(wie.kaat, 'mina', 1.7); fx('gemompel', .6); loop(wie.kaat, 1156, 594, 90); }],
      [3.2, () => { hup = { x: 1024, y: 668, v: 120 }; beeld(1.9, 1160, 620, 1112, 636, 1.5, 1.55); }], [3.9, () => { bij('vijver'); }],
      [5, () => { gl.oog = 3; F.vraag('de vijver leegdrinken', { houd: 2.8, stap(n) { vol = n; if (!stil && (stil = 1)) F.G('muziek', null, { over: .5 }); }, klaar() { fx('plonsklein', .5); } }); }],
      // het water is weg. Mina staat in de modder, met een eend op haar hoofd
      [5.1, () => { bij(); gl.oog = 0; mina.staat = 1; beeld(1.55, 1112, 636, 1150, 636, 1.2, 2.1); fx('eend', .8); }],
      [6, () => loop(wie.kaat, 1180, 646, 120, () => { kijk(wie.kaat, 0, 1); mina.vast = 1; mina.eraf = 1; fx('eend', .6); })],
      // eerst haar dochter, dan een deken voor Gloop
      [7.4, () => { mina.vast = 0; mina.los = { x: MX, y: MY }; loop(wie.kaat, 1146, 584, 120, () => { laken.weg = true; kijk(wie.kaat, 0, -1); }); beeld(2.1, 1150, 636, 1084, 634, 2.6, 1.9); }],
      [8.3, () => { mina.volg = 1; loop(wie.kaat, 1090, 640, 110, () => loop(wie.kaat, 1086, 672, 90, () => { kijk(wie.kaat, -1, 0); om = .001; })); }],
      [10.4, () => { gl.oog = 0; F.G('muziek', 'dagrustig', { over: 1 }); }], [11.8, () => { gl.oog = 3; }], [12.6, () => { gl.oog = 5; }]],
    stap(dt) { if (hup) { const a = hup.x - gl.x, s = Math.min(Math.abs(a), hup.v * dt); gl.x += Math.sign(a) * s; gl.z = Math.abs(Math.sin(S.t * 9)) * 8; if (Math.abs(a) < 1) { hup = null; gl.z = 0; } }
      const b = Math.round(8 + vol * 36), h = Math.round(15 + vol * 47); F.op(ding, gl.y); B.opding(ding, { b, h, f: S.t * (vol ? 1.8 : 3), oog: vol && vol < 1 ? 1 : gl.oog, water: vol, dun: vol }, gl.x, gl.y, gl.z);
      if (mina) { const m = mina; m.t += dt; if (m.staat) m.n = 40; else m.n = 25 + Math.round(vol * 14); if (m.los) { if (m.volg) { const k = wie.kaat, a = k.x + 18 - m.los.x, c = k.y + 2 - m.los.y, l = Math.hypot(a, c); if (l > 5) { const s = Math.min(l, 95 * dt); m.los.x += a / l * s; m.los.y += c / l * s; m.f = (m.f || 0) + dt * 10; } else m.f = 0; } }
        const x = m.los ? m.los.x : MX, y = m.los ? m.los.y : MY; if (!m.d) m.d = F.ding({ c: hoofd(25), x: 0, y: 0, voet: y }); if (m.los && m.f > 0) { const l = kindje.rechts; m.d.c = l[Math.floor(m.f) % l.length]; m.d.x = Math.round(x) - (m.d.c.width >> 1); m.d.y = Math.round(y) - m.d.c.height + 2 - (Math.floor(m.f) & 1); } else { const c = m.staat ? hoofd(60) : hoofd(m.n), hele = kindje.onder[0].height; m.d.c = c; m.d.x = Math.round(x) - (c.width >> 1) + (m.vast ? 3 : 0); m.d.y = Math.round(y) - 12 + 2 - (m.staat ? hele : m.n) + (m.staat || vol > .7 ? 0 : Math.round(Math.sin(m.t * 5) * 2)); } F.op(m.d, y + (m.vast ? 8 : 0)); }
      // de eend dobbert rond, en zakt mee tot er nog maar een droge plek over is
      const e = eend; if (vol > .55 && !e.op && mina) { e.op = .001; e.x0 = e.x; e.y0 = e.y; } if (!e.op) { e.x = 1222 + Math.sin(S.t * .7) * 14; e.y = 640 + Math.cos(S.t * .5) * 6; } else if (e.op < 1) { e.op = Math.min(1, e.op + dt * 1.8); e.x = e.x0 + (MX - e.x0) * e.op; e.y = e.y0 + (MY - 24 - e.y0) * e.op - Math.sin(e.op * Math.PI) * 16; } else if (mina.eraf) { mina.eraf += dt; e.x = Math.min(1226, e.x + 40 * dt); e.y = Math.min(660, e.y + 30 * dt); } const c = e.d.c; e.d.x = Math.round(e.x) - (c.width >> 1); e.d.y = Math.round(e.y) - c.height + 2; F.op(e.d, e.op ? 660 : e.y);
      if (om) om = Math.min(1, om + dt * 2.2); },
    onder(g, cx, cy) { B.tekenvijver(g, cx, cy, vol); B.schim(g, gl.x - cx, gl.y - cy, Math.round(9 + vol * 37));
      // kringen om Mina zolang er water staat
      if (mina && vol < .8) { g.strokeStyle = '#c8f0ec'; for (let i = 0; i < 2; i++) { const v = (mina.t * .9 + i / 2) % 1; g.globalAlpha = 1 - v; g.beginPath(); g.ellipse(MX - cx, MY - cy, 8 + v * 16, 3 + v * 7, 0, 0, 7); g.stroke(); } g.globalAlpha = 1; }
      // het water trekt naar zijn kant van de vijver
      if (vol && vol < 1) { g.fillStyle = '#d6f6f0'; for (let i = 0; i < 26; i++) { const v = (S.t * 1.5 + D.hash(i, 1, 77)) % 1, y0 = 622 + D.hash(i, 2, 77) * 60, x = 1200 - v * 150, y = y0 + (664 - y0) * v; g.globalAlpha = v * .9; g.fillRect(Math.round(x) - cx, Math.round(y) - cy, 5 + v * 7 | 0, 1); } g.globalAlpha = 1; } },
    teken(g, cx, cy) { // een hand die zwaait, zolang ze niet staat
      if (mina && vol < .75 && !mina.staat) { const z = Math.round(Math.sin(mina.t * 9) * 2), x = MX + 10 + z - cx, y = MY - 11 - cy + Math.round(Math.sin(mina.t * 5) * 2); g.fillStyle = '#3a2030'; g.fillRect(x - 1, y - 1, 5, 5); g.fillRect(x - 1, y + 4, 4, 7); g.fillStyle = D.HUID?.mina || '#e0a07c'; g.fillRect(x, y, 3, 4); g.fillRect(x, y + 4, 2, 7); g.fillStyle = '#ffe0c4'; g.fillRect(x, y, 1, 2); }
      const X = Math.round(gl.x) - cx, Y = Math.round(gl.y) - cy, b = 8 + vol * 36, h = 15 + vol * 47;
      if (vol && vol < 1) { g.fillStyle = '#5fb0c2'; for (let i = 0; i < 9; i++) { const v = (S.t * 2.2 + i / 9) % 1, x0 = 1082, x1 = gl.x + b * .5, x = x0 + (x1 - x0) * v, y = 664 - Math.sin(v * Math.PI) * 20 - v * h * .42; g.fillRect(Math.round(x) - cx, Math.round(y) - cy, 7, 3); g.fillStyle = i & 1 ? '#5fb0c2' : '#a8dce0'; } }
      // in zijn buik zwemt een visje, en er drijft een lelieblad
      if (vol > .6) for (const i of [0, 1]) { const a = S.t * (.8 + i * .3) + vis[i], x = X + Math.sin(a) * b * .55, y = Y - 9 - i * 10 + Math.sin(a * 1.7) * 3, l = Math.cos(a) > 0 ? 1 : -1; g.fillStyle = i ? '#f7ecd4' : '#f0903c'; g.fillRect(x - 3 | 0, y | 0, 6, 3); g.fillRect((x - l * 5 | 0) - 1, y - 1 | 0, 2, 5); g.fillStyle = '#2a1420'; g.fillRect(x + l * 2 | 0, y | 0, 1, 1); }
      // een deken die veel te klein is
      if (om) { const c = D.T.dekenplat ? (this.dk ||= D.T.dekenplat()) : null, u = om, x0 = 1086 - cx, y0 = 640 - cy, x1 = X + 2, y1 = Y - h - 5 + Math.round(Math.sin(S.t * 1.8 / 6 * Math.PI * 2) * -2), x = x0 + (x1 - x0) * u, y = y0 + (y1 - y0) * u - Math.sin(u * Math.PI) * 18; g.drawImage(c, Math.round(x) - 24, Math.round(y) - 13); } } }; };
