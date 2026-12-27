// Versie D: elke dag weer dezelfde grote vraag, zodat je iemand kunt verdenken (inhoud/bouwklaar/VERDENKEN-DAG-1-3.md). Zinnen: 39-zzzzz-verdacht-en.js
// Dag 1: in de vergadering hoor je wie te laat was en wie er beter van werd. Dag 2: Piffle staat altijd voor de deur van de herberg (46-w2-vrij.js). Dag 3: Tilda zit 's avonds bij de herberg, dus haar nagels mist niemand
// Wie je verdenkt vraagt Gloop op dag 1 op het bankje (76-kaars.js) en daarna elke avond bij zijn bed (het steentje in 46-w2-vrij.js), de vaste regel in het boek in 70-dagboek.js. test/verdenken.js speelt iemand na die steeds de zwakste vraag kiest
(() => {
  const E = D.boekje, V3 = D.vrij3, L = D.VERDACHT_EN; if (!E || !V3?.LIJST || !L) return;
  const N1 = D.KAARS1_EN.na;
  const M = D.motor, { S, ik, wie, P, praat } = M, T = D.dagen, G3 = D.GESPREK.vrij3, aan = () => E.vrij();

  // ---- wat ze in de vergadering zeggen is ook iets waard op een briefje
  (E.KENMERK.kaat ||= []).push([/I was in the square\. Where else/, 'kaat.was']); D.GESPREK.vrij2.dekenmee = L.deken;

  // ---- de vergadering. 46-w1-rond.js laat Tilda naar voren lopen na Gloops laatste zin, dus die blijft de laatste
  { const oud = D.vrijer.kring; D.vrijer.kring = () => { const l = oud(); if (!aan()) return l; wie.otis ||= D.buren.maak('otis'); const anders = z => /smashed up our square/.test(z[1]) ? [z[0], L.begin] : !z[2] || !Array.isArray(z[2]) ? z : [z[0], z[1], z[2].map(k => k[3] === 'kring.niet' ? [k[0], k[1], [['prul', L.niet]], k[3]] : k)];
      const r = l.filter(z => !/easy for you to say/.test(z[1])).map(anders), i = r.findLastIndex(z => z[0] === 'gloop'); r.splice(i, 0, ...L.kaars.flatMap(z => z[0] === 'kaat' && (S.vrij.v.kaatlaat || S.vrij.weet.kippen.verteld) ? N1.kaat_al : z[0] === 'sjaan' && S.vrij.v.vatbetrapt ? N1.sjaan_al : [z])); return [...r, ...L.reden]; }; }

  // ---- dag 3, 's avonds: Tilda zit naast de deur van de herberg spijkers te tellen, op je weg naar huis
  const TEL = [866, 902], t = T.v3avond, tik = t.tik, nagels = () => G3.truusbord.find(z => /eleven nails/.test(z[1]));
  t.tik = dt => { if (!aan()) return tik(dt); const n = V3.nu(), m = wie.truus; if (m && !S.kamer && !n.telt) { n.telt = 1; D.meteen('truus', ...TEL, 'onder', 0, null); }
    if (!S.kamer && !S.zwart && !D.praatNu() && !n.zag.truusblik && M.afst(m, ik) < 92) return praat([...G3.truusblik, ...(n.weet.truus.nagels ? [] : [...L.nagels, nagels()])], () => { n.zag.truusblik = 1; V3.weet('truus', 'nagels'); V3.weet('truus', 'blik'); });
    tik(dt); };
  G3.lou = [...G3.lou, ...L.lou];
})();
