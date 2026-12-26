// Bron: gesprekken/engels/speurspel-en.js. Alleen in het Engels: in het Nederlands is er nog geen speurspel
if (D.TAAL === 'en')
// HET SPEURSPEL: teksten bij inhoud/bouwklaar/SPEURSPEL.md. Laden NA engels/dag-3-en.js. Nog niet gezien door Thijs.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, kip: KI } = D.NAMEN_EN;
const WAAR = ['gloop', 'At the party, where were you when the square got smashed?'];

// DAG 1, na de kring: één extra vraag aan elk van de vijf
D.WAAR1 = {
  truus: [WAAR, ['truus', 'At the edge of the square.'], ['gloop', 'Was anyone with you?'], ['truus', 'No.']],
  bol: [WAAR, ['bol', `Behind ${KA}. She was holding ${MI}'s hand, and I was holding on to ${KA}'s sleeve. I'm not proud of it.`]],
  kaat: [WAAR, ['kaat', `In front of ${BO}. He was shaking so hard that I could feel it.`], ['kaat', `And I had ${MI} by the hand. What if I'd let go of her?`]],
  prul: [WAAR, ['prul', 'We were in front, of course. Nobody was in front of us. That is where a mayor stands.'], ['gloop', `Did you see ${SJ}?`], ['prul', 'Yes, she was next to her barrel. She has a very broad back.']],
  sjaan: [WAAR, ['sjaan', 'Next to my barrel, hon. Where else?'], ['gloop', `Did you see ${PR}?`], ['sjaan', `See him? ${PR} was behind me, hanging on to my apron.`], ['sjaan', 'And nine of my chairs are broken. Someone has to pay for all this.']]
};

// DE PAGINA. Een vakje toont alleen wat iemand zei. Nergens zetten dat het een van deze zes is
D.VERDACHT = {
  kop: 'Who was in the square?',
  vraag: ['Where were you?', 'Who saw you there?', 'Why would they want me gone?'],
  ik: 'Me', redenzelf: 'None. I think.', eigen: 'Me: asleep, in the cave.', leeg: '?', niemand: 'Nobody, so far.', odd: 'Odd',
  zelf: { gloop: 'Asleep, in the cave.', truus: 'At the edge of the square.', bol: `Behind ${KA}.`, kaat: `In front of ${BO}, holding ${MI}'s hand.`, prul: 'In front. Nobody was in front of them.', sjaan: 'Next to her barrel.' },
  gezien: { gloop: 'Nobody, so far.', truus: 'Nobody, so far.', bol: `${KA}: "He was shaking so hard that I could feel it."`, kaat: `${BO}: "I was holding on to ${KA}'s sleeve."`, prul: `But ${SJ}: "${PR} was behind me."`, sjaan: `${PR}: "She was next to her barrel."` },
  reden: { kaat: `She doesn't want me near ${MI}.`, sjaan: '"Someone has to pay for all this."', truus: 'Nobody buys her nails anymore. They use my slime.' }, // truus pas vanaf dag 3,
  // 's avonds op het bankje, vanaf dag 2
  steen: { vraag: 'Who do I suspect tonight?', niemand: 'None of them.', anders: { truus: `Not ${TR} anymore, then.`, bol: `Not ${BO} anymore, then.`, kaat: `Not ${KA} anymore, then.`, prul: `Not ${PR} anymore, then.`, sjaan: `Not ${SJ} anymore, then.`, gloop: 'Not me anymore, then.' } }
};

// "THAT'S ODD." a en b zijn de twee kaartjes. `na` is wie het zegt als je ernaar vraagt. b als tabel: neem de getuige die de speler gehoord heeft
D.RAAR_KOP = 'That\'s odd.';
D.RAAR_KIES = { vraag: 'What did I hear that doesn\'t match this?', fout: 'No. Those two can both be true. What doesn\'t match?' }; // vanaf de tweede melding kiest de speler zelf de zin
D.RAAR_KNOP = 'Ask about something odd';
D.RAAR = {
  kip: { dag: 1, a: `${KA}: "My henhouse was closed until the square got wrecked."`,
    b: { bol: `${BO}: "There was a chicken under the cake table. The square was still in one piece then."`, mina: `${MI}: "${KI} was sitting on my lap. Everyone was still dancing."`, prul: `${PR}: "A chicken walked across the stage. People danced for another hour."` },
    vraag: 'How did a chicken get out before that?', lijst: 'How did a chicken get out before the square was wrecked?',
    na: { // bij Kate begint gewoon D.ONTKNOPING.kippen, zij krijgt hier geen eigen antwoord
      bol: [['gloop', 'How did that chicken get to the party?'], ['bol', `I don't know. She was already there when I put the cake down. Ask ${KA}, they're her chickens.`]],
      mina: [['gloop', `How did ${KI} get to the party?`], ['mina', 'She walked. She\'s a chicken, not a pumpkin.']],
      prul: [['gloop', 'How did that chicken get on your stage?'], ['prul', 'Up the steps, like everyone else. We found it very rude.']] } },
  voor: { dag: 1, a: `${PR}: "Nobody was in front of us."`, b: `${SJ}: "${PR} was behind me."`, vraag: 'Why would he say that?', lijst: `Why did ${PR} say he was in front?`, verderna: 'He won\'t tell me. Not me.',
    na: {
      prul: [['gloop', `${SJ} says you were standing behind her.`], ['prul', 'We were in front.'], ['gloop', 'In front of what?'], ['prul', 'Of the wall.']],
      sjaan: [['gloop', `${PR} says he was in front.`], ['sjaan', 'In front of whom, hon? Do you want to see what he did to my apron?']] } },
  klop: { dag: 2, dicht: 'deken.opgelost', a: 'Someone folded my blanket very neatly.', b: 'But they didn\'t knock.', vraag: 'Why not just knock?', lijst: 'Why didn\'t they just knock?',
    na: { // Teun hoort hier niet bij: zijn verspreking krijgt geen melding
      sjaan: [['gloop', 'Someone brought my blanket back, but they didn\'t knock.'], ['sjaan', 'Who still knocks around here, hon? Everyone\'s scared of who might open.']],
      kaat: [['gloop', 'Someone brought my blanket back, but they didn\'t knock.'], ['kaat', 'So somebody was at your door, and you didn\'t notice? Do you ever lock it?']] } },
  groet: { dag: 2, a: `${BO}: "He didn't say good evening."`, b: 'I say it to everyone. Even to the ducks.', vraag: 'Then why didn\'t I?', lijst: 'Why didn\'t I say good evening?' }, // geen `na`: Gloop hoorde dit met de hoofddoek op. Laat hem even stil staan
  kaas: { dag: 3, dicht: 'scharnier.opgelost', a: 'Someone took a piece of iron.', b: 'They left cheese in its place.', vraag: 'Who pays for something they steal?',
    na: {
      dot: [['gloop', 'Who pays for something they steal?'], ['dot', 'I don\'t know. Most people here don\'t even pay for what they buy. Sorry. Forget I said that.']],
      kaat: [['gloop', 'Who pays for something they steal?'], ['kaat', 'What if it\'s someone who can\'t afford a padlock? Then why didn\'t they just ask me?']] } },
  nagels: { dag: 3, a: `${TR} sold eleven nails this year.`, b: 'I\'ve been fixing things here for eight years.', vraag: 'Why did nobody tell me?',
    na: {
      truus: [['gloop', 'Why didn\'t you tell me about the nails?'], ['truus', 'You never asked.']],
      bol: [['gloop', `Did you know about ${TR}'s nails?`], ['bol', 'Yes. I was going to tell you. Then my oven door broke, and you had it fixed in a minute.']],
      sjaan: [['gloop', `Did you know about ${TR}'s nails?`], ['sjaan', 'Everyone did, hon. But who\'s going to complain about free repairs?']] } }
};
}
