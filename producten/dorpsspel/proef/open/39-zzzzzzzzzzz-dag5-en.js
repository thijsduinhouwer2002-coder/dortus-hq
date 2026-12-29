// Versie D, dag 5: vragen, briefjes, hints en betrappen in de vorm van dag 2 tot en met 4. De verhaallijn zelf staat in src/39-werkdagen9d-en.js (D.GESPREK.vrij5).
// Nagelezen door de schrijver op 29 december. Nergens zegt iemand "every night", en niemand noemt de nacht van het feest behalve Bun over zijn taart
// Piffle: het pakhuis te huur is van hemzelf, een concept. Hij wil dat er mensen naar hem toe komen. Meer betekent het niet, en meer mag er ook nergens staan
if (D.GESPREK.vrij5 && D.DAG4_EN) {
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, dot: DO, hank: HA, fenna: FE, cora: CO } = D.NAMEN_EN, V = D.GESPREK.vrij5, Y = D.DAG23_EN;
const KISTEN = `Did you hear about ${HA}'s crates?`, TELUIT = `"To let: one warehouse, by the water. Ask the mayor."`;
D.DAG5_EN = {
  zeg: {
    vraagkaat: [['kaat', 'He\'s been robbed all month. I\'ve never seen him with one crate less.']],
    vraagmina: [['mina', 'I looked under all of them once. There\'s nothing under them. Just more harbor.'], ['mina', 'There was a little lamp outside last night. Mom was standing by my bed, so I had to pretend I was asleep.']], // zo weet je dat het Kate niet was
    vraagprul: [['prul', 'A thief, in our own harbor. People have been at our door all morning.'], ['prul', 'We had to borrow a second chair.']],
    vraagtruus: [['truus', 'I put the bands on those crates. Twelve of them.'], ['gloop', 'So who took one?'], ['truus', 'They\'re heavy.']],
    vraagsjaan: [['sjaan', 'He was in here last night, telling everybody about it. Then he left before nine, hon. He always does.']],
    vraagbol: [['bol', 'A thief? At night? But I\'m always... in bed. I\'m always in bed then.']],
    vraagbolweet: [['bol', 'I was awake, you know that. But all I saw was dough.']], // je weet dat hij 's nachts bakt
    vraagbolsliep: [['bol', 'I wouldn\'t know. I was asleep. It was wonderful.']], // jij deed vannacht het luik
    vraagotis: [['otis', 'I saw a little lamp go past last night. And then it came back.'], ['otis', 'It stopped at a flowerpot on the way. I thought it was a moth with a job.']],
    vraagdot: [...V.dot.slice(-1), ['gloop', 'You moved that teapot.'], ['dot', 'It was a little too far to the right.']], // de kisten, de bloempot en de theepot: alles een klein stukje naar links
    vraagivo: [['ivo', 'It wasn\'t me. I mean, why would it be me?']],
    vraagivoweet: [['ivo', 'It wasn\'t me. I mean, this time it really wasn\'t me.']],
    vraagnell: [['nell', 'He came to ask if anybody had buried it.']],
    vraagcora: [['cora', 'He says good morning to me, and right after that he\'s been robbed. Bet you I\'m bad luck.']],
    vraaglou: [['lou', 'I told him it was pirates. It seemed to cheer him up.']],
    vraagvera: [['vera', 'There was no wind last night. So it didn\'t blow away.']],
    vraagteun: [['teun', 'I could keep an eye on them for him... From here.']],
    vraagriek: [['riek', 'Hank? He was the same with his peas, dear.']],
    vraagfenna: [['fenna', 'Nobody crossed last night. I\'d have heard the rope.']],
    vraagjoop: [['joop', 'Count them yourself.']],
    hankdief: [['hank', 'Somebody quiet. I never hear anything.']],
    hankkist: [['hank', 'No idea. They\'re not mine, so I don\'t look. I just count them.']],
    // Piffle over het pakhuis
    prulplan: [['gloop', `${HA} is afraid you'll give his warehouse to somebody else.`], ['prul', 'Certainly not. There is no such plan.']],
    bolfeest5: [['bol', 'The cake. And the rolls. That was everything. I think that was everything.']],
    dotwinkel: V.dot.slice(0, 1)
  },
  knop: { vraag5: KISTEN, hankdief: 'Who do you think it was?', hankkist: 'What\'s in all those crates?', prulplan: `Are you giving ${HA}'s warehouse away?`, bolfeest5: 'What did you bake for the party?', bolvraag: 'What was in the jars?', dotwinkel: 'How\'s the shop?',
    vertel: 'I counted your crates.', meel: 'Can I have some flour?', bel: 'Can I borrow a bell?' },
  betrapt: {
    prul: [['gloop', `There's a notice on your desk. ${TELUIT}`], ['prul', 'That is a draft. We write a great many drafts.'], ['gloop', `Does ${HA} know?`], ['prul', 'We like to be ready. When something goes wrong, people come and see their mayor.'], ['gloop', 'And when nothing goes wrong?'], ['prul', 'Then it is very quiet.']],
    bol: [['gloop', 'And the forty jars?'], V.bolvraag[1]],
    hank: V.hankskip,
    hanklijst: [['gloop', 'Somebody changed your list from eleven to twelve.'], ['hank', 'I saw that. In a different pencil. So who did that?']]
  },
  zie: { verhuur: [['gloop', `A notice, on ${PR}'s desk.`], ['gloop', TELUIT], ['gloop', 'It isn\'t signed yet.']], potten: [['gloop', 'I was at the party. I didn\'t see a single jar.']] },
  ding: { lijst: `${HA}'s list said eleven. Now it says twelve, in another pencil.`, twaalf: `I counted ${HA}'s crates myself. Twelve.`, verhuur: `A notice on ${PR}'s desk: ${TELUIT}`, potten: `${BO}'s book: forty jars, the night before the party. Somebody in gloves.`, dotlijst: `${DO} was in the warehouse last night. She fixed ${HA}'s list.` },
  kijk: { verhuur: 'look at the desk' },
  vraag: V && D.BOEK.vrij5.vraag.pakhuis, open: `I still don't know who's been in ${HA}'s warehouse.`,
  nietgekeken: `${HA} was counting something in his warehouse. I haven't looked yet.`, // op het bankje, als je nooit bij hem binnen was
  // wat je overdag hoorde heb je 's avonds nodig
  zeghank: `If ${HA} finds me in his warehouse at night, he'll think I'm the thief. I should talk to him first.`, // nog niet verteld wat je telde
  zegrond: 'Somebody might come tonight. But I\'ve hardly asked anybody who it could be.', // je hebt nog geen reden om aan iemand te denken
  wie: { donker: 'The lamp went out.', vraag: 'If I knew who it was, I\'d know which way to go.', kaatniet: `Not ${KA}. She was standing by ${MI}'s bed when the lamp went past.`, kaatnee: `${KA} counts everything. But she wouldn't move a flowerpot to the left.`, dotlinks: `${DO}. Her teapot was a little too far to the right.`, dotpot: `It stopped to move a flowerpot. A little to the left. That's ${DO}.`, dotover: `${KA} was standing by ${MI}'s bed. So it's ${DO}.`,
    gok: { dot: `${DO}? Or ${KA}? They both walk like that. I can't tell.`, kaat: `${KA}? Or ${DO}? They both walk like that. I can't tell.` }, kwijt: 'And now it\'s gone. I should have asked around first.' },
  terug: { knop: 'Go back to this afternoon, and ask around.', slaap: 'Go to sleep.', vraag: `I still don't know who goes into ${HA}'s warehouse.`, dag: 'It\'s still light out. Somebody must have noticed something.' },
  begin: 'Somebody\'s ringing a bell, over by the harbor.', // als hij buiten komt
  ochtend: 'That bell first. It\'s coming from the harbor.', // tegen wie hij onderweg aanspreekt
  hint: { bel: 'That bell is coming from the harbor.', pont: `${FE} is ringing that bell. I could ask her what happened.`, paal: `${FE} wants me to stick to the post.`,
    hank: `${HA} is counting something in his warehouse.`, tel: `I could count ${HA}'s crates myself.`, loop: 'I should walk past all of them.', zeil: 'There could be something behind that sail.', bovenop: 'There\'s one on top of another one.', vertel: `I should tell ${HA} what I counted.`,
    prul: `${HA} is worried about his warehouse. ${PR} would know more.`, bureau: `${PR} left something on his desk.`, meel: `${BO} has flour.`, belletje: `${FE} has a bell on her ferry.`, schep: 'The flour is in that barrel.', boek: `${BO} doesn't want me to read that book.`, val: 'I could set the trap now, in the warehouse.', plek: 'By the door, by the water, or under the window.', kist: 'I could turn one crate backward.',
    otis: 'Otis is up all night. He could have seen something.', vraagdot: `I haven't asked ${DO} about those crates.`, vraagmina: `${MI} sees everything. I could ask her about those crates.`,
    kruip: 'I fit in that empty crate.', lamp: 'I should stay behind the lamp, and be a puddle when it stops.', wacht: `Somebody goes into ${HA}'s warehouse at night. I could wait there.`, eruit: 'I should go back outside.' },
  praat: { fenna: ['Over, back, over, back. I sleep the same way.', `${HA} waves at me every day. From very far away.`], hank: ['One. Two. Don\'t talk to me now.', 'Nobody ever steals the list.'], joop: ['Tide\'s turning.', 'Quiet. Fish.'] },
  nogl: `Somebody goes into ${HA}'s warehouse at night. I'd like to see who first.`,
  brief: `You wrote down what ${DO} did.`
};
Object.assign(Y.knop, { vraag5: KISTEN }); Object.assign(Y.kop, { fenna: 'Quick. She floats off if I don\'t look.', joop: 'Mm?' }); Object.assign(Y.anders, { fenna: 'Anything else? It\'s two minutes across.', joop: 'More?' });
Object.defineProperty(Y.vraag, 5, { enumerable: true, get: () => D.S.vrij?.vijf?.zag.hank ? D.DAG5_EN.vraag : '' }); // voor Hank telt weet je nog niet dat er iets te vragen valt
Object.assign(Y.opnieuw, { prulplan: 'Certainly not. There is no such plan.', bolfeest5: 'The cake. And the rolls. That was everything.', hankelf: 'The list says twelve. I count eleven. I\'ve been robbed.' });
}
