// Bron: gesprekken/engels/dag-8-en.js. Dag 8, vrij: "There's no bread", en nacht 4, de wacht in de molen
if (D.RAAR) {
// DAG 8, VRIJ: "There's no bread", en NACHT 4, DE WACHT, 25 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-8.md, versie 2, en N4.md. Laden NA engels/dag-7-en.js. Nog niet gezien door Thijs.
// De nacht heeft dezelfde sleutels als 39-nacht-04.js en 56-kijker.js, met _EN erachter. Kate praat niet rechtstreeks met Ted, dat hoort zo.
D.NAMEN_EN.wim ||= 'Wim'; D.NAMEN_EN.ada ||= 'Ada';
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, riek: RI, otis: OT, ivo: IV, cora: CO, wim: WI } = D.NAMEN_EN;

D.GESPREK.vrij8 = {
  // ---- DE OCHTEND: een rij voor de bakkerij
  rij: [['bol', 'There\'s no bread. There\'s no flour. There\'s no wind. No, there is wind. There\'s no mill.'], ['kaat', 'What do you mean, no mill? Did it fall over?'], ['bol', 'It stopped turning.'], ['otis', 'Then why are we all standing in line?'], ['mina', 'Because everybody else is.'], ['ivo', 'I could fix it. I mean, if it was lower.']],
  rijhoed: [['otis', 'That hat was made for my head. I lost by three votes.']], // hij ziet Piffle zijn hoed omhoog duwen. Niemand gaat erop in, niet in het boekje
  rijivo: [['ivo', 'Yesterday I jumped off a roof. You can ask Gloop.']], // na ivodakklaar

  // ---- HET VIERDE ZEIL
  zeil: [['teun', 'With three sails, it turns halfway around and then it stops. Just like...'], ['gloop', 'Like you?'], ['teun', 'I was going to say an old clock. But okay...'], ['gloop', 'Can\'t you buy a new sail?'], ['teun', 'With the money from the flour. I\'ll have that as soon as it turns...'], ['gloop', 'I could be the sail.'], ['teun', 'You\'d do that? Then keep an eye on the wheat. When it bends, there\'s a gust coming.']],
  verawind: ['Now.', 'Sorry. Now.', 'Wait for it.', 'There.', 'That one was mine.'], // ballonnen van Vera, een tel voor de vlaag. Bij "Sorry" zat ze ernaast
  zakken: [['teun', 'Three sacks! And I saw all three of them fill up.'], ['teun', 'Could you tell people I was awake? They won\'t believe me.'], ['gloop', 'They don\'t believe me, either.'], ['teun', 'Oh, right. Then we\'ll ask the sacks...'], ['teun', `You can't hang up there every day. It needs a bracket. ${TR} says she'll make one tomorrow...`]],

  // ---- BOVEN, BIJ DE KIJKER
  kijker: [['teun', 'Go ahead, look through it...'], ['gloop', 'I can\'t see any faces. Just little black shapes.'], ['teun', 'It\'s far away. But my father always knew who was who.'], ['gloop', 'How did he do that?'], ['teun', 'I asked him. He said, "Just look." That was the longest talk we ever had...']],
  schaduwen: [['teun', 'This was his notebook. He drew everybody who walked by, and I\'m trying to do it, too.'], ['teun', 'I drew somebody yesterday. Then I fell asleep before I could write down the name...'], ['gloop', 'Do you remember anything about it?'], ['teun', 'I remember it was a very nice nap.']],
  // Kate en Bun, van ver gezien
  strohoed: [['kaat', 'It\'s for one day. I have two, so I\'ll notice if one is gone.'], ['bol', 'Does it look good on me?'], ['kaat', 'It keeps the sun off. Ask me something else.']],
  schaduwklaar: [['teun', 'You got it. My father would have said... well, nothing. But he\'d have nodded.']],

  // ---- ER MOET GEWAAKT WORDEN
  wacht: [['prul', 'So many stairs. We felt every one of them.'], ['prul', 'There is too much walking around at night in this village. People even write on doors.'], ['teun', 'I hardly ever walk. I mostly sit...'], ['prul', 'That is why you have the watch tonight. You write down who you see, and where.'], ['prul', 'The empty houses you may skip. Nobody goes in there.'], ['teun', 'I had the watch at the party, too.'], ['prul', 'Exactly. You have experience. At five in the morning, we will come and read it.']],
  gebeld: [['teun', 'I rang the bell that night. I assume.'], ['teun', 'They all say the storm drowned it out. So that must be it...'], ['gloop', 'You don\'t remember?'], ['teun', 'No. Do you? Do you remember everything about that night?', [['No. I was asleep.', 1, 'You just say that. Out loud. How do you do it?'], ['The beginning.', 1, 'Me too. There was cake. I had a piece with a little rose on it...'], ['(Say nothing.)', 1, 'Yes. That\'s how I usually put it.']]],
    ['teun', `If I doze off again tonight, ${PR} will find out. Then they'll never ask me for anything again...`], ['gloop', 'I\'ll come by later.'], ['teun', 'Don\'t knock, that wakes me up. Oh. No. Do knock.']],
  logboek: [['gloop', 'He wrote "quiet" twice. The second one is hard to read.']],

  // ---- KLUSSEN
  verawerk: [['vera', 'My windsock is stuck in that tree. According to the tree, there\'s no wind today.'], ['vera', 'Could you spit at it? Aim a little to the right. That part I can predict.']],
  verawerkklaar: [['vera', 'There it goes. Wind from the west, with a chance of slime.']],
  riekwerk: [['riek', 'Hold this flour sack for me, dear. There\'s a hole in it somewhere, and I can\'t see it.'], ['gloop', 'It\'s under your thumb.'], ['riek', 'Then hold still. You\'re good at that. If I sew you to it, just say so.']],
  riekwerkklaar: [['riek', 'There. I didn\'t sew you in, did I? Good.']],
  d9kussen: [['gloop', 'There\'s a pillow in my cave. It used to be half a flour sack.']],
  corawerk: [['cora', 'These sacks have to go on my cart. And that goat thinks they have to come off again.']],
  corawerkklaar: [['cora', 'All loaded! Bet you a cheese there\'s bread by noon.']],

  // ---- LAATSTE GEDACHTE
  slapen: [['gloop', 'Whatever I wrote down, that\'s what happened.']], // nacht gespeeld
  slapenniet: [['gloop', 'There\'s a light on in the mill. It\'s snoring.']],
  d9logboek: [['gloop', `${TE}'s logbook. "Quiet." Six times.`]] // nacht overgeslagen
};

// ÉÉN SCHADUW ZONDER NAAM (Otis met de hoge hoed is vervallen). Allemaal Ted
D.WIE8 = {
  vraag: 'Who is that?',
  1: { ziet: 'A straw hat. Leaning forward, pushing.', goed: `${BO}? I'd have said ${KA}. Because of the hat...`, fout: { kaat: `That's what I thought. But ${KA} counts when she stands still. Take a look...`, anders: 'Hm. I don\'t think so. Look again...' } }
};

// NACHT 4. Zelfde sleutels als D.GESPREK.n4
D.GESPREK.n4_EN = {
  pet: [['teun', 'All quiet.'], ['gloop', `Go back to sleep, ${TE}. I'll keep watch.`]],
  deken: [['gloop', 'That\'s my blanket.'], ['gloop', 'He\'s asleep already. He can have it.']],
  dotlamp: [['gloop', 'Twelve.']], // het lampje van Dot, na het invullen, alleen als je bij haar raam was en niets zei
  belpand: [['prul', 'There is nobody here.']], // in beeld "Voice"
  belherberg: [['wim', `${TE}. You're awake. Since when?`, [['I\'m not sure...', 1, 'I hear that a lot. If it starts to hurt, come and see me.'], ['Since just now.', 1, 'Keep it up. No, don\'t sit down. Then I\'ll lose you again.'], [`I'm looking for ${SJ}...`, 1, 'Then you\'re too late. Or too early.']]], ['wim', 'She\'s out with her herons. I\'m watching the bar.'], ['wim', 'It\'s going well. I sold one glass of water, to myself.']],
  belbakkerij: [['truus', 'Closed.', [[`Good night, ${BO}.`, 1, 'Night.'], [`${TR}?`, 1, 'Don\'t you see the hat?'], ['I came for bread...', 1, 'Four o\'clock. Hatch.']]], ['truus', 'Your cap is on straight.'], ['truus', `That's not like you. Good night, ${TE}.`]], // in beeld "Voice"
  belkaat: [['kaat', 'I see a cap. I don\'t talk to that cap.', [[`Hi, ${KA}.`, 1, 'A hundred and twelve. Now I have to remember that number.'], ['I just wanted to...', 1, 'Still can\'t finish a sentence. Some things never change.'], ['(Just stand there.)', 1, 'It\'s drafty. I\'m saying that to the door.']]], ['kaat', `If anyone sees ${TE}, tell him it's quiet here. He can write that down.`]],
  vijfuur: [['teun', 'All quiet.'], ['prul', 'We prefer to read that for ourselves.']],
  lezen: {
    prul: [['prul', 'Did you write this?'], ['teun', 'I must have. There was nobody else here.'], ['prul', 'There is a stain on it. What a shame. We cannot keep it like this.'], ['teun', 'I don\'t see a stain.'], ['prul', 'It is on the back.']],
    ander: [['prul', 'Well. That is very clear. It is more than we hoped for.'], ['teun', 'Hoped?'], ['prul', 'Feared. More than we feared.']],
    leeg: [['prul', 'Boarded-up house: nothing to report. Excellent work.'], ['teun', 'Thanks. I really didn\'t see a thing.'], ['prul', 'That is what we mean.']] },
  ruil: {
    bol: [['prul', `And here. The forge: ${BO}. In her bed? ${BO}?`], ['teun', 'Isn\'t he allowed to?'], ['prul', `He is. We will not tell anyone. Except ${WI}, maybe.`]],
    truus: [['prul', `The bakery: ${TR}. What is ${TR} doing at an oven?`], ['teun', 'Getting warm?'], ['prul', `We will not tell anyone. Except ${WI}, maybe.`]] },
  meelzakken: [['teun', 'Good morning, sacks.'], ['teun', 'It was in my book. So I must have seen it.'], ['teun', 'I stayed up all night, and I don\'t remember a thing...'], ['teun', 'Was it nice?']],
  // ---- DE OCHTEND ERNA (dag 9), naar wat je opschreef
  duim: [['gloop', 'Your thumb is blue.'], ['prul', 'Council business.'], ['gloop', 'Does it hurt?'], ['prul', 'Yes. We have blown on it three times this morning.']],
  ochtend: {
    prul: [['teun', `There's a page missing from my book. ${PR} needed it. For a stain, I think...`], ['gloop', 'Do you remember what it said?'], ['teun', 'No. But it was very neat. I did see that...']],
    sjaan: [['sjaan', 'Did you hear? I\'m a burglar now. Do you see me fitting through a gap like that?'], ['gloop', 'I\'m sorry.'], ['sjaan', 'Why, hon? Did you write it?', [[`It's ${TE}'s book.`, 1, `${TE}'s, sure. And how many years have I been giving that man soup?`], ['(Say nothing.)', 1, 'Don\'t look at me like that. Did you eat?']]], ['sjaan', 'I\'ll stay in this week. Then at least they\'ll know where to find me.']],
    leeg: [['teun', `Look. A pin, from ${PR}. For staying alert.`], ['gloop', 'It\'s shiny.'], ['teun', 'It\'s sharp, too. Every time I doze... ow.'], ['teun', 'See?']],
    kaat: [['prul', `The book says you were in the boarded-up house, ${KA}.`], ['kaat', 'I was home. A hundred and twelve. Go ahead and count.'], ['prul', 'A hundred and twelve what?'], ['kaat', 'Do you really want to know?'], ['prul', 'No. No, thank you.']],
    truus: [['prul', `According to the book, you broke in, ${TR}.`], ['truus', 'Then that door would be straight now.'], ['prul', 'That is not proof.'], ['truus', 'No. But look at it.']],
    bol: [['prul', `You were in the boarded-up house last night, ${BO}. It is in the book.`], ['bol', 'Me? I\'m scared to even walk past it! I was in bed. Well. In a bed.'], ['prul', 'A bed?'], ['bol', 'Would you like a roll? They\'re still warm.']],
    wim: [['prul', `You were seen in the boarded-up house, ${WI}.`], ['wim', 'Two places at once? That would save me a lot of time.'], ['prul', 'So you deny it.'], ['wim', 'I spent the night watching an empty bar. Let me see that thumb.']] },
  sjaanweg: [['prul', `The book says you were at the river at one o'clock, ${SJ}.`], ['sjaan', 'At one? I was in bed. Where else would I be?'], ['prul', 'Then the watch should have seen that.'], ['sjaan', 'My bedroom\'s in the back. Do you want to come up and look?'], ['prul', 'No. We will take your word for it.']],
  ruilpraat: [['bol', 'Everybody\'s staring at me! I slept, and she kneaded the dough. That\'s all it was.'], ['truus', 'He snores.'], ['bol', 'You can\'t know that. You were at the bakery.'], ['truus', 'I heard it from there.'], ['bol', 'Oh. Was the bread okay?'], ['truus', 'The bread was straight.']],
  dekenkaat: [['kaat', 'So it\'s the dog. The dog took your blanket.'], ['gloop', 'Yes. He walks backward. I think it\'s easier to pull that way.'], ['kaat', 'Okay. Then I\'ll cross off the blanket.'], ['kaat', 'Just the blanket, Gloop. The rest stays.'], ['gloop', 'Should I wash it?'], ['kaat', 'The blanket or the dog? Do both.']]
};
D.LOS.n4_EN = {
  vlaag: 'The wheat\'s bending, Gloop! Here it comes!', goed: 'Hear that rattle? That\'s lovely...', snel: 'It\'s squeaking! Flatten out a little!', staat: 'It stopped. So that\'s what I look like.', vijver: 'Did you get wet? Oh. You already were.', hooi: 'I lie there sometimes. There\'s a good dip on the left.', trog: 'Stay there. I\'ll dust you off in a minute.',
  zagTruus: 'That\'s how she knocks on my door, too.', zagBol: 'There\'s no dough there. That\'s a fence.', zagPrul: 'That hat\'s too big for him. It has been for seven years...', zagSjaan: 'She cleaned that yesterday, too.', zagLicht: 'There\'s a little lamp on the ground. Who puts it there...', zagWim: 'I sit like that a lot. But with my eyes...', zagKaat: `Oh. That's ${KA}. Maybe look at someone else.`,
  muts: 'My hat\'s drying over the oven. There was a frog in it!',
  bel: 'I\'m here. I\'m here...', feest: ['The night of the party.', 'Eleven to twelve: quiet. Nothing happened.', 'One o\'clock, quiet.'],
  deurraadhuis: 'Nobody\'s opening. He isn\'t even turning around.', deursmederij: 'Don\'t knock. He\'s asleep. T.',
  dekenlaat: 'Keep it. You\'re already lying on it.', dekenpak: 'Sorry, Bobble. You can have it back later.'
};
D.KIJKER_EN = {
  uren: ['Ten o\'clock', 'Midnight', 'One o\'clock', 'Two o\'clock'],
  ramen: { kaat: KA, bakkerij: 'Bakery', raadhuis: 'Town hall', herberg: 'Inn', smederij: 'Forge', pand: 'Boarded-up house' }, rivier: 'By the river',
  mensen: { truus: [TR, 'Arms crossed. Then a bang.'], bol: [BO, 'Leans forward and pushes.'], prul: [PR, 'Pushes his hat up. Twice.'], sjaan: [SJ, 'Big circles, with a rag.'], wim: [WI, 'Sits still. Checks his pulse.'], kaat: [KA, 'Licks her thumb and counts.'] },
  knop: { pet: ['Borrow cap'], zolder: ['Look', 'Turn it over', 'Turn it back', 'Logbook'], lens: ['Back', 'Turn it over', 'Logbook', 'Ring the bell'], loopt: ['Follow', 'Faster'], leer: ['Done'] },
  tab: { schets: 'Seen', uur: '1 a.m.', dag: 'By day', oud: 'Before' }, teken: 'Close the book', vraag: `${PR} reads it after this.`, nee: 'Keep looking', ja: 'Close the book',
  uurvraag: 'You haven\'t looked everywhere yet.', uurnee: 'Look first', uurja: 'Turn it anyway',
  hulp: 'Click or drag a stamp', hulptoets: '1 to 6, arrows, Enter', vijf: 'Five o\'clock.', twee: 'Two o\'clock.',
  druk: { touw: 'Throw the cap', zak: 'Get under', stoel: 'Push', eerst: 'The cap doesn\'t go there.', trap: `${TE}? We're coming up.`, tree: 'So many stairs...' },
  leer: { kop: 'Who\'s who', hulp: 'Keep watching for a bit', kies: 'Who is that?', kieshulp: '1 to 6, or click' }, stem: 'Voice'
};

D.BOEK.vrij8 = {
  vraag: { schaduw: 'Whose shadow is that?', pand: 'Who goes into the boarded-up house?', wacht: 'Who was awake that night?' },
  weet: {
    schaduw: { 1: `The shadow is ${BO}, in ${KA}'s straw hat.` },
    pand: { licht: 'There was a light behind the boards, in the middle of the night.' },
    wacht: { bel: `${TE} had the watch. He assumes he rang the bell.`, boek: 'The logbook, party night: "Eleven to twelve: quiet. Nothing happened."' } },
  hulp: { vera: 'Vera\'s windsock is stuck in a tree. On the hill.', riek: `${RI} is mending a flour sack. By the orchard.`, cora: `${CO} has sacks to load. At the mill.` }
};
Object.assign(D.RAAR, {
  logboek: { dag: 8, a: `${TE}'s logbook, the night of the party: "Eleven to twelve: quiet. Nothing happened."`, b: `${KA}: "Quarter past eleven." "And then the lights went out."`, vraag: 'Who was awake that night?' }, // bij Ted: gebeld
  pand: { dag: 8, a: `${PR}, about the empty houses: "Nobody goes in there."`, b: 'My drawing from the mill. A light behind the boards. Somebody\'s standing there.', get vraag() { return D.S.keus?.log_pand === 'prul' || D.S.vrij?.acht?.n4?.kijker?.logboek?.prul === 'pand' ? 'So what was he doing in there?' : 'Who goes in there?'; } } // bij Piffle: duim
});
D.OPVANG8 = [
  { id: 'nieuw', wie: ['nell', 'lou'], g: [['nell', 'I\'ve been here two years, and they still call me the new one.'], ['lou', 'I\'ve been here three. They call me "still here?"'], ['nell', 'Do you want to be the new one again?'], ['lou', 'No, you keep it.']] },
  { id: 'komma', wie: ['ada', 'vera'], g: [['ada', 'You forgot a comma.'], ['vera', 'It\'s rain, Ada. It doesn\'t need a comma.'], ['ada', '"Rain, then sun."'], ['vera', 'Fine. One comma. Clearing up later.']] }
];
}

// Wat de bouwer erbij zette: de knoppen en opschriften, en de nacht op dezelfde sleutels als 39-nacht-04.js en 56-kijker.js
if (D.TAAL !== 'nl') { const N = D.NAMEN_EN, E = D.KIJKER_EN; Object.assign(D.GESPREK.n4, D.GESPREK.n4_EN); Object.assign(D.LOS.n4, D.LOS.n4_EN, { toets: ['Space', 'hold: catch the wind', 'let go: flat'] });
  D.KIJKDAG_EN = { plek: { prul: 'On the town hall steps', truus: 'At the forge', kaat: 'By the market stall', sjaan: 'Outside the inn', wim: 'On the bench', bol: `In ${N.kaat}'s yard` }, dit: 'That\'s the one', weg: 'Leave it', uitleg: 'Look around until you see somebody who moves like this.' };
  // de kijker (56-kijker.js) houdt zijn eigen lijst vast, dus de woorden gaan daar op hun plek
  const zet = () => { const K = D.KIJKER; for (const w in E.ramen) K.ramen[w].naam = E.ramen[w]; K.rivier.naam = E.rivier; for (const w in E.knop) E.knop[w].forEach((t, i) => { K.knop[w][i][1] = t; }); Object.assign(K.druk, E.druk); Object.assign(K.leer, { ...E.leer }); Object.assign(K, { uren: E.uren, mensen: E.mensen, tab: E.tab, teken: E.teken, vraag: E.vraag, nee: E.nee, ja: E.ja, uurvraag: E.uurvraag, uurnee: E.uurnee, uurja: E.uurja, hulp: E.hulp, hulptoets: E.hulptoets, vijf: E.vijf, twee: E.twee, verder: 'Go on', herbergtwee: 'A rag, going in circles. Two fingers on a wrist.', donker: 'Dark. As it should be.' }); K.naam = { gloop: 'Gloop', stem: E.stem }; for (const id of ['prul', 'teun', 'wim', 'kaat', 'bol', 'truus']) K.naam[id] = N[id]; };
  D.kijkeren = zet; }
}
