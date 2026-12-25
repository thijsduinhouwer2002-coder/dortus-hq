// Dag 1, 2 en 4: kleine dingen erbij. Wie er even niet te storen is (zwijgt), wat Gloop denkt als je te vroeg wilt slapen (vroeg), en de regel van Prul in het boekje.
(() => {
  const D0 = D.dagen, S = D.S, X = () => S.w1b || {};
  const ruzie = m => !!D.hoortNu?.()?.wie?.includes(m.id), truus = m => m.id === 'truus' || m.id === 'prul' || ruzie(m), groet = m => !!X().groet?.[m.id] || ruzie(m);
  for (const n of ['w1vuur', 'w1haak', 'w1paal', 'w1eend', 'w1kraam']) if (D0[n]) D0[n].zwijgt = truus;
  D0.w1mee.zwijgt = m => m.id === 'truus' || ruzie(m); D0.w1naarkraam.zwijgt = m => m.id !== 'truus' && ruzie(m);
  // de koek is voor Truus: sta je bij haar, dan komt er niemand tussen
  D0.w4koek.zwijgt = m => m.id !== 'truus' && Math.hypot(D.motor.wie.truus.x - D.motor.ik.x, D.motor.wie.truus.y - D.motor.ik.y) < 80; D0.w1avond.zwijgt = D0.w1hol.zwijgt = groet;
  D0.w2thuis.zwijgt = m => (m.id === 'kaat' || m.id === 'mina') && !/^(op|loop|dorp)$/.test(S.w2?.f);
  const vroeg = (n, t) => { if (D0[n]) D0[n].vroeg = () => t; };
  vroeg('w1avond', ['Eerst nog even bij Truus zitten.']); vroeg('w2thuis', ['Eerst Kaat en Mina thuisbrengen.']); vroeg('w2sjaan', ['Eerst nog bij Sjaan langs.']); vroeg('w4avond', ['Eerst nog bij Sjaan langs.']); vroeg('w4schaduw', ['Er brandt nog licht bij Truus.']);
  // in het nieuwe begin heeft Prul iets anders gezegd dan in het oude
  const oud = D.BOEK.weet; Object.defineProperty(D.BOEK, 'weet', { get: () => S.nieuwbegin ? '"Vóór het feest dan. Daarna is het te laat."  Prul' : oud, enumerable: true, configurable: true });
})();
