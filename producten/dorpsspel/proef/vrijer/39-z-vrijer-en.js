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
  kringkaat: ['kaat', 'And then last night. My henhouse was wide open, and I\'m still missing three chickens.'],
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
}

// de laatste zin op het plein zegt nu waar de bel voor is
D.GESPREK.w1.plein[D.GESPREK.w1.plein.length - 1] = D.GESPREK.vrijer1.pleinslot;
