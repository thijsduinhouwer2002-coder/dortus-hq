// DAG 13, VRIJ: "Is it me?", 29 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-13.md, versie 2, en N6.md dag 12. Laden NA engels/dag-12-en.js. Nog niet gezien door Thijs.
// Niemand vraagt wie Kates hoed droeg. Mina kijkt lang naar Gloop en zegt niets. Bun liegt één keer: over het kussen ("Really.").
// Niet noemen: jam, fruit, potten. Niemand zegt wat het mandje is.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, riek: RI, vera: VE } = D.NAMEN_EN;

D.GESPREK.vrij13 = {
  // ---- DE OCHTEND: een briefje op je kop. Kate loopt alweer weg
  briefje: [['gloop', 'There\'s a note on my head. "Gloop: hole."']],
  // Rita, naar wat je vannacht zei
  riek: {
    waarheid: [['riek', 'Hold still, dear. Let me put this ribbon around you. There. Nine.'], ['gloop', 'Nine what?'], ['riek', 'Heads. I got a note, for a tent, and the size was in heads. They wanted sixteen.'], ['gloop', 'Do I have to get wider?'], ['riek', 'No, dear. You\'re done. But what I sewed wasn\'t a tent. I remember now.'], ['riek', 'And who would I tell? They think I\'m old.', [['Me.', 1, 'Well, I just did. That\'s one.'], [`${KA}.`, 1, 'She\'s sleeping badly enough. I heard her last night.'], ['You\'re not that old.', 1, 'Oh, I am, dear. Just not my fingers.']]]],
    troost: [['gloop', 'What are you making?'], ['riek', 'A new tent, for the harvest festival. Somebody told me the last one was beautiful work.'], ['gloop', 'Who told you that?'], ['riek', 'I forget. Somebody with good taste.'], ['riek', 'This time, I\'m leaving them off.'], ['gloop', 'Leaving what off?'], ['riek', 'Are you sitting on my fabric, dear? Something feels wet.']],
    zweeg: [['riek', 'Sweetheart, do you remember that big piece of cloth? From before the party?'], ['kaat', 'What cloth, Mom?'], ['riek', 'I worked on it for nights. You brought me tea.'], ['kaat', 'Tea, yes. But cloth...'], ['riek', 'Never mind. I\'m not sure myself.'], ['kaat', 'So I forgot that, too.']] }, // haar laatste zin zacht, met haar rug naar Rita
  kaatsliep: [['kaat', 'My mother says I was asleep that night.'], ['gloop', 'I believe her.'], ['kaat', 'My mother doesn\'t know what day it is.'], ['gloop', 'What day is it?'], ['kaat', 'Wednesday. I asked somebody this morning.']], // na "You were asleep": geen briefjes

  // ---- KLOPT KATE NOG? Acht briefjes. tekst = wat erop staat, ziet = Gloop, geeft = Kate als je haar het verkeerde briefje geeft
  briefjes: {
    hek: { tekst: 'Gate: shut.', ziet: 'It\'s shut.', geeft: 'It is shut. I can see it from here.' },
    kippen: { tekst: 'Chickens: nine.', ziet: 'Eight. And one on the roof.', geeft: 'Nine. Did you look on the roof?' },
    knijpers: { tekst: 'Clothespins: 24.', ziet: 'Twenty-three.' }, // dit is het goede
    stappen: { tekst: 'Steps to Mom\'s: 112.', ziet: 'One hundred and twelve.', geeft: 'A hundred and twelve. My feet know that one.' },
    soep: { tekst: 'Soup: two spoons salt.', ziet: 'Two. I can taste it.', geeft: 'Two spoons. Get your face out of my soup.' },
    kaarten: { tekst: 'I played cards. All evening.', ziet: 'Only her hat did.', geeft: 'There\'s a receipt from the inn. So it has to be true.' },
    hoed: { tekst: 'Hat: nail.', ziet: 'It\'s on the nail.', geeft: 'It\'s hanging right there. Now it is.' },
    mina: { tekst: `${MI}: mine.`, ziet: 'Someone wrote "Yes."', geeft: 'That one stays.' } },
  zeg: [['kaat', 'Twenty-three? So it is me.'], ['gloop', 'No. You counted right. Bobble\'s lying on the last one.']],
  knijper: [['kaat', 'Twenty-four!'], ['kaat', 'Twenty-four. Good. Good dog. Move over.']], // de eerste heel hard
  // daarna kies je één ding. 'ikwas' lukt niet: Gloops mond gaat open, er komt een druppel, één tel stil, de knop vervaagt
  daarna: { keus: ['All the other notes are right.', 'You count better than anyone.', 'It was me. At the cards.'],
    ook: [['kaat', 'You checked?'], ['gloop', 'Even the chicken on the roof.']], // ze haalt er vijf weg
    beter: [['kaat', 'Than anyone here? That\'s not saying much.']], // ze haalt er drie weg
    ikwas: [['kaat', 'What is it?'], ['gloop', 'Nothing. You had good cards.']] },

  // ---- DE MEELGLIJBAAN
  ijzer: [['teun', `I've stopped asking ${TR} when it'll be done. Just take her this iron, would you?`]], // alleen als je op dag 9 niet met haar smeedde
  glijbaan: [['teun', 'My wheel\'s dragging. If we get the sacks out of the loft first, I can tip the cart over...'], ['gloop', 'There\'s nothing written on the sacks.'], ['teun', 'Don\'t need it. I can hear what\'s in them...'], ['gloop', 'What if you\'re asleep?'], ['teun', `Then you listen. Flour goes left, for ${BO}. Feed goes right, for ${KA}.`], ['gloop', 'And if it\'s not a sack?'], ['teun', 'Let it through. I\'ve been missing a boot for a while...']],
  praat1: [['teun', 'Last night I dreamed I was awake.', [['Was it fun?', 1, 'Busy. I was glad when I got back to...'], ['What did you do?', 1, 'Sacks. Out of a loft. Hey, is this...'], ['(Keep working.)', 1, '']]]],
  praat2: [['teun', `${KA} asked me twice yesterday if it was going to rain. She never asks anything twice...`, [['Maybe she\'s tired.', 1, 'Yeah. That\'s what they say about me, too...', 'moe'], ['Go and see her.', 1, 'Just like that? No. For the gate. I\'ll say I\'m there about the gate.', 'langs'], ['(Keep working.)', 1, 'Oh. Well, I was mostly telling the sacks...', 'zakken']]]],
  praat3: [['teun', 'I used to stand down there. And my father stood up here. He just kept throwing.', [['Did you ever miss one?', 1, 'One. It landed on my foot. That foot\'s still asleep...'], ['Was he strict?', 1, 'He never said anything. There was just another sack.'], ['(Keep working.)', 1, '']]]],
  mandje: [['gloop', 'There\'s a basket stuck behind your wheel.'], ['teun', 'Not mine. I\'ve only got sacks.'], ['teun', 'You can have it. Then the cart can go back on its wheels...']], // alleen na nacht 6. Gloop houdt het voor zijn mond en proeft toch maar niet
  hek: [['kaat', 'What are you doing with my gate?'], ['teun', 'Holding it. It looked a little...'], ['kaat', 'There\'s nothing wrong with that gate.'], ['teun', 'No. I see that now.'], ['kaat', 'Well, if you\'re standing there anyway, hold this bucket.']], // avond, alleen na 'langs'

  // ---- KLUSSEN
  bolwerk: [['bol', 'I forgot the salt yesterday. In one of these. I don\'t know which one!'], ['gloop', 'Should I taste them?'], ['bol', 'Would you? You never get a stomachache.']],
  bolwerkklaar: [['gloop', 'This one tastes like nothing.'], ['bol', 'That\'s it! I\'ll put an X on it.'], ['gloop', 'What about this one? It tastes like a candle.'], ['bol', 'Two X\'s.']],
  verawerk: [['vera', 'Would you hang these up for me? "Tomorrow night: fog."'], ['gloop', 'There isn\'t a cloud in the sky.'], ['vera', 'That\'s what they\'ll say. High up, please. They draw on them.']],
  verawerkklaar: [['vera', 'Did anyone believe it?'], ['gloop', `${MI} asked if she could keep one.`], ['vera', 'That\'s one more than last time.']],

  // ---- DE AVOND: er ligt een kussen op je krat
  raam: [['sjaan', 'Was that there yesterday?'], ['gloop', 'The cushion? No.'], ['sjaan', 'How odd.'], ['gloop', 'It smells like your soap.'], ['bol', 'I don\'t know anything about it. Really.'], ['sjaan', `Did anyone ask you, ${BO}?`]],
  slapen: [['gloop', 'How could it look like me?']], // na nacht 6
  slapenniet: [['gloop', `Why does ${RI} always wake up?`]]
};
D.LOS.vrij13_EN = { plat: 'Oh. You\'re lying down, too...', kip: 'She was asleep. Leave her...', dof: `That was flour. Flour's for ${BO}, left.`, ritsel: `That was feed. Feed's for ${KA}, right.`, geenzak: 'That wasn\'t a sack. It can go through.', voer: 'Nice and crunchy. Really. Everyone\'s asking for it.', meel: 'Nine chickens. And when they sit down, there\'s a cloud.' }; // voer = Bun, als er voer in zijn brood zat: niet waar, dus "Really"
D.DOEL.vrij13_EN = { zakken: [`Help ${TE} with the sacks`, 'Flour is slow and dull, feed rustles. Flour left, feed right, let the rest through.'], wiel: ['Look under the cart', 'It\'s empty. You can tip it over.'] };
D.BOEK.vrij13 = {
  vraag: { vergeet: `Is ${KA} forgetting things?`, onder: 'Who forgets to look underneath?' },
  weet: {
    vergeet: { briefjes: 'There are eight notes around her house.', hond: 'Twenty-three on the line, one under the dog.', goed: `${KA} can count just fine.` },
    onder: { mandje: 'A flat basket, stuck under the cart. With pink stains.', teun: `${TE}: "Not mine. I've only got sacks."` } },
  hulp: { bol: `${BO} forgot the salt. He doesn't know where.`, vera: `${VE} needs notes hung up. On the hill.` }
};
Object.assign(D.RAAR, {
  mandje: { dag: 13, a: `${TE}, about his cart: "In the morning it was. Clean."`, b: 'The basket under it. With stains.', vraag: 'Clean on top. Who forgets to look underneath?' } // alleen na nacht 5
});
D.OPVANG13 = [
  { id: 'touw', wie: ['hank', 'fenna'], g: [['hank', 'How much rope is in a rope?'], ['fenna', 'All of it.'], ['hank', 'That\'s what I ordered.']] },
  { id: 'roos', wie: ['nell', 'riek'], g: [['nell', 'I think that rosebush wants to be left alone.'], ['riek', 'I think so, too, dear.'], ['nell', 'Should we tell it?'], ['riek', 'No. Let\'s just go.']] }
];
}

// ---- losse regels van de bouwer: knoppen, het bord en de korte zinnen bij het spelen
{
const N = D.NAMEN_EN, V = D.GESPREK.vrij13;
Object.assign(V, {
  geteld: 'Eight.', zesdag: 'The clothespin note is wrong. The others are right.', verder: 'All of these are right. I\'ll try another one.', eerst: `${N.teun} needs me at the mill first. It won't take long.`, telstart: 'One. Two. Three...',
  brood: ['Salty.', 'Salty. Good, though.', 'Tastes like a candle.', 'Salty.', 'Tastes like nothing.'], hoog: ['Too low. They\'ll draw on that.', 'Still too low. Somebody has a pencil.'], hangt: 'Nobody can reach that.',
  zelfkar: 'It\'s empty. I\'ll tip it over myself, that\'s quicker...', terug: 'It rolls again. Listen. You can\'t hear a thing...', stoel: 'She\'s looking at me.',
  te_vroeg: ['It\'s still light out. I could wait on the bench by the notice board.'] });
D.KNOP13 = { hek: 'push the gate', kippen: 'count the chickens', dak: 'count that one, too', knijpers: 'count the clothespins', stappen: 'count your steps', soep: 'taste the soup', kaarten: 'look at the receipt', hoed: 'look at the nail', mina: 'look closer', weg: 'take the note down', geef: 'give her the note', proef: 'taste it', hang: 'stick it here', kar: 'push the cart over', raam: 'look in at the window' };
Object.assign(D.TALEN.en.zinnen, { Bol: N.bol, Kaat: N.kaat, door: 'let it through', tegenhouden: 'holding it back', 'vasthouden: dan wacht hij even': 'hold: it waits a moment', 'vasthouden om te duwen': 'hold to push', 'vasthouden om te trekken': 'hold to pull' });
Object.assign(D.DOEL.vrij13_EN, { verder: [`Check the notes at ${N.kaat}'s house`, 'The ones you checked are right. Try another one.'], tel: ['Count your steps', `From ${N.kaat}'s mailbox to ${N.riek}'s front door.`], briefjes: [`Check the notes at ${N.kaat}'s house`, 'Read a note, and then see if it\'s right. Five is enough.'], fout: ['One of the notes is wrong', `Take that one down and give it to ${N.kaat}.`], ijzer: [`Take the iron to ${N.truus}`, 'She\'s at the forge.'], hangop: ['Hang up the bracket', 'At the mill.'], molen: [`Go and see ${N.teun} at the mill`, 'His wheel is dragging.'], vrij: ['The rest of the day is yours', 'You can help somebody, or sit on the bench by the notice board until it\'s dark.'], hek: [`Go to ${N.kaat}'s gate`, 'Somebody\'s leaning on it.'], raam: ['Go to the inn window', 'There\'s something on your crate.'], bed: ['Go to sleep', 'Your hole is right here.'] });
D.BOEK.vrij13.regel = { briefjes: `There are notes all over ${N.kaat}'s house.`, riek: `${N.riek} is up already. She's looking at me.`, molen: `${N.teun}'s wheel is dragging. At the mill.`, ijzer: `Take the iron to ${N.truus}.`, otis: `There's an apple on ${N.otis}'s board.` };
D.SLOT13 = [`${N.kaat} took some of her notes down.`, 'There\'s a cushion on your crate now.', 'That\'s the end of day 13. There\'s no day 14 yet.'];
}
