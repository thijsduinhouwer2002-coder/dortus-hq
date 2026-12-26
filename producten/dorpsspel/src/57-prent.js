// D.prent: klein gereedschap voor grote beelden (letters, ballonnen, regels afbreken). Gebruikt door 57-wiek.js, 48-dag-8.js, 59-smeden.js en het boekje op dag 1.
D.prent = (() => {
  const letters = new Map(), meet = D.mk(4, 4).getContext('2d'), FONT = `${56 / 3}px J10, monospace`, klem = (v, a, b) => Math.max(a, Math.min(b, v));
  if (document.fonts) document.fonts.load(FONT).then(() => letters.clear()).catch(() => {});
  const breed = t => { meet.font = FONT; return Math.ceil(meet.measureText(t).width); };
  // Jersey 10 op 56/3 pixel valt precies op hele spelpixels, zie 50-luik.js
  const schrijf = (g, t, x, y, kl) => { if (!t) return; const k = t + kl; let c = letters.get(k);
    if (!c) { const w = breed(t) + 2, d = D.mk(w, 16), q = d.getContext('2d'), v = D.rgb(kl); q.font = FONT; q.textBaseline = 'alphabetic'; q.fillText(t, 1, 11); const b = q.getImageData(0, 0, w, 16); for (let i = 0; i < b.data.length; i += 4) { const a = b.data[i + 3] > 127; b.data[i] = v[0]; b.data[i + 1] = v[1]; b.data[i + 2] = v[2]; b.data[i + 3] = a ? 255 : 0; } q.putImageData(b, 0, 0); c = d; if (letters.size > 200) letters.clear(); letters.set(k, c); }
    g.drawImage(c, Math.round(x) - 1, Math.round(y)); };
  const regels = (t, w) => { const uit = []; let r = ''; for (const q of t.split(' ')) { const n = r ? r + ' ' + q : q; if (r && breed(n) > w) { uit.push(r); r = q; } else r = n; } if (r) uit.push(r); return uit; };
  // tekstballon met de punt op (x, y)
  const ballon = (g, t, x, y, W = 640, opzij = 0) => { const l = regels(t, 190), b = Math.max(...l.map(breed)) + 14, h = l.length * 14 + 8, X = Math.round(klem(x + opzij - b / 2, 4, W - b - 4)), Y = Math.round(Math.max(4, y - h - 7)), v = (c, a, d, e, f) => { g.fillStyle = c; g.fillRect(a, d, e, f); };
    v('#4a2c38', X + 1, Y - 1, b - 2, h + 2); v('#4a2c38', X - 1, Y + 1, b + 2, h - 2); v('#4a2c38', X, Y, b, h); v('#fff8ec', X + 1, Y + 1, b - 2, h - 2); v('#ead2a6', X + 2, Y + h - 2, b - 4, 1);
    const p = Math.round(klem(x, X + 8, X + b - 9)); for (let i = 0; i < 5; i++) { v('#4a2c38', p - 5 + i, Y + h + i, 11 - i * 2, 1); if (i < 4) v('#fff8ec', p - 4 + i, Y + h - 1 + i, 9 - i * 2, 1); } l.forEach((r, i) => schrijf(g, r, X + 7, Y + 5 + i * 14, '#3a2434')); };
  // een toets met uitleg ernaast. aan: hij is nu ingedrukt
  const toets = (g, naam, tekst, x, y, aan) => { tekst = D.v?.(tekst) ?? tekst; const b = breed(naam) + 10, v = (c, a, d, e, f) => { g.fillStyle = c; g.fillRect(a, d, e, f); }, o = aan ? 2 : 0; v('rgba(28,13,34,.72)', x - 5, y - 4, b + 14 + breed(tekst), 24); v('#1c0d22', x, y + 1 + o, b, 16 - o); v(aan ? '#ffd772' : '#c4b4a4', x + 1, y + 2 + o, b - 2, 14 - o); v(aan ? '#fff6cf' : '#fff8ec', x + 1, y + 1 + o, b - 2, 12); schrijf(g, naam, x + 5, y + 2 + o, '#3a2434'); schrijf(g, tekst, x + b + 6, y + 3, '#fff8ec'); return b + 14 + breed(tekst); };
  // twee keer zo groot zonder blokken: een schuine rand blijft een schuine rand
  const groot = c => { const w = c.width, h = c.height, a = new Uint32Array(c.getContext('2d').getImageData(0, 0, w, h).data.buffer), u = D.mk(w * 2, h * 2), q = u.getContext('2d'), im = q.createImageData(w * 2, h * 2), b = new Uint32Array(im.data.buffer), P = (x, y) => x < 0 || y < 0 || x >= w || y >= h ? 0 : a[y * w + x];
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const p = P(x, y), A = P(x, y - 1), B = P(x + 1, y), C = P(x - 1, y), E = P(x, y + 1), i = (y * 2) * w * 2 + x * 2; b[i] = C === A && C !== E && A !== B ? A : p; b[i + 1] = A === B && A !== C && B !== E ? B : p; b[i + w * 2] = E === C && E !== B && C !== A ? C : p; b[i + w * 2 + 1] = B === E && B !== A && E !== C ? E : p; } q.putImageData(im, 0, 0); return u; };
  const speel = (n, volume = 1, o = {}) => { try { return window.Geluid?.speel?.(n, { volume, ruimte: 'dorp', ...o }); } catch (e) { return null; } }, zetklaar = (...n) => { try { window.Geluid?.klaarzetten?.(...n); } catch (e) { /* geluid mag ontbreken */ } };
  // ingedrukt houden: het spel geeft een scherm alleen door dat een toets naar beneden gaat, dus loslaten horen we zelf
  const los = (is, f) => { addEventListener('keyup', e => { const k = e.key.toLowerCase(); if (is() && (k === ' ' || k === 'e' || k === 'enter')) f(k); }); addEventListener('blur', () => is() && f('')); addEventListener('pointercancel', () => is() && f('')); };
  return { klem, breed, schrijf, regels, ballon, toets, groot, speel, zetklaar, los, glad: t => t * t * (3 - 2 * t), druk: k => k === ' ' || k === 'e' || k === 'enter' };
})();
