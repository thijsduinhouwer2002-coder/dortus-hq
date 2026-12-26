// Versie C: een pijl komt pas als het even duurt, of als je er in het boekje om vraagt. Het bord links zegt meteen wat er kan, waar het is zoek je eerst zelf.
// Dit gaat over de pijlen die vroeger meteen kwamen: uit de grot, naar het plein, de vergadering, het bankje, je hol en de smidse. De sporen en de klussen hadden al geduld (65-vrijer.js).
// De klok loopt alleen als Gloop echt kan lopen, en begint opnieuw zodra het doel verandert. Binnen is alles dichtbij, dus daar komt de pijl eerder.
(() => {
  if (!D.vrijer) return;
  const S = D.S, WACHT = { buiten: 60, begin: 30, binnen: 20 }, st = { t: 0, doel: '', factor: 1 };
  const eigen = q => /^c-/.test(q[4] || '') && !/^c-(kring|laat|bed)$/.test(q[4]), geldt = q => !!q?.[2] && /^w1/.test(S.stap) && !eigen(q);
  const lang = () => (S.kamer ? WACHT.binnen : /^w1(dorp|plein)$/.test(S.stap) ? WACHT.begin : WACHT.buiten) * st.factor;
  // om de weg gevraagd: het bankje gekozen in het boekje, of 's avonds de regel van je hol aangezet
  const gevraagd = q => q[4] === 'c-laat' && S.vrij?.v?.bank || S.stap === 'w1vavond' && S.vrij?.wijs === 'hol';
  const oud = D.doel; let echt = null; D.doel = () => { const q = oud(); echt = q; if (!geldt(q) || st.t >= lang() || gevraagd(q)) return q; return Object.assign([...q], { 2: null }); };
  const stap = D.stap; D.stap = dt => { const uit = stap(dt); if (S.fase !== 'spel' || !/^w1/.test(S.stap)) return uit; D.doel(); const k = geldt(echt) ? S.stap + '|' + (S.kamer || '') + '|' + echt[0] + '|' + echt[1] : ''; if (!k) { if (!D.praatNu() && !S.zwart) { st.t = 0; st.doel = ''; } return uit; }
    if (k !== st.doel) { st.doel = k; st.t = 0; } if (!D.praatNu() && !S.zwart && !D.hoortNu?.() && !S.film) st.t += dt; return uit; };
  D.geduld = { WACHT, st, vraag: () => { st.t = 1e4; }, kan: () => geldt(echt) && st.t < lang() };
})();
