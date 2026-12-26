// DAG 19, VRIJ: "Not even quietly", 26 december. Rustdag, geen klein raadsel. Inhoud: inhoud/bouwklaar/VRIJE-DAG-18.md, deel 7 tot 10, en N9.md dag 18. Laden NA engels/dag-18-en.js. Nog niet gezien door Thijs.
// ALLES BIJ DE VLIEGER FLUISTERT, ook in beeld kleiner. Nacht 9 nog open? Dan geen bord op de deur, de klas vliegert gewoon hardop, en Wim zit nog in zijn stoel.
// Kast open? Na 'wimopen' zegt Wim nooit meer iets tegen Gloop. Hij kijkt op en werkt door.
// Eén beeld zonder tekst: Piffle in het hoge gras, rechts voetstappen, links een streep. Ook het boekje zegt niets.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, teun: TE, wim: WI, fenna: FE, gerrit: GE } = D.NAMEN_EN;

D.GESPREK.vrij19 = {
  // ---- DE OCHTEND
  stoep: { riek: [['gloop', 'Socks.'], ['gloop', '"From Grandma. The left one is longer."']], teun: [['gloop', 'Half a loaf. And a note that isn\'t finished.']], fenna: [['gloop', 'Coffee. "For later."']], niets: [['gloop', 'I\'m the doorstop.']] },
  // twee ochtenden na nacht 8, welke dag dat ook is. Daarna gaan touw, ketting, otterbord of bel eraf
  bewijs: [['kaat', 'Two bits of evidence. Where\'s the third?'], ['prul', 'There was... it was dark.'], ['kaat', 'That\'s not evidence. That\'s Tuesday.'], ['kaat', 'Take it down.']],
  bewijsbel: [['kaat', 'Has it rung?'], ['prul', 'Not that we heard.'], ['kaat', 'No? Then take it down.']],
  natouw: [['bol', 'I\'m allowed to untie the rope. I left it on last night, actually. Just to be safe.']],
  naketting: [['joop', 'Chain\'s off.'], ['gloop', 'Are you going out on the river?'], ['joop', 'Tomorrow. Sitting nicely now.']],
  naotter: [['mina', 'The sign\'s coming down. I\'m keeping the marbles.']],

  // ---- HET SLEUTELTJE. Mag je overslaan. Terugleggen is genoeg
  sleutel: [['gloop', 'A little key. It was in his hat.']],
  sleutelterug: [['gloop', 'There. Back in the lining.']],
  wimsleutel: [['wim', 'Hold still. You\'ve got something of mine stuck to you.'], ['wim', 'Thank you. For not asking.']], // je deed niets, hij plukt het er 's middags af

  // ---- WIE JE VANNACHT HIELP
  teungoed: [['teun', 'The cat\'s eating again. First hers, then mine.'], ['teun', `${TR} says my stovepipe's bent. All that time, I thought it was me...`], ['gloop', 'Is she going to fix it?'], ['teun', 'Yeah. And I have to pay for it, she said. She looked so happy about that, I...'], ['gloop', 'You what?'], ['teun', 'I\'m getting a new lock, too.']],
  teunfout: [['teun', 'The cat wouldn\'t stop screaming. Until I was outside. Then she took my spot...'], ['gloop', 'Did you sleep in the cart?'], ['teun', `Yeah. ${TR}'s working on my stovepipe now. I can't go in until she's done.`], ['gloop', 'What about the flour?'], ['teun', `Tomorrow. Will you tell ${BO}? Then I'll just have a quick look at...`]],
  fennagoed: [['fenna', 'I slept on my side. And then on the other one. Just because I could.'], ['gloop', 'Did the bed stay put?'], ['fenna', 'Like a dock. The doctor held my head like it was an egg.'], ['gloop', 'Was that nice?'], ['fenna', 'Yes. Now get in or stand back, people want to get across.']],
  fennafout: [['fenna', 'Good morning! When I went to bed, the ferry was still tied up.'], ['gloop', 'Should I pull you back?'], ['fenna', 'Please. There are three people waving over there, and I don\'t think they\'re saying hello.']],
  kaat: {
    goed: [['kaat', 'My mother drank four glasses. Four. And she won\'t tell me why.'], ['gloop', 'The posts to the outhouse fell over.'], ['kaat', 'I know. They\'re on my list. Number twelve.'], ['kaat', 'She walks out there in the dark.'], ['kaat', 'Here, rope. You do it with her. She won\'t want to hear it from me.']],
    slapen: [['kaat', 'My mother has a bruise. From the doorpost, she says.'], ['gloop', 'What do you think?'], ['kaat', 'I think she was outside. There\'s mud on her slippers, and the posts are down.'], ['kaat', 'They\'re on my list. Number twelve. Here, rope. Will you help her?']],
    drinken: [['kaat', 'My mother\'s drinking again, she says. And all of a sudden, that fern under her window looks wonderful.'], ['gloop', 'Do you water it?'], ['kaat', 'No. I don\'t.'], ['kaat', 'The posts are down out back. Number twelve on my list. Here, rope. Will you ask her about it?']] },
  touw18: {
    lijf: [['riek', 'Give me that end. I\'ve been tying knots for fifty years without looking.'], ['riek', 'Nice and tight. A good bit colder than last night\'s.', [['That was rope.', 1, 'Of course it was, dear.'], ['(Say nothing.)', 1, 'No, no. I\'m not saying anything, either.']]]],
    touw: [['riek', 'The doctor put this up last night. Is it straight?'], ['gloop', 'Almost.'], ['riek', 'Then he did it himself. Leave it, dear. Now I know where it bends.']],
    fout: [['riek', 'There. At least now I can get out there. That doctor could have asked.'], ['gloop', 'He should have.'], ['riek', 'He was tired, I think. He kept walking into things, the dear.']] },
  touwtekst: { eerst: 'The posts first, dear.', paal: ['That one\'s up.', 'That one, too.'], scheef: 'thump', vast: 'hold: straighten the post', lees: 'read', kijk: 'look', dicht: 'close', trek: `pull ${FE} back`, praatm: `talk to ${MI}`, naamteun: TE },

  // ---- VLIEGEREN
  vlieger: [['gloop', 'Why are you all talking so...'], ['ada', '...quietly? The doctor\'s asleep. If you scream, you go...'], ['mina', '...home. We know.'], ['gloop', `Is that ${PR}'s notice?`], ['mina', 'I wanted to trade for it, but he wasn\'t home. You get the string.'], ['gloop', 'Why me?'], ['mina', 'You can\'t let go.']],
  wakker: [['wim', 'Since when is it afternoon?'], ['ada', 'Since twelve. We let you...'], ['wim', '...lie there. Yes. I dreamed I had a patient who just answered the question.'], ['ada', 'What was wrong with him?'], ['wim', 'I don\'t remember. He stayed for a while.']],
  boek: {
    goed: [['wim', 'Three visits, and the page is still wet. This is better than mine. I don\'t like that.']],
    poeder: [['wim', 'Three visits. And it says powder here. Who does that? Where\'s my bag?']],
    water: [['wim', 'Three visits. "Drink more," it says. The neighbor could have told her that. Where\'s my bag?']] },
  wimdicht: [['wim', 'Here. This isn\'t mine.'], ['wim', 'And the cabinet\'s locked. I checked anyway.'], ['gloop', 'You said five minutes.'], ['wim', 'Yes. You\'re much too late.'], ['wim', 'Move over. How does this work?']],
  wimopen: [['wim', 'Somebody left wet fingerprints on my cards.', [['Is that bad?', 1, 'Ask the people who are on them.'], ['That was me.', 1, 'I can see that.'], ['(Say nothing.)', 1, '']]], ['wim', `${MI}, will you take that string?`]], // het laatste wat hij ooit in jouw buurt zegt
  truushand: [['gloop', `How much longer will your hand hold up, ${TR}?`], ['truus', 'Who\'s asking?']], // alleen als la Hands open was

  // ---- DE AVOND: de tafel van Tilda staat ineens tegen het open raam
  raam: [['sjaan', `Isn't it drafty over there, ${TR}?`], ['truus', 'Yeah.'], ['sjaan', 'And what do you need two spoons for?'], ['truus', 'I drop one sometimes.'], ['gloop', 'Good evening, everybody.'], ['bol', 'Hi, Gloop. There\'s leek in it, actually.']], // na de groet van Gloop vier tellen stil
  slapen: [['gloop', `What did ${WI} forget to look into?`]]
};
D.DOEL.vrij19_EN = {
  kaat: [`Go see ${KA}`, 'She\'s outside her mother\'s house, by the fields.'], riek: [`Talk to ${D.NAMEN_EN.riek}`, 'The posts are up. Now for the knots.'], teun: [`See how ${TE}'s doing`, 'He\'s sitting outside in his cart, by the mill.'], wim: [`Stop by ${WI}'s`, 'Up on the hill. There\'s a sign on his door.'],
  klas: ['Go see the class', `They're in the grass on the hill, with ${MI}.`], wakker: ['See who\'s coming', `${WI}'s door is opening.`], bed: ['Go to sleep', 'Under the inn. You still smell of soup.']
};
// uit 59-vlieger.js, zelfde sleutels als TX
D.VLIEGER_EN = { kop: 'Fly the kite', start: `${MI}'s holding it. Pull it into the air.`, leer: 'Watch the grass.', op: 'The wind has you. Give it line.', ver: `Give it line, until it's over ${WI}'s roof.`, ring: 'Keep it in the ring. Grass goes flat: give it line.', zakt: 'It\'s dropping. Pull.', sst: 'Somebody\'s about to cheer.', weer: 'Pull it back into the air.', stil: 'Nobody moves.', k: { s: 'pull', w: 'give line', a: 'back', d: 'on', ' ': 'shh' }, sst2: 'shh', pf: 'phew', hap: ['h', 'ho', 'hoo'], luid: 'HOORAY!' };
D.BOEK.vrij19 = { vraag: { vergeten: `What did ${WI} forget to look into?` } };
D.OPVANG19 = [
  { id: 'kaas', wie: ['dot', 'cora'], g: [['dot', 'How long does this cheese keep?'], ['cora', 'A year, easily.'], ['dot', 'Oh. I don\'t like it very much.'], ['cora', 'Then it\'ll keep even longer.']] }
];
}

// ---- losse regels van de bouwer: knoppen, het bord, het boekje, en wat er op het scherm van de vlieger staat
{
const { truus: TR, kaat: KA, prul: PR, teun: TE, wim: WI, fenna: FE, mina: MI, riek: RI, vera: VE } = D.NAMEN_EN, V = D.GESPREK.vrij19, DO = D.DOEL.vrij19_EN, B = D.BOEK.vrij19, zin = q => `${q[0]}. ${q[1]}`;
Object.assign(V, { te_vroeg: ['It\'s still light out. I could wait on the bench.'], eerst: 'The class is waiting for me, up on the hill.' });
D.KNOP19 = { vel: 'read the sign', sleutel: 'put the key back, quietly', stoep: 'look', vlieger: 'fly the kite', trek: V.touwtekst.trek, raam: 'climb up' };
Object.assign(DO, {
  bewijs: [`Talk to ${KA}`, `She's on the path up here, with ${PR}.`], sleutel: ['Put the little key back', `${WI}'s asleep. His door's open a crack.`], touw: ['Straighten the posts', 'Hold them until they stay up.'], fenna: [`Help ${FE}`, 'The ferry\'s in the middle of the river.'], fennagoed: [`See how ${FE}'s doing`, 'She\'s at the ferry, down at the harbor.'],
  vrij: ['The rest of the day is yours', 'Look around, or sit on a bench until it\'s dark.'], raam: ['Look through the window of the inn', 'There\'s a table right up against it.'], bednacht: ['Go to sleep', 'Your bed\'s right below the inn.'], klashard: ['Go see the class', `They're up on the hill with ${MI}, and they're loud.`] });
B.regel = Object.fromEntries(Object.keys(DO).map(k => [k, zin(DO[k])])); B.hulp = { vera: `${VE} is staring at her weather vane. Up on the hill.` };
B.weet = { vergeten: { naalden: D.BOEK.n9_EN.naalden } };
D.SLOT19 = [`${TR}'s table is right up against the window now, with two spoons on it.`, 'The class got the whole kite to stay up for twenty seconds, and nobody screamed.', 'That\'s the end of day 19. There\'s no day 20 yet.'];
D.SLOT19_NIET = [`${WI}'s still in his chair, with one eye open.`, `There are four names on his board now.`, D.SLOT19[2]];
D.RAAR_BEELD = 'What did I see that goes with this?  A and D: choose.  E: this one.';
Object.assign(D.TALEN.en.zinnen, { 'vel lezen': D.KNOP19.vel });
void TE; void RI;
}
