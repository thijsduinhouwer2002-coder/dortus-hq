// Hoe Gloop groet. Hij groet iedereen, elke dag, want dat hoort bij hem (en nacht 1 hangt ervan af).
// Dag 1 is daarom overal de gewone groet. Vanaf dag 2 wisselt het per persoon en per dag, en elk rijtje begint na zijn laatste weer vooraan.
// % wordt Goedemorgen, Goedemiddag of Goedenavond. Een rij in de rij = de ander is Gloop voor.  '' = geen regel in het gesprek, wel een ballon.
D.GROET = {
  truus: ['%, Truus.', 'Dag, Truus.', [['truus', 'Je druppelt.'], ['gloop', 'Ook %.']], '', [['truus', 'Jij weer.'], ['gloop', 'Ja. %.']], '%. Ik blijf van de deur af.'],
  bol: ['Dag, Bol.', '%, Bol. Het ruikt lekker.', [['bol', 'Dag, Gloop! Kom erbij.'], ['gloop', '%.']], '%.', '', [['bol', 'O, daar ben je. Ik schrok even.'], ['gloop', 'Sorry. %.']]],
  kaat: ['%, Kaat.', '%.', 'Dag, Kaat. Heb je even?', '', [['kaat', 'Zeg het maar, ik luister wel. Ik loop alleen door.'], ['gloop', '%.']], 'Dag, Kaat.'],
  mina: ['Dag, Mina.', [['mina', 'Ik zag je al. Allang.'], ['gloop', '%.']], '%, Mina.', [['mina', 'Zeg eens iets anders dan goedemorgen.'], ['gloop', 'Goedemiddag.']], '', 'Dag. Heb je weer iets te ruilen?'],
  prul: ['%, burgemeester.', '%, Prul.', [['prul', 'Ah. Wij hadden je al gehoord.'], ['gloop', '%.']], 'Dag, burgemeester.', '', '%. Stoor ik?'],
  sjaan: ['%, Sjaan.', 'Dag, Sjaan.', [['sjaan', 'Heb je je voeten geveegd?'], ['gloop', 'Ik heb geen voeten. %.']], '', '%. Is het druk?', [['sjaan', 'Daar ben je. Heb je al gegeten?'], ['gloop', 'Een beetje. %.']]],
  teun: ['%, Teun.', '%. Slaap je?', [['teun', 'Was jij hier al, of...'], ['gloop', 'Net. %.']], '', 'Dag, Teun. Blijf maar liggen.', '%.'],
  riek: ['Dag, Riek. Ik ben het.', [['riek', 'Dat is Gloop. Ik hoor het aan het gras.'], ['gloop', '%, Riek.']], '%, Riek.', '', [['riek', 'Wie komt daar zo zacht aan?'], ['gloop', 'Ik. %.']], '%. Ik heb het hekje dichtgedaan.'],
  joop: ['%, Joop.', 'Dag.', '', [['joop', 'Hm.'], ['gloop', '%.']], '%. Bijten ze?', 'Dag, Joop.'],
  fenna: ['%, Fenna.', [['fenna', 'Heen of terug?'], ['gloop', 'Eerst %.']], 'Dag, Fenna.', '', '%. Ik betaal straks.', [['fenna', 'Kijk eens wie er komt aandrijven.'], ['gloop', '%.']]],
  wim: ['%, dokter.', [['wim', 'Wat scheelt eraan?'], ['gloop', 'Niets. %.']], '%. Heb je geslapen?', '', 'Dag, dokter.', [['wim', 'De volgende. O, jij bent het.'], ['gloop', '%.']]],
  ada: ['%, juf.', [['gloop', 'Goede...'], ['ada', '...morgen. Of middag. Dag, Gloop.']], 'Dag, juf Ada.', '%.', '', '%. Ik ben op het pad gebleven.']
};
D.GROETBALLON = ['%.', 'Dag!', '%.', 'Hallo.'];
{ const vul = (z, g) => z.replace(/%/g, (_, i) => i === 0 || /[.!?] $/.test(z.slice(0, i)) ? g : g.toLowerCase());
  const keus = (id, dag) => { const l = D.GROET[id]; return !l || dag < 2 ? '%' : l[(dag - 2) % l.length]; };
  // regels vóór het eerste gesprek van de dag
  D.groetregels = (id, dag, groet) => { const k = keus(id, dag); return !k ? [] : typeof k === 'string' ? [['gloop', vul(k.replace(/^%$/, '%.'), groet)]] : k.map(([w, z]) => [w, vul(z, groet)]); };
  // wat hij in een ballon zegt als er geen gesprek volgt
  D.groetballon = (id, dag, groet) => { const k = keus(id, dag); return vul(typeof k === 'string' && k.length > 1 ? k : D.GROETBALLON[dag % D.GROETBALLON.length], groet); }; }
