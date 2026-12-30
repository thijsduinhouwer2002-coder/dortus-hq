// DAG 24, VRIJ: "Who lives over there?", 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-24.md, deel 1 tot 4, versie 2, en N12.md. Laden NA engels/dag-23-en.js. Nog niet gezien door Thijs. Alles hangt aan "nacht 11 gespeeld".
//
// SAL ZEGT "HE". GLOOP ZEI DAT NIET. Dat is de aanwijzing van vandaag: zet het woord niet schuin of vet. En niemand anders zegt vandaag of morgen "he" (of him, his) over iemand aan de overkant.
// Niet noemen: hoe lang Sal al kookt, voor wie, kamfer, en dat de jam de kleur heeft van het mandje van dag 13. Bij de achtste kaars geen vraag en geen melding.
{
const { truus: TR, bol: BO, kaat: KA, prul: PR, sjaan: SJ, joop: JO, fenna: FE, ada: AD } = D.NAMEN_EN;

D.GESPREK.vrij24 = {
  // ---- DE OCHTEND: je hebt zijn muts nog op, hij heeft een melksnor
  pot: [['bol', 'Was somebody there?', [['Twenty jars. For the festival.', 1, 'Again. Well. Now I know what for, at least.', 'twintig'], ['Nobody.', 1, 'There are twenty coins on my windowsill. That\'s a lot, for nobody.', 'niemand']]]],
  pottwintig: [['bol', 'And it\'s already paid for. That\'s the awful part.']], // hij gaat zitten
  potgeef: [['bol', 'They wanted forty, that first time. I always make one extra, in case I drop one.'], ['bol', 'I didn\'t drop one. It was behind the flour. Will you take it? I sleep next to it, and it looks at me.']],
  potruik: [['gloop', 'Raspberries.'], ['bol', 'Jam. It\'s just jam, actually.']],

  // ---- "WHO LIVES OVER THERE?" Iedereen geeft antwoord, niemand zegt iets
  wie: {
    prul: [['gloop', 'Who lives across the river?'], ['prul', 'Nobody. We have established that.'], ['gloop', 'How?'], ['prul', 'By not going to look.']],
    kaat: [['gloop', 'Who lives across the river?'], ['kaat', 'People who live somewhere eat. Nobody from over there buys from me. Zero.']],
    fenna: [['gloop', 'Who lives across the river?'], ['fenna', 'I take people over and back. That would be an over with no back.']],
    fennapont: [['gloop', 'I\'ve been over there. There was a tree.'], ['fenna', 'There\'s always a tree.']], // alleen als je op dag 15 met de pont mee was
    joop: [['gloop', 'Who lives across the river?'], ['joop', 'Calm water.']],
    ada: [['gloop', 'Miss Ada, who lives...'], ['ada', '...in the big blue house? That\'s a spelling exercise.'], ['gloop', '...across the river.'], ['ada', 'Oh. That one I haven\'t graded yet.']] },
  // ze veegt een tafel die al schoon is. Na haar eerste zin veegt ze door, dan staat de doek stil
  sjaan: [['gloop', 'Somebody lives across the river.'], ['sjaan', 'Oh yeah? Did he look warm enough?'], ['sjaan', 'Or she. Could be, right?']],

  // ---- TILDA BIJ DE BRUG, met plank vier van de negen
  brug: [['truus', 'There\'s a lamp on the other side. So there\'s a path. So there should be a bridge.'], ['gloop', 'Can I help?'], ['truus', 'Tomorrow. Today, I just want to make something straight.']],
  brugrecht: [['truus', 'That one was straight. I\'m checking.']], // nacht 11 nog open

  // ---- DE AVOND: ACHT KAARSEN. Sal vraagt het elke avond opnieuw, tot het gebeurd is
  kaars: [['sjaan', 'Got nothing to do, hon?'], ['gloop', 'I was sitting.'], ['sjaan', 'Can you do that out back? Otherwise the whole inn smells like wax for three days.']],
  dompel: [['sjaan', 'In, count to two, and out again. And let them drip. Got it?'], ['gloop', 'Aren\'t you going to sit down?'], ['sjaan', 'Who sits down when there\'s wax on the fire?']],
  dompelfout: { lang: [['sjaan', 'Did you fall asleep in there? The last coat melted right off.']], plak: [['sjaan', 'Now it\'s one candle with two wicks. Who\'s that for?']], lepel: [['sjaan', 'Is that my spoon?'], ['gloop', 'It\'s a candle now.']], staart: [['sjaan', 'No, Bobble. How would we ever light you?']] },
  blauw: [['sjaan', 'And the bottoms in the blue. Blue\'s mine. You knew that, right?']],
  // dit gebeurt altijd: een druppel van jou op de achterste, midden op de blauwe streep. Groot in beeld
  stipje: [['gloop', 'There\'s a bit of me in that one now.'], ['sjaan', 'Does it hurt?'], ['gloop', 'No.'], ['sjaan', 'Then shall we leave it?']],
  acht: [['gloop', 'Seven hooks. Eight candles.'], ['sjaan', 'One always breaks. Ever heard of a week where nothing breaks?']],
  slapenniet: [['gloop', 'There was a light over there. I should ask somebody.']]
};
D.DOEL.vrij24_EN = { pot: [`Talk to ${BO}`, 'He\'s standing right next to you.'], wie: ['Ask who lives over there', 'Everybody has an answer.'], brug: ['Take a look at the bridge', `${TR}'s putting down planks.`], stoel: ['Sit down in your chair', 'By the door of the inn.'], kaars: ['Dip the candles', 'S: down. W: up. Three coats.'] };
D.BOEK.vrij24 = {
  vraag: { overkant: 'Who lives over there?' },
  weet: { overkant: { zelf: 'I said, "Somebody lives across the river."', prul: `${PR}: "By not going to look."`, kaat: `${KA}: "Nobody from over there buys from me. Zero."`, fenna: `${FE}: "That would be an over with no back."`, fennapont: `${FE}: "There's always a tree."`, joop: `${JO}: "Calm water."`, ada: `${AD}: "That one I haven't graded yet."`, sjaan: `${SJ}: "Oh yeah? Did he look warm enough?"` } }
};
// Toon alleen antwoorden die je echt gehoord hebt. De speler kiest er één. Vraag je Sal vandaag niets, dan zegt ze het 's avonds bij de kaarsen, en komt dit morgenochtend
Object.assign(D.RAAR, {
  warm: { dag: 24, kies: 1, a: 'I said, "Somebody lives across the river."', vraag: 'Who knows something I didn\'t say?',
    b: { sjaan: `${SJ}: "Oh yeah? Did he look warm enough?"`, prul: `${PR}: "By not going to look."`, kaat: `${KA}: "Nobody from over there buys from me. Zero."`, fenna: `${FE}: "That would be an over with no back."`, fennapont: `${FE}: "There's always a tree."`, joop: `${JO}: "Calm water."`, ada: `${AD}: "That one I haven't graded yet."` },
    goed: [['gloop', 'That\'s odd. I never said "he".']],
    fout: { prul: `${PR}'s just wrong. That isn't odd.`, kaat: `${KA} only counts customers.`, fenna: 'She talks like that about everything.', fennapont: 'There was a tree. I saw it.', joop: 'He says that about every kind of water.', ada: 'She doesn\'t know. That\'s different.' } }
});
}
// ---- toegevoegd bij het bouwen (30 december), nog niet nagelezen door de schrijver
Object.assign(D.GESPREK.vrij24, { te_vroeg: D.GESPREK.vrij19.te_vroeg, eerst: `${D.NAMEN_EN.bol}'s standing right outside my door. I should talk to him first.`, ver: 'Just trees, from here. I should ask a few more people.', stil: 'Trees. And a bit of path, I think.', dun: 'That was too quick. Nothing stuck.', een: 'One.', twee: 'Two.', druip: 'Let them drip, hon.', nat: 'They were still dripping.', muts: [['gloop', 'Here\'s your hat back.'], ['bol', 'Oh, good. My head was cold, actually.']], kaarsnog: 'There\'s wax on the fire at the inn. I could still go and sit down.',
  // wie de schrijver geen antwoord gaf. Niemand zegt "he" of "him" over iemand aan de overkant
  over: {
    truus: [['truus', 'I build bridges. Who walks on them is their business.']], bol: [['bol', 'Somebody with a lot of jam, actually.']], mina: [['mina', 'A witch. Or a really big duck.']], teun: [['teun', 'I always thought that was just more of...'], ['gloop', 'Of what?'], ['teun', 'Of this.']], riek: [['riek', 'You\'re asking the wrong one, dear. I\'ve never seen this side, either.']],
    wim: [['wim', 'Nobody\'s ever come in from over there. So either it\'s empty, or it\'s very healthy.']], hank: [['hank', 'Who drives across the river?'], ['gloop', 'Lives.'], ['hank', 'Then they\'d better have a boat.']], dot: [['dot', 'Do they need chalk?']], cora: [['cora', 'I\'ll give you three to one on nobody.']], nell: [['nell', 'Nettles. They\'re doing very well.']], lou: [['lou', 'In another village there\'d be a song about it. Here they start talking about soup.']], ivo: [['ivo', 'I can throw a stone over there. I mean, halfway.']], otis: [['otis', 'I can only see as far as the board.']], vera: [['vera', 'Fog lives there. It gets up before I do.']] } });
D.KNOP24 = { slik: 'swallow the jar', ruik: 'smell it', kijk: 'look across', stoel: 'sit in your chair', lepel: 'dip her spoon, too', neer: 'lower them', op: 'lift them' };
D.DOEL.vrij24_EN.slik = ['Take the jar', 'E.']; D.DOEL.vrij24_EN.blauw = ['Now the bottoms', 'S: down. W: up. Just a dip.']; D.DOEL.vrij24_EN.druipt = ['Let them drip', 'Not yet.'];
D.BOEK.vrij24.weet.overkant.hij = 'I never said "he".';
D.SLOT24 = ['That was day 24.', 'Seven candles on seven hooks. And one more.']; D.SLOT24_NIET = ['That was day 24.', `${D.NAMEN_EN.sjaan} still has wax on the fire.`]; D.SLOT24_OPEN = ['That was day 24.', 'Tilda checked every plank. Twice.'];
