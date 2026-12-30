// DAG 22, VRIJ: "Somebody called back", 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-22.md, versie 2. Laden NA engels/dag-21-en.js. Nog niet gezien door Thijs. Alles hangt aan "nacht 10 gespeeld".
// HET WOORD "ECHO" STAAT HIER NERGENS, ook niet in het boekje. De speler denkt dat zelf. Niemand anders dan Fenna zegt iets over hoe die stem klonk.
// Drie mensen hebben een stukje (Kate, Vera, Joe), en geen van drieën snapt het. Het antwoord van de rots: zelfde tekst, kleiner en iets later, van de overkant. Spreker 'rots'.
// Niet noemen: een naam, hoeden, vijf jaar, wie er lachte en waarom.
{
const N = Object.assign(D.NAMEN_EN, { rots: '...', man: 'The man', stem: '...', moss: 'Moss' });
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, joop: JO, fenna: FE, vera: VE, ivo: IV, otis: OT } = N;

D.GESPREK.vrij22 = {
  // ---- DE OCHTEND: ruzie onder je raam. Loop mee
  ruzie: [['kaat', 'It\'s been on that path for three weeks!'], ['truus', 'I know where it is.'], ['kaat', 'Then why is it still there?'], ['truus', 'Because it\'s a tree.']],
  boom: [['truus', 'One more.'], ['teun', 'You said that twice already...'], ['truus', 'It was true both times.']],
  boomklaar: [['kaat', `${FE} sat out there all night. Forty yards from the bank. I heard her yell.`], ['kaat', 'She always yells. I went back to sleep.'], ['truus', 'It\'s gone now.'], ['kaat', `Three weeks, ${TR}.`]],

  // ---- FENNA IS NIET MOE, ZE IS BELEDIGD
  fenna: [['fenna', 'I got stuck on the sandbar. In the fog. Over, and then for a very long time, no back.'], ['gloop', 'Did you call for help?'], ['fenna', 'I yelled "Over!" And somebody yelled it back. Three times! Then he just left me sitting there.'], ['fenna', 'I know everybody\'s voice in this village. I didn\'t know his.'], ['gloop', 'Maybe he was shy.'], ['fenna', 'Shy people don\'t yell.']],

  // ---- DRIE STUKJES
  stuk: {
    kaat: [['kaat', 'Six times. I counted. "Over," six times.'], ['gloop', `${FE} says she yelled three times.`], ['kaat', 'Then she can\'t count. It was six.']],
    vera: [['vera', 'I\'ve been keeping track of a bird out there for four years. A bittern. It sits in the reeds and honks.'], ['vera', 'There\'s a second one, over by the rocks. Very shy. He only ever calls after the first one.'], ['gloop', 'What does he look like?'], ['vera', 'I\'ve never seen him.']],
    joop: [['joop', 'No boat out. Tied them up myself.'], ['gloop', 'Did you yell back?'], ['joop', 'I was asleep.'], ['joop', 'I\'d have gotten her.']] }, // dat laatste vindt hij erg
  // ---- DRIE VERKEERDE DEUREN
  mis: {
    ivo: [['ivo', 'That was me. I mean, somebody had to answer.'], ['gloop', 'How did you do it?'], ['ivo', 'Like this. Ooooover! I mean, louder. And lower.'], ['gloop', 'Were you outside?'], ['ivo', 'I mean, in my head.']],
    otis: [['otis', 'I do yell in my sleep. But only "bad move".'], ['gloop', 'Never "over"?'], ['otis', 'Only when I\'m losing. So, no.']],
    prul: [['prul', 'It is forbidden to yell back at night.'], ['gloop', 'So did somebody do it?'], ['prul', 'No. It is forbidden.']] },

  // ---- ROEPEN. Je kiest niet wat. Eén tel tussen vraag en antwoord
  roep: {
    eiland: [['gloop', 'Hello?'], ['gloop', 'A duck looked up.']],
    riet: [['gloop', 'Hello?'], ['gloop', 'Something honked.']],
    rots: [['gloop', 'Hello?'], ['rots', 'Hello?'], ['gloop', 'Who\'s there?'], ['rots', 'Who\'s there?'], ['gloop', 'I asked first.'], ['rots', 'I asked first.']],
    nog: [['gloop', 'Good evening.'], ['rots', 'Good evening.']] }, // elke keer daarna

  // ---- JE ANTWOORD: haal Fenna, en wijs waar ze stil moet liggen
  haal: [['gloop', 'Can you come and yell something?'], ['fenna', 'I can always yell something. Where?']],
  meefout: { eiland: [['fenna', 'Hey! You!'], ['fenna', 'See? Now he\'s not even trying.']], riet: [['fenna', 'Hey! You!'], ['fenna', 'That\'s a bird. I know birds.']] },
  sorry: [['fenna', 'You could at least say sorry!'], ['rots', '...say sorry!'], ['fenna', 'SORRY!'], ['rots', 'SORRY!'], ['fenna', 'There. Was that so hard?']], // voor "SORRY!" denkt ze even na. Ze lacht al voor ze klaar is
  sorryna: [['gloop', 'Did you know it was the rocks?'], ['fenna', 'After the first one. But I wanted my sorry.']],

  // ---- VERA: vertel je het haar?
  vera: [['vera', 'Two calls last night. One and one.', [['The second one is the rocks.', 1, 'Oh.', 'ja'], ['(Say nothing.)', 1, 'I\'ll put down a line for each.', 'nee']]]],
  veraja: [['vera', 'Four years. Then I\'ll cross him out. Neatly.'], ['vera', 'He had a lovely voice.']],

  // ---- KLUSSEN
  verawerk: [['vera', 'I want to draw the real one. But he won\'t hold still for people.'], ['gloop', 'I can lie down in the reeds.'], ['vera', 'Don\'t look at him. He\'ll think you want something.']],
  veraklaar: [['vera', 'Got him. He sat on you for a quarter of an hour.'], ['gloop', 'He was asleep.'], ['vera', 'That\'s not in my book yet.']],
  d23vera: { ja: [['vera', 'That\'s him. And the empty frame is the other one.']], nee: [['vera', 'That\'s him. Now I only need the shy one.']], los: [['vera', 'That\'s him. You can see he trusts you. He\'s crooked.']] },
  joopwerk: [['joop', 'Rope. Dock to sandbar.'], ['gloop', 'So nobody gets stuck again?'], ['joop', 'You\'re the buoy.']],
  joopklaar: [['joop', 'It holds.'], ['gloop', 'You checked it three times.'], ['joop', 'Four\'s better.']],
  d23joop: [['joop', 'Still there.']],

  // ---- DE SCHEMER: jij bent het glas. MOET, ook als je het raadsel liet liggen
  ophalen: [['fenna', 'Are you coming? I still have to get back, and I can\'t see my own nose.']],
  tocht: [['gloop', 'Your boat doesn\'t make a sound.'], ['fenna', `Grease. Every Sunday. ${JO} would hear a squeak from his grave, and he isn't even dead.`]], // kroos, eend en stilte: camera stil, niemand wijst
  glas: [['truus', 'The posts are straight. The glass is broken.'], ['gloop', 'I\'m see-through, too.'], ['truus', 'Huh. That could work.']], // voor haar laatste zin houdt ze haar hand achter je
  thuis: [['fenna', 'Now I can see my own hands. When did those get so old?']],
  mis22: 'Over here! No, over HERE!', // je vindt haar niet, ze roeit nog een keer
  vel: [['prul', 'There is a hole in our notice.'], ['gloop', 'Where?'], ['prul', 'Precisely in "Nobody".']], // je brandde het vel "Nobody goes along the river." door
  haan: [['kaat', 'It\'s nine fifteen. I\'ve told him, too.']],
  slapen: [['gloop', 'If nobody lives over there, who lit the light?']]
};
D.LOS.vrij22_EN = { vel: 'Nobody goes along the river.', velgat: '     goes along the river.', eend: 'Quack?', ivoroep: 'Ooooover!', fennaroep: 'Over!' };
D.DOEL.vrij22_EN = {
  boom: ['Push the tree off the path', `${TR} and ${D.NAMEN_EN.teun} are pushing, too. Mostly ${TR}.`], fenna: [`Talk to ${FE}`, 'She\'s down by the water, and she isn\'t happy.'], pad: ['Walk along the river', 'There are three spots where you can call. Hold E.'], haal: ['Who called back?', `If you know, take ${FE} there. She has a boat.`], wijs: [`Show ${FE} where to stop`, 'Point with A and D.'],
  schemer: [`Help ${FE} get home`, 'It\'s getting dark on the river.'], glas: ['Be the glass', 'A and D: turn. W: thin and sharp. S: wide and dim.'], volg: [`There's ${FE}`, 'Keep her in your light until she\'s home.']
};
D.BOEK.vrij22 = {
  vraag: { terug: 'Somebody called back. Who?' },
  weet: { terug: { fenna: `${FE}: "I yelled 'Over!' And somebody yelled it back. Three times!"`, kaat: `${KA}: "'Over,' six times."`, vera: `${VE}: "He only ever calls after the first one."`, joop: `${JO}: "No boat out."`, rots: 'Across from the rocks: "I asked first."' } },
  hulp: { vera: `${VE} wants to draw a bird. In the reeds.`, joop: `${JO} has a rope that has to go to the sandbar.` },
  water: { boot: 'After a boat, the light rocks for a long time. All the way across.', hond: 'After Bobble, it stops halfway.', kroos: 'In duckweed, a boat leaves a wide, straight path. A duck, a thin, crooked one.', stil: `${FE}: "Grease. Every Sunday."` } // tekeningen
};
D.OPVANG22 = [
  { id: 'boot', wie: ['hank', 'dot'], g: [['dot', `${FE} sat on the river all night.`], ['hank', 'That\'s why I don\'t go on it.'], ['dot', 'You don\'t go near it.'], ['hank', 'That\'s why I don\'t go near it.']] }
];
}
// ---- toegevoegd bij het bouwen (30 december), nog niet nagelezen door de schrijver
Object.assign(D.GESPREK.vrij22, { te_vroeg: D.GESPREK.vrij19.te_vroeg, eerst: 'Fenna\'s in a mood. I want to know why first.', slapenniet: [['gloop', 'Somebody\'s still out on the river.']], nietshier: 'There\'s nobody here. Not even a duck.', velvast: 'It\'s one of Piffle\'s notices.', kom: [['truus', 'Hold still.']], zacht: 'It works better if I\'m thin.' });
D.DOEL.vrij22_EN.pad = ['Who called back?', 'Call out at the yellow flags along the river.']; D.DOEL.vrij22_EN.haal = ['Who called back?', `If you know, ask ${D.NAMEN_EN.fenna} to come and yell.`]; D.DOEL.vrij22_EN.over = ['The rest of the day', 'Look around, or sit on the bench by the river until dark.']; D.GESPREK.vrij22.schuift = 'It moved!';
D.DOEL.vrij22_EN.ruzie = ['Go outside', 'Two people are arguing out there.']; D.DOEL.vrij22_EN.vrij = ['Play with the light', 'As long as you like. E: climb down.'];
D.KNOP22 = { duw: 'push the tree', roep: 'call out', stop: 'stop here', vaar: 'A and D: point the way', vel: 'read the notice', lig: 'lie down in the reeds', touw: 'take the rope', knoop: 'tie it on', af: 'climb down' };
Object.assign(D.TALEN.en.zinnen, { 'Eerste!': 'First!', 'Verloren van een blad.': 'Beaten by a leaf.' });
D.SLOT22 = ['That was day 22.', 'One lantern is burning along the river again.']; D.SLOT22_LICHT = ['That was day 22.', 'If nobody lives over there, who lit the light?']; D.SLOT22_NIET = ['That was day 22.', 'It\'s still dark along the river.'];
