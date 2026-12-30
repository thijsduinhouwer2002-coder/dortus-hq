// DAG 16, VRIJ: "Something wet comes in at night", en NACHT 8, DE ZOEKPLOEG, 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-16.md, versie 2, en N8.md. Laden NA engels/dag-15-en.js. Nog niet gezien door Thijs.
// Nacht 8 heet hier n8_EN: zelfde sleutels als D.GESPREK.n8 in 39-nacht-08.js. Wat daar bij de ochtend erna hoorde staat in dag-17-en.js. DE BAKKERIJ EN DE VIS ZIJN VERVALLEN, overdag en 's nachts.
//
// Als Tilda praat de speler kort. Joe zegt hooguit vier woorden per zin. Tilda zegt overdag niets waaruit blijkt dat ze iets weet.
// Niet noemen: dat Kate zelf een briefje kreeg, dat Bun en Joe er ook een kregen, een rekening, Piffles enkel, of dat er nog iemand is die het van de hoeden weet.
{
const { truus: TR, bol: BO, kaat: KA, prul: PR, teun: TE, joop: JO, gloop: GL } = D.NAMEN_EN;

D.GESPREK.vrij16 = {
  // ---- DE OCHTEND: Bobble vindt je, waar je ook zit
  zoekroep: 'Seek!', // ballon van Piffle
  zoek: [['prul', 'Excellent. He is very fast.'], ['gloop', 'I was right here.'], ['prul', 'Do not distract the dog.']],
  zoek2: [['gloop', 'He found me again.'], ['prul', 'Yes. But we were looking for something else.']], // na de tweede keer verstoppen
  vel: [['prul', 'Go ahead, read it. Tonight, we are going to search.'], ['gloop', 'What are you searching for?'], ['prul', 'Something wet. It comes in, and it takes nothing. We find that the worst part.'], ['gloop', 'And then you follow a dog.'], ['prul', 'Bobble, yes. He sleeps at your place, does he not?'], ['gloop', 'Every night.'], ['prul', 'Excellent. Then he will be well rested.']],

  // ---- REKKEN. Ze oefent met een lantaarn, het licht danst. Haar zin over Kate MOET: dat is de regel van vannacht
  riem: [['truus', 'Don\'t look.'], ['gloop', 'The light\'s dancing all over your wall.'], ['truus', `That's the problem. One lamp each tonight. ${PR}'s idea.`], ['gloop', 'Can\'t you hold it with your left?'], ['truus', `Then ${KA} asks why.`],
    ['truus', `${KA} only believes what's right there in front of her. But she'd see this, too.`, [['Say you\'re sick.', 1, `Then ${BO} comes over. With soup. And stays.`], ['I could stick the lamp to you.', 1, 'Then it still shakes. It\'s just stuck.'], [`Should I tell ${PR}?`, 1, 'No.']]],
    ['truus', 'That belt over there\'s gone all stretchy. Throw it out for me, will you?']],
  tangen: [['gloop', 'Sorry.'], ['truus', 'Outside.']], // na je eerste schot

  // ---- TWEE LANTAARNS
  ophangen: [['prul', 'Two lanterns. One in the henhouse, one at the dock. As high as you can get them.'], ['gloop', 'Is there a ladder?'], ['prul', `${KA} has one. But then somebody has to ask her.`], ['gloop', 'Are you scared to?'], ['prul', 'We considered it this morning.']],
  haakhok: [['kaat', 'Two sticky spots, all the way up there. I need the ladder to get that high.'], ['gloop', 'Is it always in here?'], ['kaat', `Always. Last year, I found ${BO} on it in the middle of the night. Eleven rungs up, snoring.`], ['gloop', `${BO} sleepwalks?`], ['kaat', 'When he sleeps. That\'s not very often.'],
    ['kaat', `And another empty egg, with a little hole in it. That's an otter, says ${JO}.`], ['gloop', 'Do you believe him?'], ['kaat', 'I\'m missing eight eggs this month. I\'d be happy with an otter.']],
  haaksteiger: [['joop', 'Wet trail. Into the water.'], ['gloop', 'Do you know what it is?'], ['joop', 'Otter. Every year.'], ['gloop', 'Has anybody else seen it?'], ['joop', 'No.', [['Do they laugh at you?', 1, 'A little. Nice breeze.'], ['What does it look like?', 1, 'Flat. Reeds on top.'], ['I\'d like to see it, too.', 1, 'Get up early. Quietly.']]]],
  bolwater: [['gloop', 'I\'m going to the dock. Do you want to come?'], ['bol', 'To the water? No. I never go near it, actually. I\'m always covered in flour.'], ['bol', 'One wave, and I\'m dough.']], // Bun, onderweg naar de haven
  klaar: [['gloop', 'They\'re both up. Did you see me fly?'], ['prul', 'At first, we thought it was a large bird. Then we did not.'], ['prul', 'Ten o\'clock tonight. Thank you, Gloop.']],

  // ---- WAT JE KUNT MEENEMEN. Niemand zegt waarvoor
  ding: { meel: [['gloop', 'Flour, under the ladder.']], schaal: [['gloop', 'An empty eggshell.']], touw: [['gloop', 'A piece of rope.']] },

  // ---- DE AVOND: het briefje aan de knijper
  knijper: [['gloop', `"${KA} talks. You don't."`]],
  slapenniet: [['gloop', 'What will they find, if they look?']] // nacht overgeslagen
};

// ---- NACHT 8: je bent Tilda. Zelfde sleutels als D.GESPREK.n8
const NAMEN = [[`${BO}.`, 1, '', 'bol'], [`${JO}.`, 1, '', 'joop'], ['The otter.', 1, '', 'otter'], [`${GL}.`, 1, '', 'gloop']];
const GEENANTWOORD = [['prul', 'It still says "Gloop?" here.'], ['kaat', `That's a question, ${PR}. Not an answer.`]];
D.GESPREK.n8_EN = {
  melden: [['prul', `You did not bring anything, ${TR}. Are you sure?`, [['Sure.', 1, 'Good. Then no complaints along the way.', 'ga'], ['One minute.', 1, `We will wait. ${TE} is already sitting down.`, 'wacht']]]],
  ploeg: [['prul', `Then we are all here. You are late, ${TR}.`], ['teun', 'I was early. I sat down here this afternoon, and then...'], ['kaat', 'Your lamp\'s not moving.', [['It\'s not heavy.', 1, ''], ['(Say nothing.)', 1, '']]], ['kaat', 'Good.'], ['prul', `${TR} goes first. When she stops, we all stop.`], ['kaat', `Why ${TR}?`], ['prul', 'Because we do not want to.']],
  vraag: [['kaat', `Who was it, ${TR}?`, NAMEN]], weer: [['kaat', 'Take another look. Who?', NAMEN]],
  onduidelijk: { hok: [['prul', 'Unclear. With a K, we think.'], ['kaat', 'With a C.']], steiger: [['prul', 'Unclear.'], ['joop', 'Story of my life.']] },
  vraagteken: { klodder: [['kaat', 'There\'s just that pink blob left. It doesn\'t fit.'], ['kaat', 'I\'ll put down "Gloop?" next to it.']], hok: [['kaat', 'And after that, "Gloop?" For now.']], steiger: [['kaat', 'Well. "Gloop?" then. In pencil.']],
    een: GEENANTWOORD, twee: [['prul', 'It says "Gloop?" here twice.'], GEENANTWOORD[1]], drie: [['prul', 'It says "Gloop?" here three times.'], GEENANTWOORD[1]],
    melk: [['gloop', 'It says "Gloop?" on the list.'], ['truus', 'With a question mark. So you still get to answer.']],
    ochtend: [['kaat', 'You\'re on the list, Gloop. With a question mark.'], ['gloop', 'Is that better than without one?'], ['kaat', 'You were in bed. I saw it myself. That\'s why it\'s there.'], ['gloop', 'Thank you.'], ['kaat', 'It\'s pencil. That\'s the best I can do today.']] },
  afdruk: { een: [['kaat', 'And this is where he hit the wall.'], ['teun', 'That happens to me, too...']], twee: [['kaat', 'And this is where he hit the wall. Twice.'], ['teun', 'Then he must have really wanted to...']], drie: [['kaat', 'And this is where he hit the wall. Three times.'], ['teun', 'Three times. I don\'t even get up that often...']], meer: [['kaat', 'And this is where he hit the wall. A lot. I\'ll count them tomorrow, in daylight.'], ['prul', 'Is that necessary?']] },

  hok: {
    begin: [['kaat', 'Quiet. The rooster\'s sleeping in my mother\'s kitchen. Otherwise he\'d crow at the lamps.'], ['teun', 'Does she have room for one more...']],
    goed: {
      bol: [['kaat', 'A white handprint. On my ladder, again.'], ['kaat', 'Well. At least he got some sleep.']],
      joop: [['kaat', `Rope on my beam. So ${JO} climbed up there. With those knees.`]],
      otter: [['kaat', `An empty egg, with a little hole in it. So ${JO} was right after all.`], ['kaat', 'Now I\'ll have to tell him, too.']],
      gloop: [['kaat', 'Two spots on the ceiling. Yes. I wouldn\'t know who else.'], ['kaat', 'Write down that not one chicken woke up.']] },
    maar: { bol_niets: [['kaat', `But he can't fly, ${TR}. How did he get up there?`]], bol_leeg: [['kaat', 'But then it\'d be all white in here. That man makes a cloud when he sneezes.']], bol_touw: [['kaat', `But ${BO} doesn't climb ropes. He's out of breath from my front step.`]], bol_schaal: [['kaat', `But ${BO} cracks his eggs on the edge. He doesn't poke little holes.`]],
      joop_niets: [['kaat', `But how did ${JO} get up that high? He had nothing to hang from.`]], joop_leeg: [['kaat', `But what makes it ${JO}? All I see is chicken.`]], joop_meel: [['kaat', `But ${JO} would leave fish scales on my ladder. Not flour.`]], joop_schaal: [['kaat', `But ${JO} pays for his eggs. In fish, but he pays.`]],
      otter_plekken: [['kaat', 'An otter. On the ceiling.'], ['teun', 'It could happen. If something really scared him...']], otter_leeg: [['kaat', 'But what did he eat, then? All the eggs are still here.']], otter_meel: [['kaat', 'But who spilled the flour? The otter?']], otter_touw: [['kaat', 'But who hung up that rope? His wife?']],
      gloop_schoon: [['kaat', 'But it\'s clean in here. After Gloop, even the rooster\'s sticky.']], gloop_meel: [['kaat', 'But what about the flour? Gloop is pink.']], gloop_touw: [['kaat', 'But Gloop doesn\'t need a rope. He stays up there all by himself.']], gloop_schaal: [['kaat', 'But Gloop eats the egg, shell and all.']] },
    spijker: [['kaat', 'So it wasn\'t me.'], ['prul', 'What was not?'], ['kaat', 'Nothing. Keep walking.']] }, // altijd, bij het weggaan

  steiger: {
    begin: [['prul', `${JO}. We are investigating.`], ['joop', 'Go ahead.'], ['prul', 'It might be about you, too.'], ['joop', 'I\'m comfortable.']],
    goed: {
      bol: [['kaat', 'Flour, on the dock. So he was here after all. Awake, he wouldn\'t dare.']],
      joop: [['kaat', `He's lying right there, ${TR}. You tell him.`, [[`It was you, ${JO}.`, 1, ''], ['(Point at him.)', 1, '']]], ['joop', 'Evening.'], ['joop', 'Getting chilly.']], // na "Evening" vijf tellen niets
      otter: [['teun', 'There! I\'m awake, and there\'s an otter!'], ['joop', 'Been saying so.'], ['prul', 'Was he not a little pink?'], ['kaat', 'That\'s your lamp.'], ['kaat', `All three of us saw him, ${JO}. That's three more than last year.`], ['joop', 'Thank you.']], // bij "Thank you" kijkt hij naar jou
      gloop: [['kaat', 'A wet trail, right into the water. Yes, that could be Gloop.'], ['joop', 'Gloop always says hi.'], ['prul', 'We do not need to write that down.']] },
    maar: { bol_niets: [['kaat', `But ${BO} never goes near the water. He says he'd turn into dough.`]], bol_kop: [['kaat', `But an otter just swam by. Or are you saying that was ${BO}?`]], joop_meel: [['kaat', `But what about the flour? ${JO} only fries fish.`]], joop_kop: [['kaat', `But something just swam by, ${TR}. And ${JO}'s right here, all dry.`]],
      otter_niets: [['kaat', `But I don't see an otter. I see ${JO}.`]], otter_meel: [['kaat', 'But that otter was soaking wet. And the flour\'s dry.']], gloop_meel: [['kaat', 'But Gloop plus flour? There\'d be a loaf of bread lying here.']], gloop_kop: [['kaat', `But that was an otter, just now. Even ${TE} saw it.`]] },
    fenna: [['fenna', 'What\'s that, in the water?']] }, // alleen als je in nacht 7 niets zei maar belde

  // ---- JE EIGEN HOL. Geen muziek
  deur: [['prul', 'This is Gloop\'s door.'], ['teun', 'Oh, good. He has a bed...']],
  slaap: [['prul', 'Gloop. Are you asleep?', [['Yes.', 1, 'Good. Then we will not disturb you.', 'gloop'], ['He\'s asleep.', 1, 'We can see that. We were just making sure.', 'truus'], ['(Nobody says anything.)', 1, 'He looks very comfortable.', 'niemand']]]],
  slaapja: [['kaat', `${PR}.`], ['prul', 'What?'], ['kaat', 'Never mind.']],
  kist: [['kaat', `He hardly owns anything. Did you know that, ${TR}?`, [['No.', 1, 'Me neither.'], ['He never asked.', 1, 'No. I always found that convenient.']]], ['kaat', 'Eight years. And there isn\'t even a hook in here.']],
  // DE ENIGE AANWIJZING. Eerst leest ze voor. Dan vouwt ze het briefje langzaam dicht, over de oude vouwen. De tweede zin zegt ze met het briefje DICHT. Nergens op wijzen
  briefje: [['kaat', '"Six iron hoops for a barrel. Leave them under the bridge."'], ['kaat', '"Don\'t talk about it."', [['I found it.', 1, 'Go back to sleep. I don\'t need to know.', 'gloop'], ['That\'s mine.', 1, 'I don\'t need to know.', 'truus'], ['(Nobody says anything.)', 1, 'Well. I don\'t need to know.', 'niemand']]], ['prul', 'Is there anything in it?'], ['kaat', 'A basket. That\'s all.']],
  // ---- HET OORDEEL, twee plekken. zaak: twee keer dezelfde. half: één naam en één keer onduidelijk. Anders: bel
  zaak: { bol: [['prul', `Case closed. It was ${BO}.`], ['kaat', 'I\'ll tell him myself. After he\'s eaten.']], joop: [['prul', `Case closed. It was ${JO}.`], ['kaat', 'He didn\'t say a word.'], ['prul', 'No. So there is nothing to add.']], otter: [['prul', 'Case closed. It was the otter.'], ['teun', 'And who\'s going to tell him...']] },
  half: { bol: [['prul', `Case closed. It was ${BO}. Probably.`], ['kaat', 'Then write that down, too.'], ['prul', 'It does not fit on the line.'], ['kaat', 'Then write smaller.']], joop: [['prul', `Case closed. It was ${JO}. Probably.`], ['kaat', 'Then write that down, too.'], ['prul', 'He did not deny it. That counts as half.']], otter: [['prul', 'Case closed. It was the otter. Probably.'], ['kaat', 'Then write that down, too.'], ['teun', 'I half saw him. With one eye, I think...']] },
  bel: [['prul', 'Then we will hang a bell on his door. For his own peace of mind.'], ['kaat', 'Will that help him sleep?'], ['prul', 'It will help us.']],

  // ---- TWEE GLAZEN MELK. Alles mag hier langzaam
  melk: [['truus', 'Hang it up. You know where.'], ['truus', 'Then I can stop snoring. That\'s hard work.', [['How long have you known?', 1, 'Since the first time.'], ['(Sit down.)', 1, 'Before you ask: since the first time.']]], ['truus', 'You hung it up straight. I always hang it crooked.'], ['gloop', 'I thought it looked neater. Why didn\'t you say anything?'], ['truus', 'You brought it back.'],
    ['truus', `Ever since, ${BO} talks to me. He thinks I'm a good listener.`], ['gloop', 'Are you going to tell him it wasn\'t you?'], ['truus', 'I don\'t dare. So now I really do listen. Every day.'], ['truus', 'He talks so much, Gloop.']],
  glas: [['truus', 'I don\'t like milk.'], ['gloop', 'Then why do you order it?'], ['truus', 'You hold a warm glass with two hands. Then nobody notices.'], ['truus', 'And you drank four. On my tab. Four.']], // daarna alleen het tikken tegen haar ring
  geplakt: [['truus', 'Thank you.']], nietgeplakt: [['truus', 'That\'s what it sounds like. Every night.']],
  wiewas: { bol: [['truus', 'So who did it, tonight?'], ['gloop', `${BO}.`], ['truus', 'He\'ll believe that, too. You know that, right?'], ['gloop', 'Yes.']], joop: [['truus', 'So who did it, tonight?'], ['gloop', `${JO}. He didn't say anything back.`], ['truus', 'No. He never does. So that was easy.']], otter: [['truus', 'So who did it, tonight?'], ['gloop', 'An otter.'], ['truus', 'An otter.'], ['truus', 'You went to some trouble for that.']], bel: [['truus', 'So who did it, tonight?'], ['gloop', 'I did, I think. I\'m getting a bell.'], ['truus', 'So you\'re taking the blame. You can do that. Doesn\'t make it true.']] },
  wieook: { belna: [['truus', 'And who gets the bell?'], ['gloop', 'Me.'], ['truus', 'You blame somebody else and still get the bell. That\'s double the work.']], joopsteiger: [['gloop', 'He just said, "Evening."'], ['truus', 'He\'ll say the same tomorrow.']], joop: [['gloop', 'He doesn\'t know yet.'], ['truus', 'He will tomorrow. And he won\'t say anything back.']] },
  krom: [['truus', 'When they all pointed at you, I just said I had work for you. That was crooked of me.', [[`${KA} knows about your hand.`, 1, 'Since when?', 'gezegd'], ['You did take me with you.', 1, 'As a bellows. Yeah.', 'gezwegen'], ['(Say nothing.)', 1, '', 'gezwegen']]]],
  kaatweet: [['gloop', 'She didn\'t say. She saw that your lamp wasn\'t shaking. She said, "Good."'], ['truus', 'Then she\'s nicer than I thought.']],
  kaarsje: [['truus', `That little candle on the cake. That wasn't ${BO}, either.`], ['gloop', 'No. Happy birthday. A little late.'], ['truus', 'I kept the stub.']], // alleen als je in nacht 2 het kaarsje aanstak
  drinkop: [['truus', 'If there\'s a candle in my window, the scarf\'s hanging outside.'], ['gloop', 'Then you don\'t have to snore.'], ['truus', 'Drink up. It\'s getting light.']] // buiten hoor je haar echt snurken, heel anders en veel harder. Dan zwart
};
D.LOS.n8_EN = {
  vel1: 'SEARCH PARTY. Something wet comes in at night.', vel2: 'Tonight, ten o\'clock. Henhouse and dock.', vel3: 'Then we follow the dog. Four people, one lamp each.', vel4: `${PR}, ${KA}, ${TE}, ${TR}.`,
  muur: 'Did that hurt? It sounded like it hurt.', hooi: 'That chicken belongs in the henhouse. You don\'t.', plons: 'Water\'s that way. Found it.', vogel: 'Hello, bird. Stay right there, please.',
  ziet: { plekken: 'Two spots, up there.', sleep: 'A wet trail, into the water.', touw: 'A piece of rope.', meel: 'Flour.', schaal: 'An empty egg, with a little hole in it.', joop: `And ${JO}.`, klodder: 'A pink blob, on the wall.', niets: 'Nothing. Just floor.' },
  // A en b zijn de namen. Met twee plekken valt 3 weg
  wieook: { bel: { 1: 'A, I said. Once.', 2: 'A or b. It depended on where you looked.' }, eens: { bol: `${BO}, once.`, joop: `${JO}, once.`, otter: 'An otter, once.', gloop: 'Me, once.' }, twee: { bol: `And ${BO}, twice.`, joop: `And ${JO}, twice.`, otter: 'And an otter, twice.' }, stil: 'He didn\'t say anything back.' },
  knijper: `"${KA} talks. You don't."`,
  teun: 'I\'m dreaming again...', tenen: `${TR}, are you on your tiptoes?`, bleek: `You look pale, ${TR}. Sit down for a minute.`, kaal: 'He\'s bald.',
  plint: 'Something just ran along the wall.', koud: 'He\'s cold.', echo: 'Nice. An echo...', schoen: `It won't come off. ${KA}? It won't come off.`, blaf: 'Bobble, hush. Somebody\'s trying to sleep here.',
  bord: 'No otters.', rinkel: 'jingle',
  tok: 'tock', scheef: 'There. Otherwise nobody would believe it was us.', teunstruikel: 'Oh. That one was there yesterday, too...', minaspring: 'I skip this one. That\'s why I\'m always first.', prulpardon: 'Excuse me.'
};
D.DOEL.n8_EN = {
  vel: ['Read the notice', 'There\'s something new at the town hall.'], riem: [`Stop by ${TR}'s forge`, 'There\'s a light dancing behind her window.'], rek: ['Practice outside', 'Hold Shift and walk away. Then let go.'],
  lantaarns: ['Hang two lanterns', 'Henhouse and dock. Stretch back, then let go. What you pick up on the way, you\'ll have tonight.'], haan: ['Hang two lanterns', 'The rooster\'s sitting on the hook. He only moves if something flies past.'],
  n8Hoed: ['Borrow the headscarf', 'It\'s drying behind the forge.'], n8Meld: [`Report as ${TR}`, 'They won\'t leave without you. Check your belly first.'], n8Plek: [`Give ${KA} a name`, `${KA} believes what she sees lying there. If you stand still, everybody stands still.`], n8Steiger: [`Give ${KA} a name`, 'Nobody can see you under the boards.'],
  n8Kruip: ['Make sure somebody\'s in that bed', 'The scarf stays in the doorway. The rest of you doesn\'t.'], n8Adem: ['Sleep', 'Bobble breathes first. Hold W when his belly goes up.'], n8Terug: ['Bring back the headscarf', `There's a candle burning at ${TR}'s.`],
  trap: ['Build the steps up the hill', 'Every stone can lie down or stand up. Hop, and it tips over in your belly.'], raam: ['Go to the inn', 'A window\'s opening.']
};

// WAT ER VERDER IN BEELD STAAT, uit 59-ploeg.js. De gesprekken komen uit n8_EN, dus D.PLOEG_EN is compleet
D.PLOEG_EN = Object.assign({}, D.GESPREK.n8_EN, {
  los: D.LOS.n8_EN,
  past: {
    hok: { plekken: 'Two spots, up there. Only Gloop sticks that high.', meel: `Flour, on my ladder. So ${BO} climbed up there.`, touw: `Rope, on the beam. So ${JO} climbed up there.`, schaal: 'An empty egg, with a little hole in it. That fits an otter.', leeg: 'The ceiling\'s clean. So nobody had to get up that high.' },
    steiger: { sleep: `A wet trail, into the water. That fits ${JO}. Or Gloop.`, meel: `Flour, on the dock. That fits ${BO}.`, touw: 'Rope, on a dock. That doesn\'t tell me anything.', schaal: 'An empty egg. Seagulls do that, too. That doesn\'t tell me anything.' } },
  weg: { touw: 'The rope\'s gone. So it wasn\'t anybody\'s.', meel: 'The flour\'s gone. So it was just dust.', schaal: 'The egg\'s gone. Then I saw it wrong.' },
  schuurt: { hok: { 'meel touw': 'But flour and rope? That\'s not the same man.', 'meel schaal': 'But who bakes with an egg that has a hole in it?', 'touw schaal': `But ${JO} doesn't have to steal my eggs. So whose rope is that?`, 'plekken schaal': 'But an otter can\'t reach the ceiling.', leeg: 'But now there\'s nothing here. Then I don\'t know, either.' }, steiger: { 'meel kop': 'But what about the flour? Otters don\'t bake.' } },
  vraagteken: Object.assign({}, D.GESPREK.n8_EN.vraagteken, { oordeel: { 1: D.GESPREK.n8_EN.vraagteken.een, 2: D.GESPREK.n8_EN.vraagteken.twee } }),
  wieook: Object.assign({}, D.LOS.n8_EN.wieook, D.GESPREK.n8_EN.wieook),
  naam: { kaat: KA, prul: PR, teun: TE, truus: TR, gloop: GL, joop: JO, fenna: D.NAMEN_EN.fenna, bol: BO, otter: 'the otter', onduidelijk: 'unclear' },
  plek: { hok: 'The henhouse', steiger: 'The dock', hol: 'Your own place' }, nacht: 'Tonight',
  ding: { meel: 'Flour', touw: 'Rope', schaal: 'Egg', klodder: 'Blob', plek1: 'Spot', plek2: 'Spot', water: 'Under the boards', doek: 'The scarf' },
  doel: { doek: 'Take the headscarf off the line', hok: `Give ${KA} a name`, steiger: `Give ${KA} a name`, kruip: 'Crawl to your bed', adem: 'Breathe along with Bobble', otter: 'Be the otter' },
  lijst: { kop: `${KA}:`, regel: `${KA} says yes: at least one check, no crosses.`, niets: 'says nothing', ziet: 'later' },
  tijd: { stil: 'time stands still', loopt: 'time is moving', nog: 'left', rustig: 'no rush' },
  knop: { wijs: 'Point away', naam: 'Give a name', stil: 'Lie still', nogniet: 'Not yet.' },
  hulp: { loop: 'Walk with D. Time only moves when you do. On the bar, yellow is light.', los: `Let go. Now everything stops, even ${PR}.`, rek: 'No yellow in the frame on the bar? Hold E until you\'ve got it.', wacht: 'Yellow in the frame means somebody will see you. Shuffle with A or D.', wijs: 'Light on you? Press V. They\'ll look away for a moment.', klodder: 'One of your own blobs. You can swallow it.', leg: 'You can put something down, too. Press 1 to 3.', terug: `And swallow it again. ${KA} will notice by herself.`, kies: 'Pick something: W and S, or the mouse.', naam: 'Done? Press N and give a name.', tik: 'Not finished. Keep holding, or stop with A or D.', schuifel: 'Shuffle with A or D until it\'s dark.',
    plafond: 'Those spots point at you. Swallow them, or leave something else here with 1 to 3.', water: 'Nobody can see you under the boards.', duik: 'Head up: hold W.', weg: 'Dive! Let go of W.', kruip: 'It\'s dark. Crawl with D. All of you counts, not just the front.', kist: 'Nobody can see you behind the chest. Crawl with D.', lig: 'Light. Lie still with S.', ligkaat: `${KA}'s light. Lie still with S.`, ligprul: `${PR}'s light. Lie still with S.`, adem: 'Watch his belly. Going up: hold W. Going down: let go.', toets: 'W', in: 'HOLD', uit: 'LET GO', mond: `A is ${TR}, D is Gloop, S is nobody. E does it.` },
  prompt: { slok: 'Swallow', leg: 'Put down', houd: 'Hold E', doek: 'Stretch', water: 'Slip under', donker: 'dark', licht: 'light' },
  nog: { tik_: 'Hold it, don\'t tap.', even: 'One moment.', kies: 'Pick an answer first.', ding: 'Pick something first.', op: 'You already pointed twice.', niet: 'Not right now.', leeg: 'You don\'t have that with you.' },
  goed: { slok: 'Gone.', leg: 'It\'s there.', doek: `You're ${TR}.`, naam: `${KA} nods.`, kop: 'All three saw an otter.', bed: 'You\'re in bed.', adem: 'You\'re asleep.' },
  fout: { gezien: 'Seen!', schuurt: 'Something doesn\'t fit.', twee: 'Wrong again.', extra: '12 more seconds, and you can point once more.', extrab: 'Take another look. There\'s no rush.' },
  roep: { wiedaar: 'Is somebody there?', snurk: 'snrrk', slaap: 'zzz', tok: 'tock', tik: 'tick', plop: 'plop', eenplek: 'One spot, up there.' },
  mond: { gloop: 'The mouth in the bed', truus: 'The mouth by the door', niemand: 'Both shut' },
  hang: 'Hang up the scarf', plak: 'Stick the glass down', luister: 'Or listen.', gloop: 'Gloop?', eind: { gesloten: 'closed', half: 'probably', bel: 'a bell' }, waslijst: 'Search party'
});

D.BOEK.vrij16 = {
  vraag: { wie: 'Who will they say it was?' },
  weet: { wie: { deeg: `${BO}: "One wave, and I'm dough."`, ladder: `${KA}, about ${BO}: "Eleven rungs up, snoring."`, ei: `${KA}: "And another empty egg, with a little hole in it."`, otter: `${JO}: "Otter. Every year."`, kaat: `${KA} only believes what's right there in front of her.` } }
};
D.BOEK.n8_EN = { zaakbol: `${PR}: "Case closed. It was ${BO}."`, zaakjoop: `${PR}: "Case closed. It was ${JO}."`, zaakotter: `${PR}: "Case closed. It was the otter."`, bel: `${PR}: "For his own peace of mind."`, briefje: `${KA}, with the note folded shut: "Don't talk about it."`, recht: `${TR}: "You hung it up straight."` };
// stil: geen keuze, alleen de twee kaartjes. Pas de ochtend na nacht 8
Object.assign(D.RAAR, {
  laatste: { dag: 17, stil: 1, a: `${KA} folded my note shut.`, b: `Then she said, "Don't talk about it."`, vraag: 'How did she know the last line?',
    na: { kaat: [['gloop', 'How did you know the last line of my note?'], ['kaat', 'I read fast.'], ['kaat', 'And you\'re a light sleeper.']] } }
});
}

// ---- losse regels van de bouwer: knoppen, het bord, het boekje en de schermen van het rekken en van nacht 8
{
const { truus: TR, bol: BO, kaat: KA, prul: PR, joop: JO, fenna: FE } = D.NAMEN_EN, V = D.GESPREK.vrij16, N8 = D.DOEL.n8_EN, B = D.BOEK.vrij16, BN = D.BOEK.n8_EN;
Object.assign(V, { te_vroeg: ['It\'s still light out. I could wait on the bench.'], eerst: `I promised ${PR} those lanterns first.`, wacht: { teun: D.LOS.n8_EN.teun, prul: `We are still waiting for ${TR}.`, kaat: `Go to bed, Gloop. We're only waiting for ${TR}.` }, eerstvel: `${PR} is up to something. I want to see what it is first.` });
D.KNOP16 = { achter: 'hide behind it', boom: 'hide in the tree', vel: 'read the notice', smid: 'knock', lamp: 'hang the lantern', meel: 'take some flour', schaal: 'take the eggshell', touw: 'take the rope', doek: 'borrow the headscarf', meld: `report as ${TR}`, verder: 'go on with the search party', dok: 'ask about the dock' };
D.DOEL.vrij16_EN = {
  roep: ['Go outside', 'Somebody\'s calling your dog.'], zoek: ['Hide from Bobble', 'Behind the well, behind the statue, or in the hollow tree.'], vel: N8.vel, riem: N8.riem, rek: ['Practice with Shift', 'Hold it and walk away. Then let go. Twice is enough.'],
  prul: [`Talk to ${PR}`, 'He\'s at the well, with two lanterns.'], lamp: ['Hang two lanterns', 'One at the henhouse, one at the dock. Look around while you\'re there.'], klaar: [`Tell ${PR}`, 'Both lanterns are up.'],
  vrij: ['The rest of the day is yours', 'Look around, or sit on the bench until it\'s dark.'], doek: ['Borrow the headscarf', `It's on the line, behind ${TR}'s forge. Then you can go along as ${TR}.`], bed: ['Go to sleep', 'The search party can wait.'], terug: ['Go to sleep', `The headscarf's hanging in ${TR}'s kitchen.`], ligt: { null: 'Something\'s lying on the ground here. It could be useful tonight.', haven: 'There\'s a rope on the ground here. It could be useful tonight.' } };
B.regel = { hok: `Hang a lantern in the henhouse, at ${KA}'s.`, steiger: `Hang a lantern at the dock, in the harbor. ${JO}'s there.`, bol: `Ask ${BO} to come along to the dock.` };
Object.assign(B.weet.wie, BN);
Object.assign(D.PLOEG_EN.ding, { spoor: 'Trail', sleep: 'Trail', plekken: 'Spots', kop: 'Otter' });
D.SLOT16 = [`The headscarf's hanging in ${TR}'s kitchen, next to two full glasses of milk.`, 'The search party wrote down a name. It isn\'t yours.', 'That\'s the end of day 16. There\'s no day 17 yet.'];
D.SLOT16_BEL = [...[`The headscarf's hanging in ${TR}'s kitchen, next to two full glasses of milk.`, 'You\'re getting a bell on your door.'], D.SLOT16[2]];
D.SLOT16_VRAAG = 'The search party wrote down a name. And behind it, in pencil: "Gloop?"';
D.SLOT16_NIET = ['The search party is still waiting for its fourth lamp.', `The scarf is still on ${TR}'s line.`, D.SLOT16[2]];
D.REKKEN_EN = { smederij: ['Shoot yourself out the door', 'Stretch to the left and let go.'], bakkerij: ['Hang the lantern on the hook', 'Stretch down and to the left. Then let go.'], hok: ['Hang the lantern on the hook', 'The rooster\'s sitting on it. He only moves if something flies past.'], steiger: ['Hang the lantern on the hook', 'Watch the wind. The dots show where you\'ll fly.'],
  vrij: 'The hook\'s free. Stretch down and to the left. The dots show where you\'ll fly.', riem: ['Throw out the belt', 'It\'s right in front of you, on the anvil.'], straks: 'Later' };
Object.assign(D.TALEN.en.zinnen, { 'riem opslokken': 'swallow the belt', rekken: 'stretch', 'loslaten en je schiet weg': 'let go, and off you fly', 'vasthouden: je voet plakt vast': 'hold: your foot sticks', Muis: 'Mouse', 'verder met de ploeg': 'go on with the search party', 'melden als Truus': `report as ${TR}` });
}
