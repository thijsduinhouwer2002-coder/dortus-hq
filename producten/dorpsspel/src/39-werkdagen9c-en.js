// DAG 4, VRIJ: "Who are those bags for?", 25 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-4.md, versie 2. Laden NA engels/speurspel-en.js. Nog niet gezien door Thijs.
if (D.RAAR) {
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, dot: DO, hank: HA, otis: OT, ivo: IV } = D.NAMEN_EN;

D.GESPREK.vrij4 = {
  // ---- DE OCHTEND. Bun slaapt staand tegen de deurpost
  ochtend: [['bol', 'Is it four in the morning yet?'], ['gloop', 'It\'s nine. The sun is up.'], ['bol', 'Oh, good.'], ['gloop', 'Your rolls are all over the square. Do you have a bag for them?'], ['bol', 'Nobody needs a bag. Everybody has a basket.']], // en hij loopt tegen de lantaarnpaal

  // ---- VIER
  wekker: [['gloop', 'There\'s an alarm clock in the bakery window. It\'s set for 3:55.']],
  luik: [['gloop', 'A little hatch. It\'s locked from the inside.'], ['gloop', 'There\'s a bowl next to it, with some coins in it.']], // telt niet mee
  otis: [['otis', 'I was up all night with one game. At four in the morning I heard footsteps near the bakery.'], ['gloop', 'Did you look out the window?'], ['otis', 'No, it was my turn. I had three pieces left, and I still lost.']],
  hank: [['hank', `${BO} ordered paper bags. He needed them before four in the morning.`], ['hank', 'And he wanted one more than usual.'], ['gloop', 'What does he need them for?'], ['hank', 'I didn\'t ask. Somebody said he\'s starting a bag store, but that can\'t be right.']],
  // ---- STIL. Gloop zegt alleen wat hij ziet
  prul: [['prul', 'A mayor never eats yesterday\'s bread.'], ['gloop', 'There\'s an old crust on your papers.'], ['prul', 'That is a paperweight.'], ['gloop', 'It\'s lying on a paper bag.'], ['prul', 'And that is a paper.']],
  kaatbord: 'We bake our own.', // op het bord bij haar deur
  kaat: [['gloop', 'There\'s a chicken in your oven.'], ['kaat', 'She lives there. Why were you looking in my oven?'], ['gloop', 'There\'s a paper bag on your table, too.'], ['kaat', 'Is there? Who put that there?']],
  teun: [['teun', 'I never sleep on the job.'], ['gloop', 'Your eyes are closed.'], ['teun', 'That\'s how I listen to the mill.'], ['gloop', 'There\'s a paper bag in your pocket, with mocha crumbs on it.'], ['teun', 'So that\'s where it went...']],
  // ---- TELT NIET MEE
  mina: [['gloop', 'What\'s that on your sleeve?'], ['mina', 'Stems. From currants. The currants were for Grandma, and I only carried them. In my mouth.']],
  sjaan: [['sjaan', 'Morning, hon. Is it me, or does everybody look tired today?']],
  truus: [['gloop', 'Anything special today?'], ['truus', 'No. Ordinary day.']],
  truuskalender: [['gloop', 'She circled today.']],
  otisfeest: [['gloop', 'What did you see the night of the party?'], ['otis', 'That night? I saw a big pink back. Same as everybody.']],

  // ---- BUN IN DE BAKKERIJ
  bol: [['gloop', 'Why are you so tired?'], ['bol', 'I can\'t tell you. I\'m scared I\'ll say too much if I start. So I\'m not starting.']],
  bolbegin: [['gloop', 'I think I know why you\'re so tired.'], ['bol', 'You do? Oh no.']], // dan D.VERKLARING.zakken
  bolgoed: [['bol', 'Yes.'], // eerst doet hij de deur dicht
    ['bol', 'Twenty years ago, someone left my shop without bread, because other people were standing there.'], ['bol', 'So I made the hatch. At four, they put a hand through it, and I fill it. Nobody has to explain anything.'],
    ['gloop', 'Who are they?'], ['bol', 'I promised never to say. Please don\'t ask me again. I\'m bad at this.']],
  bolnacht: [['gloop', 'You need sleep. Want me to do the hatch tonight?'], ['bol', 'I wish you could. But if people see you there, they\'ll run. I\'m sorry. I ran too.']],

  // ---- KLUSSEN
  bolwerk: [['bol', `I need two sacks of flour from ${TE}'s mill. I tried to go myself, but I fell asleep on the way.`]],
  bolwerk2: [['bol', 'You\'re back! Could you knead this dough too? Just roll back and forth.']],
  bolwerkklaar: [['bol', 'Thanks. I got one hour of sleep last night, and I dreamed about dough.']],
  hankwerk: [['hank', 'These paper bags have to go to the bakery, and they have to stay dry. Can you carry them in your belly?'], ['gloop', 'Why don\'t you take the boat?'], ['hank', 'I heard the boat sank.'], ['gloop', 'It\'s right there.']],
  hanknat: [['hank', 'They\'re soaked. Here, take new ones. And stay away from the edge. I always do.']],
  hankwerkklaar: [['hank', `Did you pass ${DO}'s shop? She looks well. Or tired. One of the two.`]],

  // ---- DE PLANK EN HET RAAM
  // pas als het raadsel op is, of 's avonds
  zakken: [['gloop', 'Seven bags, and each one has something written on it in chalk.']],
  raam: [['gloop', `${BO} is asleep on his table. His alarm clock says 3:55.`]],
  raamhand: [['gloop', 'A hand came through the hatch. Then it saw me, and it was gone.']], // alleen als het raadsel nog open is
  raammuts: [['gloop', `They only come for ${BO}. And his hat is on the hook.`]],
  zakover: [['gloop', 'One left. For the duck, then.']], // na Tilda, als de korsten nog op de plank staan
  slapen: [['gloop', 'Whoever it was, they said it so quietly.']],

  // ---- DE OCHTEND VAN DAG 5
  d5bol: [['bol', 'I slept. The whole night. And the bread is gone, and the money\'s all there.'], ['bol', 'I wasn\'t there, Gloop. Somebody did it for me, and I\'m a little scared of who.'], ['bol', 'I\'m only telling you. Everybody else thinks I was there.']],
  // wie de verkeerde zak kreeg. Ze geven niets toe
  d5fout: {
    prul: 'Somebody left a cake with a candle on our desk. We ate the evidence.',
    kaat: 'My own bread came out strange today. It\'s all currants. How does that happen?',
    teun: 'I had the wrong breakfast... I\'ve been asleep since six.',
    sjaan: 'The soup\'s a little odd today, hon. Why does everybody keep asking?',
    mina: 'I got old bread this morning. I traded it to a duck.'
  },
  // alleen met hand.truus
  d5truus: [['truus', 'Oh. Gloop.', [
    ['Did you like the little candle?', 1, 'What candle?', 'kaars.gezegd'], // eerst staat ze stil. Daarna kijkt ze naar de bakkerij
    ['Hello, Tilda.', 1, 'There\'s work, if you want it.', 'kaars.stil']]]],
  d5nell: [['gloop', 'Could I have a flower? It\'s for someone\'s door.'], ['nell', 'Take this yellow one. She\'s a marigold, and she likes to travel.']],
  d5bloem: [['gloop', `My flower is in ${TR}'s window. She put it in a nail tin.`]],
  echo: [['gloop', 'I still hear it. "I\'d have work again."']], // één keer in nacht 4 en één keer in nacht 8, alleen met hand.truus

  // ---- IVO, na dag 3
  ivoveegt: [['gloop', `Did ${TR} let you inside yet?`], ['ivo', 'No, just the step. But I\'m really good at the step. I mean, it\'s a step.'], ['ivo', 'My rooster\'s up on her roof, though. Did you see it?']], // na vaan.tonen
  dank: 'Thank you. Good night.', // ballon van Bun, 's ochtends, als hij zijn broodjes terugkrijgt
  ivoterug: [['ivo', 'I put everything back. All of it. Nobody even saw me.'], ['ivo', 'I mean, one goat did.']], // na vaan.terug
  kaasdeur: [['gloop', `More cheese by my door. ${IV} must have given up another breakfast.`]], // na vaan.terug
  paal: 'Sorry. Didn\'t see you there.', // ballon: Bun tegen de lantaarnpaal

  // ---- SLOTTEKST van de dag
  slot: {
    nacht: 'Six hands came to the hatch. Nobody said a name.',
    over: 'At four, the alarm clock rang and rang. The hatch stayed shut.' }
};

// DE DRIE VERKLARINGEN, bij Bun. Zelfde idee als D.ONTKNOPING: knop, wat Gloop zegt, wat Bun zegt
D.VERKLARING = {
  zakken: [
    { knop: 'You have a second job.', zeg: 'You have a second job. In another village.', fout: 'A second job? I can barely stay awake for the...' }, // hij slaapt
    { knop: 'You give bread away.', zeg: 'You give bread away, and you don\'t want anyone to know.', fout: 'Give it away? No, they pay. Some of them twice.' },
    { knop: 'People come here at night.', zeg: 'People come here at night, so nobody sees them.', goed: 'bolgoed' }]
};

// HET LUIK. Zelfde vakjes als D.LUIK in 50-luik.js. Het boek blijft dicht tot dag 5, dus boek, knop B en Piffles zin daarover zitten hier niet in
D.LUIK_EN = {
  // [van wie, krijt op de zak, wat Bun in zijn slaap zegt: alleen de hand, nooit een naam]
  zakken: {
    mokka: ['teun', 'To stay awake.', 'Clean hand. One short finger. The mocha buns.'],
    oud: ['prul', 'Half price. We do not discuss it.', 'Gray glove. Mothballs. The old bread.'],
    krent: ['mina', 'Grandma pays.', 'That glove is much too big. The currants.'],
    taart: ['truus', 'Once a year. Say nothing.', 'Smoke. The little cake.'],
    groot: ['sjaan', 'For the soup. Sure.', 'Wet hand. Soap. The big white loaf.'],
    kaal: ['kaat', 'Must not taste like a bakery.', 'Flour, and dirt. The four plain ones.'],
    korst: [null, 'Yesterday\'s. For the duck.', ''] },
  // wat erin zit staat boven het krijt, en wat het lampje laat zien staat onder de hand. Nooit een naam: van wie hij is bedenk je zelf
  inhoud: { mokka: 'Mocha buns.', oud: 'Old bread.', krent: 'Currants.', taart: 'A little cake.', groot: 'A big white loaf.', kaal: 'Four plain loaves.', korst: 'Crusts.' },
  ziet: { sjaan: 'Bubbles, up to the wrist.', kaat: 'Dirt, under all that flour.', mina: 'That glove is much too big.', teun: 'One finger is too short.', prul: 'Ink on the glove.', truus: 'A scar on the thumb.' },
  ruik: { sjaan: 'Soap.', kaat: 'Chickens.', mina: 'Currants.', teun: 'Coffee.', prul: 'Mothballs.', truus: 'Smoke.' },
  zegt: { sjaan: 'It\'s for the soup.', kaat: 'Four, please. Are there four?', mina: '', teun: 'I\'m not asleep.', prul: 'The usual. We were never here.', truus: '' },
  keus: {
    sjaan: [['That\'s a lot of soup.', 'Is that a question?'], ['(Say nothing.)', 'See? It\'s not that hard.']],
    mina: [['On the tab?', ''], ['Pay first.', 'She always pays.', 1]],
    prul: [['Half price.', 'Not so loud, please.'], ['Who are you?', 'Nobody. We are nobody at all.', 1]] },
  mompel: ['Mmm. Is it... no.', 'Huh? Who\'s making that noise?', 'What was that?'],
  wakker: 'I was awake.', opnieuw: 'Half past three.',
  les: { // één voor één, telkens als de knop voor het eerst nodig is
    lezen: 'Click a bag to read the chalk.', geven: 'Drag the bag to the hand.', lamp: 'Move the lamp to see the hand.', ruik: 'Press E to smell the hand.', nogzak: 'The hand is still waiting for a bag.', wacht: 'Not sure? Press Q. They\'ll come back later.' },
  lestoets: { lezen: 'Press 1 to 7 to read the chalk.', geven: 'Press Enter to pick it up.', bijhand: 'Arrow up, then Enter to give it.', lamp: 'Arrow up moves the lamp to the hand.' }, hulpgeef: ['Arrow up: to the hand', 'Enter: give'], // zonder muis
  knop: { e: 'Smell', q: 'Wait' }, hulp: ['Click: read', 'Drag: give'], hulptoets: ['1 to 7: read', 'Arrows: lamp', 'Enter: pick up'], dicht: 'E: close',
  // TILDA, altijd als laatste en één keer. Vóór de zak. '...' is een stilte zonder tekst, minstens 2 tellen
  truus: {
    zin: ['Did you tell anyone?', '...', 'I had a thought today.', '...', 'If Gloop leaves, I\'d have work again.', '...', 'I can\'t get rid of it.'],
    keus: [['Everybody has thoughts like that.', 'That doesn\'t make it a nice one.'], ['Do you want him gone?', 'I didn\'t say that.'], ['(Say nothing.)', 'Never mind. Forget it.']], // bij de tweede eerst heel lang niets
    laat: 'It\'s late. So am I.', // als de nacht een dag of meer later wordt gespeeld, vóór de eerste zin
    kaars: 'You lit the candle. Thank you.', // kaarsje aan
    slot: 'No names.' }
};

D.BOEK.vrij4 = {
  vraag: { bol: `Why can't ${BO} stay awake?` },
  weet: {
    bol: { wekker: `${BO}'s alarm clock is set for 3:55.`, luik: 'There\'s a hatch behind the bakery, and a bowl with coins.', otis: `${OT} heard footsteps near the bakery, at four.`, hank: `${BO} needed paper bags before four in the morning.`,
      prul: `${PR} says he never eats old bread. He had a crust, on a paper bag.`, kaat: `${KA} says she bakes her own. But there\'s a chicken in her oven, and a paper bag.`, teun: `${TE} says he never sleeps on the job. He had a paper bag with mocha crumbs.`,
      opgelost: 'At four, people put a hand through the hatch. Nobody has to explain.' },
    plein: { hand: 'A left hand that smells of smoke: "If Gloop leaves, I\'d have work again."' } },
  hang: 'Whose hand was that?', // de speler hangt de zin zelf bij een gezicht
  hulp: { bol: `${BO} needs flour. At the bakery.`, hank: `${HA} has bags that have to stay dry. At the harbor.` }
};

Object.assign(D.RAAR, {
  zakken: { dag: 4, dicht: 'bol.opgelost', a: `${BO}: "Nobody needs a bag. Everybody has a basket."`, b: `${HA}: "${BO} ordered paper bags."`, vraag: 'Then who are the bags for?',
    na: {
      bol: [['gloop', 'Who are the paper bags for?'], ['bol', 'What bags? Oh, those bags. I\'m scared you\'re going to keep asking.']],
      hank: [['gloop', 'Who are the paper bags for?'], ['hank', 'I just carry them. Nobody tells me anything. Well, they do, but it\'s never right.']] } },
  gewoon: { dag: 4, a: `${TR}: "No. Ordinary day."`, b: 'The hand: "Did you tell anyone?"', vraag: 'Why didn\'t she tell me?' } // alleen als de speler de hand bij Tilda hangt. Geen `na`
});

D.OPVANG4 = [
  { id: 'rook', wie: ['kaat', 'sjaan'], g: [['sjaan', `Your bread is delicious, ${KA}. How do you do that without any smoke from your chimney?`], ['kaat', 'It\'s a very quiet oven.'], ['sjaan', 'Is it now?']] },
  { id: 'vieruur', wie: ['otis', 'hank'], g: [['otis', 'At four in the morning, you say "good night."'], ['hank', 'No, "good morning." I heard that from a rooster.'], ['otis', 'Never listen to a rooster. He opens too early, every time.']] }
];
}
