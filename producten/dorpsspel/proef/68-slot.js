// Alleen in de gratis proef: het scherm na de laatste dag (dag 2, in versie D met dag 3 erbij dag 3). Drie vragen om aan te klikken, een voor een. De antwoorden blijven in deze browser (67-teller.js).
(() => {
  const M = D.motor, $ = id => document.getElementById(id), LAATST = D.TOT === 4 ? 4 : Math.max(0, ...Object.keys(D.sprong).map(k => +(/^v(\d+)$/.exec(k)?.[1] || 0))) > 6 ? Math.max(...Object.keys(D.sprong).map(k => +(/^v(\d+)$/.exec(k)?.[1] || 0))) : D.sprong.v6 ? 6 : D.sprong.v5 ? 5 : D.sprong.v4 ? 4 : D.sprong.v3 ? 3 : 2, VRAGEN = [
    [`If day ${LAATST + 1} were right here, what would you do?`, ['Play it now', 'Maybe later', 'I\'m done']],
    ['Where did you get stuck?', LAATST > 2 ? ['I didn\'t', 'At the start', 'Finding clues', 'Catching somebody out', 'At night'] : ['I didn\'t', 'At the start', 'The fire at the forge', 'Finding clues', 'At night']],
    ['What did you like most?', ['The villagers', 'Solving it', 'Dressing up as somebody', 'Fixing things', 'Nothing really']]];
  const einde = M.einde; M.einde = () => { D.teller?.meld(`dag ${LAATST} uit`); einde(); const slot = $('slot'), p = $('slottekst'), alles = p.textContent; p.textContent = alles.replace(/That's the end of day \d\..*$/, '').trim();
    [...slot.children].forEach(e => { if (e !== p && e.tagName !== 'H2') e.hidden = true; }); let vak = $('proefslot'); if (!vak) { vak = document.createElement('div'); vak.id = 'proefslot'; slot.append(vak); }
    const zeg = (t, l, f) => { const q = document.createElement('p'), rij = document.createElement('div'); q.textContent = t; rij.style.cssText = 'display:flex;flex-wrap:wrap;gap:calc(var(--p)*4)'; l.forEach(a => { const b = document.createElement('button'); b.textContent = a; b.onclick = () => f(a); rij.append(b); }); vak.replaceChildren(...(nr || !eerste ? [] : [eerste]), q, rij); };
    let nr = 0; const eerste = document.createElement('p'); eerste.textContent = 'That\'s the end of the Blame the Slime demo.';
    const volgende = () => { const v = VRAGEN[nr]; if (!v) return zeg(D.TOT === 4 ? 'Thanks for playing. Tell whoever sent you this what you thought. The bad parts, too.' : 'Thanks for playing Blame the Slime. You can follow it on this page.', ['Back to the start'], () => location.reload()); zeg(v[0], v[1], a => { D.teller?.antwoord(v[0], a); nr++; volgende(); }); }; volgende(); };
})();
