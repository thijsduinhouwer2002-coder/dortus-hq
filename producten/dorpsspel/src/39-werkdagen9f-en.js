// Bron: gesprekken/engels/dag-7-en.js. Dag 7, vrij: "What time was I there?"
if (D.RAAR) {
// DAG 7, VRIJ: "What time was I there?", 25 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-7.md, versie 2. Laden NA engels/dag-6-en.js. Nog niet gezien door Thijs.
// Vier graden is hier negenendertig: Amerikanen rekenen in Fahrenheit. De hond heet Bobble, zoals in 03-taal-en.js.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, dot: DO, hank: HA, ivo: IV, nell: NE, cora: CO } = D.NAMEN_EN;

D.GESPREK.vrij7 = {
  // ---- DE OCHTEND. Mina wrijft je tegen de deur van het raadhuis
  spons: [['gloop', 'I was asleep.'], ['mina', 'Hold still. You\'re the sponge.'], ['gloop', 'Why me?'], ['mina', 'You\'re already wet.']],
  // naar het getal dat je 's nachts neerlegde
  krijt: {
    vijf: [['prul', 'That is a house number.'], ['kaat', 'You already have a house number.'], ['prul', 'Well, now we have two.']],
    een: [['prul', 'One. Exactly what we said. Leave it there. Somebody is paying attention.'], ['mina', 'I\'m washing it anyway. I like washing.'], ['kaat', 'Since when?']],
    anders: [['prul', 'Does anyone know what this is supposed to mean?'], ['kaat', `${MI}. Go get a bucket.`], ['mina', 'It wasn\'t me! It does look nice, though.']] },
  // wat Mina met jouw antwoord over haar moeder doet. Bij 'twijfelde' alleen een lange blik
  minakaat: {
    wit: [['mina', 'Mom, should I carry the buckets? Both of them?'], ['kaat', 'What did you break?'], ['mina', 'Nothing! I\'m just being nice.']],
    vraag: [['mina', 'Mom, which bean did you put in the hat?'], ['kaat', `Later, ${MI}.`], ['mina', 'Later today, or later when I\'m old?'], ['kaat', 'Later. Really, later.']] },

  // ---- VERSTOPPERTJE
  spelen: [['mina', 'We\'re playing hide and seek. Whoever loses is the mayor.'], ['gloop', `Isn't ${PR} playing?`], ['mina', 'He already lost.'], ['mina', 'Here, I drew you a map. Only half of it, because the other half is cheating.']],
  vindotis: [['otis', 'You can\'t see me.'], ['gloop', 'Yes, I can.'], ['otis', 'Then it\'s your move.']],
  vindbol: [['gloop', 'I heard you humming.'], ['bol', 'I hum when I\'m trying to be quiet. Can I come out now? There\'s a moth in this tree.']],
  vindmina: [['mina', 'That doesn\'t count. I had to sneeze.'], ['mina', 'Now you hide. I\'ll count to twenty.']],
  stil: [['mina', 'You can come out now. It\'s no fun when it\'s this quiet.'], ['gloop', 'I\'m right here.'], ['mina', 'You won. But you didn\'t have to hide for that long.']],
  weg: [['gloop', 'A chalk mark. And ten steps on, another one.']],

  // ---- DE GROT. Mina heeft een lampion bij zich
  grotdonker: [['gloop', 'Too dark.']], // tot en met dag 6
  grot: [['mina', 'I wanted to know if this place scares me.'], ['gloop', 'Does it?'], ['mina', 'No. It\'s just a cave. You can still see where you slept.'], ['mina', 'You can use my lantern. I\'ll go ahead. That means I win.']],
  kom: [['gloop', 'This is where I was sleeping.']],
  pas: [['gloop', 'I still fit.']], // in de kom
  vet: [['gloop', 'The wax ran down to here. Then it just stopped.']],
  druppel: [['gloop', 'There\'s no wax where I was. Not even the last drop.']],
  stomp: [['gloop', 'The candle burned all the way down.']],
  streep: [['gloop', 'There\'s a blue stripe at the bottom.']],
  vetmee: [['gloop', 'It came off in one piece.']],
  // voor ze weggaat, alleen als je het van Kate miste
  minaterug: [['mina', 'Mom looked at her watch that night. Quarter past eleven, and then the lights went out. She tells everybody.']],

  // ---- IEMAND LATEN ZIEN. Kate telt alleen jouw tijden na en stopt bij kwart over elf, ze zegt niet of het klopt. Bij vetkaatgoed is ze tussen haar twee zinnen lang stil
  vetkaat: [['kaat', 'What\'s that? Is it broken?'], ['gloop', 'Candle wax, from the cave. It got hard right up against me.'], ['kaat', 'So what time was this? Go on. Tell me.']],
  vetkaatgoed: [['kaat', 'Nine. Ten. Eleven. Quarter past...'], ['kaat', 'A candle can\'t testify, Gloop.']],
  vetkaatfout: [['kaat', 'Nine. Ten. Eleven. Quarter past... Then you were somewhere else at quarter past eleven.']],
  vetkaatleeg: [['kaat', 'You don\'t know? Then what am I looking at?']], // niets ingevuld
  vettruus: [['truus', 'That\'s a clean edge.'], ['gloop', 'Does that mean you believe me?'], ['truus', 'It means it\'s a clean edge.']],
  vetbol: [['bol', 'I\'d like to believe you, Gloop. But I saw you standing there. I ran.']],
  vetprul: [['prul', 'We do not accept candles.'], ['prul', 'You slept there without a blanket?']], // hij blijft staan tussen de twee zinnen
  vetotis: [['otis', 'That\'s good proof. It won\'t change their minds.']],
  vetvera: [['vera', 'It was thirty-nine degrees that night. I wrote it down.'], ['vera', 'And you were in the cave? I\'ll write that down, too. Right under the rain.']],
  vetmina: [['mina', 'That\'s the shape of your belly! See if it still fits.']],
  vetteun: [['teun', 'Is that a pillow? Oh. No, it\'s too hard...']],
  vetriek: [['riek', 'Let me feel. Candle wax. And round on one side, like a bowl. What did you spill it on, dear?']],

  // ---- KLUSSEN
  kaatspeel: [['gloop', `${MI}'s looking for someone to play with.`], ['kaat', 'Me? I still have to do the buckets.'], ['kaat', 'How high do I count?'], ['gloop', `${MI} counts to twenty. More or less.`], ['kaat', 'I\'ll do a hundred. Exactly a hundred.']],
  ivodak: [['gloop', 'The game\'s over. Are you stuck?'], ['ivo', 'No. I just don\'t know how to get down.'], ['gloop', 'I can make myself round. You could land on me.'], ['ivo', 'Sure. If that helps you.']],
  ivodakklaar: [['ivo', 'Don\'t tell anyone. I mean, tell them I jumped.']],
  nellstenen: [['nell', 'My broom is too wide for the letters. Could you roll over the stones? They\'re old, so be gentle.']],
  nellstenenklaar: [['nell', 'Now you can read them again. Say hello to them on your way out.']],

  sjaandag: [['gloop', 'How long do your candles burn?'], ['sjaan', 'From nine to one, hon. Four hours. Didn\'t I tell you that already?'], ['gloop', 'Was one burning the night of the party, too?'], ['sjaan', 'Sure. You\'d already left by then. Why, are you buying? I don\'t sell them.']], // overdag, alleen als je het gisteren miste

  // ---- DE AVOND, weer de drempel. Alleen als nacht 3 gespeeld is
  kier: [['sjaan', 'Are you comfortable, hon, half out the door? Isn\'t it drafty?'], ['gloop', 'I can hear you all from here.'], ['bol', 'Hi, Gloop. It\'s nice that you\'re... Well. Hi.']],
  // als je de streep zag. Na zijn eerste zin houdt ze op met vegen. Haar laatste zin is geen vraag, en geen "hon"
  sjaankaars: [['gloop', 'One of your candles was in the cave. With a stripe.'], ['sjaan', 'One of mine? Are you sure?'], ['gloop', 'The stripe was blue. Who put it there?'], ['sjaan', 'Eat your soup, Gloop.']],
  slapen: [['gloop', 'Somebody left a candle there. Who was it for?']],
  slapenniet: [['gloop', 'My cave has chalk marks leading up to it.']] // grot niet bezocht
};

// DE TWEE KAARSEN in het boekje: één beeld, één balk schuiven, één vraag. D.TIJDLIJN is vervallen
D.KAARSEN = {
  kop: 'What time was I here?',
  boven: `${SJ}'s candle`, onder: 'The candle in the cave', streep: 'Lights out', begin: 'It was still long', eind: 'No wax where I was',
  mist: { boven: `Ask ${SJ} how long her candles burn.`, streep: `Ask ${MI} when the lights went out.` },
  weet: ['I left before nine.', 'This candle was still long when I got here.'],
  vraag: 'Where was I when the lights went out?', keus: { grot: 'In the cave.', onderweg: 'On my way there.', plein: 'On the square.', weetniet: 'I don\'t know.' },
  klaar: 'Now I want to show someone.'
};

// VERSTOPPERTJE. Zelfde sleutels als bovenaan 57-verstoppen.js
D.VERSTOP_EN = {
  telt: ['One. Two. Three.', 'Four. Six.', 'Nine.', 'Ten. Ten and a half.', 'Eleven. Eleven. Eleven.', 'I\'m not looking.', 'Fourteen.'],
  tel: 'Eighteen, twenty! Here I come!',
  plek: { lijn: 'Socks. Dish towel. Socks.', wagen: 'Let me check under the hay...', hooi: 'This smells like hay. Just hay.', mand: 'Behind the apples? Nope.', boom: 'He can\'t climb trees. Can he?', huis: 'If I were slime, where would I go?' },
  verloor: { zag: ['Pink! Nothing else here is pink.', 'I can see you. You\'re pretty big, you know that?'], loopt: ['You moved! I saw you.', 'So you can\'t sit still, either.'], nat: ['You\'re dripping.', 'I just had to follow the puddles.'], wagen: ['There\'s some pink in the hay.', 'Hay doesn\'t have eyes.'], hond: ['Bobble can\'t lie.', 'He\'s sitting right next to you, wagging his tail.'], zit: ['The hay ran away! I was sitting on it!', 'I thought this hay was a little warm.'] },
  gluurt: ['You\'re looking! Start over.', 'I can see your eyes.', 'No. Closed means closed.'],
  nogeens: ['One more time?', 'Yes. You won\'t find me now.', 'You go hide again.'],
  leeg: ['Hay. And a spider.', 'Just the spider now.', 'Nobody. Just a mouse.', 'The mouse isn\'t talking.'],
  eerst: 'You count first. To ten. Eyes closed.', drie: [['mina', 'My turn again. Count to a hundred. And no skipping.'], ['gloop', 'You skip.'], ['mina', 'I was busy looking.']]
};

D.BOEK.vrij7 = {
  vraag: { tijd: 'What time was I here?', kaars: 'Who left a candle there? And who was it for?' },
  weet: {
    tijd: { vet: 'The wax ran down, and then it stopped.', druppel: 'No wax where I was. Not even the last drop.', stomp: 'The candle burned all the way down.', vera: 'Vera wrote it down in her weather book.' },
    kaars: { streep: `The candle in the cave had a blue stripe. ${SJ}'s candles have one, too.`, sjaan: `${SJ} stopped wiping when I asked about it.` } },
  hulp: { ivo: `${IV} is on the roof of the old wagon shed. He says he's not stuck.`, nell: `${NE} has stones that need cleaning. At the graveyard.`, mina: `${MI}'s looking for someone to play with. ${KA} can count.` }
};
D.VAKJE7 = { sjaan: 'One of her candles was in the cave.' }; // bij "Odd"

Object.assign(D.RAAR, {
  kaars: { dag: 7, a: `${SJ}, about her candles: "I don't sell them."`, b: 'The candle in the cave had a blue stripe.', vraag: 'How did it get there?' } // bij Sal: sjaankaars
});

D.OPVANG7 = [
  { id: 'kool', wie: ['kaat', 'cora'], g: [['kaat', 'One of your goats was in my cabbages again.'], ['cora', 'How do you know it was one of mine?'], ['kaat', 'She still had a cabbage in her mouth.'], ['cora', 'Then I owe you a cheese.']] },
  { id: 'theepotten', wie: ['hank', 'dot'], g: [['hank', 'Five teapots.'], ['dot', 'Six.'], ['hank', 'Six. That\'s what I meant.']] }, // niets verteld, of alleen dat er geen dief is
  { id: 'theepottenweet', wie: ['hank', 'dot'], g: [['hank', 'Four teapots. Or nine.'], ['dot', `It's six, ${HA}.`], ['hank', 'See? I\'m hopeless.']] } // na hankja
];
}

// Wat de bouwer erbij zette: het bord, de knoppen, en de Nederlandse regels die in 57-verstoppen.js staan
{ const Z = D.TALEN.en.zinnen, E = D.VERSTOP_EN, L3 = D.LOS.n3, G3 = D.GESPREK.n3, V = D.GESPREK.vrij7, zet = (l, m) => l.forEach((q, i) => { if (m[i]) Z[q] = m[i]; });
  zet(['Eén. Twee. Drie.', 'Vier. Zes.', 'Negen.', 'Tien. Tien en een half.', 'Elf. Elf. Elf.', 'Ik kijk niet, hoor.', 'Veertien.'], E.telt);
  zet(['Sokken. Theedoek. Sokken.', 'Even onder het hooi voelen...', 'Hier ruikt het naar hooi. Alleen naar hooi.', 'Achter de appels? Ook niet.', 'Een boom kan hij niet in. Toch?', 'Als ik slijm was, waar ging ik dan heen?'], [E.plek.lijn, E.plek.wagen, E.plek.hooi, E.plek.mand, E.plek.boom, E.plek.huis]);
  zet(['Roze! Dat is hier verder niks.', 'Ik zie je. Je bent best groot, weet je dat?', 'Je liep! Ik zag je lopen.', 'Stilzitten kun jij dus ook niet.', L3.gevonden2.split('.')[0] + '.', 'Ik hoefde alleen maar achter de plasjes aan.', 'Er zit roze tussen het hooi.', 'Hooi heeft geen ogen.', 'Bobbel kan niet liegen.', 'Hij zit gewoon naast je te kwispelen.', 'Het hooi liep weg. Onder mij!', 'Ik dacht al, wat is dit hooi warm.'], [...E.verloor.zag, ...E.verloor.loopt, ...E.verloor.nat, ...E.verloor.wagen, ...E.verloor.hond, ...E.verloor.zit]);
  zet(['Nog een keer?', 'Ja. Nu vind je me niet.', 'Verstop jij je maar weer.'], E.nogeens); Z[L3.tel] = E.tel; G3.stil.forEach((r, i) => { if (V.stil[i]) Z[r[1]] = V.stil[i][1]; });
  Object.assign(Z, { 'O. Ik druip.': 'Oh. I\'m dripping.', 'Bobbel ruikt mij. Kon hij maar ergens op kauwen.': 'Bobble can smell me. If only he had something to chew on.', 'Knaag.': 'Gnaw.', 'Snuf.': 'Sniff.', 'Woef!': 'Woof!', 'Bobbel? Wat heb je?': 'Bobble? What is it?', 'Hm?': 'Hm?', 'Hé.': 'Hey.', 'Wat was dat?': 'What was that?', 'Weer nat.': 'Wet again.', 'Het is hier nat.': 'It\'s wet here.', 'Bobbel, er is hier niks.': 'Bobble, there\'s nothing here.', 'Hier houdt het op.': 'It stops here.', 'Oké. Verder.': 'Okay. Moving on.', 'Even zitten, hoor.': 'I\'m just going to sit down for a second.', 'Roze appels. Raar jaar.': 'Pink apples. Weird year.', 'Zo ver weg telt niet.': 'That far away doesn\'t count.', 'Gloop? Ben je er nog wel?': 'Gloop? Are you still playing?', 'Gloop?': 'Gloop?', '!': '!',
    'bij de appels kruipen': 'hide in the apples', 'in het hooi kruipen': 'crawl into the hay', opslokken: Z.opslokken || 'swallow it', eruit: 'get out', 'vasthouden: plat': 'hold: lie flat', 'stilstaan is hooi zijn': 'stand still and be hay', 'stok gooien': 'throw the stick', uitspugen: 'spit it out', 'vasthouden: ogen dicht': 'hold: close your eyes', bekijken: Z.bekijken || 'look' });
  // Ada en Wim, als ze verder niets te vertellen hebben
  zet(D.PRAAT.ada || [], ['You were going to ask me what time it is. No? Oh. Never mind, then.', 'On the path, please. That\'s what it\'s for.', 'It\'s "you and I," not "you and me." Sorry. Hello, Gloop.', 'There\'s a mistake on the notice board. I\'ve been walking around it for weeks.', 'A child asked if you get homework. I didn\'t have an answer.', 'There\'s chalk on my sleeve. Never mind. It always comes back.']);
  zet(D.PRAAT.wim || [], ['Since when? Sorry. Hello, Gloop, I mean.', 'Everybody\'s in a hurry, until I tell them to stay in bed.', 'Sixty-eight. Oh. That was my own pulse.', 'Stick out your tongue. Do you have one?', 'My tea is from this morning. Or yesterday morning. It\'s brown.', 'Is it urgent? No? Sit down for a minute anyway. I will, too.']);
  D.KAATTELT = ['One. Two. Three. Four.', 'Twenty-seven. Twenty-eight.', 'Forty-nine. Fifty.', 'Seventy-three. Seventy-four.', 'Ninety-nine.', 'One hundred.']; }
}
