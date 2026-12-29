// Versie D, dag 6: vragen, briefjes en hints in de vorm van dag 2 tot en met 5. De verhaallijn zelf staat in src/39-werkdagen9e-en.js (D.GESPREK.vrij6 en n3_EN)
// Nieuwe zinnen van 29 december, de schrijver heeft ze nog niet nagelezen
if (D.GESPREK.vrij6 && D.DAG5_EN) {
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, dot: DO, hank: HA, fenna: FE, joop: JO, otis: OT, riek: RI, teun: TE } = D.NAMEN_EN, V = D.GESPREK.vrij6, Y = D.DAG23_EN, Q = D.SMOES;
Q.weet.riek = `${RI} says that walk is news to her.`;
const VANAVOND = 'Do you know what\'s going on tonight?';
D.DAG6_EN = {
  zeg: {
    vraagdot: [['dot', 'No. But everybody straightened their coats this morning. That\'s never for nothing.']],
    vraagivo: [['ivo', 'Nobody asked me. I mean, asked me what?']],
    vraagnell: [['nell', `${BO} wanted to know what time I put my lamp out. He's never wanted to know that before.`]],
    vraagcora: [['cora', 'Nothing, they all say. Bet you a cheese I\'ve never seen so many people in a hurry for nothing.']],
    vraagvera: [['vera', 'No rain, no wind. If they\'re all staying in, it isn\'t because of the weather.']],
    vraaghank: [['hank', 'I\'ve got crates to count. If something\'s going on, it can come here.']],
    vraaglou: [['lou', 'Not much, if you ask the people who\'d know. And I did ask.']],
    vraagsjaan: [['sjaan', 'Nothing, hon. Quiet night.']],
    vraagriek: [['riek', `${KA} says I'm taking a walk with her. That's news to me, dear.`]],
    vraagteun: [['teun', 'I was going to lie down... Is that still allowed?']],
    mina6: [['mina', `${BO}, checkers. Mom, a walk with Grandma. ${JO}, fishing. ${FE}, the ferry till ten. ${TR}, bed.`], ['mina', 'It\'s free this time. You can owe me.']]
  },
  knop: { vraag6: VANAVOND, otis: `Are you playing checkers with ${BO} tonight?`, prul6: 'Is there a meeting tonight?', sjaan6: 'Are you open tonight?', lou6: 'Are you playing at the inn tonight?', mina6: 'What did they all say this morning?',
    zeg: { bol: 'About those checkers.', kaat: 'About that walk.', joop: 'About your fishing.', fenna: 'About the ferry.', truus: 'About going to bed early.' }, draad: 'Do you need any help?', zak: 'Do you need a hand with those?', naald: 'Shall I do the next one?', dotweet: `About ${HA}'s crates.` },
  zegbekers: [['gloop', `Both cups by the checkerboard are ${OT}'s.`], ...V.zegbol.slice(1)],
  // Mina op de ton: wat je overdag nakeek, wil zij eerst horen
  mina: { wie: ['mina', 'So? Who isn\'t doing what they said?'], alle: ['mina', 'All five? I knew it.'], goed: ['mina', 'I knew it.'], niets: ['gloop', 'I don\'t know yet.'], tekort: n => ['gloop', `${n}. I didn't check the others.`],
    nee: ['mina', 'Then maybe they\'re all just taking walks. I\'m not getting in trouble for a walk.'], vraag: 'She wants to know who made something up this morning.' },
  terug: { knop: 'Go back to this afternoon, and check.', slaap: 'Leave it.', vraag: 'I never found out what they\'re really doing tonight.', dag: 'It\'s still light out. Somebody\'s plan doesn\'t add up.' },
  vraag: V && D.BOEK.vrij6.vraag.vanavond, antwoord: 'The inn', open: 'I still don\'t know where everybody\'s going tonight.', weinig: 'I haven\'t checked enough of those plans yet.',
  begin: 'Something is rattling down the road.', ochtend: 'That cart first. Nobody\'s steering it.', avond: 'It smells like soup by the inn.', geenslaap: 'I can\'t sleep yet. I keep smelling soup.',
  nogl: `${MI} is still sitting on that barrel, behind the inn.`,
  ding: { d6bol: Q.weet.bol, d6truus: Q.weet.truus, d6fenna: Q.weet.fenna, d6joop: Q.weet.joop, d6kaat: `${RI}'s cane is on its hook, and her nightcap is ready.`, d6kaars: `${SJ}'s candle has a stripe on it. She lights one at nine, and by one it's gone.`, d6bonen: `Five black beans in the hat. ${PR} said there was one.` },
  brief: { kwart: 'You wrote down what time the lights went out.', kaars: `You wrote down what ${SJ} said about her candle.`, nacht: `You wrote down the beans, and what ${MI} told you.` },
  hint: { kar: 'Something is rattling down the road.', wacht: `${KA} is coming this way.`, bord: 'They\'re all standing at the notice board.', vraag: 'I could ask them what they\'re doing tonight.',
    bol: `${BO} says he's playing checkers with ${OT}. There's a checkerboard on ${OT}'s table.`, truus: `${TR} says she's going to bed early. I could look by her door.`, fenna: `${FE} says the ferry runs till ten. I could look at the ferry.`, joop: `${JO} says he's going fishing. His rod is in the warehouse.`, kaat: `${KA} says she's walking with ${RI}. I could look by ${RI}'s house, in the fields.`,
    sjaan: `Three plans don't add up. ${SJ} hears everything. I could ask her about tonight.`, kijk: 'I wanted to see where they\'re going.', raam: 'I could look through the window of the inn.', bank: 'I know where they\'re going. I could sit on the bench until it\'s dark.', bankgenoeg: 'I know enough for tonight. I could sit on the bench until it\'s dark.',
    klop: `It smells like soup. I could knock at the inn.`, soep: 'I should finish my soup.', zit: 'I could sit here a while longer. People keep passing by.', mina: `${MI} is on a barrel, behind the inn.`, eruit: 'I should go back outside.' },
  n3: { n3Strik: `I should talk to ${MI}. She's on that barrel.`, n3Hoed: 'I fit through that cat door.', n3Loop: `I should stay next to ${KA}. She's counting her steps, all the way home to the fields.`, n3Bonen: `${MI} is at her window. She wants to know what I saw.` },
  praat: { fenna: ['Over, back, over, back. I sleep the same way.', 'If anybody asks, I\'m working tonight.'], hank: ['One. Two. Don\'t talk to me now.', 'Nobody ever steals the list.'], joop: ['Tide\'s turning.', 'Quiet. Fish.'] }
};
Object.assign(Y.knop, { vraag6: VANAVOND, draad: D.DAG6_EN.knop.draad, zak: D.DAG6_EN.knop.zak });
Object.defineProperty(Y.vraag, 6, { enumerable: true, get: () => D.S.vrij?.zes?.zag.smoezen ? D.DAG6_EN.vraag : '' });
}
