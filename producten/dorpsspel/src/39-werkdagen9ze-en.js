// DAG 31, HET OOGSTFEEST, 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-30.md, versie 3, deel 6 tot 11, en nachten-11-17-brug.md. Laden NA engels/dag-30-en.js. Nog niet gezien door Thijs. HIER EINDIGT HET EERSTE DEEL.
//
// Drie eindes: a (bij hem: "Moss."), b (bij jezelf), c (bij een ander, of bij niemand). Voor je loslaat staat in Gloops ballon wat hij gaat zeggen.
// Niemand schreeuwt en niemand legt uit wat hij voelt. Niemand zegt hardop hoe de stemmen verdeeld worden, en er staat geen teller in beeld.
// Na het opstaan van Ted: niemand let erop. Niet op wijzen, de winter begint daar.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, joop: JO, moss: MO } = D.NAMEN_EN;

D.GESPREK.vrij31 = {
  // ---- DE MIDDAG. Iedereen één zin
  hoi: { truus: 'I put on the good headscarf. It\'s the same one, but ironed.', bol: 'I baked for sixty. There are twenty of us, actually.', kaat: 'Twenty-two chairs. I counted twice. I\'m leaving it.', mina: 'I get to stay up until it\'s over.', prul: 'Four pages. I have read them to the wall. It did not object.', sjaan: 'Did you eat yet, hon?', teun: 'I\'m awake. I\'m saving it for tonight...', riek: 'Is that the banner flapping, dear? What does it say now?', joop: 'Left the rod home.', fenna: 'I tied up the ferry. Over and back can wait one night.', wim: 'Nobody\'s sick today. Since when does that happen?', ada: 'If you need a word tonight, I\'m sitting right...', dot: 'One extra chair. It\'s allowed. Is it allowed? It\'s allowed.', hank: 'I know what to do tonight. Dot told me twice.', nell: 'I put your chair next to the sunflowers. They\'re good listeners.', otis: 'I taught that box a trick.', ivo: 'I combed my hair. I mean, the wind did.', lou: 'I\'m leaving tomorrow. So tonight, I\'m playing everything.', cora: 'The goat\'s at home. She voted.', vera: 'Dry until midnight. After that, don\'t blame me.' },
  // en één erbij, als je diegene ooit hielp
  hielp: { truus: 'Those steps are still good.', bol: 'The hatch is open tonight, too. For anybody.', kaat: 'All my chickens are in. You can check.', mina: 'You still owe me a hiding game.', prul: 'Your chair is on the list. I wrote it down myself.', sjaan: 'I left yours a little less salty.', teun: 'The mill\'s turning. You can hear it, if you\'re quiet...', riek: 'My gate still squeaks, dear. I told them not to oil it.', joop: 'Rope\'s still holding.', fenna: 'I said good morning to the rocks for you.', wim: 'You look all right. That\'s a diagnosis.', ada: 'They drew you again. You\'ve got two mouths now, and...', dot: 'I put your cheese aside. The good kind.', hank: 'Twelve crates. I counted them right this time.', nell: 'They still leave a gap for you.', otis: 'That leg you held? Watch it tonight.', ivo: 'I told everybody I helped you. I mean, you helped me.', lou: 'The last note tonight is yours. I wrote it down.', cora: 'I owe you three cheeses! I stopped losing on purpose!', vera: 'You\'re in my book four times. Mostly under "damp".' },
  stoel: [['sjaan', 'Sit down, hon. It\'s starting.']]
};

D.GESPREK.feest_EN = {
  // ---- PIFFLE OP DE KIST. Vier blaadjes, hij vouwt ze op
  kist: [['prul', 'We were going to vote on whether Gloop has to go.'], ['prul', 'That first morning, I found something. I put it in a drawer.']],
  kistput: [['prul', 'I bought half a loaf here yesterday. As a stranger.']], // alleen als zijn hoed op de put lag
  lap: [['kaat', 'So it was a person.'], ['bol', 'Actually...']], // roze, met een mouw. Bun gaat weer zitten
  // Vera leest jouw regel van dag 7 voor
  vera: { klopt: [['vera', 'Candle lit before eleven. Burned all the way down. He didn\'t move.']], kloptniet: [['vera', 'He got the time wrong. People who lie get it right.']], geen: [['vera', 'Nobody told me where he was. I should have asked.']] },

  // ---- JE BUIK LEEGMAKEN. Zet het voor iemand neer
  ding: {
    jam: [['bol', 'Forty. I didn\'t know anything. No. I thought it was strange, and I kept quiet.']],
    bestel: [['truus', 'The hoops were mine. He wrote barrel. It wasn\'t a barrel.']],
    mandje: [['kaat', `Twenty baskets. Cash. Go on, write that down, ${PR}.`]],
    garen: [['riek', 'Sixteen heads. With sleeves. I thought I was seeing it wrong.']], garenwaar: [['riek', 'Sixteen heads. Gloop is nine.']] }, // garenwaar: je vertelde haar toen de waarheid
  niet: { anders: ['That\'s not mine.', 'No. Not mine.', 'That isn\'t mine, Gloop.'], joop: 'Not mine.', prul: 'That is not mine.', mina: 'I wish.' },
  // je hebt niets meer, of je mist er een: diegene staat zelf op
  zelf: { bol: [['bol', 'There were jars. Forty. I may as well say it, actually.']], truus: [['truus', 'I made something. Out of iron.']], kaat: [['kaat', 'I sold twenty baskets. I never asked what for.']], riek: [['riek', 'Is it my turn, dear? I sewed it.']] },
  joop: [['joop', 'Boat\'s out, nights. For years.'], ['joop', 'It squeaks.'], ['joop', 'I said, "Calm water."']],
  ook: [['joop', 'You too?'], ['kaat', 'I thought I was the only one.'], ['truus', 'Me too.']],
  teun: [['teun', 'And I was on watch. I...'], ['prul', 'Rang the bell, yes. Nobody could hear it in that wind.']], // Ted gaat weer zitten, met zijn mond nog open
  nogiets: [['ada', 'Is there anything else in there, Gloop?', [['No.', 1, 'Good.'], ['There\'s a note. I\'m keeping that one.', 1, 'Yes. I would, too.']]]],

  // ---- "THEN WHO ORDERED IT?" Je laatste steentje
  terugblik: [['vera', 'I wrote it down as we went. One suit. Forty jars. Six hoops. Twenty baskets.'], ['vera', 'One customer.']],
  vraag: [['kaat', 'That leaves one. Who ordered it?']],
  ballon: { hem: `${MO}.`, zelf: 'I have to say something first.', niemand: 'None of them.', ander: { sjaan: `${SJ}.`, kaat: `${KA}.`, truus: `${TR}.`, bol: `${BO}.`, joop: `${JO}.`, prul: `${PR}.` } },

  // ---- A. Bij hem. Niemand schreeuwt
  a: [['gloop', `${MO}.`], ['bol', 'Didn\'t he move to the city?'], ['moss', 'No.']],
  a2: [['moss', `The jam was good, ${BO}.`]],
  a3: [['gloop', 'That\'s the hat. It\'s still flat.'], ['moss', 'Keep it. You had it already anyway.'], ['moss', 'You don\'t have to vote on me. I know the way.']], akomt: [['mina', 'Is he coming back?']], // hij legt de platte hoed bij je neer, en loopt de brug over, verder dan zijn hut
  aweer: [['sjaan', 'Does anybody want more?'], ['vera', 'It\'ll stay dry.'], ['dot', 'That\'s nice. That it\'ll stay dry.']],

  // ---- B. Bij jezelf
  b: [['gloop', 'I have to say something first.'], ['gloop', 'Five years ago, I ate a hat. Most of you were there.', [['You laughed.', 1, ''], ['I laughed, too.', 1, '']]], ['truus', 'I banged on the table.'], ['wim', 'I remember. I had to sit down.'], ['gloop', 'The next day, he was gone. I didn\'t go looking.'], ['gloop', 'Neither did you.']],
  // de knoppen zijn weg. Hij kan ook weggaan. Hij komt
  b2: [['moss', 'It was my suit.'], ['moss', 'The wind wasn\'t mine. The rest was.']], // dan zet hij de platte, natte hoed op. Niemand lacht

  // ---- C. Bij een ander. Niet boos. Moe
  c: { sjaan: [['sjaan', 'Me?'], ['sjaan', '...After all that soup?']], kaat: [['kaat', 'Okay. Then put me down.']], truus: [['truus', 'No. But I see why.']], bol: [['bol', 'I thought you might. I would have, actually.']], joop: [['joop', 'Not me. Should\'ve talked more.']], prul: [['prul', 'I understand. I would have picked me, too.']], niemand: [['gloop', 'None of them.']] },
  c2: [['moss', 'Leave them alone. It was mine.']],
  c3: [['moss', 'He ate my hat. Five years ago. Everybody laughed.'], ['moss', 'I\'m not saying that\'s worse.'], ['moss', 'It was my suit. The wind wasn\'t mine. The rest was.']],
  stil: [['mina', 'Is he going to say something?'], ['kaat', 'Shh.']], // je zegt niets. Er loopt geen klok

  // ---- STEMMEN MET JE VOETEN (b en c). Eerst veegt Kate 9 : 9 weg, met haar mouw
  veeg: [['kaat', 'That\'s done.']],
  beslis: [['otis', 'The mayor decides.'], ['prul', 'For seven years, I did not decide anything. I was good at it.'], ['prul', `Whoever wants ${MO} to stay, go stand next to him.`]],
  // wat iemand zegt als hij opstaat. De helft zegt niets. Sal is altijd de eerste, met de pan
  loop: { sjaan: 'You left this. Clean.', truus: '', riek: 'Which way is he? Never mind. I smell camphor.', fenna: 'Over.', bol: 'I still have your coins, actually.', joop: '', kaat: 'One more.', teun: 'I\'m on watch. I can do that from over there...', wim: 'Let me see that ankle.', ada: '', prul: '', dot: '', hank: '', otis: 'Good move.', nell: '', cora: 'I\'m not betting on this one.', lou: '', vera: '' },
  loopivo: [['ivo', 'Just to see. I mean, yes.']], minastaat: [['mina', 'I was here first.']],
  haal: { gewoon: [['gloop', 'Are you coming?']], dictee: [['gloop', 'Are you coming?'], ['bij', 'Now you come and get me.']], beschuldigd: '' }, // 'bij' is wie je haalt. beschuldigd: die schudt zijn hoofd, en je loopje is niet op
  // tien of meer
  ja: [['moss', 'Go on. You can laugh.']], // één tel. Tilda slaat op tafel, dan Bun, dan iedereen, en als laatste Moss
  // minder dan tien. Niemand is gemeen
  nee: [['wim', 'It\'s late.'], ['kaat', 'Yes. It\'s late.'], ['moss', 'I don\'t live far.']] // hij gaat bij de brug zitten, aan deze kant, met zijn hoed op
};
D.DOEL.vrij31_EN = { rond: ['The harvest festival', 'Sit down in your chair when you\'re ready.'], buik: ['Empty your belly', 'Put things down in front of whoever they belong to.'], wie: ['Who ordered it?', 'Put down your last stone.'], loop: ['You can walk, too. Once.', 'Go stand next to somebody.'], kijk: ['', ''] };
}
// ---- toegevoegd bij het bouwen (30 december), nog niet nagelezen door de schrijver
Object.assign(D.GESPREK.vrij31, { te_vroeg: 'Not now. Everybody\'s out in the square.', eerst: 'I\'m not waiting on a bench tonight. I\'ve got a chair.', begin: [['gloop', 'My chair\'s right there. After this, there\'s no going back to walking around.', [['Sit down.', 1, ''], ['Not yet.', 1, '']]]] });
Object.assign(D.GESPREK.feest_EN, { zeker: [['gloop', 'Is that everything I\'ve got?', [['No. There\'s more.', 1, ''], ['Yes. That\'s all.', 1, '']]]], veegna: [['kaat', 'Gloop stays. We\'re done voting on Gloop.']], blijft: [['prul', 'Then he stays. I have decided. I saw all of you decide, and I decided that.']], op: [['gloop', 'That\'s everything I\'ve got.']], ziet: 'He came.', niethem: 'No. Not them.', wacht: '...', stoel: [['dot', 'So that\'s who it\'s for.']] });
D.GESPREK.feest_EN.ruikt = { jam: 'It smells like the bakery.', bestel: 'It says "forge" at the top.', mandje: 'There\'s a chicken feather in it.', garen: 'Somebody sews with this.' };
D.KNOP31 = { legbij: 'put it down for *', steenbij: 'put the stone down for *', loopbij: 'ask * to come along', stoel: 'sit in my chair', leg: 'put it down here', klaar: 'that\'s all I have', steen: 'put the stone down', zeg: 'say it', loop: 'ask them to come along', moss: `go stand next to ${D.NAMEN_EN.moss}`, kijk: 'look over there' };
D.DING31_EN = { jam: 'the jam jar', bestel: 'the order slip', mandje: 'the pink basket', garen: 'the pink yarn' };
Object.assign(D.DOEL.vrij31_EN, { buik: ['Empty your belly', 'Whose is this? Put it down in front of them.'], stenen: ['Every night, one stone.', 'Thirty-one nights.'], wissel: 'A and D: walk. E: put it down. W and S: something else.', wie: ['Who ordered it?', 'Put your last stone down in front of somebody.'], zeg: ['Is that what I want to say?', 'E: say it. Walk away: take the stone back.'], moss: ['Everybody\'s standing', `Go stand next to ${D.NAMEN_EN.moss}.`] });
D.BOEK.vrij31 = { vraag: { stem: 'Tonight they decide.' } };
D.SLOT31 = ['That was day 31.', 'The harvest is in.', 'End of part one.'];
