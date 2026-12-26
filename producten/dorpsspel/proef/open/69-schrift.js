// Versie D: vrij schrijven in het dagboek. De tekst is een lange reeks tekens, zonder grens. Hoeveel bladzijden dat zijn, volgt uit wat er op een bladzijde past.
// Tik je ergens iets tussen, dan schuift de rest vanzelf door naar de volgende bladzijde. Alleen het tekstvak zelf staat hier, de rest van het boek in 70-dagboek.js.
// D.schrift({ lees, zet, op }): lees() geeft de hele tekst, zet(tekst) bewaart hem, op(wat) meldt 'blz' (andere bladzijde), 'aan' en 'uit'
(() => {
  if (!D.vrijer) return;
  const MAX = 60000, KIJK = 2400; // meer dan KIJK tekens past nooit op een bladzijde
  D.schrift = ({ lees, zet, op, tip }) => {
    const v = document.createElement('textarea'), proef = document.createElement('textarea'); let begin = [0], blz = 0, hoog = [0, 0], lijn = 1, bezig = false, stil = false;
    for (const e of [v, proef]) { e.spellcheck = false; e.autocomplete = 'off'; e.className = 'schrift'; } v.setAttribute('aria-label', tip); v.placeholder = tip; proef.classList.add('proef'); proef.tabIndex = -1; proef.setAttribute('aria-hidden', 'true');
    const eind = p => begin[p + 1] ?? lees().length, regel = p => p + 1 < begin.length && lees()[eind(p) - 1] === '\n'; // een Enter op de grens hoort bij de vorige bladzijde, maar staat daar niet als lege regel
    const past = (t, p) => { proef.value = t; return proef.scrollHeight <= hoog[p ? 1 : 0] + 1; };
    // waar houdt de bladzijde op die bij teken a begint?
    const grens = (t, a, p) => { let lo = 0, hi = Math.min(KIJK, t.length - a); if (a + hi >= t.length && past(t.slice(a), p)) return -1; while (lo < hi - 1) { const m = lo + hi >> 1; if (past(t.slice(a, a + m), p)) lo = m; else hi = m; } let i = a + Math.max(1, lo); if (t[i] === '\n') return i + 1; if (/\s/.test(t[i - 1])) return i; if (t[i] === ' ') return i + 1; const w = Math.max(t.lastIndexOf(' ', i - 1), t.lastIndexOf('\n', i - 1)); if (w >= a) return w + 1; return /[\uDC00-\uDFFF]/.test(t[i]) && i > a + 1 ? i - 1 : i; };
    const verdeel = (van = 0, oud = null, schuif = 0) => { const t = lees(), l = begin.slice(0, van + 1); for (let p = van; ; p++) { const g = grens(t, l[p], p); if (g < 0) break; l.push(g); if (oud && p > van + 1) { const k = oud.indexOf(g - schuif); if (k === p + 1) { l.push(...oud.slice(k + 1).map(q => q + schuif)); break; } } } begin = l; };
    const toon = (caret = null) => { const t = lees(), w = t.slice(begin[blz], eind(blz) - (regel(blz) ? 1 : 0)); v.style.height = hoog[blz ? 1 : 0] + 'px'; if (v.value !== w) v.value = w; if (caret !== null) v.setSelectionRange(caret, caret); v.scrollTop = 0; };
    const bij = i => { for (let p = begin.length - 1; p > 0; p--) if (i >= begin[p]) return p; return 0; }, naar = (p, caret = null) => { p = Math.max(0, Math.min(begin.length - 1, p)); const anders = p !== blz; blz = p; if (anders) op('blz'); toon(caret === null ? null : Math.max(0, Math.min(caret, eind(p) - begin[p]))); };
    const zetcaret = i => { const p = bij(i); naar(p, i - begin[p]); };
    const wissel = (t, i, vanaf = blz) => { const oud = begin, d = t.length - lees().length; if (t.length > MAX) return toon(Math.min(v.selectionStart, eind(blz) - begin[blz])); zet(t); verdeel(Math.max(0, vanaf - 1), oud, d); const n = begin.length !== oud.length; zetcaret(i); if (n) op('blz'); };
    v.oninput = () => { if (bezig) return; const t = lees(), a = begin[blz], z = eind(blz) - (regel(blz) ? 1 : 0); wissel(t.slice(0, a) + v.value.replace(/\r/g, '') + t.slice(z), a + v.selectionStart); };
    v.addEventListener('compositionstart', () => { bezig = true; }); v.addEventListener('compositionend', () => { bezig = false; v.oninput(); });
    v.onfocus = () => { v.dataset.dagboek = ''; if (!stil) op('aan'); }; v.onblur = () => { delete v.dataset.dagboek; if (!stil) op('uit'); };
    // de toetsen komen via 00-typen.js. Over de rand van een bladzijde heen lopen of wissen gaat gewoon door
    v.toets = e => { const a = v.selectionStart, vast = a === v.selectionEnd, voor = vast && !a, na = vast && a === v.value.length, k = e.key; if (e.shiftKey && k !== 'Backspace') return; if (k === 'PageUp' || k === 'PageDown') { e.preventDefault(); return naar(blz + (k === 'PageUp' ? -1 : 1), 0); }
      if (voor && blz) { if (k === 'ArrowLeft' || k === 'ArrowUp') { e.preventDefault(); return naar(blz - 1, 1e9); } if (k === 'Backspace') { e.preventDefault(); const t = lees(), i = begin[blz]; return wissel(t.slice(0, i - 1) + t.slice(i), i - 1); } }
      if (na && blz + 1 < begin.length) { if (k === 'ArrowRight' || k === 'ArrowDown') { e.preventDefault(); return naar(blz + 1, 0); } if (k === 'Delete') { e.preventDefault(); const t = lees(), i = begin[blz] + a; return wissel(t.slice(0, i) + t.slice(i + 1), i); } } };
    return { v, proef, blz: () => blz, aantal: () => begin.length, naar,
      // na het tekenen van het boek: hoe hoog is een bladzijde, met en zonder de kop erboven? Altijd een heel aantal regels
      meet: (h0, h1) => { lijn = parseFloat(getComputedStyle(v).lineHeight) || 20; hoog = [h0, h1].map(h => Math.max(2, Math.floor((h + .5) / lijn)) * lijn); proef.style.width = v.clientWidth + 'px'; verdeel(0); blz = Math.min(blz, begin.length - 1); toon(); },
      typ: (achteraan = true) => { v.focus({ preventScroll: true }); if (achteraan) zetcaret(lees().length); }, rust: f => { stil = true; f(); stil = false; },
      // de regel waar je het laatst was, voor op het bord
      regel: () => { const t = lees(), i = begin[blz] + (v.selectionStart || 0), hier = t.slice(t.lastIndexOf('\n', i - 1) + 1, (t + '\n').indexOf('\n', i)).trim(); return hier || t.split('\n').map(q => q.trim()).filter(Boolean).pop() || ''; } }; };
})();
