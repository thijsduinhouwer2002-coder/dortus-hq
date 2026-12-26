// In het nieuwe begin (dag 1 tot en met 4) zijn de haven en de heuvel al open. Je mag er rondlopen en spelen, het verhaal van daar begint pas later.
// Op dag 5 is alles weer zoals 21-trap.js, 25-reizen.js en de latere dagen het willen: dicht, en met schone gebieden. Zonder S.nieuwbegin doet dit bestand niets.
//   S.randopen = { haven: 1, heuvel: 1 }   wat dit bestand heeft opengezet. Opent het verhaal zelf iets (D.reis.open), dan blijft dit bestand er voortaan af
(() => {
  const M = D.motor, { S, ik, wie } = M, R = D.reis, T = D.dagen, w = D.wereld, RANDEN = ['haven', 'heuvel'];
  Object.assign(D.TALEN.en.zinnen, { 'Morgen weer. Het wordt donker.': 'Tomorrow. It is getting dark.', 'Straks. Eerst dit.': 'Later. This first.', 'Niet nu. Het is nacht.': 'Not now. It is night.', 'Dag.': 'Hello.' });

  const NACHT1 = ['nTruus', 'nHoed', 'nHerberg', 'nBol', 'nTerug', 'nSlaap'];
  const vroeg = () => !!S.nieuwbegin && S.fase === 'spel' && (/^[wv][1-9]/.test(S.stap) || NACHT1.includes(S.stap) && S.nacht !== 2 || !!S.vrij && S.stap[0] === 'n');
  const daar = () => RANDEN.includes(S.oord) && !!S.randopen?.[S.oord] && vroeg() && !(S.oord === 'heuvel' && S.vrij?.achttien) /* vanaf dag 18 speelt het verhaal er zelf */;

  // ---- mag Gloop nu weg? Niet in de nacht, niet in de avond, en niet als er iets loopt waar hij bij hoort
  const AVOND = /^(w1(vavond|avond|hol)|w2(sjaan|slaap)|w3(raam|wachten)|w4(rust|schaduw|avond|slaap)|v[2-46-9]avond)$/, SAMEN = /^(w1(grot|dorp|plein|kring|mee|vuur|haak)|w2(mee|kippen|eieren|kolen|mina|soep|thuis)|w3plek|v[2-46-9]ochtend)$/;
  const bezig = () => SAMEN.test(S.stap) || !!S.mee || S.rustig > 0 || !!S.film || !!S.zit || !!D.hoortNu?.() || !!D.werk?.nu?.() || !!D.w1rond?.bezig?.() || !!D.w1hulp?.isfilm?.() || D.doel()?.[4] === 'leeg';
  const mistnacht = () => /^n7/.test(S.stap); /* de mistwacht speelt in de haven zelf */
  const waarom = () => mistnacht() ? null : S.stap[0] === 'n' ? 'Niet nu. Het is nacht.' : AVOND.test(S.stap) ? 'Morgen weer. Het wordt donker.' : bezig() ? 'Straks. Eerst dit.' : null;
  // net voor de rand blijven staan
  const TERUG = { haven: () => { ik.y = 1001; }, heuvel: () => { ik.y = 53; } };
  let nee = 0;
  const stap = R.stap; R.stap = dt => {
    nee -= dt;
    if (S.randopen && !S.zwart && vroeg()) {
      if (!S.kamer) for (const n of RANDEN) { if (!S.randopen[n] || !R.WEG[n].dorp.rand(ik.x, ik.y)) continue; const t = waarom(); if (!t) break; TERUG[n](); if (nee <= 0) { nee = 6; M.denk(t); } break; }
      // begint de avond toch terwijl hij daar is, dan staat hij even later weer in het dorp
      else if (daar() && !mistnacht() && (S.stap[0] === 'n' || AVOND.test(S.stap))) { R.naar(null); return true; }
    }
    return stap(dt); };

  // ---- open op dag 1, weer dicht na dag 5
  const open = () => { S.randopen ||= {}; S.gebied ||= {}; for (const n of RANDEN) { const op = !(n === 'haven' && D.havendicht?.()) /* versie D: op dag 1 hangt er een ketting */; S.randopen[n] = op ? 1 : 0; S.open[n] = op; }
    { const h = S.gebied.haven ||= {}; (h.herstel ||= {}).stil = 1; } };                  // de drie klussen in de haven zijn voor later
  const dicht = () => { const later = (M.DAGVAN[S.stap] ?? S.dag) >= 13; for (const n of RANDEN) { const van = S.randopen[n]; if (van) S.open[n] = false; if (later) { if (n === 'haven') delete S.gebied?.haven?.herstel?.stil; continue; }
      if (!van) continue; if (S.gebied) delete S.gebied[n]; S.los = S.los.filter(d => d.kamer !== n); S.geweest = (S.geweest || []).filter(q => q !== n); }
    weg(); delete S.randopen; };
  const zet = R.open; R.open = (id, ja) => { if (S.randopen && RANDEN.includes(id)) S.randopen[id] = 0; return ja === undefined ? zet(id) : zet(id, ja); };
  const tik = R.tik; R.tik = dt => { if (S.fase === 'spel' && !S.zwart) { if (vroeg()) open(); else if (S.randopen) dicht(); } return tik(dt); };

  // ---- wie daar woont, zegt alleen gedag. In het dorp bestaan ze nog niet: hun verhaal begint later
  const WONEN = RANDEN.flatMap(n => D.gebied[n].bewoners.map(b => b.id));
  const weg = behalve => { for (const id of WONEN) { const m = wie[id]; if (!m || !m.gebied || m.geleend || m.gebied === behalve) continue; const i = S.mensen.indexOf(m); if (i >= 0) S.mensen.splice(i, 1); delete wie[id]; } };
  const aan = R.aan; R.aan = (id, van) => { const r = van === undefined ? aan(id) : aan(id, van); if (S.randopen && vroeg()) { weg(id); /* wie deze dagen in het dorp staat, staat niet ook hier */ if (RANDEN.includes(id)) for (let i = S.mensen.length; i--;) if (S.mensen[i].gebied === id && D.BUREN?.[S.mensen[i].id]) S.mensen.splice(i, 1); } return r; };
  // en nooit twee keer dezelfde: laden of beginnen in de haven roept de bewoners op, terwijl de dag ze zelf al neerzet
  const enkel = () => { if (!S.vrij || S.fase !== 'spel') return; let nu = null; for (let i = S.mensen.length; i--;) { const m = S.mensen[i]; if (!WONEN.includes(m.id) || m.geleend) continue; nu ||= D.buren.nu(); const b = nu.find(q => q.id === m.id); if (!b || b === m || (b.kamer || null) !== (m.kamer || null)) continue; S.mensen.splice(i, 1); if (wie[m.id] === m) wie[m.id] = b; } };
  { const oud = D.stap; D.stap = dt => { enkel(); return oud(dt); }; }
  const groet = m => { M.kijk(m, ik.x - m.x, ik.y - m.y); m.wacht = 2.5; m.route = null; M.klank.praat(m.id); M.roep(m, m.gegroet === S.dag ? 'Dag.' : M.groet() + '.', 2.4); m.gegroet = S.dag; return true; };
  // en wat er in het dorp aan de gang is, staat zolang stil en luistert niet naar E
  for (const n of Object.keys(T)) { if (!/^[wv][1-9]/.test(n) || !T[n] || typeof T[n] !== 'object') continue; const o = T[n], oud = { ...o }, ver = () => daar() && !(parseInt(n.slice(1)) >= 4 && S.oord === 'haven'); // vanaf dag 4 is er ook in de haven werk
    o.spreek = m => ver() ? groet(m) : oud.spreek?.(m); o.tik = (...a) => daar() && !oud.overal ? undefined : oud.tik?.(...a); o.kansen = (...a) => ver() ? undefined : oud.kansen?.(...a);
    for (const k of ['voor', 'knop', 'zwijgt']) if (oud[k]) o[k] = (...a) => ver() ? false : oud[k](...a); }

  // ---- de deuren: aankloppen kan, open gaan ze niet
  // (de namen staan hier los: wie .deuren opvraagt, laat het hele gebied meteen tekenen)
  const DEUREN = ['joop', 'pakhuis', 'fenna', 'klas', 'wacht', 'toren'], deur = R.deur;
  R.deur = (id, ja) => ja === undefined && DEUREN.includes(id) && daar() ? false : ja === undefined ? deur(id) : deur(id, ja);

  // ---- de pijl wijst terug naar het dorp. Ook als er niets op het bord staat: er is hier niets dat moet.
  // Ligt het doel wel hier (de papieren zakken van dag 4), dan wijst hij daarnaartoe
  const wijs = R.wijs; R.wijs = d => daar() && !(d[2] && d[2][2] === S.oord) ? [d[0], d[1], D.boekje?.vrij() && !S.vrij.v.hulp /* versie D: geen pijl zolang je er niet om vraagt */ ? null : R.WEG[S.oord].daar.uit.slice(0, 2), d[3], d[4]] : wijs(d);

  // ---- de trap is nog heel. 21-trap.js tekent bij een open heuvel de scheve treden van na dag 16
  { const i = w.dingen.findIndex(d => d.naam === 'heuveltrap'), t = w.dingen[i], RECHT = [2, 3, 2, 2, 3, 2]; let heel = null;
    if (t) w.dingen[i] = Object.create(t, { c: { enumerable: true, get: () => { if (!S.randopen?.heuvel || !w.uitgang.heuvel.open || D.trapstuk?.() || Array.isArray(S.trap_krom) && S.vdag >= 17) return t.c; if (heel) return heel; const k = S.trap_krom; S.trap_krom = RECHT; try { return heel = t.c; } finally { if (k === undefined) delete S.trap_krom; else S.trap_krom = k; } } } }); }
  D.randopen = { waarom, daar, vroeg };
})();
