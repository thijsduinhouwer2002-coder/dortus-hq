// Bron: gesprekken/engels/dag-11-en.js. Dag 11, vrij: "Everybody in the field"
if (D.RAAR) {
// DAG 11, VRIJ: "Everybody in the field", 27 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-11.md, versie 2, en N5.md dag 10. Laden NA engels/dag-10-en.js. Nog niet gezien door Thijs.
// Een rustige dag. Bun zegt in dit bestand nergens "really". Joe en Fenna zeggen niets over water of boten.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, riek: RI, otis: OT, ivo: IV, hank: HA, dot: DO, vera: VE } = D.NAMEN_EN;

D.GESPREK.vrij11 = {
  // ---- DE OCHTEND: Kate slaat met een lepel op een melkemmer en houdt niet op
  emmer: [['gloop', `${KA} is banging on a bucket. Everybody's carrying a basket.`]],
  emmerkaat: [['kaat', 'There\'s frost coming tonight. Everything has to be in by dark. Everything!']],
  // Eén van de twintig loopt naast je: wie je tot nu toe het meest hielp. Eén ballon, onderweg
  naast: {
    truus: 'You\'re slow. I\'ll walk slower.', bol: 'Is it okay if I walk here? I brought rolls.', kaat: 'Stay next to me. That way I can count you, too.', mina: 'I\'ll walk with you, and you carry my basket. Deal?', prul: 'We happen to be going the same way.', sjaan: 'Did you eat, hon? Then why are you so quiet?',
    teun: 'If I stop walking, just give me a push...', riek: 'I know that sound. May I hold on to you, dear?', joop: 'Morning. Nice walk.', fenna: 'Usually people walk next to me and I do all the talking. So go on.', wim: 'You\'re breathing fine. Do you breathe?', ada: 'Two by two, please. That means you\'re with me.',
    dot: 'I can walk somewhere else. No? Okay. Good.', ivo: 'I\'m not walking with you. I mean, we\'re just both walking.', otis: 'You take the left side. I\'ll cover the right.', lou: 'I\'ll walk with you as far as the field. After that, I\'m leaving.', nell: 'Mind the clover, please. It just woke up.', cora: 'Race you to the gate! You can have a head start!', hank: 'Did you say something? No? Me neither.', vera: 'You\'re sunny today. With a little drizzle.'
  },
  // ---- HET HEK, nacht 5 gespeeld. {uren} is een heel stukje: zie D.UREN11, bijvoorbeeld "three hours"
  schuld: { onder: [['teun', `Tell ${KA} she owes me {uren}. There's no rush.`]], boven: [['teun', `Tell ${KA} I owe her {uren}. So I came early.`]], acht: [['teun', `Tell ${KA} we're even. I just happened to be in the neighborhood.`]] }, // acht: ogen wijd open
  sliep: [['kaat', `Tell ${TE} I was asleep.`], ['teun', 'Tell her it was a nice evening.'], ['kaat', 'I was asleep, Gloop. I counted nine chickens, and then I was asleep.', [['Did you want to go?', 1, 'I was busy. Sleeping.'], ['I know.', 1, 'Good. Nobody else believes me.'], ['He says it was a nice evening.', 1, 'I heard him. Nice with who?']]]],
  poetsen: {
    ja: [['teun', 'And tell her thank you again. For cleaning my cart.'], ['kaat', 'Cleaning what? I never had his cart.'], ['teun', 'But last night she said... oh.'], ['teun', 'Then somebody scrubbed it and never said a word.']],
    anders: [['teun', 'Ask her one more time if she had my cart. The night of the party.'], ['kaat', 'I never had his cart.'], ['teun', 'No. I was afraid of that.'], ['teun', 'Then somebody scrubbed it and never said a word.']] },
  hekgeen: [['kaat', `Tell ${TE} to stay awake. Everything has to go on his cart.`], ['teun', 'Tell her I am awake.'], ['kaat', 'Tell him I can see that. Since when?'], ['teun', 'Tell her I don\'t know, either...']], // nacht 5 niet gespeeld

  // ---- WIE WAS HIER AL?
  rij: [['kaat', 'Somebody\'s been working in my field.'], ['bol', 'Is that bad?'], ['kaat', 'I don\'t know yet.']],
  rijscheef: [['gloop', 'It starts out straight. Then it gets more and more crooked.'], ['gloop', 'Then nothing for a while. And then it\'s straight again.']],
  rijafdruk: [['gloop', 'Somebody lay down here. With a cap on.']],
  rijwakker: [['gloop', 'You\'re awake.'], ['teun', 'I know. I don\'t get it, either. Is there any more bread?']], // Ted, met aarde aan zijn knieën, aan zijn derde broodje
  rijknie: [['gloop', 'There\'s dirt on his knees. That\'s his third roll.']],
  // tegen Kate kies je een naam. Bij Ted slaapt hij na de tafel plat onder zijn kar: ze legt haar jas over hem heen en zegt niets
  rijkaat: { vraag: [['gloop', 'I think I know who did it.'], ['kaat', 'Who?']], keus: { teun: TE, ivo: IV, bol: BO }, teun: [['kaat', 'Hm.']], ivo: [['kaat', 'He\'d have told everybody by now.']], bol: [['kaat', 'He was baking. I could smell it.']] },
  rijteun: [['gloop', 'I know it was you. The first row.'], ['teun', 'Don\'t tell her. She\'ll pay me...']],
  // niets zeggen: Kate loopt zelf de scheve rij af, ziet de afdruk en veegt hem niet weg. Geen tekst

  // ---- OOGSTEN
  oogst: [['kaat', 'These two fields are yours. Before another slug gets in.'], ['gloop', 'I\'ll just slide through. They\'ll stick to me.'], ['kaat', 'To you? We still have to eat those.', [['I\'ll wash first.', 1, 'In the tub. Not in the drinking water. Okay, go.'], ['You cook them, don\'t you?', 1, 'From now on, for a very long time. Okay, go.']]]],
  veld: { ivo: 'Catch! I mean, that one was a practice throw.', ada: 'Small ones here, big ones there. Single file, please.', otis: 'That one next. No. That one. I\'m thinking three cabbages ahead.', hank: 'Thirty-one, thirty-two, thirty... What comes after Dot?', dot: 'Thirty-three. Never mind.', cora: 'Bet you a cheese I fill mine first! Don\'t look at my goats!', nell: 'Thank you. And you. Thank you. You were a lovely cabbage.', lou: 'One more row. Then I\'m leaving.' }, // ballonnen. Hank en Dot horen bij elkaar

  // ---- DE LANGE TAFEL: naast wie ga je zitten?
  tafelbol: [['bol', 'This is just like the party. Except nobody\'s mad yet.'], ['gloop', 'Was it nice, before the table broke?'], ['bol', 'Oh, yes! Actually, after eleven there was nobody at the barrel. We had to do it ourselves.'], ['bol', 'I\'m not complaining. I poured very generously. Mostly into my shoe.']],
  tafelriekotis: [['otis', 'I\'m just going to sit here.'], ['riek', 'With milk, dear.'], ['otis', 'I didn\'t ask you anything.'], ['riek', 'No. But you were about to.']],
  tafelriekotisna: [['gloop', 'I\'m sitting between them. I don\'t dare move.']], // na een lange stilte
  tafelverahank: [['vera', 'It\'s going to freeze tonight.'], ['hank', `Cheese tonight? Is ${D.NAMEN_EN.cora} paying?`], ['vera', 'Freeze. I\'ll bet you a fish.'], ['hank', 'You\'re on. Do you have a fish?'], ['vera', 'No. Do you?'], ['hank', 'No.'], ['vera', 'Then it\'s a fair bet.']],
  tafelver: 'Actually, after eleven there was nobody at the barrel! We had to do it ourselves!', // Bun, hard, door een ander gesprek heen als je niet naast hem zit
  // ALTIJD, aan het hoofd van de tafel, vóór Bun
  sjaanvoeten: [['cora', `Sit down, ${SJ}! You've been on your feet since breakfast!`], ['sjaan', 'This is nothing. You should have seen me at the party.'], ['sjaan', 'I never left that barrel all night. My feet still hurt.']],
  sjaanvat: [['gloop', `${BO} says there was nobody at the barrel after eleven. Where were you?`], ['sjaan', 'Pouring. Where else?'], ['gloop', 'My plate\'s already full.'], ['sjaan', 'Is it? So eat faster.']], // na haar eerste zin schept ze op
  mina: [['mina', 'Is that for me? Then you get something, too. From that night.'], ['mina', 'It stomped, you know. You hardly make a sound.'], ['mina', 'There. Now we\'re even.']],
  bolmuts: { // wat Kate 's nachts tegen Bun zei. Kate lacht niet
    grap: [['bol', 'An egg walks into a bakery. And the baker says, "Give me a break."'], ['kaat', 'What did the egg cost?'], ['bol', 'That\'s... that\'s not part of it.'], ['kaat', 'Then I don\'t know if he made any money.']],
    muts: [['kaat', 'Where\'s your hat?'], ['bol', 'At home. So you don\'t have to laugh at it.'], ['kaat', 'Did I laugh?'], ['bol', 'The other day. Once.'], ['kaat', 'Put it back on.']] },

  // ---- TE VER WEG. Na zin 1 kijkt ze naar jou. Na zin 2 drie tellen niets
  ver: [['kaat', `Tell ${TE}...`], ['kaat', `${TE}. Your cart's crooked.`], ['teun', 'I know.'], ['kaat', 'Good.']],
  vergeen: [['kaat', `Tell ${TE}...`], ['kaat', 'Never mind. I\'ve got it.']], // nacht 5 nog niet gespeeld: ze duwt de kar zelf recht. ver komt dan de dag na nacht 5, bij het hek
  verdrie: [['kaat', 'Three.'], ['teun', 'Count them, if you like.']], // ze telt ze niet na
  vertwee: [['kaat', 'Two.'], ['teun', 'Yeah. Two...']], // ze kijkt ernaar, en zegt niets meer
  d12zak: [['gloop', 'There\'s a third sack next to them now.']], // de ochtend erna, alleen na vertwee

  // ---- DE AVOND: de kaarttafel staat tegen het open raam
  raam: [['sjaan', 'Is it drafty in here, or is it me?'], ['bol', 'You just pushed the table right up to an open window.'], ['sjaan', 'Did I? And who\'s sitting there?'], ['prul', 'The rules do not say that you have to sit inside. We checked this afternoon.'], ['sjaan', 'Here, two cards. Are you in, hon?', [['Yes, please.', 1, 'Can you even lie?'], ['I don\'t have any beans.', 1, `How about marbles? ${MI} will lend you five. But she wants six back, okay?`]]], ['gloop', `Is ${KA} coming, too?`], ['teun', 'She said maybe. She said it to me...']], // laatste twee regels alleen als nacht 5 gespeeld is
  bolnaarhuis: [['bol', 'Well. I\'d better go. I still have to eat.', [['Enjoy your dinner.', 1, 'Thanks. There\'s half a sandwich waiting for me.'], ['You\'re allowed to sit down for it.', 1, '', 'zitten'], [`See you tomorrow, ${BO}.`, 1, 'See you tomorrow. Do you want this last cookie? It\'s a little broken.']]]], // alleen als je hoorde dat hij staand eet
  slapen: [['gloop', 'Who walked next to me this morning?']],
  d12stoel: [['bol', 'I sat down for dinner last night.'], ['gloop', 'How was it?'], ['bol', 'It was gone so fast. So I stayed there for a while. Looked outside. A cat came by.']] // na 'zitten', er staat een stoel achter zijn raam
};
D.UREN11 = ['', 'one hour', 'two hours', 'three hours', 'four hours', 'five hours', 'six hours', 'seven hours', 'eight hours'];
D.LOS.vrij11_EN = {
  au: 'Ow. On behalf of the cabbage.', geit: 'Behind you, Gloop. The goat\'s eating, too.', pijl: 'That arrow has been there for years. Since just now.', geteld: 'That\'s all of them. Except the ones the slugs got.',
  samen: [['kaat', 'You\'re awake.'], ['teun', 'Looks like it...'], ['kaat', 'It\'s cold.'], ['teun', 'Has been...'], ['kaat', 'Hold this open.'], ['teun', 'It\'s open...']],
  knikkers: 'Gloop always drips. That is not fair.'
};
D.BOEK.vrij11 = {
  vraag: { rij: 'Who already did the first row?', schenken: `Where was ${SJ} after eleven?` },
  weet: {
    rij: { scheef: 'The row starts out straight, and then it gets crooked.', afdruk: 'Somebody lay down in the dirt. With a cap on.', wakker: `${TE} is awake. He has dirt on his knees.`, kaat: `I told ${KA}. She put her coat over him.`, teun: `I told ${TE} I know. He doesn't want to get paid.`, stil: `I didn't say anything. ${KA} found the spot herself.` },
    schenken: { voeten: `${SJ}: "I never left that barrel all night."`, bol: `${BO}: "After eleven there was nobody at the barrel."`, sjaan: `${SJ}: "Pouring. Where else?"` },
    kar: { kaat: `${KA}: "I never had his cart."` } } // hoort bij de vraag van dag 10
};
Object.assign(D.RAAR, {
  schenken: { dag: 11, a: `${SJ}: "I never left that barrel all night."`, b: `${BO}: "After eleven there was nobody at the barrel."`, vraag: `Where was ${SJ}?` }
});
}
// Eigen zinnen van de bouwer: doelen, knoppen en wat er bij het kijken hoort. Nagelezen op 26 december
{
const N = D.NAMEN_EN, V = D.GESPREK.vrij11;
V.te_vroeg = ['Not now. Everybody\'s waiting for these cabbages.'];
V.plek = [['gloop', 'Three empty spots.']];
V.plekken = { bol: `Next to ${N.bol}.`, riekotis: `Between ${N.riek} and ${N.otis}.`, verahank: `Between ${N.vera} and ${N.hank}.` };
V.los = { teun: ['That? That\'s just dirt...', 'I\'m awake. Tell everybody.'], kaat: ['Frost doesn\'t wait.', 'Eight in a row. I count them twice.'], bol: ['I baked for twenty. Twenty-two, just in case.'], mina: ['I\'m not hiding. I\'m helping from down here.'], sjaan: ['Soup first, hon. Then talk.'], truus: ['I\'ve got the small basket. Don\'t say anything.'], prul: ['We are supervising. It is heavy work.'], riek: ['I hear cabbages rolling. That\'s a good sound, dear.'], joop: ['This is a long row. I like that.'], fenna: ['I talk less when I\'m carrying something. So give me something.'], wim: ['Lift with your knees. You don\'t have any? Good for you.'], nell: ['Thank you. And you. Thank you.'], vera: ['It smells like frost.'] };
// na het laatste veld zegt iedereen iets nieuws
V.na = {
  ivo: 'I caught four. I dropped eleven. So that\'s fifteen.', ada: 'Nobody lost a basket. Gold stars for everybody.', otis: 'I was going to say that one. Honestly.', hank: 'We\'re at thirty-four. I think. Don\'t make me start over.', dot: 'He did say thirty-four. I didn\'t correct him.', cora: 'I won! I wasn\'t racing anybody, but I won!', nell: 'It\'s quiet in that row now. I\'ll plant clover there.', lou: 'I was going to leave after lunch. Then there was cake.',
  teun: 'Still awake. It\'s strange. Everything\'s so close by...', kaat: 'The rest we\'ll do by lantern. You\'ve done yours.', bol: 'There were no rolls left. None! I checked twice.', mina: 'I found a slug. He\'s on my side now.', sjaan: 'Look at them, hon. They\'ll sleep tonight.', truus: 'My basket\'s full. It was a small basket.', prul: 'Our gloves have been in the dirt. We do not wish to discuss it.',
  riek: 'It got quiet over there. Is it done, dear?', joop: 'That was a long row. Shame it\'s over.', fenna: 'I haven\'t said a word for an hour. I\'m saving them up.', wim: 'Three sore backs, one blister. I call that a good harvest.', vera: 'Clear sky. That\'s your frost, right there.' };
V.weinig = [['kaat', 'And what did you see?'], ['gloop', 'Not much yet.']];
D.DOEL.vrij11 = {
  lopen: ['Follow the baskets', 'Everybody\'s walking up to the fields.'], hek: ['Talk to ' + N.kaat, `She's standing by ${N.teun}'s cart, on the fields.`], een: ['Harvest the first field', 'It\'s yours. The very first row is already done.'],
  tafel: ['Sit down to eat', 'There\'s a long table by the chicken coop.'], drie: ['Harvest the last field', 'Before the frost gets here.'], klaar: ['Your fields are done', 'You can talk to somebody, or sit on the bench by the notice board until it\'s dark.'],
  raam: ['Look in through the window', 'The lights are on at the inn. Your crate is under the window.'], bed: ['Go to sleep', 'Your hole is right here.'] };
D.BOEK.vrij11.regel = { rij: 'Somebody already did the first row. You can still see it on the ground.', twee: 'There\'s one more field, if you feel like it.', kaat: `Tell ${N.kaat} who did the first row. Or don't.`, sjaan: `Ask ${N.sjaan} about the barrel.`, mina: `${N.mina} is under the table. She's looking at my roll.` };
D.KNOP11 = { hek: 'talk to them', rijscheef: 'look at the row', rijafdruk: 'look at the dirt', rijkaat: 'tell her who did the row', rijteun: 'tell him you know', oogst: 'harvest', zitten: 'find a spot', sjaan: 'ask about the barrel', mina: 'give her your roll' };
D.SLOT11 = 'All the cabbages are in, and there\'s frost on the empty fields. That\'s the end of day 11. There\'s no day 12 yet.';
Object.assign(D.PRENT5, { schuiven: 'slide', opnieuw: 'start over', weg: 'leave', van: 'of', kiezen: 'choose', neerleggen: 'put it down' });
}
}
