// Versie C, dag 1: er komt nooit vanzelf een pijl, ook niet na een tijdje. Alleen wie er in het boekje om vraagt, krijgt er een, tot het doel verandert (Thijs, 26 december).
// Het bord links zegt nog wel wat er kan. De sporen en de klussen regelen hun pijl zelf (65-vrijer.js), dit bestand doet de rest: de grot, het plein, de vergadering, het bankje, je hol en de smidse.
// Zo loopt niemand vast zonder pijl: Piffle luidt de bel nog eens als je niet komt, 's avonds brandt er een lantaarn bij het hol, en de plekken staan op de kaart.
(() => {
  if (!D.vrijer) return;
  const M = D.motor, { S, ik, klank } = M, w = D.wereld, st = { doel: '', gevraagd: 0, bel: 0, keer: 0 };
  const eigen = q => /^c-/.test(q[4] || '') && !/^c-(kring|laat|bed)$/.test(q[4]), geldt = q => !!q?.[2] && /^w1/.test(S.stap) && !eigen(q), sleutel = q => S.stap + '|' + (S.kamer || '') + '|' + q[0] + '|' + q[1];
  const mag = q => st.gevraagd || S.stap === 'w1vavond' && S.vrij?.wijs === 'hol' || q[4] === 'c-laat' && S.vrij?.v?.bank; /* het bankje zelf gekozen in het boekje is ook vragen */
  const oud = D.doel; let echt = null; D.doel = () => { const q = oud(); echt = q; return !geldt(q) || mag(q) ? q : Object.assign([...q], { 2: null }); };

  // ---- de bel nog eens: na 75 tellen, en daarna elke twee minuten. Niet als je er al bijna bent
  const bel = dt => { if (S.stap !== 'w1vrij' || !S.vrij?.v?.luidt || S.vrij.v.kring) { st.bel = st.keer = 0; return; } if (S.kamer || S.oord || S.zwart || D.praatNu() || D.pet?.bezig()) return; if ((st.bel += dt) < (st.keer ? 120 : 75)) return; st.bel = 0; st.keer++; const K = D.w1rond.KRINGPLEK; if (M.afst(K, ik) < 160) return; klank.bel(); M.straks(.7, () => klank.bel()); M.meld('The bell is ringing in the square.', 6); };
  // ---- de lantaarn bij het hol
  const LX = 852, LY = 966, uit = () => !(S.stap === 'w1vavond'), c = D.SPUL.lantaarn.c, lamp = { x: LX, y: LY - 8, r: 54, flik: 1 }, ding = { c, x: LX - (c.width >> 1), y: LY - c.height, voet: LY, wieg: 0 };
  Object.defineProperty(ding, 'weg', { get: uit, set: () => {}, enumerable: true }); Object.defineProperty(lamp, 'uit', { get: uit, set: () => {}, enumerable: true }); w.dingen.push(ding); w.dingen.sort((a, b) => a.voet - b.voet); w.lampen.push(lamp);

  const stap = D.stap; D.stap = dt => { const r = stap(dt); if (S.fase !== 'spel' || !/^w1/.test(S.stap)) return r; bel(dt); D.doel(); if (D.praatNu() || S.zwart || !echt?.[0]) return r; const k = sleutel(echt); if (k !== st.doel) { st.doel = k; st.gevraagd = 0; } return r; };
  D.geduld = { st, LAMP: [LX, LY], vraag: () => { st.gevraagd = 1; }, kan: () => geldt(echt) && !mag(echt) };
})();
