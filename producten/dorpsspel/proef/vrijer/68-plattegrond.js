// De kaart van het dorp, alleen in versie C. M of de knop "Map": het dorp van boven, met de wegen, de huizen en waar Gloop is. Geluid uit zit daardoor op N.
// Wie waar woont staat er pas op als Gloop met diegene gepraat heeft. Tot dan staat er een vraagteken bij het huis. Er staan geen sporen op en niets hoeft vrijgespeeld te worden.
// Zolang de kaart open is staat het spel stil, dus kijken kost geen tijd. Een bordje verschuiven of iemand ergens anders laten wonen doe je in PLEKKEN.
(() => {
  if (!D.vrijer) return;
  const M = D.motor, { S, ik, klank } = M, w = D.wereld, $ = id => document.getElementById(id), klem = (q, a, b) => Math.max(a, Math.min(b, q)), VOL = [0, 26, w.W, w.W * D.H / D.W];
  // [naam van de plek (leeg: gewoon een huis), x, y midden van het bordje, wie er woont of werkt, naar buiten (2: x is de linkerkant, zodat het naast de trap blijft staan)]
  const PLEKKEN = [['Square', 810, 445, []], ['Town hall', 810, 200, ['prul']], ['Bakery', 504, 246, ['bol']], ['Forge', 1122, 252, ['truus']], ['Inn', 796, 772, ['sjaan', 'lou']], ['', 200, 452, ['kaat', 'mina']], ['Shop', 636, 520, ['dot']], ['', 1010, 494, ['otis']], ['', 612, 138, ['nell']], ['', 1124, 794, ['cora', 'ivo']],
    ['Closed shop', 1310, 432, []], ['Pond', 1170, 650, []], ['Cave', 1512, 190, []], ['My hole', 810, 990, ['gloop']], ['Fields', 90, 905, ['teun', 'riek'], 1], ['Harbor', 1484, 960, ['joop', 'fenna', 'hank'], 1], ['Hill', 950, 60, ['wim', 'ada', 'vera'], 2]];
  const DEUR = { truus: [1120, 362], smidse: [1120, 362], herberg: [810, 896], bakkerij: [504, 364], grot: [1490, 280], hol: [810, 960], akkers: [60, 842], haven: [1484, 980], heuvel: [894, 60], jaagpad: [914, 984] };

  // ---- wie Gloop kent: met wie hij gepraat heeft, of die hij gedag zei
  const kent = () => S.w1b ? S.w1b.kent ||= {} : {}, bekend = id => id === 'gloop' || !!kent()[id] || !!S.w1b?.buren?.[id];
  const luister = () => { const g = D.praatNu(), id = g?.regels?.[g.i]?.[0]; if (id && id !== 'gloop' && S.w1b && !kent()[id]) kent()[id] = 1; };

  const stijl = document.createElement('style'); stijl.textContent = `#plattegrond{--p:var(--u);position:absolute;inset:0;z-index:4;background:#1c0d22b8;display:flex;align-items:center;justify-content:center;font:calc(var(--p)*15)/.9 J15,monospace}#plattegrond[hidden]{display:none}
#plattegrond>div{position:relative;width:calc(var(--p)*592);height:calc(var(--p)*333);max-width:94%;max-height:94%;box-shadow:0 0 0 calc(var(--p)*2) #2a1420,0 0 0 calc(var(--p)*5) #a8683a,0 0 0 calc(var(--p)*7) #2a1420}#plattegrond canvas.dorp{position:absolute;inset:0;width:100%;height:100%}
#plattegrond .naam{position:absolute;color:#4a2412;white-space:nowrap;border-width:calc(var(--p)*3);padding:0 calc(var(--p)*2) var(--p);display:flex;flex-direction:column;align-items:center}#plattegrond .naam.uit{color:#a02c50}#plattegrond .wie{display:flex;gap:calc(var(--p)*4)}#plattegrond .wie span{display:flex;align-items:center;gap:calc(var(--p)*2);color:#4a2412}#plattegrond .wie canvas{width:calc(var(--p)*13);height:calc(var(--p)*13);image-rendering:pixelated}
#plattegrond .hint{position:absolute;right:calc(var(--p)*3);top:calc(var(--p)*3);background:#1c0d22d9;color:#fff0cc;padding:calc(var(--p)*1) calc(var(--p)*4) calc(var(--p)*2)}`; document.head.append(stijl);
  const laag = document.createElement('div'), lijst = document.createElement('div'), doek = document.createElement('canvas'), knop = document.createElement('button'); laag.id = 'plattegrond'; laag.hidden = true; doek.className = 'dorp'; laag.append(lijst); $('boek').before(laag);
  knop.id = 'kaartknop'; knop.textContent = 'Map (M)'; $('boekknop').before(knop);

  // ---- het dorp zoals het er nu bij staat: een gemaakt dak is op de kaart ook gemaakt
  // alleen wat er al staat als het spel laadt. Wat er voor een klus bij komt (pompoenen, krukje, sporen) hoort Gloop zelf te vinden. Kleine spullen die een klus aan en uit zet, liggen er bij het laden al: die ook niet
  const KLEIN = d => d.huis === 1 && d.c?.width < 34 && !!Object.getOwnPropertyDescriptor(d, 'weg')?.get, VAST = new Set(w.dingen.filter(d => !KLEIN(d)));
  const dorp = () => { const c = D.mk(w.W, w.H), g = c.getContext('2d'); g.drawImage(S.schoon ? w.schoon : w.grond, 0, 0); w.dingen.slice().sort((a, b) => a.voet - b.voet).forEach(d => { if (VAST.has(d) && !d.weg && d.c && d.naam !== 'bordaltijd') g.drawImage(d.c, Math.round(d.x), Math.round(d.y)); }); return c; };
  let beeld = null, plek = null, t = 0;
  const kop = id => { if (!M.wie[id] && typeof D.UIT[id] !== 'function') return ''; const c = D.mk(26, 26); c.getContext('2d').drawImage(D.portret(id, null, 0, false), 0, 0); return c; }; // zonder gezicht staat alleen de naam er
  const bord = ([naam, x, y, wie, uit]) => { const e = document.createElement('div'), er = wie.filter(bekend); if (!naam && !er.length) naam = '?'; e.className = 'naam perk' + (uit ? ' uit' : ''); if (naam) { const s = document.createElement('span'); s.textContent = naam; e.append(s); }
    if (er.length) { const r = document.createElement('div'); r.className = 'wie'; for (const id of er) { const s = document.createElement('span'); s.append(kop(id)); if (id !== 'gloop') s.append(D.NAMEN_EN[id]); r.append(s); } e.append(r); } e.dataset.wie = er.join(); lijst.append(e);
    const B = lijst.clientWidth, H = lijst.clientHeight, m = 4, b = e.offsetWidth, h = e.offsetHeight; e.style.left = Math.round(klem((x - VOL[0]) / VOL[2] * B - (uit === 2 ? 0 : b / 2), m, B - b - m)) + 'px'; e.style.top = Math.round(klem((y - VOL[1]) / VOL[3] * H - h / 2, m, H - h - m)) + 'px'; };
  // Mina staat overdag bij de vijver. Dan staat ze daar op de kaart, en niet bij het huis van haar moeder
  const nuwaar = () => { if (S.stap === 'v2avond') /* 's avonds zitten ze in de herberg, zoals de hint ook zegt */ return PLEKKEN.map(([n, x, y, wie, uit]) => [n, x, y, n === 'Inn' ? ['sjaan', 'bol', 'prul'] : wie.filter(id => !/^(bol|prul|lou)$/.test(id)), uit]); const m = M.wie.mina, buiten = m && !m.binnen && !m.kamer && Math.hypot(m.x - 1170, m.y - 650) < 260; return buiten ? PLEKKEN.map(([n, x, y, wie, uit]) => [n, x, y, n === 'Pond' ? [...wie, 'mina'] : wie.filter(id => id !== 'mina'), uit]) : PLEKKEN; };
  const waar = () => S.oord ? DEUR[S.oord] || plek : S.kamer ? DEUR[S.kamer] || plek : [ik.x, ik.y];
  const verf = () => { const r = window.devicePixelRatio || 1, B = Math.round(lijst.clientWidth * r), H = Math.round(lijst.clientHeight * r); if (doek.width !== B || doek.height !== H) { doek.width = B; doek.height = H; }
    const g = doek.getContext('2d'), s = B / VOL[2], n = B / 592; g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; g.drawImage(beeld, VOL[0], VOL[1], VOL[2], VOL[3], 0, 0, B, H); const p = waar(); if (!p) return; const x = klem((p[0] - VOL[0]) * s, 8 * n, B - 8 * n), y = klem((p[1] - 8 - VOL[1]) * s, 8 * n, H - 8 * n), q = t % 1.8 / 1.8, rond = (R, k) => { g.fillStyle = k; g.beginPath(); g.arc(x, y, R, 0, 7); g.fill(); };
    g.globalAlpha = 1 - q; g.strokeStyle = '#ffffff'; g.lineWidth = n * 1.5; g.beginPath(); g.arc(x, y, (5 + q * 11) * n, 0, 7); g.stroke(); g.globalAlpha = 1; rond(6.5 * n, '#4a1030'); rond(5.5 * n, '#ffffff'); rond(4 * n, '#e0509c'); };

  // ---- open en dicht
  const open_ = () => !laag.hidden, mag = () => S.fase === 'spel' && !!S.w1b && !S.zwart && !S.cam && !S.film && !D.praatNu() && !D.mengNu?.() && !D.speur?.raar && !D.pet?.bezig() && !D.w1rond?.bezig() && !D.schrijfboek?.aan && !(S.kamer === 'smidse' && D.werk?.nu?.()) && $('begin').hidden && !M.SCHERMEN.some(n => D[n]?.aan) && S.stap !== 'w1kring';
  const dicht = () => { laag.hidden = true; beeld = null; lijst.replaceChildren(); };
  const open = () => { if (!mag()) return; $('boek').hidden = true; for (const k of ['w', 'a', 's', 'd', 'arrowup', 'arrowdown', 'arrowleft', 'arrowright']) dispatchEvent(new KeyboardEvent('keyup', { key: k })); ik.loopt = false; S.geleerd.plattegrond = 1; klank.schrijf?.(); beeld = dorp(); t = 0; laag.hidden = false; lijst.replaceChildren(doek); nuwaar().forEach(bord); const h = document.createElement('div'); h.className = 'hint'; h.textContent = 'M: close'; lijst.append(h); verf(); D.teller?.meld('kaart open'); };
  const wissel = () => open_() ? dicht() : open();
  knop.onclick = e => { wissel(); e.target.blur(); }; laag.onclick = dicht; addEventListener('resize', () => { if (open_()) { dicht(); open(); } });
  // vooraan in de rij: M is de kaart, N het geluid. Staat de kaart open, dan doet geen enkele andere toets iets in het spel eronder
  addEventListener('keydown', e => { if (e.ctrlKey || e.metaKey || e.altKey) return; const k = e.key.toLowerCase(), op = open_(); if (!op && D.ploeg?.aan) return; /* bij de zoekploeg is N: geef een naam */ if (!op && (k !== 'm' && k !== 'n' || $('pauzevak')?.hidden === false /* het pauzescherm regelt zijn eigen toetsen */)) return; if (op && k === '0') return; e.preventDefault(); e.stopImmediatePropagation(); if (e.repeat) return;
    if (k === 'n') return void M.meld(klank.stil() ? 'Geluid uit' : 'Geluid aan', 1.5); if (k === 'm') return wissel(); if (/^(e|b|q|escape|enter| )$/.test(k)) dicht(); }, true);
  // ---- het spel staat stil zolang hij open is. Verder: onthouden wie er praat en waar Gloop het laatst buiten was
  { const oud = D.stap; D.stap = dt => { if (open_()) { if (S.fase === 'spel' && !S.zwart) { t += dt; return; } dicht(); } const uit = oud(dt); if (S.fase === 'spel') { luister(); if (!S.kamer && !S.oord) plek = [ik.x, ik.y]; knop.hidden = !mag() && !D.praatNu(); if (S.stap === 'w1vrij' && !S.geleerd.plattegrond && mag() && S.vrij?.v && (wacht += dt) > 20) { S.geleerd.plattegrond = 1; { const van = S.t; D.kaart('plattegrond', 'M', 'look at the map', () => keer || S.t - van > 14 /* een tip, geen opdracht: na een tijdje gaat hij vanzelf weg */); } } } return uit; }; }
  let wacht = 0, keer = 0; { const oud = D.teken; D.teken = (...a) => { if (open_()) { keer = 1; verf(); return; } return oud(...a); }; }
  // op het beginscherm
  Object.assign(D.TALEN.en.zinnen, { 'WASD of pijltjes M: geluid uit': 'WASD or arrow keys \u00a0\u00a0 M: map \u00a0\u00a0 N: mute' });
  D.plattegrond = { open, dicht, wissel, aan: open_, mag, bekend, waar, PLEKKEN };
})();
