// Bron: gesprekken/engels/dag-10-en.js. Dag 10, vrij: "Ask her. Ask him."
if (D.RAAR) {
// DAG 10, VRIJ: "Ask her. Ask him.", 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-10.md, versie 2, en N5.md. Laden NA engels/dag-9-en.js. Nog niet gezien door Thijs.
// Nacht 5 heet hier n5_EN: zelfde sleutels als D.GESPREK.n5 in 39-nacht-05.js. Wat daar bij dag 10 hoorde (schuld, sliep, poetsen, oogst en verder) staat in dag-11-en.js.
//
// DRIE TREKJES, NIET BREKEN. Bun zegt "really" alleen als het niet waar is. Ted: ogen wijd open = niet waar, half dicht = waar. Piffle: handschoen strak = niet waar.
// Het kaartspel heet Crows. Een kool is een cabbage, een kraai een crow.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, otis: OT, cora: CO, lou: LO, wim: WI } = D.NAMEN_EN;

D.GESPREK.vrij10 = {
  // ---- DE OCHTEND: Mina in de deur van het hok, met iets achter haar rug. Voor "Oh." slikt Gloop het door
  hars: [['mina', 'Here. Don\'t swallow it.'], ['gloop', 'What is it?'], ['mina', 'Resin. It was stuck under my table all winter.'], ['gloop', 'Oh.'], ['mina', 'You swallowed it. Okay. Then walk up that wall.']],
  // je hangt aan het plafond, met een plank in je buik
  dak: [['kaat', 'Left. Your other left.'], ['gloop', 'I\'m upside down.'], ['kaat', 'Then it\'s the first one.']],
  dakmis: [['kaat', 'That board is keeping the sun out. The rain\'s coming in over there.']], dakmis2: [['kaat', 'The hole\'s right next to it, Gloop.']], dakkip: [['kaat', 'Why is that chicken standing still?']], // je drupt op een kip
  dakklaar: [['kaat', 'Two holes, two boards. Good. Now I can\'t see a thing.']], // donker, alle kippen slapen
  daklicht: [['prul', 'We are here to inspect the roof. Is it always this dark in... Oh.'], ['gloop', 'They\'re just chickens.'], ['prul', 'We are not afraid of chickens.'], ['kaat', `Two holes, ${PR}. Both closed. So is the door, in a minute.`], ['prul', 'Two holes, both closed. We will write it down.']], // hij staat in de deur met zijn lamp. Bij "not afraid" handschoen strak en een stap achteruit. Bij "write it down" hoed omhoog, en hij schrijft het ook op
  // Kate zit op haar kussen, een kip klimt op haar hoed. Haar hand voelt veren, klopt twee keer, zakt weer
  kussen: [['gloop', 'There\'s a chicken on your hat.'], ['kaat', 'There always is. I don\'t even feel it anymore.'], ['gloop', 'Do you sleep in here?'], ['kaat', `When ${MI}'s at my mother's. At home, something creaks, and I think she's out of bed.`], ['kaat', 'And then I remember she\'s not home. In here, I just hear chickens.'], ['kaat', `Don't tell ${MI}. She thinks I enjoy the quiet.`]],

  // ---- HET TOUWTJE: drie keer doorgeven. Ze staan naast elkaar en horen alles
  // touw1.wakker: na Kates zin, voor de keuze. Zijn ogen schieten wijd open, er zit stro op zijn wang
  touw1: { vraag: [['kaat', `Tell ${TE} his cart's in the way.`], ['gloop', 'He\'s right next to you.'], ['kaat', 'I can see that.']], wakker: [['teun', 'I wasn\'t asleep.'], ['gloop', 'There\'s straw on your cheek.']], keus: ['Your cart\'s in the way.', 'She says good morning.', 'She says it\'s a great spot.'],
    precies: [['teun', 'Tell her I\'ll move it. Right after I...'], ['kaat', 'Tell him now.']], aardig: [['teun', 'Did she? That\'s new. Tell her good morning back...'], ['kaat', 'Tell him his cart\'s still in the way.']], andersom: [['teun', 'It is, isn\'t it? I thought so, too.'], ['kaat', 'Gloop.']] },
  // RESERVE, niet verplicht: het dagplan heeft één keer doorgeven (touw1). touw2 en touw3 alleen als je ze zelf nog eens aanspreekt
  touw2: { vraag: [['teun', 'Tell her the roof looks good.']], keus: ['He says the roof looks good.', 'He says you did a great job.', 'He says it\'s still leaking.'],
    precies: [['kaat', 'Tell him he\'s looking at the wrong roof.'], ['teun', 'Oh. Well, that one looks good, too...']], aardig: [['kaat', 'I didn\'t do it. You did.'], ['teun', 'Then tell yourself, Gloop.']], andersom: [['kaat', 'Where?'], ['teun', 'I didn\'t say that.'], ['kaat', 'Tell him I heard what he said.']] },
  touw3: { vraag: [['kaat', 'Tell him thanks for the boards. And that I counted them.']], keus: ['Thanks for the boards. She counted them.', 'She\'s really happy with them.', 'She says you\'re one short.'],
    precies: [['teun', 'Two, right?'], ['kaat', 'Tell him two is correct.']], aardig: [['teun', 'Happy? How could you tell?'], ['kaat', 'Tell him I counted them. That\'s all I said.']], andersom: [['teun', 'One short? But I counted them. Twice. I never count anything twice...'], ['kaat', 'Two, Gloop. There were two.']] }, // Teds ogen zijn hier steeds half dicht: het is waar

  // ---- WAT GEBEURDE ER DRIE JAAR GELEDEN? Eerst een dichte deur. Vraag je nog eens, dan de getallen
  waaromkaat: [['gloop', `Why don't you just talk to ${TE}?`], ['kaat', 'It\'s been three years. Ask him why.']],
  waaromteun: [['gloop', `Why doesn't ${KA} talk to you?`], ['teun', 'It\'s been three years. Ask her why...']],
  waaromkaat2: [['gloop', 'He says to ask you.'], ['kaat', 'Of course he does. I brought him ten sacks of grain. He paid me for seven.'], ['gloop', 'What did he say?'], ['kaat', '"The scale says so." And I say I don\'t count wrong.']],
  waaromteun2: [['gloop', 'She says to ask you.'], ['teun', 'She brought ten sacks. I carried them in myself...'], ['gloop', 'But you paid for seven.'], ['teun', 'The scale said seven. That\'s what a scale is for...']],

  // ---- WEGEN. Gloop alleen. Links het graan, rechts de gewichten. weegrecht = tien tegen tien, weegleun = hij duwt rechts
  weeg: [['gloop', 'Grain on the left, weights on the right.']],
  weegrecht: [['gloop', 'Ten sacks, ten weights. It hangs straight.']],
  weegkip: [['gloop', 'A chicken sat down on the right side. Now it\'s going down.']], // hint
  weegduw: [['gloop', 'I\'m pushing. Now it only needs nine.']],
  weegzeven: [['gloop', 'And now it needs seven.']],
  // VOORDOEN aan Ted: GEEN TEKST. Hij kijkt naar de schaal, dan naar jouw puntje op de rand, en valt heel snel in slaap met zijn ogen wijd open
  zegkaat: [['gloop', 'I think somebody leaned on the scale.'], ['kaat', 'I know.'], ['gloop', 'Then why don\'t you say so?'], ['kaat', 'Seven, eight, nine. I\'d like him to say it.']], // ze telt haar kippen

  // ---- CROWS, op een kist naast het hok. Drie regels, één potje van twee rondes. De bonen legt Sal vannacht uit
  kraaien: [['mina', 'You get a cabbage and a crow. Put one down. Always say "cabbage."'], ['gloop', 'Even if it\'s a crow?'], ['mina', 'Especially if it\'s a crow.'], ['mina', 'If you don\'t believe somebody, you knock.'], ['bol', 'And whoever\'s wrong has to say something true. That\'s the house rule, actually.'], ['mina', `${BO}, put one down.`]],
  gloopwaar: [['mina', 'Wrong! Now you have to say something that\'s true.', [['I miss the inn.', 1, 'I knew that already. But it counts.'], ['I swallowed your resin.', 1, 'I was there, Gloop. But okay. It counts.'], ['I\'m scared of the vote.', 1, 'Me too. And I don\'t even get to vote.']]]],
  druip: [['mina', 'You\'re dripping. So you\'re lying.'], ['gloop', 'I\'m always dripping.'], ['mina', 'Yeah. But they don\'t know that.'], ['bol', 'Who doesn\'t?'], ['mina', `The chickens. Your turn, ${BO}.`]],

  // vraag je naar het brood op de kist. Het tikt als een deur
  brood: [['bol', 'Go ahead, have some. It\'s fresh. Really fresh.'], ['gloop', 'It sounds like a door.'], ['bol', 'That\'s the crust. Do you have teeth?'], ['gloop', 'No.'], ['bol', 'See? No problem.']],
  // wie je gisteren beschuldigde, is vandaag kortaf. Eén ballon, daarna geen losse praatjes
  kortaf: { sjaan: 'We\'re closed. For you.', prul: 'You may file a complaint. We will not read it.', kaat: 'I\'m counting. Go away.', bol: 'I\'m not mad. I\'m just standing over here.', truus: 'Busy.' },

  // ---- KLUSSEN
  corawerk: [['cora', 'I want to know what this goat weighs. She doesn\'t!'], ['gloop', 'She\'s already on the scale.'], ['cora', 'And now she won\'t get off. Bet you a cheese you can\'t move her.']],
  corawerkklaar: [['cora', 'A hundred and sixty-one pounds! And you moved her. That\'s one cheese for you.'], ['gloop', 'I didn\'t bet anything.'], ['cora', 'I know. I lost all by myself.']],
  louwerk: [['lou', 'There\'s a hole in my accordion. I can\'t leave tomorrow with an accordion that wheezes.'], ['gloop', 'Keep playing. I\'ll feel where the air comes out.']],
  louwerkklaar: [['lou', 'It works. One of the notes sounds like you now.'], ['gloop', 'Should I take it out?'], ['lou', 'No. I\'ll play around it. Or I won\'t.']],

  // ---- DE AVOND: kaartavond. Je zit op je krat bij het open raam. De klok slaat negen
  glas: [['prul', 'It is nine o\'clock. We are dealing.'], ['gloop', 'Who\'s that glass for?'], ['sjaan', 'Who do you think it\'s for, hon?'], ['teun', `Tell ${KA} it's card night.`], ['gloop', 'Should I tell her that her glass is already full?'], ['teun', 'Tell her we... no. Just tell her it\'s card night.']],
  slaapt: [['gloop', `${TE} says it's card night.`], ['kaat', `Tell ${TE} I'm asleep.`], ['gloop', 'You\'re talking.'], ['kaat', 'So does he, in his sleep.'], ['gloop', 'They poured you a glass.'], ['kaat', 'A full one?'], ['gloop', 'Yes.'], ['kaat', 'What a waste.']], // ze trekt haar hoed over haar ogen
  slapen: [['gloop', 'Who washes a cart that isn\'t theirs?']], // na de nacht
  slapenniet: [['gloop', 'Her glass is still full.']] // nacht overgeslagen
};

// ---- NACHT 5: je bent Kate. Zelfde sleutels als D.GESPREK.n5
D.GESPREK.n5_EN = {
  binnen: [['sjaan', `${KA}? Do you still remember the way?`], ['bol', 'Sit down, sit down. It\'s clean. Well. In the middle.'], ['teun', `Hi, ${KA}.`, [[`Hi, ${TE}.`, 0, 'Did she say that... to me?'], [`Tell ${TE} I can hear him.`, 1, 'That\'s more than last year.'], ['(Nod.)', 1, 'That\'s more than last year.']]], ['prul', 'Is something wrong with the cabbages? No? Then you are just sitting here. That is allowed, of course.'], ['sjaan', `Didn't you bring any beans? Then borrow eight from ${TE}. One bean is one hour of work, remember?`], ['teun', 'I already counted them out for her.']],
  regels: [['sjaan', 'A cabbage or a crow, face down, and you always say "cabbage." Or did you forget?'], ['prul', 'You may knock once every round. Whoever is wrong pays a bean and says something true.'], ['sjaan', 'And if nobody knocks on a crow, it takes a bean from the bowl. Who\'s first?'], ['bol', 'We never knock on each other. We know each other too well, actually. We might as well be knitting.']],
  speel: [['sjaan', 'So now you remember. Are you playing, or are you just sitting?', [['I\'m playing.', 1, 'Then watch your beans.', 'speel'], ['I\'m just sitting.', 1, 'That\'s fine. Do you want a cushion?', 'zit']]]],
  waar: {
    teun1: [['teun', 'I pull that chair out every week. That way, it looks like you could just...'], ['prul', `We thought ${SJ} did that.`], ['sjaan', `And I thought it was ${BO}.`]],
    // Ogen half dicht. Drie keuzes na "Two sacks.". [Three.] alleen als je overdag de getallen hoorde. Er gaat nergens een oogje open. Bij twee blijft het zo, bij drie schenkt Sal in
    teun2: [['teun', `It was my thumb, ${KA}. On the scale.`, [['How many?', 1, 'Two sacks.'], ['(Say nothing.)', 1, 'Two sacks.']]]],
    teun2keus: { knop: ['Two.', '(Say nothing.)', 'Three.'], twee: [['teun', 'Two. Yeah.']], stil: [['teun', 'Three.']], drie: [['teun', '...Three. You always knew.']] },
    bol1: [['bol', 'I eat standing up. That way, it doesn\'t actually count as eating alone.'], ['teun', 'What do you eat?'], ['bol', 'A sandwich, by the window. Sometimes I wave at somebody. So it looks like I\'m on my way out.']],
    bol2: [['bol', `You laughed the other day, ${KA}. Was it the joke, or was it my hat?`, [['The joke.', 1, 'Oh. Well. Then I\'ll keep it.', 'grap'], ['The hat.', 1, 'I thought so, actually.', 'muts'], ['(Say nothing.)', 1, '', 'stil']]]],
    prul1: [['prul', 'We read the complaints in the evening. If we read them at noon, we cannot nap.'], ['sjaan', 'Are there that many?'], ['prul', 'One, today. About the duck. We wrote it ourselves.']],
    prul2: [['prul', 'Seven years ago, we voted for ourselves. We were still nervous.'], ['bol', `I voted for you, too, ${PR}.`], ['prul', 'Oh. Nobody has ever told us that.']] },
  kaat1: [['teun', 'Now she has to say something. It doesn\'t have to be long. As long as it\'s true...', [['I sleep with the chickens.', 1, 'Tell her I know. I can see her lamp.'], ['I don\'t miss anybody here.', 0, '']]]],
  kaat2: [['bol', `One more time, ${KA}. Sorry. I always think this is the hardest part.`, [['I\'m not angry. I\'m tired.', 1, 'We could have asked, actually.'], ['I\'m sleeping fine.', 0, 'Oh. Yes. That\'s what I always say, too.']]]],
  moe: [['sjaan', `Are you tired, ${KA}? Give me that glass. Why don't you stay until your coat's dry?`]],
  // VERPLICHT, hoe je ook speelde. Bij 'ja' gaat Ted rechtop zitten, maar geen wijd open ogen
  kar: [['teun', `Tell ${KA} it was nice of her. About the cart.`], ['sjaan', `What cart, ${TE}?`], ['teun', 'Mine. The night of the party, I wanted to lie down in it. It wasn\'t there.'], ['teun', 'In the morning it was. Scrubbed. Rain doesn\'t scrub.'], ['teun', `I thought: that's ${KA}. She doesn't say sorry. She gets a bucket.`, [[`Tell ${TE} he's welcome.`, 1, 'I knew it. I sat next to it all morning. Not in it. Next to it.', 'ja'], [`Tell ${TE} it wasn't me.`, 1, 'Oh. Well. Then it was somebody else with a bucket.', 'nee'], ['(Say nothing.)', 1, 'Never mind. It was just nice to think so.', 'stil']]]],
  // VERVALLEN sinds 26 december: lantaarns en droom. Na de zin over de kar wordt het zwart, je hoort alleen de haan. Kate wordt nooit wakker. Het ei zit de volgende ochtend altijd in haar hoed, zonder tekst
  lantaarns: [['prul', 'A lady does not walk alone in the dark. We will go first.'], ['prul', 'There. Two lanterns. Now you can see the holes.'], ['prul', `I had a nice time, ${KA}. We did, I mean. Good night.`]],
  droom: [['kaat', 'Eight on the perch, one on my head. That\'s nine. I\'m dreaming this.']]
};
D.LOS.n5_EN = {
  oefenMina: 'Cabbage.', oefenBol: { kool1: 'Cabbage.', kool2: 'Actually, just a cabbage.', kraai1: 'Really a cabbage.', kraai2: 'It\'s actually really a cabbage.' },
  oefenwaarMina: 'There\'s a hole in my pocket. That\'s why I trade so fast.', oefenwaarBol: 'I eat dough. Raw. Pretty often.', goedgezien: 'How did you see that? No, don\'t tell me.',
  telt: 'Eight... nine...', mina: `${MI}?`,
  teunlegt: ['Cabbage...', 'Cabbage. Yeah.', 'That\'s a cabbage. I think...', 'Cabbage. Whose turn is it?'],
  bollegt: { kool: ['Cabbage.', 'Actually, just a cabbage.', 'Cabbage. Again, actually.'], kraai: ['This is really a cabbage.', 'It\'s actually really a cabbage.', `Really a cabbage, ${KA}.`] },
  prullegt: ['We are playing a cabbage.', 'A cabbage. We are known for it.', 'A cabbage, naturally.', 'Cabbage.'],
  omdraaien: 'For anyone who hasn\'t been here in a while.',
  klop: { teun: 'Knock, knock...', bol: `You're sweating, ${KA}. I'm knocking!`, prul: 'We see a drip. We are knocking.' },
  kloptniet: { teun: 'She\'s just warm...', bol: 'No, no. I\'m not falling for that again.', prul: 'We are leaving that drip alone.' },
  waarheid: 'Want another one? Makes it easier to talk.', krijt: 'Out of beans? Want me to write it down?',
  stoel: { teun: ['It\'s been ready for a while, that chair...', 'Sit down. Or stand. That\'s fine, too...'], bol: ['I just wiped it off. Again.', 'Sit down first. Then we\'ll talk. Or not.'], prul: ['We are waiting for one more player.', 'No rule says you have to sit. But you may.'], sjaan: [`Your chair's over there. Next to ${TE}, remember?`, 'Do I have to carry you?'] },
  bolstil: `${BO} drinks from an empty glass.`, kijktniet: 'Nobody looks at you.', haan: 'Cock-a-doodle. Drip.',
  prulloop: [`This way, ${KA}. Follow the light.`, `Careful, ${KA}. There is a hole here. We think.`]
};
D.DOEL.n5_EN = {
  n5Hoed: [`Borrow ${KA}'s hat`, 'She checks if there\'s something on her head. Feathers will do.'], n5Tafel: ['Play cards at the inn', 'Watch the others. They\'re watching you, too.'], n5Zit: [`Sit down next to ${TE}`, 'That chair is free. It\'s dusty.'],
  n5Prul: [`Walk with ${PR}`, 'He\'s taking you home. He thinks that\'s how it\'s done.'], n5Terug: [`Bring back ${KA}'s hat`, 'The rooster crows as long as he sees light.']
};
// Ook vervallen: n5Prul, n5Terug, D.LOS.n5_EN.prulloop en hieronder `klaar`
D.NACHTREGELS5_EN = { kip: 'First I swallow a chicken, from down on the floor. Then I put it on her head.', donker: 'It was dark outside, too. One more time.', klaar: 'She\'s asleep again. Her hat is back on.', leeg: 'I have nothing to trade. The chickens are down on the floor.' };

// HET KAARTSPEL ZELF: zelfde sleutels als D.KRAAIEN in 54-kraaien.js
D.KRAAIEN_EN = {
  naam: { teun: TE, bol: BO, prul: PR, sjaan: SJ },
  zin: {
    teun: [[['Cabbage.', 'Let\'s say cabbage.'], ['Cabbage. Yeah.', 'A cabbage, I think...']], [['Cabbage.', 'Let\'s say cabbage.'], ['Cabbage. Yeah.', 'A cabbage, I think...']]],
    bol: [[['Cabbage.', 'A cabbage.'], ['Actually, just a cabbage.', 'Another cabbage, actually.']], [['Really a cabbage.', 'This is really a cabbage.'], ['Actually, this is really a cabbage.', 'It\'s actually really a cabbage.']]],
    prul: [[['We are playing a cabbage.', 'A cabbage, naturally.'], ['A cabbage. We are known for it.', 'We are sticking with cabbage.']], [['We are playing a cabbage.', 'A cabbage, naturally.'], ['A cabbage. We are known for it.', 'We are sticking with cabbage.']]] },
  waar: {
    teun: ['I pull that chair out every week. That way, it looks like you could just...', `It was my thumb, ${KA}. On the scale.`],
    bol: ['I eat standing up. That way, it doesn\'t actually count as eating alone.', `You laughed the other day, ${KA}. Was it the joke, or was it my hat?`],
    prul: ['We read the complaints in the evening. If we read them at noon, we cannot nap.', 'Seven years ago, we voted for ourselves. We were still nervous.'] },
  naTeun: [['How many?', 'teun', 'Two sacks.'], ['(Say nothing.)', 'teun', 'Two sacks.']],
  naTeun2: [['Two.', 'teun', 'Two. Yeah.', 0, 'twee'], ['(Say nothing.)', 'teun', 'Three.', 0, 'drie'], ['Three.', 'teun', '...Three. You always knew.', 0, 'drie']], // de laatste alleen als je de getallen hoorde
  schenkt: `${SJ} pours. For all four of you. Nobody picks up their cards.`,
  naBol: [['The joke.', 'bol', 'Oh. Well. Then I\'ll keep it.', 0, 'grap'], ['The hat.', 'bol', 'I thought so, actually.', 0, 'muts'], ['(Say nothing.)', '', `${BO} drinks from an empty glass.`, 0, 'stil']],
  jij: [[['I sleep with the chickens.', 'teun', 'Tell her I know. I can see her lamp.'], ['I don\'t miss anybody here.', '', 'Nobody looks at you.', 1]],
    [['I\'m not angry. I\'m tired.', 'bol', 'We could have asked, actually.'], ['I\'m sleeping fine.', '', 'Nobody looks at you.', 1]]],
  vaker: 'How much truth can a person take on one glass?', jijvraag: 'You were wrong. Say something that\'s true.',
  binnen: [['sjaan', `${KA}? Do you still remember the way?`], ['', `${BO} wipes off the chair. It's still dusty.`], ['teun', `Hi, ${KA}.`]],
  dag: [[`Hi, ${TE}.`, '', '', 1], [`Tell ${TE} I can hear him.`, '', ''], ['(Nod.)', '', '']],
  binnen2: [['teun', 'That\'s more than last year.'], ['sjaan', `No beans? Then borrow eight from ${TE}.`], ['sjaan', 'One bean is one hour of work, remember?']],
  regelkop: 'Crows', regels: ['Every round, everybody has a cabbage and a crow.', 'Put one face down. You always say "cabbage."', 'Once a round, you can knock on someone you don\'t believe.', 'Whoever is wrong pays a bean and says something true.', 'If nobody knocks on a crow, it takes a bean from the bowl.'],
  open: 'Everything face up. For anyone who hasn\'t been here in a while.', breien: 'We never knock on each other. We might as well be knitting, actually.', speel: `Are you playing, ${KA}?`, speelkeus: ['I\'m playing.', 'I\'ll watch this round.'], moe: `Are you tired, ${KA}?`, moe2: `${SJ} takes your glass. The cards are done.`,
  gelooftniet: { teun: `You always drip, ${KA}.`, bol: `Actually, you always drip, ${KA}.`, prul: `We know by now. You always drip, ${KA}.` },
  uitleg: 'You drip when you lie. Hold Space when somebody turns to look at you. Let go in between.', oefen: 'saw you drip. The first time doesn\'t count.', oefenuit: 'Caught. The first time is free.', nietgeloofd: 'Nobody falls for your drip. That costs a bean.',
  kieszelf: 'Pick one yourself: arrow keys, number, or mouse.',
  tel: 'I\'m counting the beans.', tellaatst: 'That was the last round. I\'m counting the beans.', telnaam: KA, getal: ['Zero', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen'],
  telwinst: `for ${KA}. You started with eight. So you're ahead.`, telgelijk: `for ${KA}. Exactly what you started with.`, telverlies: `for ${KA}. You started with eight.`,
  kar: [['', `${PR} gets his coat and leaves. ${BO} stays a little longer.`], ['teun', `Tell ${KA} it was nice of her. About the cart.`], ['sjaan', `What cart, ${TE}?`], ['teun', 'Mine. The night of the party, I wanted to lie down in it. It wasn\'t there.'], ['teun', 'In the morning it was. Scrubbed. Rain doesn\'t scrub.'], ['teun', `I thought: that's ${KA}. She doesn't say sorry. She gets a bucket.`]],
  karkeus: [[`Tell ${TE} he's welcome.`, 'teun', 'I knew it.', 0, 'ja'], [`Tell ${TE} it wasn't me.`, 'teun', 'Oh. Well. Then it was somebody else with a bucket.', 0, 'nee'], ['(Say nothing.)', 'teun', 'Never mind. It was just nice to think so.', 0, 'stil']],
  goed: 'A crow. Good eye.', mis: 'A cabbage. Wrong knock.', gezien: 'saw you drip. It was a crow.', erin: 'fell for it. It was a cabbage.', stil: 'Nobody knocks.', pikt: 'Your crow takes a bean.', niets: 'A cabbage. Nothing happens.',
  vraagklop: 'Who don\'t you believe?', vraagleg: 'What do you play?', niemand: 'Nobody', kool: 'Cabbage', kraai: 'Crow', inhouden: 'hold it in', druppen: 'drip', vast: 'Space', verder: 'E', ronde: 'Round', van: 'of', boek: 'Book', dicht: 'B: close', vandaag: 'Today', vanavond: 'At the table',
  // het boekje: alleen wat je zag en hoorde. Alleen regels tonen die de speler echt meemaakte
  dagboek: [`${TE}: "I wasn't asleep." Eyes wide open, straw on his cheek.`, `${TE} sighed. "She brought ten sacks." Eyes half closed. ${KA} says ten, too.`, `${BO}: "Really a cabbage." It was a crow.`, `${BO} kneaded. "Actually, just a cabbage." It was a cabbage.`, `${PR}: "We are not afraid of chickens." Tight glove, one step back.`, `${PR} pushed up his hat. "We will write it down." He did.`, `${MI}: "You're dripping. So you're lying. But they don't know that."`],
  zag: { teun: [['Eyes half closed', 'Sighed, eyes half closed'], ['Eyes wide open', 'Sighed, eyes wide open']], bol: [['"Cabbage"', '"Actually," kneading'], ['"Really"', '"Actually really," kneading']], prul: [['Sat still', 'Pushed up his hat'], ['Tight glove', 'Hat up, tight glove']] }
};
D.BOEK.vrij10 = {
  vraag: { drie: 'What happened three years ago?', kar: 'Who washes a cart that isn\'t theirs?' },
  weet: {
    drie: { kaat: `${KA} brought ten sacks. She doesn't count wrong.`, teun: `${TE} paid for seven. The scale said so.`, schaal: 'Ten sacks, ten weights. The scale hangs straight.', duw: 'If I push on the right, it only needs seven.', voordoen: `I showed ${TE}. He fell asleep. With his eyes open.`, zegkaat: `${KA} knows. She'd like him to say it.`, duim: `${TE}: "It was my thumb, ${KA}. On the scale."` },
    kar: { weg: `${TE}'s cart was gone, the night of the party.`, schoon: 'In the morning it was back. Scrubbed. Rain doesn\'t do that.', dank: `${TE} thought it was ${KA}.` } },
  hulp: { cora: `${CO}'s goat won't get off the scale. At the mill.`, lou: `${LO}'s accordion has a hole in it.` }
};
D.BOEK.n5_EN = {
  teun1: `${TE}: "I pull that chair out every week."`, teun2: `${TE}: "It was my thumb, ${KA}. On the scale."`, bol1: `${BO}: "I eat standing up."`, bol2: `${BO}: "Was it the joke, or was it my hat?"`,
  prul1: `${PR}: "We read the complaints in the evening."`, prul2: `${PR}: "We voted for ourselves. We were still nervous."`
};
Object.assign(D.RAAR, {
  kar: { dag: 10, a: `${TE}, about his cart: "It wasn't there."`, b: '"In the morning it was. Scrubbed. Rain doesn\'t scrub."', vraag: 'Who washes a cart that isn\'t theirs?' }
});
D.OPVANG10 = [
  { id: 'raad', wie: ['otis', 'prul'], g: [['otis', 'If I were mayor, I\'d put a bench here.'], ['prul', 'You did put a bench here. Eight years ago.'], ['otis', 'Good. Then somebody listened.']] },
  { id: 'cijfer', wie: ['ada', 'wim'], g: [['ada', `I read your sign, ${WI}. For the handwriting, I can't go higher than a D.`], ['wim', 'It says I\'m out to lunch.'], ['ada', 'Half the village thinks it says you\'re out of leeches.']] }
];

// Wat de bouwer erbij zette
Object.assign(D.GESPREK.vrij10, {
  krat: [['gloop', 'A bent iron hoop. And a note.']],
  geitkijkt: ['She saw me coming.', 'She digs her feet in when she\'s looking.'],
  tedlos: ['I\'m just resting my eyes. The left one first...', 'The cart\'s fine where it is...'],
  katelos: ['Two holes, two boards. I counted.', 'It\'s dry in there. They\'re almost quiet.'],
  minalos: ['My mom knocks twice on her hat. To check if there\'s a chicken.', 'Want to know a secret? I can\'t whistle.'],
  bollos: ['I\'m still at the table, actually. In my head.'],
  weegnaarteun: [['gloop', `${D.NAMEN_EN.teun}'s in the doorway.`]]
});
// De losse schermen: het dak, het hok in het donker, en Crows op de kist. Zelfde Nederlandse zinnen als in 59-dakhok.js, 49-nacht-5.js en 59-kist.js
D.PRENT5 = { 'slokken': 'swallow it', 'vastspijkeren': 'nail it down', 'lostikken': 'pry it loose', 'inhouden': 'hold it in', 'loslaten': 'let go', 'omhoog': 'up', 'tegen de muur op': 'up the wall', 'naar de muur': 'to the wall', 'naar de planken': 'to the boards', 'Spatie': 'Space',
  'Dat was mijn hoed.': 'That was my hat.', 'Mijn hoed heeft al een kip.': 'My hat already has a chicken.', 'Eén plank minder. Nee. Daar ligt hij.': 'One board short. No. There it is.',
  'de muur op': 'up the wall', 'zakken': 'lower yourself', 'opslokken': 'swallow it', 'hoed pakken': 'take the hat', 'kip neerzetten': 'put the chicken down', 'kip pakken': 'take the chicken', 'hoed terugzetten': 'put the hat back', 'ei opslokken': 'swallow the egg',
  'Eerst een kip in mijn buik. Die zet ik dan op haar hoofd.': 'First I swallow a chicken, from down on the floor. Then I put it on her head.', 'Buiten was het ook donker. Nog een keer.': 'It was dark outside, too. One more time.', 'Ze slaapt alweer. Haar hoed staat er weer op.': 'She\'s asleep again. Her hat is back on.', 'Met een lege buik valt er niets te ruilen.': 'I have nothing to trade. The chickens are down on the floor.',
  'Die hars heb ik eerst zelf geproefd.': 'I tasted that resin first. Myself.', 'Dat brood van vanochtend was van gisteren.': 'This morning\'s bread was yesterday\'s.', 'Mijn kraai pikt er een. Dat mag, als niemand klopt.': 'My crow takes one. It can, if nobody knocks.', 'Dan pik ik er een. Sorry.': 'Then I\'ll take one. Sorry.', 'Nu leg jij ook.': 'Now you play one, too.', 'Je hebt alleen je kraai nog.': 'All you have left is your crow.', 'Je druipt.': 'You\'re dripping.', 'Jij': 'You',
  'Iedereen zegt altijd kool.': 'We all say "cabbage."', 'Soms ligt er een kraai.': 'Sometimes it\'s a crow. Knock if you don\'t believe it.', 'Goed: jij krijgt een knikker.': 'If you\'re right, you get a marble.', 'Mis: jij betaalt er een.': 'If you\'re wrong, you pay one.', 'Kool is veilig.': 'A cabbage is safe.', 'Een kraai pikt een knikker.': 'A crow takes a marble.', 'Maar dan druip je. Zien ze': 'But then you drip. If they', 'dat, dan betaal jij er een.': 'see it, you pay one.',
  'Was dat een kraai? Bol, let eens op.': `Was that a crow? ${D.NAMEN_EN.bol}, pay attention.`, 'Een kool. Saai, maar eerlijk.': 'A cabbage. Boring, but honest.', 'Wie geloof je niet?': 'Who don\'t you believe?', 'Wat leg je neer?': 'What do you play?', 'Bol': D.NAMEN_EN.bol, 'Mina': D.NAMEN_EN.mina, 'Niemand': 'Nobody', 'Kool': 'Cabbage', 'Kraai': 'Crow', 'Kool.': 'Cabbage.', 'Knikkers': 'Marbles' };
}
}
