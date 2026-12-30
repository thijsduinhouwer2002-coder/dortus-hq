// DAG 20, VRIJ: "Three strokes. Not four", en NACHT 10, HET DICTEE, 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-20.md, versie 2, en N10.md. Laden NA engels/dag-19-en.js. Nog niet gezien door Thijs.
// Nacht 10 heet hier n10_EN: zelfde sleutels als D.GESPREK.n10 in 39-nacht-10.js. Wat daar bij de ochtend erna hoorde staat in dag-21-en.js.
//
// DE LETTER g. HIER HANGT HET VERHAAL AAN. Alles van de onbekende hand heeft een kleine g, en dat is steeds dezelfde tekening:
//   bordje op de drie dichte panden "Closed for good." / bestelbriefje van dag 9 "Leave them under the bridge." / dit briefje "Come to the cave tonight. Alone." / de brief van nacht 15.
//   Verander aan deze zinnen niets zonder te kijken of er een g in blijft. De drie oefenzinnen hebben "good", Ada's strook heeft "going".
// Vierde deel van een keuze is wat het spel onthoudt, precies als in het Nederlands: pot, stempel, slaapt, joop, mina, gedeeld.
// Na het propje vijf tellen wind. Bij het propje en bij de twaalf tellen stilte: geen melding, geen boekje, geen muziek.
// Niet noemen: een naam, een beroep behalve de ene zin over hoeden, vijf jaar geleden, dat anderen ook een briefje kregen.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, riek: RI, fenna: FE, wim: WI, joop: JO, ada: AD } = D.NAMEN_EN;

const BRIEFJE = 'Come to the cave tonight. Alone.';

D.GESPREK.vrij20 = {
  // ---- DE KLOK. De dag begint terwijl je al aan de klepel hangt
  klok: [['ada', 'Ever since the storm, half the class comes in late. And I can\'t say anything, because there\'s no...'], ['gloop', '...bell?'], ['ada', 'Yes. That was my line, but fine. Are you comfortable up there?', [['No.', 1, 'No? The old rope never complained.'], ['I\'ve been a chimney.', 1, 'And that went well. Then you can do this, too.']]], ['ada', 'Three strokes, then it\'s school. Not four. Four is fire.'], ['gloop', 'What about five?'], ['ada', 'Nobody knows. At four, they\'re already running.']],
  brand: [['prul', 'Where is it?'], ['ada', 'Nowhere. That was one too many.'], ['truus', 'Bucket\'s full now.']], // Tilda kijkt naar jou, en gooit toch
  brandweer: [['ada', 'No buckets this time. Just the class. So it worked.']],
  drie: [['ada', 'Three. And look at that, they\'re running.'], ['gloop', `Not ${MI}.`], ['ada', `${MI} was already inside. She wants to see who's last.`]],

  // ---- HET PROPJE, op de omloop. Dan vijf tellen wind
  propje: [['gloop', 'So that candle was there for me.']],
  tegen: { een: [['gloop', 'What if it\'s them?']], nog: [['gloop', 'Not to them. Not yet.']] }, // je loopt met het briefje naar een ander dan Ada

  // ---- ADA. Voor "I'm not sure" geeft ze het te snel terug
  briefje: [['gloop', 'Miss Ada, could you...'], ['ada', '...read something? Of course. Usually they only come to ask how to spell "Wednesday".'], ['gloop', 'It\'s short. And a little wet.'], ['ada', 'There are no mistakes in it.'], ['ada', 'I\'m not sure.'], ['gloop', 'I hadn\'t asked anything yet.'], ['ada', 'No.'], ['gloop', 'That board was already clean.'], ['ada', 'I have a headache. There won\'t be a dictation tonight.'], ['gloop', `Should I get ${WI}?`], ['ada', 'No. Will you stick these over the posters? There are three. You\'re sticky anyway.']],
  vast: [['gloop', 'Huh. It\'s stuck to the note.']],
  g: [['gloop', 'Hers is closed, and it has no hook.']], // na het oefenen in je buik

  // ---- HET GAAT DOOR, of niet
  ham: [['prul', 'Tonight, nine o\'clock. So it is happening. We read what is posted.'], ['bol', 'So does everybody have to write, actually? Even if you were never that good at it?'], ['prul', 'Everybody. Miss Ada says it, and we all write it down. There is a ham.'], ['bol', 'A whole one?'], ['prul', 'We went to have a look. A whole one.']],
  geenham: [['prul', 'It is cancelled. Miss Ada. And we had already sharpened the pencil.'], ['bol', 'Then I\'m going to bed early, actually.']], // alle drie dicht
  vel: [['prul', 'We have been practicing. Everybody may see that.']], // zijn oefenblad naast het vel van de zoekploeg, zelfde krul
  houvast: { ja: [['gloop', 'I\'m keeping this one.']], niet: [['gloop', 'No. Not here.']], strook: [['gloop', 'This one goes over a poster.']] },

  slapenniet: [['gloop', 'Tomorrow, nine o\'clock.']] // het dictee schuift een dag op, elke dag weer
};

// ---- NACHT 10: je bent Ada. Zelfde sleutels als D.GESPREK.n10
D.GESPREK.n10_EN = {
  binnen: [['prul', 'Miss Ada! We spent all afternoon...', [['...putting it off.', 1, 'How do you know that?'], ['...practicing? How clever of you!', 0, 'Clever? May we have that in writing?']]], ['sjaan', 'If I have to write, too, who\'s going to...', [['...pour the drinks? Nobody.', 1, 'Did you all hear that? So who wants one now, quick?'], ['Go on, keep pouring.', 0, 'I\'m allowed to? Last year, you wouldn\'t even let me dry a glass.']]], ['mina', 'You\'re up late, Miss Ada. For you.'], ['kaat', `${MI}. Pencil.`]],
  kruk: [['riek', 'The only thing I write with is a needle, dear. But I can listen. Is this one taken?'], ['sjaan', `Yes, ${RI}. That one's Gloop's. Will you come sit next to ${MI}?`], ['riek', 'Oh, right. I thought it felt cold.']],
  roze: [['wim', 'You look a little pink, Miss Ada. Since when? Sit down for a minute.']],
  begin: [['prul', 'We are ready. Go ahead.', [['A good counter never misses a jar.', 1, '', 'pot'], ['A good loaf has a stamp on it.', 1, '', 'stempel'], ['A good watchman does not sleep.', 1, '', 'slaapt']]]],
  stopt: { pot: [['bol', 'My pencil broke. It\'s the pencil\'s fault.']], stempel: [['kaat', 'Stamp. Five letters. I\'m just checking.']], slaapt: [['teun', 'I was listening. I just had my eyes...']] },
  // Na zin twee. Tien potloden krasten gewoon door
  punt: [['prul', 'Is there a period after "tonight"?'], ['bol', 'Is "alone" one word, actually?'], ['joop', 'Done.']],

  // Zes bladen open op tafel, drie voor jou. "It's none of them" gaat voor de speler ook gewoon over de ham
  ophalen: [['kaat', `I'll do mine first. Then nobody has to ask. I make a little box.`], ['kaat', `${TR} and ${JO} print. ${MI} draws faces in hers. On ${TE}'s, everything slides down.`], ['kaat', `And that fat one with the flour on it is ${BO}'s.`], ['kaat', `These three are for you, Miss Ada. ${WI}'s is on the bottom. Good luck.`], ['mina', 'That\'s nine, Mom.'], ['prul', 'We are still working. We are at the period.'], ['mina', 'Which one?'], ['prul', 'The first one.']],
  lijst: [['mina', 'What about the other eight?'], ['kaat', 'They all signed the list for the harvest festival. I\'ve done those. It\'s none of them.']],
  prulblad: [['prul', 'We made it look nice. Please pay attention to that.'], ['prul', 'And that spot is soup. That is not part of it.']],
  wie: [['kaat', 'Well? Who gets the ham?']],
  aangewezen: { prul: [['prul', 'That one is not ours. We make it prettier.']], bol: [['bol', 'Did I do it?'], ['bol', 'Oh. No. Look, mine\'s a lot fatter.']], wim: [['wim', 'I can read that note. So, no.']], fenna: [['fenna', 'I don\'t write notes. If I want something, I come and say it.']], sjaan: [['sjaan', 'Do you see a price on it anywhere?']], kaat: [['kaat', 'I make a little box. Go on, put it next to mine.']], mina: [['mina', 'So where\'s my little face?']], truus: [['truus', 'No.']], joop: [['joop', 'Too long for me.']], teun: [['teun', 'No. A whole note like that, I\'d never...']] },
  geefhier: [['kaat', 'Give me that note, Miss Ada.']],

  // NA DE TWAALF TELLEN STILTE. Na de eerste zin van Bun vier tellen niets
  niemand: [['kaat', 'It\'s wet. Then it\'s Gloop\'s.'], ['bol', 'So there was a note.'], ['mina', 'So somebody wanted him in that cave.'], ['prul', 'Then he wrote it himself.'], ['truus', 'With what?'], ['teun', 'So it was none of us.'], ['bol', 'That\'s good news, actually.']],
  open: [['kaat', 'Miss Ada. There\'s still a question mark next to W.'], ['prul', 'Then we will keep an eye on that.']],
  hamvraag: [['joop', 'And the ham?', [[`For ${JO}. Not one mistake.`, 1, 'Ham. Finally, no fish.', 'joop'], [`For ${MI}.`, 1, 'Good. She\'s still growing.', 'mina'], ['Everybody shares.', 1, 'I\'ll get a knife.', 'gedeeld']]]]
  // HET LICHT: geen tekst. Bij de trap D.LOS.n10_EN.overkant, bij het dichte pand D.LOS.n10_EN.plek
};
const ZIN = { pot: ['A', 'good', 'counter', 'never', 'misses', 'a', 'jar.'], stempel: ['A', 'good', 'loaf', 'has', 'a', 'stamp', 'on', 'it.'], slaapt: ['A', 'good', 'watchman', 'does', 'not', 'sleep.'], brief: ['Come...', 'to...', 'the...', 'cave...', 'tonight.', 'Alone.'] };
D.LOS.n10_EN = {
  propje: BRIEFJE, daarom: 'So that candle was there for me.', bord: ['Closed', 'for good.'],
  affiche1: 'The village dictation.', affiche2: 'Tonight, nine o\'clock, at the inn.', affiche3: 'First prize: a ham.', strook: 'Not going ahead. Ada.',
  een: 'One. Nobody even looks up for that.', twee: 'Two. That\'s not a time. That\'s a mistake.',
  dicht: 'Hers is closed, and it has no hook.', hierniet: 'Not here.', klopt: 'It fits there.', plop: 'plop',
  watten: '"For snoring. Whole village."', klok1: 'Sit down.', klok2: 'No, raise your hand first.', klok3: 'I sleep, I slept, I have slept. You sleep, no S...',
  watten2: ['She\'s got cotton in her ears. The little box says "For snoring. Whole village."', 'It smells like chalk in here.'], laag: 'Not here. It\'s a long way down.',
  zin: ZIN,
  overkant: 'Nobody lives there.', plek: 'Someone made hats there.',
  brand1: 'Four strokes. And now I\'ve got three buckets left.', brand2: 'Two fires. The second time, I finished my coffee first.'
};
// uit 59-bel.js. echt: vlak voor de derde slag
D.BEL_EN = { eerst: 'Just swing a little at first. You\'ll get used to it.', duif: 'That was the pigeon. It doesn\'t count.', stil: 'And now hang still. That\'s the hard part.', echt: 'Yes. Like that. Now it counts. Three.', tel: ['One...', 'Two...', 'Three.', 'Four!'], maat: 'Mm-hmm. Mm-hmm. And there, and back.', rek: 'You\'re the rope. First, stretch all the way to the ground.' };
D.DOEL.n10_EN = {
  klok: ['Ring the bell, three times', 'Ada\'s standing under the tower. She\'s counting along.'], touw: ['Ring the bell, three times', 'Push along with A and D. At the bottom, hold Space to slow down.'], omloop: ['Crawl up', 'You\'re hanging there anyway.'],
  propje: ['There\'s something loose in your belly', 'Press E to spit it out.'], lezen: ['Show Ada the note', 'She\'s in the classroom. She reads everything people write here.'], strook: ['Put up the strips, or don\'t', 'There are three posters: by the steps, on the square, and by the inn.'], oefen: ['Put the strip over the note', 'In your belly, you can lay one thing on top of another.'],
  dicht: ['Take one of the strips down', 'Like this, it\'s off. And tonight, everybody writes.'], vel: [`Look at what ${PR} put up`, 'His practice sheet, next to the notice of the search party.'], avond: ['Tonight, everybody writes', 'Ada goes to sleep at eight. Wait at your place until it\'s dark.'],
  n10Hoed: ['Borrow the straw hat', 'It\'s hanging by her window, right by the bell. The bell\'s still swinging.'], n10Binnen: ['Go to the inn as Ada', 'She finishes everybody\'s sentences. She never pays anyone a compliment.'], n10Verder: ['Go back to the inn', 'They\'re still at the table.'], n10Dictee: ['Give the dictation', 'E is the next word. You decide how fast it goes.'],
  n10Kijk: ['Check the sheets', 'The kitchen\'s empty. Lay them over the note in your belly.'], n10Wijs: ['Who wrote it?', 'V points at somebody. You can also put the note on the table.'], n10Terug: ['Bring back the straw hat', 'Up the tower, by Ada\'s window.'], n10Plek: ['Go home', 'The path goes past the empty house. The lantern\'s shining on its door.'], n10Slaap: ['Go to sleep', 'Across the square, to your place.']
};

// WAT ER VERDER IN BEELD STAAT, uit 59-dictee.js. De gesprekken komen uit n10_EN, dus D.DICTEE_EN is compleet
D.DICTEE_EN = Object.assign({}, D.GESPREK.n10_EN, {
  naam: { bol: BO, kaat: KA, sjaan: SJ, fenna: FE, wim: WI, prul: PR, truus: TR, joop: JO, teun: TE, mina: MI, ada: AD },
  zin: ZIN, hierniet: 'Not here.', klopt: 'It fits there.', plop: 'plop', dicht: 'Hers is closed, and it has no hook.',
  open: w => [['kaat', `Miss Ada. There's still a question mark next to ${w}.`], ['prul', 'Then we will keep an eye on that.']],
  netjes: [['kaat', 'You looked at every sheet, Miss Ada. And you didn\'t blame anybody.']],
  overkant: 'Nobody lives there.',
  boek: { zeker: `${AD}: "I'm not sure."`, niemand: `${TE}: "So it was none of us."` },
  plek: { dak: 'roof', stok: 'stem', lus: 'loop', haakje: 'hook' }, briefje: 'the note', bladen: 'Sheets', tafel: 'From the table', legenda: ['fits', 'note only', 'sheet only'],
  waar: 'Where doesn\'t it fit?', overelkaar: 'Lay one g over the other.', oefen: 'The sheet moves by itself. Press Space when they line up.', hulp: { dak: 'Take another good look at the roof.', stok: 'Take another good look at the stem.', lus: 'Take another good look at the loop.', haakje: 'Take another good look at the hook.' }, nognet: 'Just missed.', knop: { woord: 'Next word', stil: 'Hold still', wijs: 'Point', misschien: 'Maybe', tafel: 'To the table', leg: 'Put down the note', aan: 'Light it', trap: 'Downstairs', vast: 'Space' }, naast: 'Doesn\'t fit.',
  doel: { binnen: 'Finish their sentences, as Ada', dictee: 'Give the dictation', buik: 'Who wrote the note?', tafel: 'Go back to the table', strook: 'Compare the two g\'s', wijs: 'Who wrote it?', ham: 'Give away the ham' },
  nog: { even: 'One moment.', niet: 'Not right now.', kies: 'Pick an answer first.', plek: 'Pick a spot first.', wie: 'Pick somebody first.', hang: 'Lay them over each other first.', prul: 'Not this one. Look closely, then point.', vanzelf: 'The sheet moves by itself.', al: 'It fits there.' }, kiesiemand: 'Pick somebody'
});
D.VOORAF_N10_EN = [`There was a note in your belly: "${BRIEFJE}" You didn't write it. You can't write.`, 'Ada isn\'t sure who wrote it. Tonight, there\'s a dictation at the inn.', 'But Ada goes to sleep at eight. And her straw hat is hanging outside.'];

// Alleen Ada mag het lezen. Laat je propje of strook aan een ander zien, dan zegt die dit
D.TOON20_EN = { bol: ['That\'s wet, Gloop.', 'It\'s off? Oh. Too bad, actually.'], prul: ['A wet piece of paper. We do not accept that.', 'That one is not ours. It is Ada\'s.'], kaat: ['Not on my clean counter.', 'Is that three? Then you\'ve still got all three.'], mina: ['Can I have a turn with it in my mouth?', 'If you have one left, I want to trade.'], truus: ['Hm.', 'You put it up crooked.'], sjaan: ['Who gave you that?', 'So who\'s going to eat that ham?'] };

D.BOEK.vrij20 = {
  vraag: { hand: 'Who wrote to me?' },
  weet: { hand: { briefje: `"${BRIEFJE}" From my belly.`, zeker: `${AD}: "I'm not sure."`, dicht: 'The g on Ada\'s strip is closed. The one on my note isn\'t.', iedereen: `${PR}: "Miss Ada says it, and we all write it down."` } }
};
D.BOEK.n10_EN = { propje: `"${BRIEFJE}" From my belly.`, zeker: `${AD}: "I'm not sure."`, niemand: `${TE}: "So it was none of us."` };

Object.assign(D.BEL_EN, { k_rek: 'hold: stretch', k_op: 'hold: climb', k_duw: 'push', k_spatie: 'Space', k_stil: 'hang still', k_buik: 'back in your belly', k_schuif: 'move the sheet', k_hang: 'hang it back', k_laat: 'leave it', woef: 'Woof.' });
// ---- wat 59-dictee.js nodig heeft om Engels te schrijven: na welk woord iemand ophoudt, waar het stil valt, en wat er op de bladen staat
Object.assign(D.DICTEE_EN, { stopbij: { pot: 'jar', stempel: 'stamp', slaapt: 'sleep' }, stilbij: 'tonight.', lijst: D.GESPREK.n10_EN.lijst, lijstkop: 'Harvest festival', lijstnamen: { dot: 'Dot', otis: 'Otis', nell: 'Nell', ivo: 'Ivo', cora: 'Cora', lou: 'Lou', hank: 'Hank', vera: 'Vera' }, vantafel: 'E: carry on' });
D.KNOP20 = { klok: 'hang on the bell', spuug: 'spit it out', lees: 'show her the note', plak: 'put up a strip', haal: 'take the strip down', lees2: 'read the poster', vel: 'look at the two sheets', toren: 'climb the tower', hoed: 'reach for the hat', rek: 'reach (hold)', raam: 'look in the window', herberg: 'go in as Ada', herberg2: 'go back in', terug: 'hang the hat back up', kijk: 'look out over the village', bord: 'look at the sign' };
D.SLOT20 = ['That was day 20.', 'None of them wrote it.', 'And across the river, there was a light.'];
D.SLOT20_NIET = ['That was day 20.', 'The pencils are sharpened. The dictation is tomorrow, nine o\'clock.'];
if (D.TAAL !== 'nl') { const { propje, tegen, vast, g, geenham, vel, houvast, slapenniet, ...rest } = D.GESPREK.vrij20; Object.assign(D.GESPREK.n10 ||= {}, D.GESPREK.n10_EN, rest); Object.assign(D.LOS.n10 ||= {}, D.LOS.n10_EN); Object.assign(D.DOEL.n10 ||= {}, D.DOEL.n10_EN); Object.assign(D.BOEK.n10 ||= {}, D.BOEK.n10_EN); }
}
D.GESPREK.vrij20.eerst = 'I still have three strips from Ada. I should go look at a poster first.';
D.GESPREK.vrij20.te_vroeg = D.GESPREK.vrij19.te_vroeg;
