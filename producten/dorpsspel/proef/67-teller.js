// Alleen in de gratis proef: hoe lang iemand echt speelt en waar het ophoudt.
// ER WORDT NIETS VERSTUURD. Alles staat in de browser van de speler zelf, onder 'slime-teller'. Geen naam, geen nummer, geen datum.
// Kijken: toets 0 (nul). Naar het idee van organisatie/codex/team/rollen-2112/x95-slime-proef.md, met de klok van de computer en zonder dubbel tellen na herladen.
(() => {
  const S = D.S, SLEUTEL = 'slime-teller', leeg = () => ({ versie: D.PROEFVERSIE || 'A', tel: 0, bij: {}, keer: 0, waar: '', stap: '', antwoord: {} });
  let T; try { T = JSON.parse(localStorage.getItem(SLEUTEL)); } catch (e) { /* geen opslag: dan telt hij alleen deze keer */ } if (!T?.bij || T.versie !== (D.PROEFVERSIE || 'A')) T = leeg(); T.keer++;
  const schrijf = () => { try { localStorage.setItem(SLEUTEL, JSON.stringify(T)); } catch (e) { /* het spel gaat voor */ } };
  const klok = { nu: () => performance.now() / 1000 }; let vorig = klok.nu(), invoer = -99, geschreven = 0;
  const meld = n => { if (n in T.bij) return; T.bij[n] = Math.round(T.tel); schrijf(); };
  for (const t of ['keydown', 'pointerdown', 'pointermove']) addEventListener(t, () => { invoer = klok.nu(); }, true);
  // een minuut zonder toets of muis telt niet als spelen. De film wel: daar kijk je alleen
  const tik = () => { const nu = klok.nu(), dt = Math.min(1, Math.max(0, nu - vorig)); vorig = nu; const film = S.fase === 'film', spel = S.fase === 'spel'; if (!film && !spel || document.hidden) return; meld('begin');
    if (film || nu - invoer < 60) T.tel += dt; if (spel) { const st = S.stap || '', q = S.vrij?.speur, w = S.vrij?.weet?.kippen; T.stap = st; const d = document.getElementById('doeltekst')?.textContent; if (d) T.waar = d;
      if (/^w1/.test(st)) meld('intro uit'); if (st === 'w1vrij' && (!S.vrij?.v || S.vrij.v.kring)) meld('kring op het plein klaar'); if (Object.keys(q?.waar || {}).length) meld('eerste aanwijzing'); if (Object.keys(q?.raar || {}).length) meld('"Hmm. That\'s odd" gezien'); if (w?.verteld) meld('kippenraadsel opgelost');
      if (st === 'w1vavond') meld('avond 1'); if (st === 'v2ochtend') meld('dag 1 uit'); if (st === 'v2avond') { meld('avond 2'); if (S.ik.hoed === 'doek') meld('vermomd'); } }
    if (nu - geschreven > 5) { geschreven = nu; schrijf(); } };
  const stap = D.stap; D.stap = dt => { const uit = stap(dt); tik(); return uit; }; addEventListener('pagehide', schrijf);
  const min = s => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, '0')}`;
  D.teller = { klok, meld, get stand() { return T; }, antwoord: (v, a) => { T.antwoord[v] = a; schrijf(); }, wis: () => { T = leeg(); schrijf(); },
    tekst: () => [`Versie ${T.versie}, ${T.keer} keer geopend, ${min(T.tel)} minuten gespeeld`, ...Object.entries(T.bij).map(([n, s]) => `${min(s)}  ${n}`), `laatst op het bord: ${T.waar || '-'} (${T.stap || '-'})`, ...Object.entries(T.antwoord).map(([v, a]) => `${v}  ${a}`), 'Dit staat alleen in deze browser. Er is niets verstuurd.'] };
  let blad = null; addEventListener('keydown', e => { if (e.key !== '0' || e.repeat || e.ctrlKey || e.metaKey || e.altKey) return; if (blad) { blad.remove(); blad = null; return; }
    blad = document.createElement('pre'); blad.id = 'tellerblad'; blad.textContent = D.teller.tekst().join('\n'); blad.style.cssText = 'position:absolute;z-index:20;right:1%;top:2%;margin:0;padding:12px 16px;background:#1a1026ee;color:#fff6e4;font:15px/1.45 monospace;white-space:pre-wrap;max-width:60%;border-radius:4px'; document.getElementById('v').append(blad); });
})();
