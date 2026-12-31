// Bron: gesprekken/engels/dag-1-vrijer-en.js
// DAG 1 VRIJER, voor de gratis proef, 26 december. Alleen de Engelse zinnen. Inhoud: inhoud/bouwklaar/VRIJE-DAG-1-PROEF.md.
// Laden NA alle andere teksten van dag 1 en 2 (ook na 39-werkdagen3-en.js en 39-werkdagen6-en.js), want dit vervangt losse regels daaruit. Nog niet gezien door Thijs.
// Vorm als altijd: [wie, zin, [[knop, 1, antwoord, vlag], ...]]. Een antwoord dat een lijst is, speelt als gesprekje, net als in de kring.
// PIFFLE: altijd "we" en "our", nooit samentrekkingen.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE } = D.NAMEN_EN;

D.GESPREK.vrijer1 = {
  // ---- 1. HET PLEIN EN DE BEL
  // vervangt de laatste zin van GESPREK.w1.plein ("Please do. After that, ..."), zodat de speler weet waar de bel voor is
  pleinslot: ['prul', 'Please do. Then come and find us. We have a bell, and we all have to talk about you.'],
  // de eerste keer E bij Piffle
  bel: [['prul', 'One ring, and everybody comes to the meeting. We shall begin when you are ready.'], ['prul', 'We are in no hurry. We are cold, but in no hurry.', [
    ['Ring the bell.', 1, 'Good. Cover your ears. Do you have ears?', 'bel.luid'],
    ['Where were you that night?', 1, '', 'bel.waar'], // speelt D.WAAR1.prul zonder de eerste zin van Gloop. Daarna belnog
    ['Not yet.', 1, 'Take your time. We cannot feel our toes anymore, so that is one less thing.', 'bel.nog']]]],
  belnog: [['prul', 'Are you ready now?', [['Ring the bell.', 1, 'Good. Cover your ears. Do you have ears?', 'bel.luid'], ['Not yet.', 1, 'No hurry. Still cold.', 'bel.nog']]]], // elke volgende keer
  belzelf: 'We are now in a hurry.', // ballon, na 8 minuten. Dan luidt hij zelf
  belvanzelf: [['prul', 'There you are. We started without you. Then we noticed it was about you.']], // alleen als hij zelf luidde en jij later komt, vóór de eerste zin van de kring

  // ---- KATE VOOR DE KRING. Eerste gesprek. Zij zegt hier al de zin die op de "That's odd"-kaart staat
  kaatvoor: [['kaat', 'My henhouse was closed until the square got wrecked. Now it\'s open, and I\'m missing three chickens.'], ['gloop', 'I didn\'t open it.'], ['kaat', 'Then who did?']],
  // je wilt het haar al uitleggen. Niet "in front of everybody": straks hoort ze het alleen, en wil ze het zelf vertellen
  kaatnogniet: [['kaat', 'Not now, Gloop. First the meeting. After that, I\'ll listen.']],
  // vervangt Kates zin over het kippenhok in de kring, maar alleen als kaatvoor al gespeeld is
  // hoeveel er nog weg zijn op het moment van de vergadering
  kringkaat: { 3: ['kaat', 'And then last night. My henhouse was wide open, and I\'m still missing three chickens.'], 2: ['kaat', 'And then last night. My henhouse was wide open, and I\'m still missing two chickens.'], 1: ['kaat', 'And then last night. My henhouse was wide open, and I\'m still missing one chicken.'] },
  kiplos: [['gloop', `That's one of ${KA}'s chickens. What's she doing out here?`]], // bij een losse kip, als het spoor nog niet liep

  // ---- TILDA
  truuszag: [['truus', 'I saw something that night.'], ['gloop', 'What?'], ['truus', 'Hold this first.']], // na de kring, direct gevolgd door vrij.truus
  truusvoor: [['truus', 'I saw something that night.'], ['gloop', 'What?'], ['truus', 'After the meeting. Then you hold something, and I talk.']], // voor de kring

  // ---- 3. DE PET VAN OTIS
  // Otis slaapt met zijn hoofd op het bord, dus Piffle ziet twee mensen. Vandaar "Your opponent is asleep"
  petbegin: [['prul', 'Good day, Otis. Your opponent is asleep.'], ['gloop', '...']], // altijd eerst
  petniets: [['prul', 'If you see that slime, do not talk to it.'], ['gloop', 'Good idea.'], ['prul', 'Finally. Somebody sensible.']], // je hoorde Piffle of Sal nog niet, of maar één van de twee
  petkeus: [['prul', 'Who is winning?', [['Where were you standing that night?', 1, '', 'pet.waar'], ['Have you seen that slime?', 1, '', 'pet.slijm'], ['(Say nothing.)', 1, '', 'pet.stil']]]],
  petkeusnog: [['prul', 'Anything else, Otis?', [['Where were you standing that night?', 1, '', 'pet.waar'], ['Have you seen that slime?', 1, '', 'pet.slijm'], ['(Say nothing.)', 1, '', 'pet.stil']]]], // na slijm of stil. Laat weg wat al gekozen is
  petwaar: [['prul', `Behind ${SJ}. She has a very broad back.`], ['gloop', 'You told that slime you were in front.'], ['prul', 'We were in front. Of the wall.'], ['prul', 'That stays between us, Otis.']], // na zin 3 even stil. Spoor af, Piffle loopt weg
  petslijm: [['prul', 'It was here a minute ago. It leaves a mark, you know.'], ['prul', 'You should wipe that.']], // tussen de zinnen kijkt hij naar de stoel
  petstil: [['prul', 'You are quiet today.'], ['gloop', 'Bad move.'], ['prul', 'Yes. It probably was.']],
  petotis: [['otis', 'That\'s my cap. And that\'s my chair. Bad move.']], // Piffle is weg. Otis hoorde niets
  petotisnog: [['otis', 'My cap again. You could just ask, you know.']], // elke volgende keer

  // DAG 2, alleen wie op dag 1 de pet op had. Vervangt minaraam, anders lijkt het of Gloop het idee voor het eerst hoort
  minaraampet: [['mina', `Psst! ${SJ} won't let you in, will she?`], ['gloop', 'No.'], ['mina', `She'd let ${TR} in. ${TR}'s headscarf is on a hook at the forge.`], ['mina', `If you put that on, they'll think you're ${TR}. Nobody in there looks very closely.`], ['gloop', 'It worked with a cap.'], ['mina', 'What cap?'], ['gloop', 'Nothing.'], ['mina', `Just put it back after. ${TR} is always asleep by ten.`]]
};

// ---- 2. HET BOEKJE. Regels citeren letterlijk wat iemand zei
D.BOEK.vrijer1 = {
  vraag: { kippen: `Who let ${KA}'s chickens out?`, prul: `Where was ${PR} standing?`, prulbeide: `Where was ${PR}, really?`, truus: `What did ${TR} see?`, kaars: 'Whose candle was in the cave?' }, // prulbeide zodra je Piffle en Sal allebei hoorde. Eerder zou "really" al zeggen dat hij liegt
  weet: {
    kippen: { kaat: `${KA}: "My henhouse was closed until the square got wrecked."` }, // de rest staat al in BOEK.vrij.weet.kippen
    prul: { prul: `${PR}: "Nobody was in front of us."`, sjaan: `${SJ}: "${PR} was behind me."`, opgelost: `Behind ${SJ}. He told Otis. He thinks he told Otis.` },
    truus: { zag: `${TR}: "I saw something that night."`, opgelost: `${TR}: "The lamps went out. Then lightning. I saw a huge back."` },
    kaars: { zelf: 'It was already burning when I got there.', kaat: `${KA} thinks it was ${MI}'s. I'm not supposed to bring it up.`, open: 'Not today, I think.' } },
  pijl: 'show me'
};

// ---- 4. HET BORD
D.DOEL.vrijer1_EN = { geen: ['Who was in the square?', 'Ask around.'], laat: ['It\'s getting late.', 'Sit on the bench when you\'re tired. Or keep going.'] };

// ---- 5. HINTS, Gloop hardop. vaag = na 3 minuten, plek = na 5 minuten. Kies de eerste die past, van boven naar beneden
D.HINT1_EN = {
  geen: { vaag: 'Everybody saw something. I should ask.', plek: `${SJ} talks to everybody. She's in front of the inn.` },
  bel: { vaag: `${PR} still has that bell.`, plek: `${PR}'s in the square, next to the bell. He looks cold.` }, // alles wat kan is gedaan, alleen de kring nog niet
  kippenklaar: { vaag: 'I think I know what happened to those chickens.', plek: `I should tell ${KA}. She's at her house.` }, // je hebt genoeg, en de kring is geweest
  kippen: { vaag: 'Somebody must have seen those chickens.', plek: `${MI} sees everything. I could ask her.` },
  kippenmina: { vaag: 'Somebody must have seen those chickens.', plek: 'I haven\'t really looked at that henhouse.' }, // je sprak Mina al
  prulalleen: { vaag: 'Somebody must have stood next to him.', plek: `${SJ} has a broad back. I could ask her.` }, // je hoorde alleen Piffle
  sjaanalleen: { vaag: `${PR} would say it differently, I think.`, plek: `I could ask ${PR}. He's in the square.` }, // je hoorde alleen Sal
  prul: { vaag: 'He won\'t tell me. Not me.', plek: 'He\'d tell Otis. There\'s an empty chair there. And a cap.' },
  truusvoor: { vaag: 'She said she saw something.', plek: `She wants the meeting first. ${PR} has the bell.` },
  truus: { vaag: 'She said she saw something.', plek: 'She\'s at the forge. I can hear her hammer.' }
};

// ---- 7. "THAT'S ODD." De naam in de vraag, het antwoord eronder als hij is opgelost, en anders wat je ermee kunt
D.RAAR.kip.vraag = 'How did a chicken get out before the square got wrecked?';
D.RAAR.kip.antwoord = `${KA} left the henhouse open herself. She was in a hurry.`;
D.RAAR.kip.verder = `I could ask ${KA} about this.`;
D.RAAR.voor.vraag = `Why did ${PR} say he was in front?`;
D.RAAR.voor.antwoord = `He was behind ${SJ}. He told Otis. He thinks he told Otis.`;
D.RAAR.voor.verder = `I could ask ${SJ} about this.`;
D.RAAR.voor.verderna = 'He won\'t tell me. Not me.'; // als je Piffle en Sal er allebei naar vroeg
D.RAAR.voor.na.prul = [['gloop', `${SJ} says you were standing behind her.`], ['prul', 'We were in front.'], ['gloop', 'In front of what?'], ['prul', 'Of everybody.']]; // "Of the wall" zegt hij alleen tegen "Otis"
D.RAAR.klop.vraag = 'Who brings back a blanket, and doesn\'t knock?';
D.RAAR.klop.antwoord = `${TE}, the miller. He thought I'd be cold.`;
D.RAAR.klop.verder = `I could ask ${SJ} about this.`;
D.RAAR.groet.vraag = 'Why didn\'t I say good evening?';
D.RAAR.groet.verder = `I can't ask ${BO}. He told ${TR}, not me.`;
D.VERDACHT.zelf.prul = 'In front. "Nobody was in front of us."';

// ---- DAG 2: DE MOLENAAR BRACHT DE DEKEN. Bun begint met wat hij zelf niet deed
D.GESPREK.vrij2.nachtdeken = [
  ['bol', `It wasn't me who brought Gloop's blanket back. It was ${TE}, the miller.`],
  ['bol', 'He was bringing me flour this morning, and there it was. In the middle of the square.'],
  ['bol', `So ${TE} folded it up and put it by Gloop's door. All I did was promise not to tell.`],
  ['bol', `Please don't tell ${KA}. She'll think Gloop was out there again, and she'll never sleep.`, [
    ['I don\'t gossip.', 1, 'I know. That\'s why I\'m telling you.', 'n.zwijg'],
    ['Hm.', 1, 'Thank you.', 'n.zwijg2'],
    ['Ooh, wait till she hears!', 0, `${TR}! You've never gossiped in your life!`]]]];
D.BOEK.vrij2.weet.deken.opgelost = `${TE}, the miller, brought it back. He doesn't want people to know.`;
D.BOEK.vrij2.weet.plek.gevonden = `${TE} found it in the middle of the square. But I was asleep.`;
D.SLOT2_DEKEN = `${TE}, the miller, found your blanket in the middle of the square. You were asleep. Weren't you?`; // vervangt de slottekst van dag 2 bij plek.gevonden

// ---- DE ZIN BOVEN DE KEUZEKNOPPEN, dag 1. Eerste keer de eerste, daarna de tweede. Vervangt de zinnen uit D.PRAAT op die plek
D.VRAAGKOP1_EN = {
  truus: ['Ask. I\'ll keep hammering.', 'Still here? Then ask.'],
  bol: ['I\'m not scared. I just like standing near a door.', 'You can ask me things. From over there.'],
  kaat: ['Make it quick. I\'m counting.', 'What now, Gloop?'],
  mina: ['I\'m not allowed to talk to you. So this isn\'t talking.', 'Mom\'s not looking. Quick.'],
  prul: ['We have a moment. We have several, in fact.', 'We are listening. Briefly.'],
  sjaan: ['Go on, hon. What do you want to know?', 'You again? What is it, hon?']
};
D.VRAAGKNOP1_EN = { waar: 'Where were you that night?', bolfeest: 'Tell me about the party.', niets: 'Never mind.' };

// ---- ALLES KAN OOK VOOR DE VERGADERING (26 december, tweede ronde). truusvoor, kaatnogniet en HINT1_EN.truusvoor hierboven zijn dan niet meer nodig
D.VRIJER2_EN = {
  // Sal en Piffle staan naast elkaar bij de bel. Ballonnen. Geen van beide legt uit wat er niet klopt, dat moet de speler zien
  salbij: 'Is that what we\'re calling it?', // na "Nobody was in front of us."
  prulbij: 'We would remember that.', // na "Piffle was behind me." Hij geeft niets toe
  kou: ['We can still feel one ear.', 'Our toes have stopped complaining. That is a bad sign.', 'We are not shivering. We are warming up the bell.', 'A duck just looked at us with pity.'],
  belavond: 'It is getting dark. We are ringing it now.',
  petgroet: 'Good day, Otis.', petdenk: 'He thinks I\'m Otis. It must be the cap.',

  // ---- DE VERGADERING. Deze vervangen Kates zin(nen) over het kippenhok. Daarna gaat het gewoon door met "I have a child"
  kringtoe: [['kaat', 'About my chickens. I left the henhouse open myself. That wasn\'t Gloop.'], ['kaat', 'But I saw him in the square. We all did.']], // ze gaf het al toe, en zei dat ze het zelf zou vertellen
  kringterug: [['kaat', 'And then last night. He brought my chickens back, yes. But who let them out?']], // ze heeft hem bedankt, maar weet nog niet dat ze het zelf was
  kringterugnieuw: [['kaat', 'And then last night. My henhouse was wide open, and I\'m missing three chickens.'], ['gloop', 'They\'re back in the henhouse.'], ['kaat', 'All three? ...Thank you. But who let them out?']], // ze zitten er weer in, en ze heeft het nog niet gezien
  // Gloop werkte al bij Tilda
  kringtruus: ['truus', 'He works for me now. I\'m the blacksmith. That goes on until the vote.'], // in plaats van "He can work for me until then."
  kringtruusslot: ['truus', 'Good hooks, Gloop. See you tomorrow.'], // in plaats van "Come by the forge later, Gloop."

  // ---- TILDA, KLAAR MET DE HAKEN, VOOR DE VERGADERING. Vervangt vrij.truusklaar
  truusklaar: [['gloop', 'What did you see in the square, the night of the party?'], ['truus', 'The lamps went out. Then lightning. I saw a huge back.'], ['gloop', 'Nothing else?'], ['truus', 'Nope. Then it was dark again, and I ran.'],
    ['truus', `There's a meeting later. ${PR} wants a vote.`], ['gloop', 'About what?'], ['truus', 'About whether you can stay.'],
    ['truus', 'So what are you going to do about it?', [
      ['Find out who did it.', 1, 'Ask them one by one. Not in a group.', 'smidse.wie'],
      ['Keep saying good morning.', 1, 'Good. Start early.', 'smidse.groet'],
      ['Make sure I can stay.', 1, 'Fix a roof. That helps.', 'smidse.blijf']]],
    ['truus', 'Don\'t knock after ten. I\'m asleep, and nothing wakes me up.']],

  hint: { plek: `${SJ} talks to everybody. She's in the square, next to ${PR}.` }, // vervangt HINT1_EN.geen.plek

  // ---- KATE EN DE KIPPEN. fout = bij de vraag "wanneer", in plaats van de gedeelde zin. Ze maakt het klein, en vraagt door
  fout: { sjaan: 'I always have straw on me, Gloop. What does that have to do with the square?', truus: 'So I had a padlock in my hand. That doesn\'t tell me when they got out.' },
  // terug = bij de vraag "wie", als Gloop het eerder al noemde. zeg = Gloop, goed = Kate
  terug: {
    sjaan: { knop: 'The straw on your dress', zeg: 'Then I\'d like to go back to the straw on your dress.', goed: 'I went to get the eggs right before the party. In a hurry.' },
    truus: { knop: 'The padlock in your hand', zeg: 'Then I\'d like to go back to that padlock.', goed: 'I was still holding it when I ran off. I was late already.' },
    hok: { knop: 'Your basket in the henhouse', zeg: 'Then I\'d like to go back to your basket.', goed: 'I put it down in there right before the party. I was in a hurry.' } }
};

// ---- NA DE EERSTE VIER SPELERS (26 december, derde ronde)
D.VRIJER3_EN = {
  // Extra keuze bij Sals "Does Gloop get to say something too", alleen als de pet zijn werk deed. Gloop vraagt het aan iedereen en verraadt dus niets: Piffle verpraat zich zelf, en denkt nog steeds dat hij het tegen Otis zei
  kringprul: ['Where was everybody standing?', 1, [
    ['prul', 'In front. Nobody was in front of us.'], ['sjaan', 'Is that so? Then who was hanging on to my apron, hon?'],
    ['prul', 'We have already discussed this with Otis. In private.'], ['otis', 'With me? I was asleep.'], // even stil
    ['prul', 'You were very quiet, yes. Next question.']], 'kring.prul'],
  kringtruus: { nogniet: ['truus', 'He can work for me until then. He\'s sticky. I need that.'], al: ['truus', 'He works for me until the vote. He\'s sticky. I need that.'] }, // vervangt ook VRIJER2_EN.kringtruus

  // Tilda. vuurklaar komt voor de eerste haak en loopt vanzelf door in truushaak1. vader vervangt alleen de eerste zin van vrij.truusvader
  vuurklaar: [['gloop', 'You\'re not afraid of me.'], ['truus', 'No.'], ['gloop', 'Why not?'], ['truus', 'Hold this hook. I talk better when I\'m hammering.']],
  vader: ['truus', 'You asked why I\'m not afraid of you.'],

  belbord: ['Ring the bell', `${PR} is still waiting in the square.`],
  herberg: ['sjaan', 'They fixed my roof and my windows today. Did you hear all that hammering, hon?'],
  pompoen: `There's still a pumpkin in me. I'll leave it by ${KA}'s cart.`,
  buikterug: 'Some of what\'s in me isn\'t mine. I\'ll take it back first.', // op het bankje, met andere spullen of meerdere dingen in zijn buik
  // eerste als Gloop zag dat Piffle de pet groette, anders de tweede
  petsneller: ['He won\'t tell me. But he did say good day to a cap.', 'He won\'t tell me. He talks to Otis, though. Every day.']
};
}

// de laatste zin op het plein zegt nu waar de bel voor is
D.GESPREK.w1.plein[D.GESPREK.w1.plein.length - 1] = D.GESPREK.vrijer1.pleinslot;
