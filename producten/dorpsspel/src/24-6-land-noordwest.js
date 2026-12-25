// Drie vondsten in het noordwesten, tussen de bakkerij en het lege huis: een mol met drie hopen, een vlieger in een boom, en een muis in het graan.
Object.assign(D.land.PLEK, { mol: [352, 338], vlieger: [424, 262], graanmuis: [320, 172] });
Object.assign(D.TALEN.en.zinnen, {
  'gedag zeggen': 'say hi', 'aan het touw trekken': 'pull the string', 'in het graan kijken': 'look in the wheat',
  'Dag. O.': 'Hi. Oh.', 'Hij is sneller dan ik.': 'He\'s faster than me.', 'We spelen, denk ik.': 'I think we\'re playing.', 'Oké, jij wint.': 'Okay, you win.',
  'Hij zit goed vast.': 'It\'s really stuck.', 'Bijna.': 'Almost.', 'Los! En nu is hij weg.': 'Got it! And now it\'s gone.',
  'Er ritselt iets.': 'Something\'s rustling.', 'Een muis. Hij schrok meer dan ik.': 'A mouse. He got a bigger scare than I did.', 'Leeg. Hij is verhuisd.': 'Empty. He moved out.' });
(() => {
  const L = D.land, ALS = () => true, NIKS = D.mk(1, 1), dag = s => s.stap[0] !== 'n', klink = (n, o = {}) => { try { window.Geluid.speel(n, { ruimte: 'dorp', volume: .6, ...o }); } catch (e) { /* dan zonder */ } };
  const geheugen = () => { const g = L.geheugen(); return g.nw ||= { mol: 0, trek: 0, los: 0, muis: 0 }; };

  // ---- de mol: drie hopen, hij steekt zijn kop uit één ervan en duikt weg als je hem aanspreekt
  { const [X, Y] = L.PLEK.mol, HOOP = [[0, 0], [38, -20], [16, 24]], pal = { a: '#5a3c34', b: '#7d5444', c: '#a0705a', d: '#3a2a3c', e: '#54405c', f: '#7a6484', n: '#f090a0', w: '#fff', k: '#1c1428', p: '#f0b0a0' };
    const HOPEN = doe(26, 14, p => p.schaduwbol(13, 9, 11, 5, ['#4a3030', '#6b4038', '#8a5a48', '#a87860'].map(D.rgb), 2, 1).rect(6, 11, 2, 1, '#a87860').rect(17, 10, 3, 1, '#4a3030'));
    const kop = [['...dddd...', '..deefed..', '.deeeeeed.', '.dekeeked.', '.deeenned.', '..deennd..', '.pdeeeedp.', '.p.dddd.p.'], ['...dddd...', '..deefed..', '.deeeeeed.', '.deeeeeed.', '.deeenned.', '..deennd..', 'p.deeeed.p', '...dddd...']].map(r => doe(12, 10, p => p.tekst(1, 1, r, pal)));
    HOOP.forEach(([dx, dy], i) => { L.ruim(X + dx - 14, Y + dy - 12, 28, 14); L.zet('mol', HOPEN, { dx, dy, als: ALS, schaduw: false, ...(i ? {} : {}) }); });
    const m = L.zet('mol', NIKS, { als: ALS, schaduw: false, voet: Y - .5 }); let nu = 0, op = 0, wacht = 0, t = 0;
    const doel = { x: X, y: Y }; const q = L.doe('mol', { t: 'gedag zeggen', r: 34, voor: -8, hoog: 18, als: s => dag(s) && op > .8 && !s.ik.weg, f: (s, M) => { const g = geheugen(); wacht = 1.1; klink('plop', { toon: 1.3 }); M.denk([['Dag. O.', 'Hij is sneller dan ik.', 'We spelen, denk ik.', 'Oké, jij wint.'][Math.min(3, g.mol++)]]); } });
    L.tik((dt, s) => { if (Math.abs(s.ik.x - X) > 480 || Math.abs(s.ik.y - Y) > 340) return; t += dt; if (wacht > 0) { op = Math.max(0, op - dt * 9); wacht -= dt; if (wacht <= 0) { nu = (nu + 1) % 3; klink('plop', { volume: .35, toon: .8 }); } } else op = Math.min(1, op + dt * 3); if (!dag(s)) op = 0;
      const [dx, dy] = HOOP[nu]; doel.x = q.x = X + dx; doel.y = q.y = Y + dy + 3; const c = kop[(t % 3.4) > 3.2 ? 1 : 0], h = Math.round(op * 8); if (!h) { m.c = NIKS; return; } m.c = D.mk(12, h); m.c.getContext('2d').drawImage(c, 0, 0); m.x = X + dx - 6; m.y = Y + dy - 7 - h; }); }

  // ---- de vlieger: zit met zijn staart in de boom. Drie keer trekken en hij vliegt weg
  { const [X, Y] = L.PLEK.vlieger, R = '#d8482c', G = '#ffd34e', B = '#4a78b8', Z = '#4a2030';
    const vl = doe(20, 24, p => { for (let y = 0; y < 22; y++) { const b = y < 9 ? y : Math.round((22 - y) * 9 / 13); for (let x = -b; x <= b; x++) p.set(10 + x, 1 + y, Math.abs(x) === b || !y || y === 21 ? Z : !x || y === 9 ? Z : (x < 0) === (y < 9) ? R : G); } });
    const zet = s => L.zet('vlieger', s, { als: ALS, schaduw: false, voet: Y + 60 }), d = zet(vl), touw = [...Array(9)].map((_, i) => zet(doe(i % 3 === 2 ? 6 : 2, 6, p => i % 3 === 2 ? p.rect(0, 1, 2, 3, B).rect(4, 1, 2, 3, B).rect(2, 0, 2, 6, '#f4ece8') : p.rect(0, 0, 1, 6, '#f4ece8'))));
    let t = 0, ruk = 0, weg = 0; const TOP = Y - 62;
    L.doe('vlieger', { t: 'aan het touw trekken', r: 32, voor: -8, hoog: 34, als: s => dag(s) && !geheugen().los && ruk <= 0 && !s.ik.weg, f: (s, M) => { const g = geheugen(); ruk = .6; klink('kraak', { toon: 1.4 }); if (++g.trek < 3) return M.denk([g.trek < 2 ? 'Hij zit goed vast.' : 'Bijna.']); g.los = 1; weg = .01; klink('fladder', { volume: .8 }); M.denk(['Los! En nu is hij weg.']); } });
    L.tik((dt, s) => { t += dt; if (ruk > 0) ruk -= dt; if (weg) weg += dt; const vrij = geheugen().los && (!weg || weg > 7); d.weg = vrij; for (const q of touw) q.weg = vrij; if (vrij) { weg = 0; return; }
      const u = weg, vx = X + Math.sin(t * 1.1) * 2 + (ruk > 0 && !u ? Math.sin(ruk * 40) * 2 : 0) + u * u * 14 + Math.sin(u * 3) * 10 * Math.min(1, u), vy = TOP + Math.cos(t * 1.7) + (ruk > 0 && !u ? 3 : 0) - u * u * 9; d.x = Math.round(vx - 10); d.y = Math.round(vy);
      touw.forEach((q, i) => { q.x = Math.round(vx - (q.c.width >> 1) + Math.sin(t * 2 + i * .7) * (1 + i * .3 + u) - u * i * 1.6); q.y = Math.round(vy + 22 + i * 5 - u * i * .5); }); }); }

  // ---- de muis: het graan ritselt, en wie kijkt jaagt hem naar buiten
  { const [X, Y] = L.PLEK.graanmuis, pal = { g: '#8f86a0', l: '#c0b8cc', k: '#1c1428', r: '#f0a0b0', d: '#5c5470' };
    const muis = [['.........', '....ggr..', '..gggggg.', 'dgggggkgr', '.lllllll.', '..d...d..'], ['.........', '....ggr..', 'd.gggggg.', '.ggggggkr', '.lllllll.', '.d..d....']].map(r => doe(11, 8, p => p.tekst(1, 1, r, pal)));
    const halm = L.zet('graanmuis', doe(12, 12, p => p.rect(2, 3, 1, 9, '#e0a83c').rect(5, 0, 1, 12, '#ffd34e').rect(8, 2, 1, 10, '#e0a83c').rect(4, 0, 3, 3, '#fff0a8').rect(1, 2, 3, 3, '#ffd34e').rect(7, 1, 3, 3, '#ffd34e')), { als: ALS, schaduw: false, voet: Y + 1 }), m = L.zet('graanmuis', NIKS, { als: ALS, schaduw: false, voet: Y + 8 });
    let t = 0, ren = 0; const x0 = halm.x;
    L.doe('graanmuis', { t: 'in het graan kijken', r: 34, voor: -8, hoog: 24, als: s => dag(s) && !ren && !s.ik.weg, f: (s, M) => { const g = geheugen(); if (g.muis) return M.denk(['Leeg. Hij is verhuisd.']); g.muis = 1; ren = .01; klink('piep'); klink('fladder', { volume: .3, toon: 1.6 }); M.denk(['Een muis. Hij schrok meer dan ik.']); } });
    L.tik((dt, s) => { t += dt; const stil = geheugen().muis; halm.x = x0 + (!stil && (t % 2.6) < .7 ? Math.round(Math.sin(t * 34)) : 0); if (!ren) return; ren += dt; if (ren > 4) { ren = 0; m.c = NIKS; return; } m.c = muis[(ren * 12 | 0) & 1]; m.x = Math.round(X + ren * 62); m.y = Math.round(Y + 2 + Math.sin(ren * 5) * 5); }); }
})();
