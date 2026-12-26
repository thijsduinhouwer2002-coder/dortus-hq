// DAG 17, VRIJ: de ochtend na de zoekploeg, en de trap, 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-16.md, deel 7 tot 9, en N8.md dag 16. Laden NA engels/dag-16-en.js. Nog niet gezien door Thijs.
// Bun zegt hier nergens "really". Joe hooguit vier woorden per zin. Piffle opent de trap met een lint: alleen beeld, geen tekst.
{
const { truus: TR, bol: BO, kaat: KA, prul: PR, mina: MI, nell: NE, ivo: IV } = D.NAMEN_EN;

D.GESPREK.vrij17 = {
  // ---- WIE HET GEDAAN HEEFT. Eén van de vier
  nabol: [['bol', 'So it was me, actually. I didn\'t notice a thing.'], ['bol', 'Tonight, I\'m tying my ankle to the bed. Look, like this.', [['I don\'t think it was you.', 1, `You're just being nice. ${PR} wrote it down.`], ['Do you want me to check the knot?', 1, 'Please. Not too loose.']]], ['gloop', 'What about the hatch? At four?'], ['bol', 'It\'s staying shut. What if I put something strange in those bags in my sleep?'], ['bol', 'They\'ll think I\'m angry at them.']],
  najoop: [['joop', 'Hi, Gloop.'], ['gloop', 'Your boat\'s chained up.'], ['joop', 'Yep. Solid chain.', [['That\'s because of me.', 1, 'Staying dry today.'], ['Do they bite here, too?', 1, 'No. Got a crab.'], ['Why didn\'t you say anything?', 1, 'They looked cold.']]], ['joop', 'Sit. Plenty of room.']],
  naotter: [['mina', 'I\'m the otter guard. One marble an hour. You pay first.'], ['prul', 'We prefer to pay afterward.'], ['mina', 'Then I\'ll look afterward.'], ['prul', 'One marble. Here.']],
  otterjoop: [['joop', 'Everybody\'s asking about him.'], ['gloop', 'About the otter?'], ['joop', 'How big. How brown.'], ['gloop', 'And what do you tell them?'], ['joop', 'About this big.']], // bij zijn laatste zin kijkt hij je net iets te lang aan
  nabel: [['prul', `Well? Is it hanging nicely? We put it up ourselves. ${TR} said she was busy.`], ['gloop', 'It\'s crooked.'], ['prul', 'That is what she shouted from her door.'], ['gloop', 'Does it have to stay up long?'], ['prul', 'Two nights. We sleep very close by.']],

  // ---- DE TRAP. Tilda komt gewoon naast je staan, waar iedereen bij is
  trap: [['truus', 'I\'m sick of going around. Six steps, eight stones. Come on.'], ['gloop', 'Everybody\'s looking at us.'], ['truus', 'Then they can see there are stones left.']],
  kromtree: [['truus', 'That one\'s crooked.'], ['gloop', 'The stone or the step?'], ['truus', 'The hill.']],
  links: [['truus', `Put them in my left hand, ${KA}. My right one shakes.`], ['kaat', 'Left it is. Got it?'], ['truus', 'Got it.'], ['kaat', 'Three more. And then you sit down for a minute, so I can, too.']], // alleen als je zei dat Kate het weet. Anders geen tekst: Kate pakt haar de zwaarste steen uit handen
  haakje: [['kaat', 'Here. A hook. I had one left over.'], ['gloop', 'I don\'t have anything to hang up.'], ['kaat', 'No. Start with the hook.']], // na nacht 8. Vanaf morgen hangt zijn deken eraan
  kaatlees: [['gloop', 'How did you know the last line of my note?'], ['kaat', 'I read fast.'], ['kaat', 'And you\'re a light sleeper.']],

  // ---- KLUSSEN
  ivowerk: [['ivo', 'I\'ve got this one. It\'s not heavy. I mean, it\'s a little heavy.'], ['gloop', 'Do you want some help?'], ['ivo', 'No! You can walk next to me. But don\'t help.']], // je plakt eronder
  ivowerkklaar: [['ivo', 'Did you see that? All by myself!'], ['gloop', 'It looked heavy.'], ['ivo', 'It was! I mean, not for me.']],
  d18ivo: [['ivo', 'That stone weighed two hundred pounds. I mean, at least.'], ['gloop', 'Yesterday you said it wasn\'t heavy.'], ['ivo', 'It rained last night. Stones get heavier.']],
  nellwerk: [['nell', 'May I have the stones that are left? I want to make a little edge around my flowers.'], ['nell', `${TR} always used to walk right through them. I asked her to go around, and now she does. Every day.`], ['gloop', 'Isn\'t that good?'], ['nell', 'It\'s very polite.']],
  nellopen: [['nell', 'You left a gap.'], ['gloop', 'Is that okay?'], ['nell', 'They\'ve never had a door before.']], // je liet een opening
  nelldicht: [['nell', 'All the way around. It\'s very neat.'], ['nell', 'Yes. Very neat.']],
  d18nell: [['nell', 'Look! Boot prints, right through the middle.'], ['gloop', 'Are you mad?'], ['nell', 'The daisies are thrilled. Two of them are flat, but they\'re thrilled.']], // alleen na nellopen

  // ---- DE AVOND: het raam
  raam: [['truus', 'Two milks.'], ['sjaan', 'Two? Who\'s the other one for?'], ['truus', 'The window.'], ['sjaan', 'Does the window have a tab, too?'], ['truus', 'Put it on mine.'], ['gloop', `Thank you, ${TR}.`], ['truus', 'It\'s hot. Two hands.'], ['gloop', 'I don\'t have hands.'], ['truus', 'Then wait a minute.']],
  raamzonder: [['sjaan', `Warm milk, ${TR}?`], ['truus', 'Not tonight. Early start.'], ['sjaan', 'And you, Gloop? Soup? Or soup?']], // nacht 8 nog open
  slapen: [['gloop', `How does ${KA} know that note?`]],
  slapenniet: [['gloop', 'What will they find, if they look?']]
};
D.DOEL.vrij17_EN = {
  bol: [`Stop by ${BO}'s bakery`, 'He\'s sitting on the front step. The hatch is shut.'], joop: [`Go see ${D.NAMEN_EN.joop}`, 'He\'s fishing at the harbor, from the shore.'], otter: ['Take a look at the dock', `There's a new sign. ${MI}'s marching up and down in front of it.`], bel: [`Talk to ${PR}`, 'There\'s something hanging on your door.'],
  trap: [`${TR}'s looking for you`, 'At the bottom of the steps, behind the town hall.'], raam: ['Go to the inn', `${TR}'s sitting by the window tonight.`]
};
D.BOEK.vrij17 = {
  vraag: { brief: 'How did she know the last line?' },
  weet: { brief: { lees: `${KA}: "I read fast."` } },
  hulp: { ivo: `${IV} is carrying stones that are too big. By the steps.`, nell: `${NE} wants the stones that are left. By her flowers.` }
};
D.OPVANG17 = [
  { id: 'voeten', wie: ['vera', 'wim'], g: [['wim', 'My feet are cold.'], ['vera', 'I know. I said so yesterday.'], ['wim', 'You said it was going to freeze.'], ['vera', 'I said feet. You weren\'t listening.']] }
];
}

// ---- losse regels van de bouwer: knoppen, het bord, het boekje en het scherm met de stenen
{
const { truus: TR, bol: BO, kaat: KA, prul: PR, nell: NE, ivo: IV } = D.NAMEN_EN, V = D.GESPREK.vrij17, DO = D.DOEL.vrij17_EN, B = D.BOEK.vrij17;
Object.assign(V, { te_vroeg: ['It\'s still light out. I could wait on the bench.'], eerst: `${TR}'s waiting for me at the steps.`, eersthaak: `${KA} wants something. She's still at the steps.`, eerstdicht: 'They\'ll have to do without me tonight.' });
D.KNOP17 = { trap: 'help with the steps', verder: 'go on with the steps', papier: 'read the sign', bel: 'look at your door', onder: 'get under the stone', los: 'let go', stapel: 'take the stones', leg: 'put a stone down', klaar: 'tell her it\'s done', raam: 'climb up' };
Object.assign(DO, {
  haak: [`Talk to ${KA}`, 'She\'s standing by the steps, with a bucket.'], vrij: ['The rest of the day is yours', 'Look around, or sit on the bench until it\'s dark.'], bed: ['Go to sleep', 'Your bed\'s right below the inn.'],
  ivo: [`Help ${IV} without him noticing`, 'Get under the stone. Let go when he\'s about to look.'], nell: ['Put stones around the flowers', `As many as you like. Then tell ${NE}.`] });
B.belhangt = 'There\'s a bell on my door. Now everybody can hear me come home.';
B.regel = { ivo: `${DO.ivo[0]}. By the steps.`, stapel: `Take the stones that are left to ${NE}'s flowers. They're by the steps.`, leg: `${DO.nell[0]}. ${DO.nell[1]}` };
D.SLOT17 = ['There\'s a hook on the wall of your hole now.', 'The steps up the hill are back, all six of them.', 'That\'s the end of day 17. There\'s no day 18 yet.'];
D.SLOT17_NIET = ['The search party is still waiting for its fourth lamp.', D.SLOT17[1], D.SLOT17[2]];
Object.assign(D.PRENT5 ||= {}, { 'Even weg': 'Leave it', 'de trap op': 'up the steps', 'deze steen terugpakken': 'take this stone back', 'laatste steen terugpakken': 'take the last stone back', 'naar de stenen': 'to the stones', 'naar de trap': 'to the steps', 'nog een steen halen': 'get another stone', 'springen: hij kantelt': 'jump: it turns over', 'steen opslokken': 'swallow the stone',
  'Daar kom ik niet op.': 'I can\'t get up there.', 'Dan ga ik omlaag.': 'That would go down.', 'Dan stap ik over de heuvel heen.': 'That\'s higher than the hill.', terugleggen: 'put it back', omhoog: 'up', lopen: 'walk', verder: 'next' });
for (let i = 1; i < 7; i++) D.PRENT5[`tree ${i} neerleggen`] = `lay step ${i}`;
}
