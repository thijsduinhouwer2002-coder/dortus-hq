// DAG 14, VRIJ: "Joe is sick", 30 december, met nacht 7 (vijf uur 's ochtends). Inhoud: inhoud/bouwklaar/VRIJE-DAG-14.md, versie 2, en N7.md. Laden NA engels/dag-13-en.js. Nog niet gezien door Thijs.
// Nacht 7 heet hier n7_EN: zelfde sleutels als D.GESPREK.n7 in 39-nacht-07.js. Wat daar bij dag 14 hoorde (haven, klep, stemming, samen en verder) staat in dag-15-en.js.
//
// JOE ZEGT HOOGUIT VIER WOORDEN PER ZIN. In de boot geldt dat ook voor de speler: een langer antwoord kost een oogje (0).
// Niet noemen: wie er in de roeiboot zat, dat Joe wakker lag, het net, een pan of reigers bij Sal. Niemand zegt dat Hank niet kan zwemmen.
{
const { kaat: KA, prul: PR, sjaan: SJ, joop: JO, fenna: FE, vera: VE, cora: CO, hank: HA, gloop: GL } = D.NAMEN_EN;

D.GESPREK.vrij14 = {
  // ---- DE OCHTEND: je drijft op één plank, bij de boei
  drijf: [['joop', 'Five planks. Drifted off.'], ['gloop', 'I\'m on one.'], ['joop', 'Four, then.'], ['joop', 'Watch the posts.']],
  steiger: [['gloop', 'Do you know where the others are?'], ['joop', 'Four different ways.'], ['gloop', 'I can get them. I float.'], ['joop', 'Take the boat.', [['Which boat?', 1, 'Small one. It floats.'], ['I\'ve never rowed before.', 1, 'Left. Right. Don\'t tip.'], ['Are you coming?', 1, 'No. Pipe\'s lit.']]], ['gloop', `${FE}'s standing over there. Should I ask her?`], ['joop', 'Windy, huh?']],
  pontfenna: [['fenna', 'The ship\'s coming tomorrow morning. First one since the storm, and it has nowhere to dock.'], ['gloop', `Does ${JO} know that?`], ['fenna', `He knows. He just won't admit it. Would you tell him I said it?`], ['gloop', 'He\'s right there. I think he can hear you.'], ['fenna', 'I\'m sure he can. But if I say it, he starts talking about the wind.']],
  doorgeven: [['gloop', `${FE} says the ship's coming tomorrow.`], ['joop', 'There\'s a ship?'], ['gloop', 'She said you knew.'], ['joop', 'Did she?'], ['joop', 'Hm. Wrong wind.']],
  steigerklaar: [['fenna', 'Look at that, it\'s straight! After the storm, I was fishing boards out of the reeds for days.'], ['joop', 'It\'s supposed to be.'], ['gloop', 'The end still creaks.'], ['joop', 'Supposed to do that.'], ['fenna', 'That dock talks more than he does.']],

  // ---- WAAROM IS JOE ELK JAAR ZIEK?
  vel: [['gloop', `"Fog watch, 5 a.m. ${FE} and ${JO}."`]],
  ziekjoop: [['joop', 'I\'m sick.'], ['gloop', 'What do you have?'], ['joop', 'Fog watch.'], ['gloop', 'Does it hurt?'], ['joop', 'Starting at five.', [['Can I get you anything?', 1, `No. Tell ${FE}.`], [`${FE}'s counting on you.`, 1, 'Getting cloudy, huh?'], ['You weren\'t sick this morning.', 1, 'This morning was clear.']]], ['joop', 'Going to lie down.']],
  ziekfenna: [['fenna', 'Sick. Last year he had a funeral.'], ['gloop', 'Whose?'], ['fenna', 'He didn\'t know yet.']],
  // het halve verhaal, als de steiger ligt
  elfjaar: [['fenna', 'Eleven years ago, we were going to leave together. On the six-fifteen.'], ['gloop', 'What happened?'], ['fenna', 'I stood right here with my coat on. He didn\'t come.'], ['gloop', 'Did he say why?'], ['fenna', '"Overslept." One word. I got one word, and I\'ve been going over and back ever since.']],
  elfjaarjoop: [['gloop', 'Why didn\'t you get on that boat?'], ['joop', 'Overslept.'], ['gloop', 'Is that true?'], ['joop', 'Nice weather, huh?']],
  // de tang hangt met een ketting aan het hek
  kaartje: [['fenna', 'Here, a ticket. You earned it, with all those planks.'], ['gloop', 'Can I punch it at home?'], ['fenna', 'The punch is on a chain. You have to be standing here. Otherwise it\'s just a hole.'], ['gloop', 'It\'s a little anchor.'], ['fenna', 'Pretty, isn\'t it? Go ahead, push the gate. It sticks a little.']],
  hekduw: [['fenna', 'Eleven years ago, it made that same sound. Early in the morning. I thought it was the wind.']], // zonder op te kijken, als jij duwt
  hekwind: [['gloop', 'The laundry\'s almost blowing away. The gate isn\'t moving.']],
  hekkat: [['gloop', 'The cat walked over it. It didn\'t make a sound.']],

  // ---- KLUSSEN
  hankwerk: [['hank', 'There\'s a crate floating over there. Would you get it? I\'ll point from here.'], ['gloop', 'You could point from a little closer.'], ['hank', 'I can point fine from here.']],
  hankwerkklaar: [['hank', 'Teapots. Those are for the shop. The crate\'s for you.'], ['gloop', 'What do I do with it?'], ['hank', 'Sit on it. I\'ll put it way back here, where it\'s nice and dry.']],
  corawerk: [['cora', 'This goat has to be on the boat tomorrow. And she knows.'], ['gloop', 'How does she know?'], ['cora', 'I packed her a lunch!']],
  corawerkklaar: [['cora', 'There, she\'s in! Bet you a cheese she stays in.'], ['gloop', 'She\'s behind you.'], ['cora', 'Then who\'s in the boat?']],

  // ---- DE AVOND: gewoon slapen. Uit Joes deur komt gesnurk, als een zaag
  vera: [['vera', 'Told you.']],
  avond: [['fenna', `I'd take you along. But ${PR} wants both names on that sheet, or I don't get the bell.`], ['gloop', 'Can you go by yourself?'], ['fenna', 'Not allowed. Last year I went alone, and the ship sailed right past me.'], ['gloop', 'Then why are there two mugs?'], ['fenna', 'In case I drop one.'], ['fenna', 'The bell rings at five. Just ignore it.']],
  slapen: [['gloop', 'Was he there?']],
  // ---- VIJF VOOR VIJF
  wakker: { knop: ['Go back to sleep', 'Get up'] }
};

// ---- NACHT 7: je bent Joe, in de boot met Fenna. Zelfde sleutels als D.GESPREK.n7
D.GESPREK.n7_EN = {
  instappen: [['fenna', 'You\'re here.'], ['fenna', 'I brought two mugs. Just in case. Still three sugars?', [['Three.', 1, 'Already in there. You have to stir it yourself.'], ['I drink it without sugar these days.', 0, 'Oh? Then don\'t stir. Maybe you won\'t taste it.'], ['Foggy.', 1, `Yes, ${JO}. That's why it's called fog watch.`]]]],
  uitleg: [['fenna', 'It comes from upriver, and it can\'t see a thing. When it honks, you ring the bell.'], ['fenna', 'Then it comes straight at you. So only ring next to something that\'s tied down.'], ['fenna', 'And always answer, even if you have nothing to say. If you don\'t answer, they think there\'s nobody there.', [['Yes.', 1, 'See, that went fine.'], ['I know.', 1, 'I know you know. I\'m saying it anyway.'], ['Thick fog.', 1, 'All right, that counts as an answer.']]], ['fenna', 'It honks, you ring. You row, I listen.']],
  // komt altijd. Ze kijkt het wit in, niet naar jou. De eerste zin staat letterlijk in het boekje
  zonderlamp: [['fenna', 'The night of the party, a rowboat went across. Without a lamp.'], ['fenna', 'I saw it from my window, when the lightning hit. I rang.'], ['fenna', `Nothing came back. So I thought, oh, that's ${JO}.`, [['It wasn\'t me.', 1, 'Could be. You just said it pretty fast.'], ['Did you tell anybody about that?', 0, 'No. You say so little already. I wasn\'t going to say it for you.'], ['Lot of rain, then.', 1, 'Yes. You brought that up the next day, too.']]], ['fenna', 'Anyway. I wanted to say it once.']],
  hek: [['fenna', 'There it goes. The six-fifteen.'], ['fenna', 'Did you see that man with his cheek against the window? He\'s going to get off with a flat face.'], ['fenna', 'I stood right there. Eleven years ago. You never ask why I didn\'t get on.', [['Why not?', 1, 'It wasn\'t any fun by myself.'], ['You could have just gone, you know.', 0, 'Yes. So could you.'], ['It was foggy.', 1, `It was clear, ${JO}. You could see everything.`]]], ['fenna', 'I heard the gate squeak. I didn\'t look back. I thought, he\'ll be standing next to me any second.'], ['fenna', 'And when nobody came, I thought, it must have been the wind.'], ['fenna', 'I had two cheese sandwiches with me. I ate them both.']],
  // Na de tweede zin: de boot toetert lang, geen wind. Ver weg piept het hek, één keer. DAN PAS de antwoorden, en de bel (E) doet het ook. Er loopt geen tijd
  vraag: [['fenna', 'There\'s one thing I never asked you.'], ['fenna', 'I\'m not going to ask it now, either.', [['I was there.', 1, '', 'gezegd'], ['I overslept.', 1, '', 'los'], ['I\'m sorry.', 1, 'For what?', 'spijt'], ['Foggy.', 1, 'Yes. I can see that.', 'weer']]]],
  gezegd: [['fenna', 'Where?', [['At the gate.', 1, '']]], ['fenna', 'How long?', [['Not long enough.', 1, '']]], ['fenna', 'Come on. The ship\'s still waiting for an answer.'], ['fenna', 'So it wasn\'t the wind.']],
  gebeld: [['fenna', `${JO} would have started on the weather by now.`], ['fenna', 'No, stay where you are. You\'re good with that bell.'], ['fenna', 'Do you know if he was there?', [['He has to tell you that himself.', 1, 'Yes. That\'s exactly the trouble.'], ['(Say nothing.)', 1, 'So you do know. That cap looks good on you.']]], ['fenna', 'This mug is his. He can bring it back himself.']],
  los: [['fenna', 'Overslept.', [['Yes.', 1, '']]], ['fenna', 'I\'ve been lying awake for eleven years, and you were asleep.'], ['fenna', 'So it was the wind. Fine.'], ['fenna', 'Somebody should oil that gate.']],
  aanleggen: { gezegd: [['fenna', 'Not today. But ask me again.']], gebeld: [['fenna', 'He doesn\'t know yet.']], los: [['fenna', 'Oh, no. I work here.']] }
  // Terugbrengen bij Joe: GEEN TEKST
};
D.LOS.n7_EN = {
  tok: 'tock', tink: 'tink', rammel: 'rattle', glok: 'glug', krak: 'creak', kwak: 'Quack.',
  zand: 'You can. Ships can\'t.', palen: 'Just under the water.', rondje: 'Now the other side.', stuiter: 'Easy. It\'ll wait.', stroom: 'There you are again.', eendin: 'Have a seat, duck. Where to?', eenduit: 'Bye, duck.',
  vel: `Fog watch, 5 a.m. ${FE} and ${JO}.`,
  los: `You're drifting, ${JO}. Tie up somewhere first.`, eend: `That isn't tied down, ${JO}.`, boeg: `Here it comes. Move over, ${JO}.`, koffie: 'Ring, and then move over. In that order.', koffieop: 'There goes the coffee.', veel: 'You\'re talking a lot tonight.',
  wijsriet: 'It wants to go across first.', wijsboei: 'Back to the buoy.', wijskade: 'Let it hear the wharf.', wijssteiger: 'Now the dock.', touw: 'Can you catch the rope?', touwgebeld: 'Can you catch the rope? At least you\'re sticky.',
  schipper: { zand: 'Who put sand there?', palen: 'Somebody\'s knocking. I\'m going back.', twee: 'Nice ringing. Two passengers?' },
  snurk: 'Rrr... pff.', kaartjejoop: ['Six-fifteen', 'One way', 'Only valid with a hole.'], // het oude kaartje uit de pet. Gloop zegt niets
  // op het scherm, uit 58-mist.js
  scherm: { vijf: 'Five o\'clock.', bel: 'Ring the bell', rem: 'Slow down first', wijs: 'Pick something first: arrow keys, number, or mouse.', antwoord: 'Pick an answer, or ring the bell with E.', peddel: 'Take turns, left and right, to go straight.', muis: 'Or hold the mouse on the water.', geluid: 'Row toward a sound. Press E there.', recht: 'The ship sails in a straight line. Check the map (B).', nu: 'Good. It\'s now at', mis: 'No. Sand. It goes back to', mispalen: 'No. Posts. It goes back to', vaart: 'It\'s coming toward your bell', hard: 'Too fast. You bounced off.', opzij: 'Row out of the way, it\'s coming right at you!', touw: 'A rope!' }
};
D.DOEL.n7_EN = {
  planken: ['Get the four planks', 'The little rowboat is ready. Take turns, left and right, to go straight.'], steiger: ['Fix the dock', 'Five gaps, five planks.'], kaartje: ['Go to the ferry', `${FE} has something for you.`], vel: ['There\'s a new sheet up', 'On the big shed. It\'s getting foggy.'],
  n7Pet: [`Borrow ${JO}'s cap`, 'Fog watch starts at five. There\'s a gap under his door.'], n7Boot: ['Go to the dock', `${FE} is there with the rowboat. You can see her lamp.`], n7Loods: ['Bring in the ship', 'It comes straight at your bell. Listen for where you are.'], n7Terug: ['Bring back the cap', 'Before it gets light.']
};

D.BOEK.vrij14 = {
  begin: 'On the way home, I went to look at the water. I closed my eyes for a second.',
  vraag: { ziek: `Why is ${JO} sick every year?`, bel: 'Who hears a bell and doesn\'t answer?' },
  weet: {
    ziek: { fenna: `${FE} waited for him, eleven years ago. He didn't come.`, joop: `${JO}: "Overslept."`, tang: 'You can only punch a ticket at the gate.', duw: 'The gate squeaks when you push it.', wind: 'The wind doesn\'t move it. A cat doesn\'t, either.', open: 'I don\'t know yet if he was there.' }, // het kaartje uit de pet: alleen het plaatje, geen zin
    bel: { lamp: `${FE}: "The night of the party, a rowboat went across. Without a lamp."`, niets: `${FE}: "I rang. Nothing came back."` } },
  haven: { kaartje: 'My ticket. The hole is an anchor.', tok: 'The yellow boat: tock.', tink: 'The reeds: tink.', rammel: 'The buoy: rattle.', glok: 'The wharf: glug.', krak: 'The dock: creak.', zand: 'A sandbar. I could get across.', palen: 'Old posts. You only see them when you\'re there.' },
  hulp: { hank: `${HA} wants a crate out of the water. At the harbor.`, cora: `${CO}'s goat doesn't want to go on the boat. At the harbor.` }
};
// pas als je weer aan wal bent
Object.assign(D.RAAR, {
  roeiboot: { dag: 15, a: `${FE}: "If you don't answer, they think there's nobody there."`, b: `${FE}, about that night: "I rang. Nothing came back."`, vraag: 'Who hears a bell and doesn\'t answer?' }
});
// JOE OP DE VERDACHTENPAGINA, de ochtend na nacht 7, zonder uitleg
D.VERDACHT_JOOP = { zelf: 'Home.', gezien: 'Nobody, so far.', reden: '?' };
}

// ---- losse regels van de bouwer: knoppen, het bord en de korte zinnen bij het spelen
{
const { joop: JO, fenna: FE, hank: HA, cora: CO } = D.NAMEN_EN, V = D.GESPREK.vrij14, B = D.BOEK.vrij14;
Object.assign(V, {
  te_vroeg: ['It\'s still light out. I could wait on a bench.'], eerst: 'The dock isn\'t done yet.', eerstvel: `Something's still bothering me about ${JO}.`,
  geitkijkt: 'She only walks when I\'m not looking.', geitin: 'She\'s on. Don\'t turn around.', reikmis: ['Too short.', 'It floated away.', 'Almost.'], reikval: 'That\'s as far as I go.' });
D.KNOP14 = { reik: 'reach for the crate', pak: 'grab it', vel: 'read the sheet', hek: 'push the gate', kaart: 'ask for the ticket', plank: 'lay a plank' };
D.DOEL.vrij14_EN = {
  planken: ['Get the four planks', 'The little rowboat is at the dock. Take turns, left and right, to go straight.'], opwater: ['Get the four planks', 'A and D are the oars. Take turns to go straight. Slow down next to a plank, and press E.'], terug: [`Bring ${JO} his planks`, 'Tie up at the dock. Slowly.'], steiger: ['Fix the dock', 'The plank swings. Press E when the outline turns green.'],
  kaartje: ['Go to the ferry', `${FE} has something for you.`], hek: ['Push the ferry gate', 'It sticks a little.'], vel: ['There\'s a new sheet up', 'On the big shed. It\'s getting foggy.'], ziek: [`Go and see ${JO}`, 'His name is on the sheet. He\'s at his house.'], fenna: [`Go and tell ${FE}`, 'She\'s at the ferry.'],
  fennanog: [`Talk to ${FE} again`, 'She isn\'t done talking.'],
  vrij: ['The rest of the day is yours', 'You can help somebody, or sit on a bench until it\'s dark.'], avond: ['Go to the ferry', `${FE} is putting out two mugs.`], bed: ['Go to sleep', 'Your hole is back in the village, by the inn.'], krat: ['Get the crate out of the water', 'Stand at the edge. Reach, and then grab it.'], geit: ['Get the goat onto the ferry', 'She only walks when you\'re not looking.'] };
Object.assign(B.vraag, { water: 'What does the water sound like?' });
B.weet.water = B.haven;
B.regel = { geit: `Take ${CO}'s goat to the ferry. Don't look at her.`, geitklaar: `Tell ${CO} the goat is on.`, krat: `Get ${HA}'s crate out of the water.`, kratklaar: `Bring ${HA} the crate.`, joopnog: `Ask ${JO} why he didn't get on that boat.` };
D.SLOT14 = ['The dock is straight again.', `${FE} put out two mugs.`, 'That\'s the end of day 14. There\'s no day 15 yet.'];
Object.assign(D.TALEN.en.zinnen, { instappen: 'get in the boat', aanleggen: 'tie up', 'aan de plank plakken': 'stick to the plank', 'plank leggen': 'lay a plank', 'Hij zit klem. Roei weg, dan trek je hem los.': 'It\'s stuck. Row away, and you\'ll pull it loose.', 'Scheef.': 'Crooked.', 'Andersom.': 'Other way.', 'Bijna. Niet.': 'Almost. No.', 'DE PONT': 'THE FERRY', 'heen en terug': 'there and back', knippen: 'punch it', 'schuif het kaartje onder de tang': 'slide the ticket under the punch', terugroeien: 'row back to the dock', piiep: 'squeak' });
}
