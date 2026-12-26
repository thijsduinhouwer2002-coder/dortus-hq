if (D.RAAR) {
// DAG 12, VRIJ: "Just before the last patch", 28 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-12.md, versie 2, en N6.md. Laden NA engels/dag-11-en.js. Nog niet gezien door Thijs.
// Nacht 6 heet hier n6_EN: zelfde sleutels als D.GESPREK.n6 in 39-nacht-06.js. Wat daar bij dag 12 hoorde (ochtend, kaat, glijbaan, mandje, hek, avond) staat in dag-13-en.js.
//
// NIET BREKEN: Rita zegt "sweetheart" alleen tegen Kate, en "dear" tegen de rest. 's Nachts kost de naam Kate een oogje.
// Overdag valt nergens een woord over een mouw, een tent, een grote lap, roze, of voor wie ze iets naaide.
// Nieuwe naam: Gerrit, de man van Rita, heet in het Engels Walt. Eén plek om te wijzigen: NAMEN_EN.gerrit.
Object.assign(D.NAMEN_EN, { gerrit: 'Walt' });
{
const { bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, riek: RI, otis: OT, ivo: IV, cora: CO, nell: NE, ada: AD, gerrit: GE } = D.NAMEN_EN;

D.GESPREK.vrij12 = {
  // ---- DE OCHTEND: Bobble sleept je aan de waslijn door de boomgaard
  sleep: [['gloop', 'Bobble? Where are we going?']], // ballon onderweg
  lijn: [['kaat', 'Three sheets in the grass. They were clean at seven.'], ['riek', 'Is that you, Gloop? I heard something fall over.'], ['gloop', 'A pole. And Bobble has the clothesline in his mouth.'], ['kaat', 'Don\'t pull on it. He\'ll think you\'re playing.'], ['riek', 'Just let him walk, sweetheart. As long as he goes the right way.'], ['gloop', 'Does he know which way that is?'], ['riek', 'Of course not, he\'s a dog. He follows his nose.'], ['kaat', 'Twenty-four clothespins. Or did I count this one already?']],
  lijnklaar: [['gloop', 'One of the sheets is crooked.'], ['kaat', 'Crooked dries just fine. Leave it, or that dog starts over.']],

  // ---- HOE DROOMT ZE?
  deken: [['riek', 'Come here, dear. You can smell my quilt. Just smell. No licking.'], ['gloop', 'Why is every patch a different color?'], ['riek', 'They\'re all different days. I was young on the left. The right side\'s more recent.'], ['gloop', 'Which one do you like best?'], ['riek', 'The hayloft. The yellow one. I\'d like to go back there, but I never stay long.']],
  dubbel: [['gloop', 'This one\'s folded over.'], ['riek', 'There was something about that one.'], ['gloop', 'What was it?'], ['riek', 'In my sleep, I almost get there. Then I wake up, and it\'s gone.', [['Is that bad?', 1, 'Not for anybody else. I walk around with it all morning.'], [`Ask ${KA}.`, 1, 'Then she says, "I\'m sure it\'s fine, Mom." And she makes me tea.'], ['Maybe it\'ll come back to you.', 1, 'That\'s what I say every night, dear. And then I lie down and try again.']]]],
  openvouwen: [['riek', 'No, dear. That one isn\'t finished.']],
  // Rita slaapt. Haar hand ligt op wit. Eén halve zin per lap die ze raakt
  hand: { wit: 'More soap...', groen: 'Get up, you\'re fine...', geel: 'It tickles...' },
  handzeep: [['gloop', 'Her hand didn\'t move.']], handop: [['gloop', 'That smell doesn\'t work anymore.']], handdeur: [['gloop', 'The door blew open. Her hand went back to the white one.']],
  brood: 'Not at teatime, dear.', // Rita in haar slaap, bij brood of lampolie
  mina: [['mina', 'Look. She\'s smiling.'], ['gloop', 'Her hand goes to whatever she smells.'], ['mina', 'Just like Bobble.']],
  bijna: [['kaat', 'Food! Six hands, and I want to see all six of them clean!'], ['riek', 'Oh, sweetheart. I was almost there.'], ['kaat', 'Where?'], ['riek', 'Yes. That\'s the question.']],

  // ---- KLUSSEN
  kaathoed: [['kaat', 'I can\'t find my hat. I\'ve looked everywhere.'], ['gloop', 'It\'s on the nail. Behind you.'], ['kaat', 'I looked there.'], ['kaat', 'I did look there. Didn\'t I?']], // alleen na nacht 5
  // Otis staat bij het hek van Rita en kan er net niet bij. Hij zegt niet voor wie hij kwam. Jij stuitert tegen de stam, hij vangt één appel met zijn pet
  otiswerk: [['otis', 'That apple. I can almost reach it.'], ['gloop', `You could ask ${RI}.`], ['otis', 'I was about to. I\'ve been about to since lunch.'], ['otis', 'You bounce against the tree, and I\'ll catch. Quietly.']],
  otiswerkklaar: [['otis', 'Got it. Right in the cap.'], ['gloop', 'Are you going to eat it?'], ['otis', 'No, no. It\'s not that kind of apple.']],
  d13appel: [['gloop', 'There\'s an apple on your board.'], ['otis', 'Yes. Don\'t touch it. It\'s winning.']], // de ochtend erna, de appel ligt op zijn dambord
  nellwerk: [['nell', `The flowers by ${GE}'s stone are thirsty. Do you have any water in you?`], ['gloop', 'Up to here.'], ['nell', 'Slowly, please. They\'re not used to visitors.']],
  nellwerkklaar: [['nell', 'There. The little blue one just sat up.'], ['gloop', 'Who planted that one?'], ['nell', 'I don\'t know. Every year there\'s one I didn\'t plant.']],

  // ---- DE AVOND
  avond: [['kaat', `${MI}'s staying with ${CO} and ${IV}, Mom. I'm sleeping at your place.`], ['riek', 'How nice, sweetheart. Is something wrong?'], ['kaat', 'No. Somebody has to count the medicine.'], ['gloop', 'Can I come in, too?'], ['kaat', 'No wet things near the quilt.']],
  slapenniet: [['gloop', `Why does ${RI} always wake up?`]] // nacht 6 overgeslagen. Na de nacht komt er GEEN laatste gedachte
};

// ---- NACHT 6. Zelfde sleutels als D.GESPREK.n6
D.GESPREK.n6_EN = {
  wakker: [['kaat', 'Mom? Are you asleep?', [['No, sweetheart.', 1, 'Me neither.'], [`No, ${KA}.`, 0, `${KA}? Are you mad at me?`], ['(Say nothing.)', 1, 'You\'re not snoring. So you\'re awake.']]], ['kaat', 'They say I was playing cards. All evening.'], ['kaat', `${TE}, ${BO}, ${PR}, and ${SJ}. The four of them wouldn't make that up.`], ['kaat', 'I remember counting the chickens. After that, nothing. I\'ve gone over it three times.']],
  kip: [['kaat', 'And there was a chicken on my head. I haven\'t told anyone that.']],
  begon: [['kaat', 'Is this how it started with you?', [['You were asleep, sweetheart.', 1, 'How would you know that?', 'sliep'], ['You still count just fine.', 1, 'Not today. Twenty-three clothespins. And then twenty-four again.', 'telt'], ['(Say nothing.)', 1, 'Never mind, Mom. It\'s not your fault.', 'zweeg']]]],
  nogeens: [['kaat', 'Say it again.', [['You were asleep.', 1, '']]]],
  // DE LAATSTE LAP. Eerst gaat alles uit beeld: buik, boekje, doel, knoppen, muziek
  naald: [['riek', 'Oh. You\'re still up.'], ['riek', 'Hold this for me.']],
  // DEZE ZIN STAAT VAST. Daarna vijf tellen niets
  mouw: [['riek', 'A tent doesn\'t have sleeves.']],
  vraag: [['riek', 'I thought, I must be seeing it wrong. I see so much wrong.'], ['riek', 'So I sewed them on. Nice and neat.'], ['riek', 'Did I do something wrong?', [['No. But it wasn\'t a tent.', 1, 'No. Well. I\'m glad somebody says so.', 'waarheid'], ['It\'s beautiful work.', 1, 'It is, isn\'t it? And I had fabric left over.', 'troost'], ['(Say nothing.)', 1, 'No. I don\'t know, either.', 'zweeg']]]],
  boos: [['riek', 'There you are. Angry little thing.'], ['riek', 'Keep the thread. In case it comes loose.']]
};
D.LOS.n6_EN = {
  appel: 'I hear that sheet needs washing again.', hooi: 'Hay on the sheets. And I\'m sleeping on those tonight.', taart: 'Who has apple pie?', tobbe: 'Doesn\'t this tub smell like something?',
  telt: ['Sixteen, seventeen... no.', 'One, two, three...', 'Eleven. Was I at eleven?'],
  ruik: { geel: 'A summer in the hayloft. It itched all over.', groen: `${GE}'s jacket. He fell out of the apple tree, right into the hay.`, wit: `${KA} had just been born. All I did was laundry.`, bruin: 'A calf, in the middle of the night. It came out backward.', zwart: `When we buried ${GE}. Everybody brought food.`, rood: `A village party. I danced with ${TE}'s father. He never got tired.` },
  eten: 'Food! Six hands, and I want to see all six of them clean!',
  zondermuts: 'Bobble, outside.', eerstterug: 'Go back first.', samen: 'Give me your hand. First over here. And then there.',
  droom: { geel: `Don't say I was here. Not even to ${GE}.`, groen: 'Right out of the tree. And then he acts like he was going to lie down anyway.', wit: 'What an angry little thing. She\'ll be fine.', bruin: 'Hold the lamp up higher. No. Give it to me.', zwart: 'Put the pie over there. Next to the others.', rood: `I laughed so hard. I was walking home to tell ${GE} about it.` }
};
// HET SCHERM VAN DE DROOM: teksten uit 56-droom.js. dag = wat er bij een lap in beeld staat
D.DROOM_EN = {
  doel: 'Bring her hand to the patch that isn\'t finished.',
  dag: { geel: 'A summer in the hayloft', groen: `${GE} falls out of the apple tree`, wit: `${KA} has just been born`, bruin: 'A calf, in the middle of the night', zwart: `${GE} is buried`, rood: 'A village party', roze: 'Not finished' },
  raamopen: 'The window is open. Your little cloud blows away.', vast: 'Her hand feels around, and stops. She can\'t find the way from here.', fris: 'Fresh air. Her hand is back, and you can smell everything again.', pakt: 'She takes your hand.', trekt: 'She pulls it back.',
  weg: 'Come on. I know the way.', blaas: 'Click a smell: blow', wijs: 'Point at a patch: smell', pijl: 'Up arrow: smell', raamdicht: 'Close window', lucht: 'Fresh air',
  geprobeerd: 'Tried tonight', nogniets: 'Nothing yet.', dicht: 'B: close', houdt: 'She\'s holding on to you.', muts: 'H: hang up the nightcap', raamuit: 'R: out the window', drup: 'Wait until you\'ve dripped. Then lean over her.'
};
D.DOEL.n6_EN = {
  was: ['Help with the clothesline', 'Bobble has to take the rope to the other pole. If you pull, he thinks it\'s a game.'], deken: [`Sit down with ${RI}`, 'She has a quilt on her lap. You\'re allowed to smell it.'], n6Muts: ['Borrow the nightcap', 'It\'s on the lamp hook. The window is open.'], n6Kaat: [`Wait until ${KA} is asleep`, 'She\'s in the blue bed.'],
  n6Droom: ['Bring her hand to the last patch', 'Close the window first. If it\'s open, she starts at the white one again.'], n6Terug: ['Hang up the nightcap', 'On the lamp hook. Then out the window.']
};

D.BOEK.vrij12 = {
  vraag: { lap: `How do I get ${RI} to the last patch?` },
  weet: { lap: { dichtst: 'Bobble went to the apples that were closest.', tweekeer: 'The same smell didn\'t work twice.', hand: 'Her hand does the same thing in her sleep.', lucht: 'Fresh air, and she starts at the white one again.', slaap: `${RI}: "In my sleep, I almost get there."` } },
  hulp: { kaat: `${KA} is looking for her hat. At her house.`, otis: `${OT} can't quite reach an apple. By ${RI}'s fence.`, nell: `${NE}'s flowers are thirsty. At the graveyard.` }
};
D.BOEK.n6_EN = { tent: `${RI}: "A tent doesn't have sleeves."` }; // pas de ochtend erna, bij de tekening van een mouw
D.VERDACHT12 = 'How could it look like me?'; // boven de rij gezichten, vanaf de ochtend na nacht 6, zonder melding
D.OPVANG12 = [
  { id: 'kwartje', wie: ['ada', 'dot'], g: [['ada', 'I owe you a quarter. From last spring.'], ['dot', 'It\'s fine. Keep it.'], ['ada', 'I can\'t keep it. I\'ve been teaching "borrow" and "keep" all week.']] },
  { id: 'wed', wie: ['ivo', 'mina'], g: [['ivo', 'Bet you I can hold my breath until that duck moves.'], ['mina', 'It\'s wood.'], ['ivo', 'It is? Since when?'], ['mina', 'Two marbles.']] }
];
}
// Eigen zinnen van de bouwer: doelen, knoppen, en wat er in de losse schermen staat. Nog niet nagelezen
{
const N = D.NAMEN_EN, V = D.GESPREK.vrij12, G = D.GESPREK.n6_EN;
V.hand.zwart = 'So much pie...'; V.handlucht = 'Fresh air. Her hand is back on the white one.';
V.te_vroeg = ['Not now. I\'m tied to a clothesline.'];
V.los = { kaat: ['Twenty-two, twenty-three... you made me lose count.', 'Crooked is fine.'], riek: ['I\'m not asleep, dear. I\'m resting my eyes.', 'Thank you for that. The hayloft, was it?'], otis: ['I\'m just standing here. That\'s allowed.'], nell: ['Slowly. They\'re drinking.'], mina: ['Grandma talks when she sleeps. Mostly about pie.'], truus: ['The bowl stays in the oven until Saturday. Don\'t ask me what\'s in it.'], bol: ['I found a pea on the bench this morning. I kept it.'], prul: ['We counted the cabbages twice. They are still cabbages.'], sjaan: ['Quiet night, hon. Everybody was tired.'], cora: ['Bet you she eats that apron.'], hank: ['Quiet today. I don\'t trust it.'], lou: ['I\'m working on a slow one.'], vera: ['It smells like rain. And soap.'] };
V.appelmis = ['Not that one. That one was in a hurry.', 'Almost. I had it with my beard.', 'A little earlier. Or later.'];
V.nellsnel = ['Slowly, please.', 'Too fast. She\'s only little.'];
V.klop = [['gloop', 'There\'s a light on.']];
D.DOEL.vrij12 = {
  lijn: ['Help with the clothesline', 'Bobble has to take the rope to the other pole. He walks to whatever he smells.'], deken: [`Sit down with ${N.riek}`, 'She\'s in her chair, inside. She has a quilt on her lap. You\'re allowed to smell it.'],
  vrij: ['The rest of the day is yours', 'You can help somebody, or sit on the bench by the notice board until it\'s dark.'], huis: [`Go to ${N.riek}'s house`, 'She falls asleep every night, and she wakes up just before the end.'], bed: ['Go to sleep', 'Your hole is right here.'],
  raam: [`Climb in through ${N.riek}'s window`, 'It\'s open. There\'s a basket of smells under it.'], thuis: ['Go to sleep', 'In your hole. It\'s late.'] };
D.BOEK.vrij12.regel = { deken: `${N.riek} says I can smell her quilt.`, huis: `${N.riek} wakes up just before the last patch. Every night.` };
D.KNOP12 = { zitten: 'sit down with her', hoed: 'ask what she\'s looking for', otis: 'ask what he\'s waiting for', appel: 'bounce against the tree', nell: 'ask about the flowers', giet: 'water it', klop: 'knock', bank: 'sit down', trek: 'pull', plek: 'swallow some' };
D.LAPPEN_EN = { stil: 'Sit still.', ruiken: 'smell', openvouwen: 'unfold', kiezen: 'choose', blazen: 'blow', deur: 'open the door', hoofd: 'Bring her hand to the yellow patch.' };
const Q = D.DROOM_EN;
Object.assign(Q, { geur: { zeep: 'soap', hooi: 'hay', appel: 'apple', brood: 'bread', olie: 'lamp oil' }, en: ' and ',
  lap: ['', Q.dag.geel, Q.dag.groen, Q.dag.wit, Q.dag.bruin, Q.dag.zwart, Q.dag.rood, Q.dag.roze],
  meld: { waait: Q.raamopen, op: 'You\'re out of {geur}.', niets: 'No other patch smells like {geur}. You can keep it.', werkt: 'The {geur} worked. Now it\'s used up.', vast: Q.vast, fris: Q.fris, leidt: Q.pakt, trek: Q.trekt },
  hulp: [Q.blaas, Q.wijs], hulptoets: ['1 to 5: blow', Q.pijl], knop: { r: [Q.raamdicht, Q.lucht], b: 'Notebook' }, boek: ['Bobble went to the apples that were closest.', 'The same smell didn\'t work twice.', '"In my sleep, I almost get there."'], boekrechts: Q.geprobeerd, boekleeg: Q.nogniets, boekdicht: Q.dicht, los: Q.houdt, weg: [Q.muts, Q.raamuit], terug: D.LOS.n6_EN.eerstterug, leidt: Q.weg });
D.SLOT12 = [`${N.riek} got to the last patch tonight.`, `${N.riek} woke up just before the end again.`, 'That\'s the end of day 12. There\'s no day 13 yet.'];
Object.assign(D.TALEN.en.zinnen, { 'Zonder geur is het gewoon blazen.': 'Without a smell, that\'s just blowing.', 'Dat ruikt nergens naar. Zelfs voor mij niet.': 'That doesn\'t smell like anything. Not even to me.', 'Gaap.': 'Yawn.', 'Snuf.': 'Sniff.', 'Als hij maar de goede kant op gaat.': 'As long as he goes the right way.', 'Blaas een geur met de wind mee. Houd Q vast.': 'Swallow a smell. Then hold Q to blow it along with the wind.', 'Wie speelt daar?': 'Who\'s playing that?', 'Wacht tot je gedrupt hebt. Ga dan pas boven haar langs.': 'Wait until you\'ve dripped. Then crawl over her.', 'door het raam': 'climb in', 'muts lenen': 'borrow the nightcap', 'luisteren': 'listen', 'trekken': 'pull', 'blazen': 'blow' });
}
}
