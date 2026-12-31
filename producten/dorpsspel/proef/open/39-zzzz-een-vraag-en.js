// Eén vraag per gesprek, dag 1 tot en met 3 (inhoud/bouwklaar/EEN-VRAAG-DAG-1-3.md). Zinnen van de verhaalmaker, nagelezen door de schrijver.
// Hier staan alleen nieuwe zinnen. Wie welke vraag krijgt en wat die oplevert staat in 71-vraag.js (dag 1) en 80-dag-2-en-3.js.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, riek: RI, dot: DO, ivo: IV, cora: CO } = D.NAMEN_EN;
D.EENVRAAG_EN = {
  // een keer in het hele spel, boven de knoppen, door de eerste bij wie er iets te vragen valt
  eenvraag: {
    truus: 'I\'ve got time for one thing. Then I need both hands again.',
    bol: 'You can ask me one thing. Two things and I burn something.',
    kaat: 'Make it quick, Gloop. I\'ve got time for one thing.',
    mina: 'You can ask one thing. I\'m in the middle of something.',
    prul: 'We have time for one question. We are terribly busy.',
    sjaan: 'One thing, hon. I\'ve got nine broken chairs.',
    sjaan23: 'One thing, hon. I\'ve got customers.', // op dag 2 en 3
    teun: 'One thing... then I\'m closing my eyes.',
    riek: 'One thing, dear. Then I have to sit down.',
    ander: 'One thing, then. I\'ve got plenty to do.'
  },

  // DAG 1
  // alleen als je vraagt. Voor wie het gesprek over het feest wegdrukte voordat de kip langskwam
  kipvraag: { knop: 'Did you see any chickens at the party?', mina: D.GESPREK.vrij.minakipgenoeg, bol: [['bol', 'There was a chicken under the cake table. She liked my cake more than anyone.']] },
  sjaanpraat: [['gloop', 'What do people say about me?'], ['sjaan', 'In here? Do you really want to know, hon?'], ['gloop', 'Yes.'], ['sjaan', 'Half of them say you\'re dangerous. The other half say you\'re very sorry.'], ['sjaan', 'They all agree that you\'re pink.']],
  minagrot: [['gloop', 'Do you ever play in the cave?'], ['mina', 'Sometimes. Never at night. And you didn\'t hear that from me.']],

  // DAG 2
  teun_slot: ['teun', 'I never even saw your blanket...'],
  // Thijs, 31 december: hij vroeg of de deken droog was en zei daarna dat hij hem nooit zag. Dat las als een fout van het spel. Nu hoort Gloop het zelf ook
  teunbegin: [['teun', 'Huh? What? I\'m awake!'], ['gloop', `${TE}, you were asleep. Standing up.`], ['teun', 'Oh, it\'s you, Gloop. Is your blanket dry yet?'], ['gloop', 'Almost. But how do you know it was wet?'], ['teun', 'Did I say that? Sorry, I\'m still half asleep...'], ['gloop', 'Did you bring it back?']],
  // als je hem iets wilt laten zien: hij zegt eerst wat hij ervan vindt, en dan pas haal jij je briefje erbij
  teunnu: { 1: 'Is it about your blanket? I never even saw your blanket...', '2a': 'Something else? Maybe it was on my cart. That doesn\'t mean I knew about it...', '2b': 'Something else? Maybe that\'s my string. That doesn\'t mean I knew about it...', 3: 'There\'s more? My cart, my string. But who says I knew anything about it...?' },
  teunverder: 'Was that it? Then I\'ll close my eyes again...', teunkijk: 'Look at this.', spuugles: 'Spit out the thing that\'s lit up. Keys 1 to 6 choose another.', teunwat: 'What will I show him?', teunal: 'He already had an answer for this.',
  bolvroeg: [['gloop', 'Did anybody come by early this morning?'], ['bol', 'Just my flour. It gets here before the sun does.'], ['gloop', 'All by itself?'], ['bol', 'I think something\'s burning.']],
  bolfeest: [['gloop', 'What do you remember about the party?'], ['bol', 'Mostly the cake. And one strange thing.'], ['gloop', 'What strange thing?'], ['bol', `I'd rather tell ${TR}. She never passes anything on. Maybe she'll be at the inn tonight.`]],
  bolbang: [['gloop', 'Are you still afraid of me?'], ['bol', 'A little less than yesterday. Is that rude?'], ['gloop', 'No.'], ['bol', 'Good. I practiced it.']],
  minanacht: [['gloop', 'Did you hear anything last night?'], ['mina', 'Mom went out, with the lantern. She thinks I was asleep.']],
  minaherberg: [['gloop', 'Is there a way into the inn?'], ['mina', 'Not for you. But I have an idea. Come to my window tonight.']],
  minaboos: [['gloop', 'Is your mom still angry with me?'], ['mina', 'She\'s not angry. She counts things when she\'s scared. Today she counted the spoons.']],
  kaatnacht: [['gloop', 'Where were you last night?'], ['kaat', 'In bed. Where else would I be?']],
  kaatbetrapt: [['gloop', `${MI} says you went out last night.`], ['kaat', `${MI} was supposed to be asleep.`]], // dan D.KAARS1_EN.dag2.kaat
  kaatvroeg: [['gloop', 'Who\'s up early around here?'], ['kaat', 'Me. The chickens. And the flour comes before six.'], ['gloop', 'Who brings it?'], ['kaat', 'The mill. It\'s out in the fields.']],
  kaatbang: [['gloop', 'Are you still afraid of me?'], ['kaat', 'I\'m afraid of being wrong about you. And I don\'t know which way.']],
  kaatteun: [['gloop', `Do you ever talk to ${TE}?`], ['kaat', 'No.']],
  riekvroeg: [['gloop', 'Who comes past here early?'], ['riek', 'A cart, dear. It rattles past before the birds are up.'], ['gloop', 'Whose cart?'], ['riek', 'It never stops long enough to say.']],
  teunkar: [['gloop', 'Is that your cart?'], ['teun', 'Yes... And that\'s not my cat. He just comes along for the ride.']],
  teunmeel: [['gloop', 'Is this your flour?'], ['teun', 'It\'s coarse when it leaves my mill, yes. But after that, it goes all over the village...']],
  teunslaap: [['gloop', 'Why do you sleep standing up?'], ['teun', 'If I lie down, I don\'t get up again. And I\'m up before everybody else...']],
  truusknoop: [['gloop', 'Is this your knot?'], ['truus', 'No. I use wire.']],
  truusnacht: [['gloop', 'What do you do at night?'], ['truus', 'Sleep. Headscarf on the hook, in bed by ten.']],
  sjaanvroeg: [['gloop', 'Who comes by early in the morning?'], ['sjaan', 'No idea, hon. When I get up, the sacks are just there. Like mushrooms.']],
  sjaanbinnen: [['gloop', 'Can I come in tonight?'], ['sjaan', 'Not yet, hon. Let me work on them first.']],
  prulnacht: [['gloop', 'Where were you last night?'], ['prul', `At the inn. We talked, and ${BO} looked at the door.`], ['gloop', 'Why?'], ['prul', 'He was waiting for somebody. We were sitting right there.']],
  prulvroeg: [['gloop', 'Did you see anybody early this morning?'], ['prul', 'We do not see anybody before nine. It is a rule.']],
  teun2a: ['teun', 'All right. Maybe it was on my cart. A lot of things end up on my cart...'],
  teun2b: ['teun', 'All right. Maybe that\'s my string. But anyone can borrow my string...'],
  teun3: ['teun', 'Fine. My cart, and my string. But who says I knew anything about your blanket...?'],
  ochtend2: 'First I want to look at my blanket. It\'s right outside my door.',
  ochtend3: 'First I want to look at my door.',
  // Ted, als wat je laat zien hem niet raakt. Hij praat zich eruit, en verwijst je zonder het te merken verder
  teunlos: {
    dekenmeel: [['gloop', 'There was white powder on my blanket.'], ['teun', 'White powder...? Sounds like the baker to me...']],
    dekenharen: [['gloop', 'There were orange hairs on my blanket.'], ['teun', 'Look at me. I barely have any hair. That sounds like a cat...']],
    dekenknoop: [['gloop', 'The string on my blanket had a strange knot in it.'], ['teun', 'That\'s just a knot... You see it on every sack around here...']],
    ander: [['teun', 'And what does that have to do with me...?']]
  },
  teunzwak: 'He talked his way out of that. I need something that\'s really his.',
  // hij gaf al iets toe: dan zegt Gloop welk stuk nog openstaat. Met een 0: hij weet nog te weinig over dat stuk
  teunzwakknoop: 'That\'s not it. But he still hasn\'t explained that knot.', teunzwakknoop0: 'That\'s not it. I should find out more about that knot first.', teunzwakhaar: 'That\'s not it. But he still hasn\'t explained those orange hairs.', teunzwakhaar0: 'That\'s not it. I should find out where those orange hairs came from.',
  // de windhaan: alleen wie je iets hoorde of zag missen staat bij de keuzes. Gloop zegt dat hij het anders eerst moet navragen
  lijstkort: 'Not here? Then I have to ask around first.', navraag: 'I can\'t say whose it is until I\'ve asked. Somebody in the village must be missing it.', kombijterug: 'I\'ll ask around who\'s missing what. Then I\'ll come back here.',
  // de windhaan: bij een stuk waarvan je nog niet weet van wie het is, en de hints daar
  onbekend: n => `Nobody told me about ${n} yet. I'll try another piece first, or ask around.`, vaanhint: { scharnier: 'One of these pieces is from my own door.', gewicht: `${DO} is missing something from her scale.`, schakel: `Something is missing from ${TR}'s sign.`, klink: 'The graveyard gate won\'t stay shut. Something is missing there.', hangslot: `${KA}'s henhouse is tied shut with rope. What was there before?` },
  uitzoek: 'Somebody must be missing the other pieces. I should look around the village.',
  open2: 'I still don\'t know who had my blanket.',
  open3: 'I still don\'t have my hinge back.',
  teunvroeg: 'He did ask that. But I need something else before he\'ll admit it.',
  teunhalf: 'He admits one thing. But my blanket had more on it than that.',
  teunander: 'Show him something else.',
  aanwijzing_teunkar: { zeg: 'There were orange hairs on my blanket. And you said the orange cat rides on your cart.', goed: 'I did say that...' },
  bolspoor: [['gloop', 'There\'s a trail of it by your back door.'], ['bol', 'Because the sack leaks! It isn\'t mine until I\'ve sifted it. Before that, it\'s just gravel.']],

  // DAG 3
  kaatwind: [['gloop', 'Did you hear anything last night?'], ['kaat', 'Something rattled by the henhouse. It was only the wind.']],
  kaatwindbetrapt: [['gloop', 'Vera says there was no wind last night.'], ['kaat', '...'], ['kaat', 'I know. I was hoping there was.'], ['kaat', 'I heard somebody at my henhouse, and I stayed in bed. My padlock is gone.']],
  kaatkaas: [['gloop', 'Do you know this cheese?'], ['kaat', `It's goat, so it's ${CO}'s. Don't leave it lying around, you'll get mice.`]],
  minaraar: [['gloop', 'Is anybody acting strange today?'], ['mina', `${PR}. He put a box outside, and he keeps looking to see if there's anything in it.`]],
  minaschuur: [['gloop', 'What\'s in the old wagon shed?'], ['mina', 'Crates. But somebody moved them. I can tell, because I used to hide there.']],
  truusscharnier: [['gloop', 'Do you have a hinge for me?'], ['truus', 'Two coins.'], ['gloop', 'I don\'t have two coins.'], ['truus', 'Nobody does.']],
  truusleerling: [['gloop', 'Would you ever take on an apprentice?'], ['truus', 'There\'s no work.'], ['gloop', 'What if somebody was really good?'], ['truus', 'Then there\'d be two of us with no work.']],
  dotijzer: [['gloop', 'Did anybody want to buy iron?'], ['dot', 'Somebody asked what it costs. Then he put it back.'], ['gloop', 'Who?'], ['dot', 'Sorry. I never say who can\'t pay.']],
  dotmist: [['gloop', 'Is anything else missing in the village?'], ['dot', `The graveyard gate won't close, and ${TR}'s sign is crooked.`], ['dot', 'People come in to tell me. I wish they came in to buy something.']],
  dotmistbord: [['gloop', 'Is anything else missing in the village?'], ['dot', 'The graveyard gate won\'t close.'], ['dot', 'People come in to tell me. I wish they came in to buy something.']], // het bord hangt al recht
  truusschakel: ['truus', 'He hasn\'t put my link back yet.'], // op dag 3, als ze haar schakel in de haan zag
  sjaanlaat: [['gloop', 'Was anybody out late last night?'], ['sjaan', 'Somebody with a wheelbarrow, hon. That wheel squeaked all the way past my window.']],
  corazoon: [['gloop', 'How is your son?'], ['cora', 'Busy. That\'s all I got out of him yesterday. "Busy." Bet you a cheese I get "fine" today.']],
  coraontbijt: [['gloop', 'Did your son eat his breakfast?'], ['cora', 'His plate was empty. But he came home hungry. You tell me.']],
  ivokaas: [['gloop', 'Is this your cheese?'], ['ivo', 'No. I don\'t even eat cheese.']],
  ivokaasbetrapt: [['gloop', `${CO} says you get it for breakfast.`], ['ivo', 'Okay, but I didn\'t eat it today. I mean, I wasn\'t hungry.']],
  ivohoop: [['gloop', 'Why are you always at the scrap heap?'], ['ivo', 'Nobody asks what I\'m doing here. I mean, until now.']],
  verawind: [['gloop', 'How was the weather last night?'], ['vera', 'Dry, and dead quiet. There was no wind at all.']],
  nellhek: [['gloop', 'Did you see anybody by the gate?'], ['nell', 'No. But the daisies are flat, in one long line.'], ['nell', 'Somebody went right over them with a wheelbarrow. They\'re very upset.']],
};
}

// Dag 2 en 3 in het dagboek: knoppen (niet hardop), losse zinnen, wat Gloop denkt bij een hint, en de briefjes van dingen die je ziet
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, riek: RI, dot: DO, vera: VE } = D.NAMEN_EN, WAS2 = 'Did you bring my blanket back?', WAS3 = 'Did you take my hinge?', KAAS = 'Where is this cheese from?', JOUW = 'Is this your cheese?';
D.DAG23_EN = {
  zakken: { open: 'A sack of flour. It\'s already open, so there\'s no string left on it.', stapel: 'A big stack of sacks. Whoever they belong to can\'t be far away.' }, // Gloop bij een zak die geen aanwijzing is
  // de grot, op dag 2 en 3. Niets over de streep of over waar het vet ophoudt: dat is dag 7
  grot: { knop: { lig: 'look at the dent', vet: 'look at the candle wax' }, lig: [['gloop', 'There\'s a dent in the ground where I slept. It has my shape.'], ['gloop', 'A whole night in here, and I missed everything.']], vet: [['gloop', 'What\'s left of that candle. The wax is hard now.'], ['gloop', 'I don\'t own any candles.']] },
  // op de knop. Wat Gloop hardop vraagt staat in het gesprek zelf
  knop: { vraag2: WAS2, vraag3: WAS3, bolmeel: 'What is this powder?', bolvroeg: 'Did anybody come by early?', plek: 'Where was my blanket?', bolfeest: 'What about the party?', bolbang: 'Are you still afraid of me?', mina2: 'Whose orange hairs are these?', minanacht: 'Did you hear anything last night?', minaherberg: 'Is there a way into the inn?', minaboos: 'Is your mom still angry with me?',
    kaatnacht: 'Where were you last night?', kaatvroeg: 'Who\'s up early around here?', kaatbang: 'Are you still afraid of me?', kaatteun: `Do you ever talk to ${TE}?`, riek: 'Do you know this knot?', riekvroeg: 'Who comes past here early?', teunkar: 'Is that your cart?', teunmeel: 'Is this your flour?', teunslaap: 'Why do you sleep standing up?', toon: 'I want to show you something.', truusknoop: 'Is this your knot?', truusnacht: 'What do you do at night?',
    sjaanvroeg: 'Who comes by early?', sjaanbinnen: 'Can I come in tonight?', prulnacht: 'Where were you last night?', prulvroeg: 'Did you see anybody early?',
    kaatwind: 'Did you hear anything last night?', kaatkaas: 'Do you know this cheese?', mina3: 'Did you see anything last night?', minaraar: 'Is anybody acting strange today?', minaschuur: 'What\'s in the old wagon shed?', truushamer: 'Did you hear anything strange?', truusscharnier: 'Do you have a hinge for me?', truusleerling: 'Would you take an apprentice?', dotkaas: KAAS, dotijzer: 'Did anybody want to buy iron?', dotmist: 'Is anything else missing?',
    sjaankaas: KAAS, sjaanlaat: 'Was anybody out late last night?', prulkist: 'Are you collecting iron?', prulkaas: JOUW, corakaas: JOUW, corazoon: 'How is your son?', coraontbijt: 'Did your son eat his breakfast?', ivo: 'Did you fix that pan yet?', ivokaas: JOUW, ivohoop: 'Why the scrap heap?', verawind: 'How was the weather last night?', nellhek: 'Did you see anybody by the gate?',
    kool: 'Do your cabbages need water?', bak: 'Are the cookies gone already?', appel: 'Do you want the apples out of that tree?', bord: 'Can I help with that sign?', dot: 'Can I help with that scale?', weer2: 'Tell me again about my blanket.', weer3: 'Tell me that again.', weer: 'Tell me that again.' },
  // boven de knoppen, als er iets te vragen valt. VOORLOPIG
  kop: { bol: 'Oh. Gloop. Yes?', kaat: 'What is it? I\'m working.', truus: 'Well?', mina: 'Do you want to ask me something?', prul: 'We have a minute. Go ahead.', sjaan: 'What is it, hon?', riek: 'Sit with me, dear. What is it?', teun: 'Hm? Yes. I\'m listening...', dot: 'Can I help you? You don\'t have to buy anything.', ivo: 'What? I\'m busy. I mean, kind of.', cora: 'Bet I know what you\'re going to ask.', nell: 'Mind the flowers. Yes?', vera: 'Dry until noon. What is it?', otis: 'Go ahead. It\'s not my turn.', lou: 'Quick, before I leave.', hank: 'What? Speak up.' },
  anders: { riek: 'Anything else, dear?', teun: 'Was there something else? Or can I...', dot: 'Did you need anything else?', ivo: 'Is there more? I mean, it\'s fine.', cora: 'What else? The goats can wait.', nell: 'Anything else? The ferns aren\'t in a hurry.', vera: 'Anything else? It won\'t rain yet.', lou: 'Still here? Me too.', hank: 'Was that it? I missed half of it.', otis: 'Anything else? Take your time.' },
  genoeg: { bol: 'Please stop shouting. I dropped a roll.', mina: 'That\'s two wrong ones. Ask me later.', sjaan: 'That\'s enough shouting for today, hon.', truus: 'Enough. I have work.', riek: 'You\'re shouting, dear. Come back when you\'ve calmed down.', ander: 'Let\'s stop there for now.' }, // na twee keer "That's not true!" met iets wat niet klopt
  // klussen: je zei "Maybe later"
  later: { kool: 'Then I\'ll keep walking to the well.', bak: 'That\'s okay. I\'ll tell people we\'re out.', appel: 'They\'ll wait, dear. They\'re apples.', bord: 'Then it stays crooked.', dot: 'Of course. It\'s fine. Really.' },
  nogeens: { kool: 'They\'re still dry. Are you going to help or not?', bak: 'We\'re still out of cookies. Would you help me after all?', appel: 'The apples are still up there, dear. Could you give that tree a push?', bord: 'Still crooked. Got time now?', dot: 'I still can\'t weigh this sugar. Would you help me? If it\'s no trouble.' },
  // iemand stuurt je door. Alleen zolang de klus nog open is
  stuurt: { kool: [['bol', `${KA}'s been carrying water since six. She could use some help. I'm just saying.`], ['mina', 'Mom\'s watering all the cabbages with one bucket. It takes forever.']], bak: [['sjaan', `${BO} ran out of cookies, hon. Everybody's complaining about it at my bar.`], ['prul', `There are no cookies today. We consider that urgent. Perhaps you could help ${BO}.`]], appel: [['kaat', 'My mother wants to pick apples. She can\'t even see the tree. Would you keep an eye on her?']],
    dot: [['bol', `${DO}'s weighing things with potatoes. I think she needs some help.`], ['truus', `${DO} weighed my sugar with two potatoes. She said it was fine. It wasn't fine.`]], bord: [['prul', `${TR}'s sign is hanging crooked. She will not ask for help. We asked.`], ['kaat', `${TR}'s sign is crooked, and she won't ask anybody. So I'm telling you.`]] },
  // "Tell me again." Alleen wat diegene al zei
  opnieuw: { teundroog: 'I asked if your blanket was dry yet...', mina: 'That cat never walks. He rides in on a cart.', minanacht: 'Mom went out last night.', riek: 'Nobody ties it that tight, unless they lift heavy sacks all day.', kaatnacht: 'I was in bed.', bolmeel: 'It\'s flour, but it\'s much too coarse to be mine.',
    ivokaas: 'I don\'t even eat cheese.', vraagivo: 'What would I do with a hinge?', prulkist: 'The village has been very generous.', kaatwind: 'It was only the wind.', verawind: 'There was no wind at all.', corakaas: 'My son gets it for breakfast.', coraontbijt: 'His plate was empty. But he came home hungry.', truushamer: 'Bad hammering. Out on the road to the cave.', mina3: 'There was a light in the old wagon shed.', sjaanlaat: 'Somebody went past with a squeaky wheelbarrow.' },
  // wat er op het briefje komt van iets wat je ziet
  ding: { dekenmeel: 'White powder on my blanket. It feels rough.', dekenharen: 'Orange hairs on my blanket.', dekenknoop: 'A strange knot. The string goes around three times.', dekenhoek: 'One corner of my blanket is wet and torn.', kat: 'An orange cat on a cart in the fields. Those hairs are his.', meelspoor: `Rough white powder, from ${BO}'s back door toward the fields.`, zak: `A sack behind the inn. It has the same knot as my blanket.`,
    deur: 'One of my hinges is gone. There was goat cheese in its place.', hek: 'The graveyard gate lost its latch. There\'s cheese on the post.', bord: `${TR}'s sign is missing a link. There's cheese on the hook.`, hok: `${KA}'s padlock is gone. There's cheese on the henhouse roof.`, spoor: 'A one-wheel track, from the scrap heap past the broken carriage.', kist: `${PR}'s box for iron. There's one spoon in it.`, prulkar: `${PR}'s wheelbarrow has two wheels.`, schuur: 'Iron things in the old wagon shed. One piece is mine.' },
  // briefjes van de dagen ervoor, als je meteen op dag 2 of 3 begint
  licht: 'There was a light by the cave last night.', dekenbrief: 'Somebody brought my blanket back, folded and tied with string.',
  // de vraag van vandaag, rechts in het dagboek
  vraag: { 2: 'Who brought my blanket back?', 3: 'Who took my hinge?' },
  // wat Gloop denkt als je om een hint vraagt
  // onder de vraag van vandaag, zolang je het antwoord niet weet
  zoiets: 'Somebody\'s story doesn\'t match a note? Press R while they talk.',
  hint: { deken: 'My blanket is right outside my door.', haren: `Orange hairs. ${MI} knows all the animals around here.`, kat: 'There\'s a cart out by the fields. I haven\'t looked at it yet.', dekenrest: 'I haven\'t looked at all of my blanket yet.', knoop: 'That knot again. There\'s a sack like that behind the inn.', teun: { meel: 'That flour goes all the way to the fields. Who\'s out there?', kat: 'That cat sleeps on somebody\'s cart. Who works out there?', niets: `The miller works out in the fields. ${TE} might know more.`, veld: 'Somebody\'s asleep out here. Standing up.' }, opschrijf: { kat: 'That cat in the fields. I should write that down.', zak: 'That sack behind the inn. I should write that down.' }, toonhaar: `Orange hairs, and an orange cat on a cart. I should show ${TE} that note.`, toonknoop: `That knot is on a flour sack. I should show ${TE} that note.`, teundroog: `${TE} has something to tell me.`, 
    klaar: n => `All done. ${n} should hear about it.`, vreemd: 'There\'s somebody over there I haven\'t talked to yet.', praat: n => `I haven't talked to ${n} yet today.`, vraag: n => `I could ask ${n} something else.`, klus: n => `${n} could use a hand with something.`, bank: 'I could sit on the bench in front of the town hall until dark.', bedhier: 'I could go to sleep now.', bol: `${BO} is at the inn tonight. He knows more about my blanket.`, raam: `${MI} is still awake. There's a light in her window.`, doek: `${TR}'s headscarf hangs at the forge at night.`, naarbinnen: `With this on, I'm ${TR}. I could walk right into the inn.`, zitten: `${BO} is sitting in the corner.`, eruit: 'I should leave before anyone looks too closely.', terug: 'The headscarf goes back on its hook, at the forge.', bed: 'I could go to sleep. My hole is just past the inn.',
    deur: 'My door is lying in the grass.', mist: 'Is my hinge the only thing that\'s gone?', spoor: 'There\'s a track by the scrap heap.', schuur: 'The old wagon shed, on the road to the cave. I never looked inside.', kratten: 'There\'s something behind these crates.', vaan: 'I know whose piece that is.', schuurweer: 'I know whose pieces those are now. Back to the wagon shed.', zoek: { dot: `${DO} might be missing something, too.`, bord: `${TR}'s sign is hanging crooked.`, hek: 'The graveyard gate looks strange.', hok: `${KA}'s henhouse is tied shut with rope.` }, deurvast: 'My door is still leaning next to my hole.', lou: 'Somebody is playing music by the inn.' }
};
Object.assign(D.OPEN_EN.nogeens, D.DAG23_EN.nogeens); D.OPEN_EN.later = D.DAG23_EN.later;
}
