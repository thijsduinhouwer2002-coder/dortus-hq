// DAG 26, VRIJ: "Is it too salty?", 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-24.md, deel 8 tot 10, en N12.md dag 25. Laden NA engels/dag-25-en.js. Nog niet gezien door Thijs. Alles hangt aan "nacht 12 gespeeld".
// Gloop zegt niets over de hand. Het spel zegt niet dat je de vraag van Sal al kende. Niet noemen: voor wie de pan was, hoe lang ze al kookt.
{
const { truus: TR, kaat: KA, prul: PR, sjaan: SJ, teun: TE, joop: JO } = D.NAMEN_EN;

D.GESPREK.vrij26 = {
  // ---- DE PAN. Ze staat aan de dorpskant en ziet wat voor brug het is
  pan: [['sjaan', 'Have you been lying there long?'], ['gloop', 'Since it got dark.', [['Your pan\'s still over there.', 1, 'Is it? How would that get there?'], ['You can walk on me.', 1, 'With these feet?'], ['(Say nothing.)', 1, 'No. I wouldn\'t say anything, either.']]]],
  pandaar: [['sjaan', 'Clean.']], // ze kijkt in de pan, dan ernaast, dan naar het pad. Net iets te lang
  panterug: [['sjaan', 'Were you cold?'], ['gloop', 'Not the whole time.']],

  // ---- KATE WIL HET VAN IEMAND HOREN. Kies een gezicht
  wie: [['kaat', 'The planks behind the town hall are piece number four. You were out there all night. Who?', [[`${PR}.`, 1, 'I thought so. I wanted to hear it from somebody.', 'prul'], [`${TE}.`, 0, `${TE} would have fallen asleep on the saw.`, 'teun'], [`${JO}.`, 0, `${JO}? ${JO} would have said good evening.`, 'joop'], [`${TR}.`, 0, 'She doesn\'t saw things off. She puts them on.', 'truus'], ['High water.', 1, 'Then you know something I\'m not allowed to know.', 'hoogwater'], ['(Say nothing.)', 1, 'Zero is a number, too.', 'niets']]]],
  wienog: [['kaat', 'Try again. Who?']],
  reiger: [['kaat', 'And that pan?'], ['sjaan', 'For the herons. Who else?'], ['kaat', 'Then a heron did the dishes.']], // de pan onder Sals arm

  // ---- WAT PIFFLE ERVAN MERKT, één dag later op het plein
  prul: { gezegd: [['prul', 'We are carrying these back. We found them.'], ['truus', 'On your woodpile.'], ['prul', 'That is where we found them.']], hoogwater: [['truus', 'They\'re back. Crooked, but they\'re back.'], ['prul', 'High water brings things, too.']], gevallen: [['prul', 'We have a cold. We slipped.'], ['gloop', 'On what?'], ['prul', 'We would rather not say.']], gesproken: [['prul', 'Gloop.']] }, // gesproken: hij groet als eerste. Meer niet
  stempel: [['prul', 'A bridge without a stamp is a pile of wood. The papers are at the town hall. Somewhere.'], ['truus', 'Then look for them.'], ['prul', 'We have been looking... for some time.']],

  // ---- DE AVOND: ze brengt soep, en blijft staan
  zout: [['sjaan', 'Is it too salty?', [['Yes.', 1, 'It is? ...Well. Somebody finally said it.', 'ja'], ['No.', 1, 'You\'re not just being nice?', 'nee'], ['A little.', 1, 'How much is a little? A pinch?', 'beetje']]]],
  zoutnee: [['gloop', 'Then I\'d have said it was delicious.']],
  zoutbeetje: [['gloop', 'Two pinches.'], ['sjaan', 'Two. Okay. Two.']],
  zit: [['bol', `${SJ}! Is there any beer left?`], ['gloop', 'They\'re calling you.'], ['sjaan', 'I heard them.']], // dan gaat ze zitten, op de drempel. Ze blijft zitten
  soepna: { ja: 'Less salt. Well?', nee: 'Same as yesterday. On purpose.', beetje: 'Two pinches less.' } // Sal, vanaf nu elke avond, één keer
};
D.DOEL.vrij26_EN = { pan: [`Carry ${SJ} across`, 'Hold Space. She\'s barefoot.'], kaat: [`Talk to ${KA}`, 'She\'s behind the town hall, counting planks.'], stoel: ['Sit down in your chair', 'It\'s back on the river side.'] };
D.BOEK.vrij26 = { weet: { zaag: { plankjes: 'Behind the town hall: piece number four, in ten equal planks.' } } };
// stil: geen keuze, alleen de twee kaartjes. Pas als Sal weg is
Object.assign(D.RAAR, {
  kaars8: { dag: 26, stil: 1, a: 'The candle in the cave, party night. A blue stripe.', b: 'The candle on the lid of the pan. A blue stripe.', vraag: 'Party night. How did her candle get there?' }
});
}
// ---- toegevoegd bij het bouwen (30 december), nog niet nagelezen door de schrijver
Object.assign(D.GESPREK.vrij26, { te_vroeg: D.GESPREK.vrij19.te_vroeg, weet: [['gloop', '...', [['I know who.', 1, null, 'ja'], ['I want to ask around first.', 1, 'Fine. The planks aren\'t going anywhere. Neither am I.', 'nee']]]], eerst: 'Kate\'s behind the town hall, and she\'s counting. She only does that when something\'s off.', soepnog: 'I can smell soup. It\'s coming from the inn.', kaars: [['gloop', D.RAAR.kaars8.b], ['gloop', D.RAAR.kaars8.a], ['gloop', D.RAAR.kaars8.vraag]], blijft: 'Shh, hon. They think I\'m still in the kitchen.', kaarsna: 'Sal put her slippers back on, and forgot this.',
  // wie bracht die plankjes? Niemand noemt een naam. Bij elkaar zeggen ze wel iets
  over: { bol: [['bol', 'I heard somebody put wood down. Neatly. One at a time.']], truus: [['truus', 'Ten equal pieces. Whoever did that owns a ruler, not a workbench.']], mina: [['mina', 'If you stack wood that straight, it isn\'t for burning.']], teun: [['teun', 'I was asleep. So was the...']], riek: [['riek', 'Somebody was out of breath under my window, dear. In very good shoes.']], wim: [['wim', 'Somebody out there has blisters. I haven\'t been asked to look at them.']], hank: [['hank', 'Ten pranks? That\'s a busy night.']], dot: [['dot', 'Ten planks, and nobody\'s selling them. That\'s suspicious.']], cora: [['cora', 'I had five coins on eleven planks.']], nell: [['nell', 'There\'s sawdust on my beans. The wind came from the square.']], lou: [['lou', 'In another village they\'d have made a bench out of it.']], ivo: [['ivo', 'It\'s not a good stack. I mean, it\'s straight. Wood needs air.']], otis: [['otis', 'Somebody went back and forth. Short steps, long rests.']], vera: [['vera', 'It was dry. You could hear every step on the gravel. One loud, one soft.']], ada: [['ada', 'Ten equal pieces. That\'s somebody who likes a...'], ['gloop', '...ruler?'], ['ada', 'I was going to say form. But yes.']], fenna: [['fenna', 'It didn\'t go by water. I\'d have heard that.']], joop: [['joop', 'Wasn\'t looking. Was fishing.']] } });
D.BOEK.vrij25.weet.zaag.plankjes = D.BOEK.vrij26.weet.zaag.plankjes; D.BOEK.vrij25.weet.zaag.kate = `${D.NAMEN_EN.kaat}: "I thought so. I wanted to hear it from somebody."`;
D.KNOP25.op = 'doze off'; // morgenvroeg lig je er nog
Object.assign(D.GESPREK.vrij26, { denkt: { rond: 'Somebody must have heard ten planks. Otis sits outside all day.', genoeg: 'That\'s enough to go back to Kate with.', papier: 'Piffle\'s off to the bridge. He\'s got that paper face again.', stomp: 'There\'s still something standing at the bridge.' }, kaarssal: [['gloop', 'You left your candle at the bridge.'], ['sjaan', 'Did I? Keep it, hon.'], ['gloop', 'There was one like it in the cave. On party night.'], ['sjaan', 'Then somebody\'s careless with my candles.'], ['gloop', 'Who?'], ['sjaan', 'Hon. I\'ve got a pan to scrub.']] });
Object.assign(D.BOEK.vrij25.weet.zaag, { r_truus: `${D.NAMEN_EN.truus}: "Whoever did that owns a ruler, not a workbench."`, r_otis: `${D.NAMEN_EN.otis}: "Short steps, long rests."`, r_riek: `${D.NAMEN_EN.riek}: "Out of breath. In very good shoes."`, r_vera: `${D.NAMEN_EN.vera}: "One loud step, one soft."`, r_wim: `${D.NAMEN_EN.wim}: "Somebody out there has blisters."` });
Object.assign(D.DOEL.vrij26_EN, { stil: ['Lie still', `${D.NAMEN_EN.sjaan} is walking across. Nothing to press.`], rond: ['Who stacked those planks?', 'Ask around, before I say a name.'], zeg: [`Go back to ${D.NAMEN_EN.kaat}`, 'I\'ve heard enough to say something.'], salkaars: [`Ask ${D.NAMEN_EN.sjaan} about the candle`, 'She left it at the bridge.'], over: ['The rest of the day', 'It smells like soup. Sit on a bench until it\'s dark.'] });
D.KNOP26 = { stoel: 'sit in your chair', op: 'get up', kaars: 'look at the candle' };
Object.assign(D.DOEL.vrij26_EN, { stempel: [`Listen to ${D.NAMEN_EN.prul} and ${D.NAMEN_EN.truus}`, 'They\'re at the bridge. It\'s about paper.'], kaars: ['Look at the bridge', `${D.NAMEN_EN.sjaan} left something there.`] });
D.SLOT26 = ['That was day 26.', `${D.NAMEN_EN.sjaan} sat down.`]; D.SLOT26_NIET = ['That was day 26.', 'There was soup, and an empty chair.']; D.SLOT26_OPEN = ['That was day 26.', `Number four came off again. ${D.NAMEN_EN.truus} has bigger nails.`];
D.OPVANG26 = [{ id: 'bier', wie: ['otis', 'hank'], g: [['otis', 'She was late with breakfast.'], ['hank', 'She ate a wreath for breakfast?'], ['otis', 'Late, Hank. Barefoot, too.'], ['hank', 'That I heard.']] }];
