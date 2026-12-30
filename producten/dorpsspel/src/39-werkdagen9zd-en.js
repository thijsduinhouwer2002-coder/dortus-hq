// DAG 30, VRIJ: "Tomorrow they vote", en DE AVOND IN HET BOS, 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-30.md, versie 3, deel 1 tot 5, en nachten-11-17-brug.md. Laden NA engels/dag-29-en.js. Nog niet gezien door Thijs.
//
// Piffle zegt hier voor het eerst "I". Niemand wijst erop. Verder blijft hij zonder samentrekkingen praten.
// De man heet "The man" (spreker 'man') tot Gloop zijn naam leest in de hoed op de kapstok. Daarna "Moss" (spreker 'moss'). Hij zegt zijn naam zelf niet.
// Hij praat kort, en maakt geen zin af die Gloop ook snapt. "I didn't make one for you here": het woord "here" komt pas veel later terug. Niet op wijzen.
// Bij wat de speler invulde (3b): geen goed, geen fout, ook Mina niet. Het antwoord komt van de man zelf.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, joop: JO, teun: TE, man: MA } = D.NAMEN_EN;

D.GESPREK.vrij30 = {
  // ---- DE HOED LAG OP HET AAMBEELD. Hij zakt niet meer. Hij duwt hem nog steeds omhoog
  aambeeld: { weg: [['prul', 'There is a letter missing.', [['You never opened it.', 1, 'No.'], ['Yes.', 1, '']]]], terug: [['prul', 'This was under Later. It is still closed.', [['You never opened it.', 1, 'No.'], ['Yes.', 1, '']]]] },
  schurk: [['prul', 'If I had read it and done nothing, I would be a scoundrel.'], ['prul', 'This is worse. I was busy.']], // dan geeft hij je een vel met een stempel
  // ---- DE HOED LAG OP DE PUT. Niemand weet wie hij is
  put: [['bol', 'Good morning, sir. Passing through?'], ['prul', 'We... Half a loaf of white, please.'], ['bol', 'Coming up. Nice village, isn\'t it?']],
  puthoed: [['kaat', 'Good morning.'], ['bol', 'Good morning! When did you get here?']], // hij zet hem op, en iedereen groet
  stempelonderdeur: [['gloop', 'A stamp. It\'s crooked. It counts.']],
  teunja: [['teun', 'I was awake. All night. You can ask anybody...'], ['kaat', 'Who else was awake?'], ['teun', 'Nobody. But you can ask them...']],
  teunnee: [['teun', 'Morning.']], // meer niet

  // ---- HET LAATSTE STUK. Niets kan mis
  laatste: [['truus', 'One more time. Everybody at once. Can you hold that?'], ['gloop', 'Yes.']],
  brug: [['truus', 'Done.'], ['truus', 'It\'s straight.'], ['kaat', 'Fourteen over. Fourteen back.'], ['kaat', 'You don\'t sag.']], // tussen Tilda's zinnen loopt ze heen en terug. Kate's laatste zin is tegen de planken
  // ---- IEDEREEN HEEFT INEENS IETS TE DOEN
  smoes: { lou: 'I should tune something.', joop: 'Fish.', truus: 'Forge.', kaat: 'I have to count the chairs.', sjaan: 'Do you smell soup? I smell soup.', prul: 'I have a speech. It is very long.', teun: 'I\'m going to go lie down. I mean, keep watch...', riek: 'I left a needle somewhere, dear.', fenna: 'Somebody might want to go back.', wim: 'Somebody\'s bound to be sick by now.', ada: 'I still have to grade...', dot: 'Is that the shop bell? It must be the shop bell.', hank: 'I don\'t do bridges. There\'s water under them.', nell: 'My daisies don\'t like being alone.', otis: 'It\'s my move. It\'s been my move since Tuesday.', cora: 'Goat! Coming!', vera: 'There\'s weather. I have to write it down.', ivo: 'I\'d go. I mean, I have homework.' },
  bolsmoes: [['bol', 'I\'ve got something in the oven.'], ['gloop', 'You\'re not baking today.'], ['bol', '...I\'m going to put something in the oven.']],

  // ---- WIE ER MEELOOPT TOT DE RAND
  rand: {
    truus: [['truus', 'It\'s a straight road.']],
    sjaan: [['sjaan', 'Take this, will you?']], // de pan
    ada: [['ada', 'You can ask me now.'], ['gloop', 'You knew that g.'], ['ada', 'Right away.']],
    wim: [['wim', 'That lump of yours. Since when has that been in there?'], ['gloop', 'Years.'], ['wim', 'It\'s got a rim on it. Lumps don\'t.']], // alleen als je zijn kast dichtliet
    mina: [['mina', 'I\'ll wait here.'], ['gloop', 'It might take a while.'], ['mina', 'I\'ve got a sandwich.']] }, // een eind verderop zit Kate op een krukje, met een deken. Ze zegt er niets over
  // ---- 3b. JIJ LOST HET OP. Je boekje gaat open bij het lege vak
  weten: [['mina', 'You can\'t just go. You have to know who you\'re going to.']],
  wetenklaar: [['mina', 'Okay. Go and ask.']], // altijd, wat er ook staat
  wetenleeg: [['mina', 'You don\'t know?'], ['gloop', 'No.'], ['mina', 'Okay. Go and ask.']],
  al: [['mina', 'Already?']] // je loopt het bos weer uit
};
D.WIE30_EN = {
  kop: { wie: 'Who?', waarmee: 'With what?', waarom: 'Why?' }, uitleg: { wie: 'Put in everything that\'s the same person.', waarmee: 'Three things.', waarom: 'Pick one.' }, klaar: 'That\'s it.', leeg: 'Leave it empty.',
  wie: { raam: 'The man at the window', lamp: 'Who turned down the lamp', briefje: 'Who wrote my note', hoeden: '"M., hats"', envelop: 'The yellow envelope', joop: `${JO}, in his boat`, zaag: 'The man with the saw' },
  waarmee: { frame: 'The iron hoops', jam: 'The jars of jam', lap: 'The pink fabric', kar: `${TE}'s cart`, kaars: 'The candle', zaag: 'The saw', bonen: 'Five black beans' },
  waarom: { lachten: 'They laughed.', dorp: 'He wanted the village to himself.', brief: 'Nobody answered his letter.', hekel: 'He just doesn\'t like me.' }
};

// ---- HET BOS. Geen hoed, geen muziek. Doe het niet: E, Fix
D.GESPREK.bos_EN = {
  deur: [['man', 'The bridge was out.'], ['gloop', 'It\'s back.'], ['man', 'Then you can use it to go home.']],
  deurg: [['man', 'You read the sign.']], // in plaats van zijn eerste zin, als je de twee g's vond
  maak: [['man', 'I didn\'t ask for that.']], // de eerste keer haalt hij de spijker er meteen weer uit
  pan: [['man', 'Put it down there.']],
  water: [['man', 'The well\'s half an hour\'s walk. Take your time.']],
  terug1: [['man', 'You\'re still here.']],
  hout: [['man', 'Wood. Dry. There isn\'t any around here.']],
  terug2: [['man', 'Well then.']],
  bijput: [['gloop', 'I can see my chair from here.']],
  berg: [['gloop', 'Somebody sat on all of these.']], // afgekeurde hoeden, platgeslagen
  naam: [['gloop', '"Moss." It\'s written inside the hat.']], // vanaf hier heet hij Moss

  // ---- OP HET KRUKJE
  kruk: [['man', 'I knew it was you. At the window.'], ['man', 'That\'s why I said it.']],
  lampaan: [['moss', 'You were up in that tower. I turned mine off.']], lampuit: [['moss', 'Five years of light. Nobody ever looked, I thought.']], // of je op dag 20 de lamp boven aanstak
  // hij leest wat jij invulde. Langzaam
  las: {
    wiegoed: [['moss', 'Took you a while.']], wiejoop: [['moss', `${JO}? ${JO} can't sew.`]], wiezaag: [['moss', 'I don\'t saw. I break things and leave them.']],
    metgoed: [['moss', 'And the cart. I washed it. You don\'t return a cart dirty.']], metjam: [['moss', 'You forgot the jam. Forty jars. I carried those.']], metframe: [['moss', 'You forgot the hoops. Six. They pinched.']], metlap: [['moss', 'You forgot the suit. It had sleeves. Nobody asked for sleeves.']],
    lachten: [['moss', 'Yes.'], ['moss', 'Do you know what at?']], brief: [['moss', 'That came after.']], dorp: [['moss', 'What would I do with a village?']], hekel: [['moss', 'I didn\'t, no.']],
    leeg: [['moss', 'You don\'t know. And you came anyway.']] },
  hoeden: [['gloop', 'Who are those for?'], ['moss', 'One every year. For everybody.'], ['moss', `I had to guess ${MI}'s. They grow, don't they.`]], // vijf strikken op een rij, elk iets groter
  hoedikke: [['gloop', 'There isn\'t one for me.'], ['moss', 'I didn\'t make one for you here.']],
  briefdicht: [['moss', 'It\'s never been opened.'], ['moss', 'I thought they\'d read it. And that was the answer.']],
  briefopen: [['moss', 'And?', [['You were usually home.', 1, 'Yes. You could put it that way.'], [`${PR} was busy.`, 1, 'Yes. You could put it that way.']]]],
  // DE KLONT. Vasthouden, lang. Dan ligt hij tussen jullie in. Het is een hoed
  klont: [['moss', 'Do you still have it?']],
  // na "Yes." een stilte, dan pas de keuzes
  klontuit: [['gloop', 'It was yours.'], ['moss', 'It was my best one.'], ['gloop', 'I ate it. At the party. They all laughed.'], ['moss', 'Yes.', [['I\'m sorry.', 1, 'I\'d have liked that five years ago.', 'spijt'], ['I thought it was a good joke.', 1, 'It was a good joke. That was the worst part.', 'grap'], ['(Say nothing.)', 1, 'No. I didn\'t have anything to say to that, either.', 'niets']]]],
  klontspijt: [['moss', 'Oh well. Give it here.']], // na spijt. Wat je ook koos, hij neemt de hoed op schoot
  feest: [['moss', 'I put a candle down. You always go and look when there\'s a light on somewhere.'], ['moss', 'I wanted them scared of you. For one night. That\'s all.'], ['moss', 'Then the wind came. And there I was in the square, on my back. My ankle.', [['What about those twenty jars?', 1, 'I wanted to do it once more. Then you opened the window.'], ['You could have said something.', 1, 'So could you.']]]],
  morgen: [['moss', 'Tomorrow they vote. I\'m no good at parties.'], ['moss', 'You say whatever you have to say.']] // hij gaat naar binnen. De deur blijft open
};
D.LOS.bos_EN = { zit: 'Sit down', fix: 'Fix', rand: 'MOSS', putzin: 'half an hour' };
D.DOEL.vrij30_EN = { brug: ['Hold it one more time', 'You can\'t do anything wrong.'], rand: ['Cross the bridge', 'Nobody\'s coming with you.'], weten: ['Who are you going to?', 'Fill it in, with what you found. Or leave it.'], bos: ['', ''] };
D.BOEK.vrij30 = { vraag: { morgen: 'Tomorrow they vote.' } };
}
// ---- toegevoegd bij het bouwen (30 december), nog niet nagelezen door de schrijver
Object.assign(D.GESPREK.vrij30, { te_vroeg: D.GESPREK.vrij19.te_vroeg, schuift: D.GESPREK.vrij29.schuift, geen: 'No stamp, no bridge. I could try the town hall again tonight.', eerst: { hoed: 'There\'s somebody I have to see first.', laatste: 'Tilda\'s at the bridge. With everybody.' }, blijft: [['gloop', 'I haven\'t been over the bridge yet. Mina\'s still sitting there.']], samen: 'Everybody at once. And nobody falls.' });
Object.assign(D.GESPREK.bos_EN, { aandeur: 'There\'s light under the door.', dicht: 'The door\'s shut. It was open a second ago.', leeg: 'Nobody\'s home. The lamp is, though.', drup: 'I\'m leaking.', nat: 'It\'s soaking wet.', vast: [['gloop', 'That\'s stuck.'], ['gloop', 'It\'s always been stuck.']], zakt: 'I look like that when I\'m asleep.' });
D.KNOP30 = { leg: 'hold it', blijf: 'wait here until it\'s dark', over: 'cross the bridge', lamp: 'change the middle of the banner', klop: 'knock', fix: 'fix', put: 'be the bucket', giet: 'pour it out', hout: 'pick up the wet wood', droog: 'keep it warm (hold)', neer: 'put the wood down', zit: 'sit down', duw: 'push (hold)', terug: 'go back', rust: 'stay a little longer', hoed: 'look at the hat', berg: 'look at the pile' };
Object.assign(D.DOEL.vrij30_EN, { geen: ['Still no stamp', 'The bridge has to wait. Try the town hall tonight.'], hoed: ['Somebody\'s at my door', 'He\'s not saying anything.'], put: ['There\'s a man in the square', 'Everybody\'s being very polite to him.'], laatste: ['The last piece of the bridge', 'Tilda needs me one more time.'], hou: ['Hold it one more time', 'Keep E pressed. Nothing can go wrong.'], bos: ['There\'s a light on in the woods', 'A and D: walk. Somebody lives there.'], water: ['He needs water', 'The well is at the end of the path, to the right.'], draag: ['Bring him the water', 'Walk in short bits. If I hurry, I leak.'], hout: ['He needs dry wood', 'There\'s wood between the hut and the well.'], droog: ['The wood is wet', 'Keep E pressed until it stops hissing.'], breng: ['The wood is dry', 'Bring it to the hut.'], kruk: ['Sit down on the stool', 'It wasn\'t there before.'], vrij: ['Everybody\'s busy all of a sudden', 'Look around, or wait at the bridge until it\'s dark.'], duw: ['It\'s been stuck for years', 'Keep E pressed. Keep pushing.'] });
D.PRAAT30 = { hoeden: 'Who are those hats for?', brief: 'I found your letter.', klont: 'There\'s something in my belly.', feest: 'What happened that night?', laat: 'It\'s late.' };
D.SLOT30 = ['That was day 30.', 'His door stayed open.'];
D.GESPREK.bos_EN.feest[2][2][0][0] = `You ordered twenty more jars from ${D.NAMEN_EN.bol}. Why?`; // was "What about those twenty jars?": de eerste speler wist niet meer welke potten
{ const V = D.GESPREK.vrij30, los = V.te_vroeg; Object.defineProperty(V, 'te_vroeg', { enumerable: true, get: () => { const f = D.motor?.S?.vrij?.dertig?.fase; return f === 'laatste' ? 'It\'s still light out. And they\'re waiting for me at the bridge.' : f === 'hoed' ? 'I just got up. And somebody\'s waiting out there.' : los; } }); }
