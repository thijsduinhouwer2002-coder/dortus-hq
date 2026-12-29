// Bron: gesprekken/engels/dag-6-en.js. Dag 6, vrij: "There's nothing tonight", en nacht 3, de bonen.
if (D.RAAR) {
// DAG 6, VRIJ: "There's nothing tonight", en NACHT 3, DE BONEN, 25 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-6.md, versie 2, en N3.md. Laden NA engels/dag-5-en.js. Nog niet gezien door Thijs.
// De nacht heeft dezelfde sleutels als 39-nacht-03.js, 44-duwen.js en 54-tafels.js, met _EN erachter.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, riek: RI, otis: OT, hank: HA, joop: JO, fenna: FE } = D.NAMEN_EN;

D.GESPREK.vrij6 = {
  // ---- DE OCHTEND. Ted rijdt slapend langs, je springt op de kar
  teunpad: [['gloop', `${TE}, there are two logs on the road.`], ['teun', 'I know. I\'m waiting for them to leave...'], ['gloop', 'How long have you been waiting?'], ['teun', 'Since yesterday. Maybe longer. It\'s pretty comfortable here...']],
  kolen: [['kaat', 'What are you going to do with those logs?'], ['gloop', 'Push them off the road.'], ['kaat', 'Do you see what\'s behind me? Cabbages. Forty-eight of them. I\'m just telling you now.']],
  karbeneden: [['teun', 'Oh. We\'re here. Did I do that?'], ['gloop', 'You slept through it.'], ['teun', 'Good. Then I\'ll go lie down for a bit...']],
  kool42: [['kaat', 'Six cabbages gone. I counted twice.'], ['gloop', 'Sorry.'], ['kaat', 'They were too small anyway. Well, two of them were.']],
  kool48: [['kaat', 'Forty-eight. I counted again.'], ['gloop', 'Did you think one was missing?'], ['kaat', 'I always think one is missing.']],
  // MOET, dag 7 rekent ermee. Kate komt naar je toe bij het hek. Na haar laatste zin een stilte
  kaathek: [['kaat', `Thanks for clearing the road. ${MI} sleeps at my mother's, and I had to go all the way around.`], ['gloop', 'Does she sleep well there?'], ['kaat', 'Not since that night. She should have been in bed hours earlier, but I kept talking.'],
    ['kaat', 'Quarter past eleven. I looked at my watch, because I wanted to go home.'], ['kaat', 'And then the lights went out.'], ['gloop', 'And then I was standing there.'], ['kaat', 'Yes. Then you were standing there.']],

  // ---- HET PRIKBORD
  bord: ['Tonight there is NO meeting.', `The council will attend it at nine. ${PR}, mayor.`],
  bordgloop: [['gloop', '"NO" is underlined twice.']],
  prul: [['gloop', 'Is there a meeting tonight?'], ['prul', 'There is not. We wrote that on the board ourselves.'], ['gloop', 'It also says the council will attend it at nine.'], ['prul', 'Certainly. We have never missed one.']],

  // ---- DE VIJF SMOEZEN, samen bij het prikbord, één zin elk
  smoezen: [['gloop', 'What\'s everybody doing tonight?'], ['bol', `Checkers. With ${OT}. Why? Did somebody say something?`], ['kaat', 'Just a walk. With my mother. That\'s allowed, isn\'t it?'], ['joop', 'Fishing. Till late.'], ['fenna', 'Working. The ferry runs till ten.'], ['truus', 'Bed. Early.']],
  minasmoes: [['mina', 'You missed it. Five people said what they\'re doing tonight, and I remembered all of it.'], ['mina', 'It\'s free this time. You can owe me.']], // kwam je later
  // ---- WAT NIET KLOPT. Gloop alleen, behalve Otis
  breekdambord: [['gloop', `Two cups by the checkerboard. They're both ${OT}'s.`]],
  otis: [['gloop', `Are you playing with ${BO} tonight?`], ['otis', `${BO}? He's never asked me to play.`], ['otis', 'Tell him I\'m free, though. I\'m free every night.']],
  breekstok: [['gloop', `${RI}'s cane is on its hook. Her candle's already out.`]],
  breekhengel: [['gloop', `${JO}'s fishing rod. There's a spider web on the hook.`]],
  breekpont: [['gloop', 'There\'s a sign on the ferry. "Back tomorrow."']],
  breeklaarzen: [['gloop', 'Her boots with the iron toes are by the door. She polished them.']],
  // ---- JE ZEGT HET TEGEN DE PERSOON ZELF. Niemand geeft iets toe
  zegbol: [['gloop', `${OT} says you never asked him to play.`], ['bol', `Did I say ${OT}? I meant a different ${OT}.`], ['gloop', 'There\'s only one.'], ['bol', 'Oh no.']],
  zegkaat: [['gloop', 'Your mother\'s already in bed.'], ['kaat', 'Is she? Well. I have to count the chickens now. One, two, three... Are you still here?']],
  zegjoop: [['gloop', 'There\'s a spider web on your fishing rod.'], ['joop', 'Slow season.']],
  zegfenna: [['gloop', 'The sign on your ferry says "Back tomorrow."'], ['fenna', 'That\'s an old sign.'], ['gloop', 'The paint is still wet.'], ['fenna', 'Then don\'t lean on it.']],
  zegtruus: [['gloop', 'Why are your boots by the door?'], ['truus', 'Boots like to be ready.']],
  // ---- DE HERBERG
  sjaan: [['gloop', 'Are you open tonight?'], ['sjaan', 'Closed, hon. Why would I need six chairs?'], ['gloop', 'I didn\'t say anything about chairs.'], ['sjaan', 'Didn\'t you?']],
  lou: [['lou', `${SJ} asked me to play somewhere else tonight. In three years, she's never asked me that.`], ['gloop', 'Where will you go?'], ['lou', 'Behind the goat shed. It\'s the best crowd I\'ve had since Dunmere.']],

  // ---- KLUSSEN
  riekwerk: [['riek', 'You\'re wet, I hear. Good. Could you thread this needle, dear? I\'ve been at it since breakfast.']],
  riekwerkklaar: [['riek', 'All three? Oh, that\'ll last me till Sunday.'], ['riek', 'You always close my gate, you know. Not many people do.'], ['gloop', 'It squeaks.'], ['riek', 'That\'s why I like it. Then I know there\'s company.']],
  corawerk: [['cora', 'That goat won\'t go inside. Bet you a cheese you can\'t move her either!']],
  corawerkklaar: [['cora', 'Look at that. I owe you a cheese. That\'s my favorite way to lose one.']],
  teunwerk: [['teun', 'The sacks go on the left. No, that\'s me. The other left...']],
  teunwerkklaar: [['teun', 'That\'s all of them. That\'s more than I did all night at the party...'], ['gloop', 'What did you do at the party?'], ['teun', 'I had the watch.'], ['gloop', 'And what did you see?'], ['teun', 'Nothing. Really, nothing...']],

  // ---- DE AVOND. MOET, dag 7 rekent ermee. Begint bij het aankloppen. Bij de voorlaatste zin draait ze de kaars vast: onderaan een blauwe streep. Alleen laten zien, niemand noemt de kleur
  drempel: [['sjaan', 'You can come as far as the doorstep, okay? Careful, the soup\'s hot.'], ['gloop', 'Do you light a new candle every night?'], ['sjaan', 'At nine. By one, it\'s burned all the way down. How else would I get them to go home?'],
    ['gloop', 'Did you light one the night of the party, too?'], ['sjaan', 'Sure. You\'d already left by then. I thought, is Gloop going to bed already?'], ['gloop', 'There was a light by the cave. A candle. It was still long.'], ['sjaan', 'By the cave? Who puts a candle there? How much cider did you have, hon?'],
    ['gloop', 'What\'s that stripe for?'], ['sjaan', 'So I know it\'s mine. I don\'t sell them. Do you know what wax costs?']],
  wegwezen: [['sjaan', 'Finish your soup, hon, and then off you go. There\'s nothing here tonight.'], ['gloop', 'What kind of nothing?'], ['sjaan', 'The kind that starts at nine. You understand?']],
  psst: 'Psst. Over here.', // Mina, als je het niet uitzocht

  // ---- LAATSTE GEDACHTE
  slapen: [['gloop', 'There were five black beans in that hat.'], ['gloop', 'He said one.']], // nacht gespeeld
  slapenniet: [['gloop', 'There\'s light at the inn. It doesn\'t look like nothing.']],
  d7mina: [['mina', 'Mom\'s going for a walk again tonight. In her good boots.'], ['mina', 'So if you want to know what they do in there, come find me.']] // nacht overgeslagen
};

// SMOEZEN IN HET BOEKJE. Zelfde bediening als D.RAAR: smoes links, iets wat je zag of hoorde rechts
D.SMOES = {
  kop: 'What doesn\'t fit?',
  zin: { bol: `${BO}: "Checkers. With ${OT}."`, kaat: `${KA}: "Just a walk. With my mother."`, joop: `${JO}: "Fishing. Till late."`, fenna: `${FE}: "The ferry runs till ten."`, truus: `${TR}: "Bed. Early."` },
  // bij Bun is een van de twee genoeg: bol of otis
  weet: { bol: `Both cups by the checkerboard are ${OT}'s.`, otis: `${OT}: "${BO}? He's never asked me to play."`, kaat: `${RI}'s cane is on its hook. Her candle is out.`, joop: `${JO}'s fishing rod is in the warehouse. There's a spider web on the hook.`, fenna: 'A sign on the ferry: "Back tomorrow."', truus: `${TR}'s boots with the iron toes are by the door, polished.` },
  fout: 'No. That could still be true.',
  waar: { vraag: 'Where are they going, then?', knop: { raadhuis: 'The town hall.', molen: 'The mill.', herberg: 'The inn.', podium: 'The stage.' },
    goed: 'The curtains are closed. But I can see six chairs.', fout: { raadhuis: `Nobody\'s in there. Just ${PR}, guarding the door.`, molen: `Nobody here. Just ${TE}, asleep.`, podium: 'Nobody here. Just leaves.' } }
};

// NACHT 3. Zelfde sleutels als D.GESPREK.n3
D.GESPREK.n3_EN = {
  strik: [['mina', 'Mom said she was going for a walk. In her good boots.'], ['gloop', 'Maybe it\'s a good walk.'], ['mina', 'She\'s in there. And she knows something. When I walk in, she starts counting.'], ['mina', 'If they look under the table and see a bow, they\'ll think it\'s me. Then you just get sent to bed.'], ['gloop', 'What do you want for it?'],
    ['mina', 'I want to know who knows something. All of them.', [['Even if it\'s your mom?', 1, 'Especially then.'], ['What if I miss one?', 1, 'Then look again. They\'ll be in there all night.']]], // hij krijgt de strik en de handschoen
    ['mina', 'Here, Grandma\'s glove. And don\'t say anything. You always say sorry.'], ['gloop', 'Sorry.']],
  opening: [['prul', 'Good. This meeting is not taking place.'], ['bol', 'Can I go home, then?'], ['prul', 'No. Sit. Everybody has one white bean and one black bean.'], ['prul', 'White means: I know nothing. Black means: I know something about that night.'], ['bol', 'Do I have to say what it is? The thing I know?'], ['prul', 'No. The hat goes around under the table. That way, nobody sees.'], ['truus', 'Get on with it.']],
  uitslag: [['prul', 'Five white.'], ['prul', 'One black.'], ['bol', 'Just one. I bet they feel pretty alone right now.'], ['joop', 'Poor thing.']],
  luchten: [['prul', 'We are going to give the hat some air.'], ['sjaan', 'Why, does it smell?']],
  hand: [['kaat', 'Come on. I knew you were there.']],
  wandeling: [['kaat', 'Your hands are so cold.'], ['kaat', 'It\'s a hundred and twelve steps to Grandma\'s. I count them when I don\'t want to think.'], ['kaat', 'Are you mad at me?', [['(Squeeze her hand.)', 1, 'Me too. But not at you.'], ['(Do nothing.)', 1, 'That\'s okay. You can be.']]], ['kaat', 'Sometimes you know something, and then you say the wrong thing.'], ['kaat', 'It\'s not lying. But it\'s not very nice, either.']],
  deur: [['kaat', `A hundred and twelve. Good night, ${MI}.`]],
  betalen: [['mina', 'So? Put them down. One bean for each of them.']],
  bonen: { nul: [['mina', 'Nobody? Did you even look?']], een: [['mina', `Just one? So ${PR} was right. That's boring.`]], meer: [['mina', `That many? ${PR} said there was one!`]] },
  mama: [['mina', 'And Mom?', [['White.', 1, 'Oh. So she doesn\'t know anything. Well. Good.', 'wit'], ['She wasn\'t sure.', 1, 'She\'s always sure. She counts everything twice.', 'twijfelde'], ['Ask her yourself.', 1, 'That\'s what grown-ups say when it\'s bad.', 'vraag']]]],
  mamazwart: 'So Mom knows something.', // in plaats van "And Mom?", als je bij haar net een zwarte legde
  mamawit: 'White? You just put a black one there.', // in plaats van het antwoord op "White.", als je bij haar een zwarte legde
  ruil: [['mina', `You get something too. When the lights went out, I looked at ${TR}. Her chair was empty.`], ['mina', 'And her glass was still full.'], ['gloop', 'Your mom gave me a kiss.'], ['mina', 'That one was mine.'], ['mina', 'You can keep it. I\'ll get another one tomorrow.']]
};
D.LOS.n3_EN = { been: 'Down, Bobble.', betrapt: `${MI}. Bed.`, joop: `${JO}, could you lift your feet?`, schenk: 'Who wanted more milk?', wagen: 'Is this thing rolling by itself now?', handlos: 'Come on. Give me your hand.', vooruit: `${MI}?`, luik: 'There\'s a cat door. It\'s a little smaller than me.' };
D.TAFELS_EN = {
  naam: { truus: 'Iron Toes', bol: 'Clogs', joop: 'Rubber Boots', sjaan: 'Wet Slippers', kaat: 'Good Boots', prul: PR, fenna: 'Rope Around the Ankle', gloop: 'Gloop', mina: MI },
  kort: { truus: TR, bol: BO, kaat: 'Mom', joop: JO, fenna: FE, sjaan: SJ },
  begin: 'Nine o\'clock.', opnieuw: 'The hat is still there.',
  tip: { hoed: 'Push the hat under the hand. Hold E to go flat and slip underneath.', vloer: 'A bean is rolling away. Crawl over it to grab it.', buik: 'The bean is in your belly. Q: into the hat.', ver: 'Too far. Get closer to the hat.', voet: 'A foot is coming. Hold E to stay flat, or move.', wagen: 'Crawl under the cart.', rem: 'Did her slippers stop? Hold E to brake.', bank: 'Arrows: pick a shoe. W is white, Z is black.' },
  knop: { e: 'Hold: flat', rem: 'Hold: brake', q: 'Spit', verder: 'Next' }, bankknop: { wit: 'White', zwart: 'Black', klaar: 'Done' }, dit: 'Enter'
};
// DE STAMMEN EN DE KAR. Zelfde sleutels als D.DUWEN
D.DUWEN_EN = {
  doel: { een: 'Push the logs off the road', twee: 'Careful, this one is on the slope', kar: 'Crawl under the cart, at the arrow', rit: 'Get the cart down the hill' },
  tip: { lopen: ['WASD', 'walk and push'], plat: ['E', 'hold: go flat'], onder: ['E', 'crawl under. Then hold E to brake'], rem: ['E', 'hold: brake'], los: ['E', 'let go: speed up'], verder: ['E', 'next'] },
  kaat: {
    berm: ['Forty-eight cabbages, and one less log.', 'Two. Now the cart can get through.'], modder: ['That one\'s staying there. Still forty-eight.'], pas: ['Gloop? It\'s coming this way.', 'Here comes another one.'], kool: ['Forty-two, Gloop!'], koolweer: ['Same six. They were already flat.'],
    plat: ['It rolled right over you. Once.', 'Twice.', 'Three times. Doesn\'t that hurt?', 'I stopped counting. I never do that.'], vrij: [`The road's clear. Now for ${TE}.`], bocht: ['Brake! Those are my cabbages!'], zak: ['That was one sack of flour.', 'Two sacks.', 'Three. Now it\'s empty.'], kip: [`That's ${D.NAMEN_EN.kip || 'Gerda'}. What is she doing here?`],
    goed: ['Well, look at that. Still forty-eight.'], klaar: ['Forty-two. But the cart\'s here.'], wit: ['You\'re all white, Gloop.'] },
  teun: { slaap: ['I\'m not lying still. I\'m waiting for the road...', 'It\'ll clear up by itself...'], hard: ['Keep left...', 'Whoa, horse...', 'We don\'t have a horse...'], zacht: ['Are we there yet?', 'Is this the mill?', 'Why did we stop?'], weer: ['Then I\'ll just go back to...', 'Oh. Okay...'], hobbel: ['Hm.', 'Bump...'] },
  gloop: { zacht: ['Almost.', 'Not yet.', 'Go back to sleep.'] }
};

D.BOEK.vrij6 = {
  vraag: { vanavond: 'Where is everybody going tonight?', bonen: 'What do five people know?' },
  weet: {
    vanavond: { bord: 'There is no meeting. The council will attend it at nine.', sjaan: `${SJ} is closed tonight. She said something about six chairs.`, lou: `${SJ} asked Lou to play somewhere else tonight.`, opgelost: 'They\'re all at the inn.' },
    bonen: { kwart: `${KA}: "Quarter past eleven. And then the lights went out."`, kaars: `${SJ} lights her candle at nine. By one, it's burned down.`, weg: `${SJ} lit her candle at the party after I left.`, uitslag: `${PR}: "Five white. One black."`, stoel: `${MI}: "Her chair was empty. And her glass was still full."` } },
  hoed: 'The hat, the last time I saw it', // bij de tekening
  hulp: { riek: `${RI} can't thread her needles. By the orchard.`, cora: `${D.NAMEN_EN.cora} has a goat that won't move. At the dairy.`, teun: `${TE} has sacks to stack. At the mill.` }
};
D.VAKJE6 = { truus: `${MI}: "Her chair was empty."`, prul: '"One black." I saw five.' }; // nieuwe zinnen op de verdachtenpagina

// Bij geen van beide een `na`: over de bonen kan Gloop niets vragen, want hij was er zogenaamd niet
Object.assign(D.RAAR, {
  vergadering: { dag: 6, a: '"Tonight there is NO meeting."', b: '"The council will attend it at nine."', vraag: 'Attend what?' },
  bonen: { dag: 6, a: 'My drawing of the hat. Five black, one white.', b: `${PR}: "Five white. One black."`, vraag: 'Did he look in the same hat?' }
});

D.OPVANG6 = [
  { id: 'bloemen', wie: ['otis', 'nell'], g: [['otis', `What kind of flowers does ${RI} like? I'm asking for a friend.`], ['nell', 'The ones that smell. She can\'t see the others.'], ['otis', 'Good move.']] },
  { id: 'stoep', wie: ['ivo', 'truus'], g: [['ivo', 'Done. That\'s the cleanest step in the village. I mean, probably.'], ['truus', 'It was clean yesterday.'], ['ivo', 'Yes. That was me.']] }
];
}

// ---- klaarzetten voor het spel: een stam in plaats van twee, en de nacht in dezelfde lijsten als de Nederlandse
{ const { teun: TE, kaat: KA, mina: MI, prul: PR } = D.NAMEN_EN, V = D.GESPREK.vrij6;
  V.teunpad = [['gloop', `${TE}, there's a log on the road.`], ['teun', 'I know. I\'m waiting for it to leave...'], ['gloop', 'How long does that take?'], ['teun', 'No rush. It\'s pretty comfortable here...']];
  V.kolen = [['kaat', 'What are you going to do with that log?'], ['gloop', 'Push it off the road.'], V.kolen[2]];
  Object.assign(D.GESPREK.n3, D.GESPREK.n3_EN, { teunpad: V.teunpad, kolen: V.kolen, karbeneden: V.karbeneden, kaathek: V.kaathek }); Object.assign(D.LOS.n3, D.LOS.n3_EN, { bord: V.bord[0], bord2: V.bord[1] });
  D.DUWEN_EN.doel.enkel = 'Push the log off the road'; D.DUWEN_EN.kaat.berm = ['Forty-eight cabbages, and one less log.']; D.TAFELS_EN.tip.volg = 'Crawl after the hat.';
  D.DOEL.n3 = { ...D.DOEL.n3, n3Strik: [`Go to ${MI}`, 'On a barrel, behind the inn.'], n3Hoed: ['Go through the cat door', 'The hat is on its way under the table.'], n3Loop: [`Walk home with ${KA}`, 'Not too fast, not too slow.'], n3Hand: [`Take ${KA}'s hand`, 'She\'s waiting for you.'], n3Bonen: [`Tell ${MI} what you saw`, 'One bean for each of them.'], n3Slaap: ['Go to your hole', 'It\'s late.'] };
  Object.assign(D.BOEK.n3, { kwart: D.BOEK.vrij6.weet.bonen.kwart, kaars: D.BOEK.vrij6.weet.bonen.kaars, weg: D.BOEK.vrij6.weet.bonen.weg, bonen: D.BOEK.vrij6.weet.bonen.uitslag, stoel: D.BOEK.vrij6.weet.bonen.stoel });
  D.N3EIGEN = { luik: [V.luik || D.LOS.n3_EN.luik], psst: 'Psst. Here. By the window.', slaap: D.DOEL.n3.n3Slaap, hoed: D.BOEK.vrij6.hoed };
  Object.assign(D.TALEN.en.zinnen, { 'door het luik': 'go through the cat door', 'bij het raam': 'at the window', 'hand pakken': 'take her hand', knijpen: 'squeeze her hand', bekijken: D.TALEN.en.zinnen.bekijken || 'look at it' });
  void PR; }
}
