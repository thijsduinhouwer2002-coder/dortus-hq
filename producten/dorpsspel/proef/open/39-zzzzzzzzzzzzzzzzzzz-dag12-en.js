// Versie D, dag 12: vragen, briefjes en hints in de vorm van dag 2 tot en met 11. De verhaallijn zelf staat in src/39-werkdagen9k-en.js (D.GESPREK.vrij12 en n6_EN)
// Nieuwe zinnen van 29 december, de schrijver heeft ze nog niet nagelezen. Niet noemen: een mouw, een tent, een grote lap, roze, voor wie Rita iets naaide, briefjes
if (D.GESPREK.vrij12 && D.DAG11_EN) {
const { kaat: KA, mina: MI, riek: RI, otis: OT, nell: NE, gerrit: GE } = D.NAMEN_EN, Y = D.DAG23_EN;
D.DAG12_EN = {
  // Wat droomt iedereen? Allemaal wat ze 's nachts ruiken. Dat is precies hoe het bij Rita werkt, maar niemand zegt het zo
  droom: {
    bol: [['bol', 'Bread. Every night. The oven\'s right under my bed, actually.']], truus: [['truus', 'Smoke. It gets in the pillow.']], sjaan: [['sjaan', 'You need to sleep for that, hon.']], prul: [['prul', 'We do not dream. We have looked into it.']], mina: [['mina', 'Of cookies, if Mom bakes. Of goats, if the wind\'s wrong.']], kaat: [['kaat', 'Chickens. I sleep over there half the time. What else is there?']],
    wim: [['wim', 'Peppermint. I keep the jar by my bed. I used to dream about feet.']], otis: [['otis', 'I almost win. Then somebody makes coffee.']], ivo: [['ivo', 'Cheese! I mean, I live next to a lot of it.']], hank: [['hank', 'Dream? Fish. The window faces the river.']], vera: [['vera', 'Rain. And then I wake up, and I was right.']], dot: [['dot', 'Soap. I sleep over the shop. The soap\'s on the bottom shelf.']],
    cora: [['cora', 'I run, and there\'s a goat behind me. When I wake up, there\'s a goat.']], nell: [['nell', 'Clover. I leave the window open for the bees.']], lou: [['lou', 'Applause. And then it turns out to be the rain.']], ada: [['ada', 'Chalk. It never comes out of your hair.']], riek: [['riek', 'You know mine, dear. All seven days of it.']]
  },
  knop: { vraag12: 'What do you dream about?', pet: 'What are you doing by that tree?', bloemen: 'Are those flowers all right?' },
  vraag: { droom: `What does ${RI} dream about?` }, antwoord: 'Whatever she smells',
  open: `I still don't know what ${RI} dreams about.`,
  ding: { d12lijn: 'Bobble walks to whatever he smells. Always the closest one. The same smell didn\'t work twice, until he had a drink.', d12deken: `${RI}'s quilt has seven patches. Every one smells like a different day. The last one isn't finished.`, d12hand: 'Her hand goes to whatever she smells, the closest one first. A smell only works once. With fresh air, she starts at the white one again.' },
  brief: { lijn: 'You wrote down how Bobble follows his nose.', deken: 'You drew the quilt.', hand: 'You wrote down what her hand did.' },
  bord: { pet: [`Drop the apple into ${OT}'s cap`, 'He walks back and forth. Bounce at the right moment.'], bloemen: [`Water ${GE}'s flowers`, 'Slowly. One drop at a time.'] },
  gedrupt: 'I dripped on her. Next time I\'ll wait for the drip first, and then crawl past.',
  lappen: { knop: 'hint', ruik: 'Every patch has a smell. I\'ll try them all.', hand: ['Her hand goes to the closest patch with that smell.', 'Green smells of hay and apple. Yellow only smells of hay.', 'First the apple. That puts her hand right next to the yellow one.'] },
  hint: { sleep: 'I\'m tied to this rope. I\'ll just see where he\'s going.', slok: 'He walks to whatever he smells. There\'s soap in the tub, and there are apples in the basket. I could swallow some.', blaas: 'I could hold Q and blow that smell at him. But only the way the wind goes. That little ribbon shows me.', zeep: 'The other pole is past the washtub. So first something that smells like the tub.', appel: 'There\'s an apple tree right next to the other pole. If he smells apples from here, he\'ll jump at it.', wacht: 'He\'s busy. I\'ll wait until he looks up again.',
    deken: `${RI}'s inside, in her chair. I'm allowed to smell her quilt.`, stoel: 'I could sit down next to her chair.', bank: 'That\'s what I wanted to know. I could sit on the bench by the notice board until it\'s dark.', eruit: 'I should go back outside.',
    klop: `The light's on at ${RI}'s house. I could knock.`, raam: `They said no. But ${RI}'s window is open, and there's a basket under it.`, balk: 'Her nightcap is on the lamp hook. I can crawl along the beam. But I drip, so I shouldn\'t be over her face when I do.', bed: `${KA}'s still awake. I could sit on the edge of her bed.`, thuis: 'It\'s late. I should go home, and to bed.' }
};
const L = D.DAG12_EN;
D.LAPPEN_EN.hulp = L.lappen; Object.assign(Y.knop, L.knop);
// een tweede losse zin: wie niets meer te vragen heeft, zei anders twee keer hetzelfde
for (const [id, t] of Object.entries({ otis: 'It\'s a good apple. I\'m sure of it.', nell: 'They like it when it\'s quiet.', mina: 'I counted the clothespins, too. I got twenty-three.', truus: 'Wet sheets. Not near my fire.', bol: 'Apples, actually. I could do something with apples.', prul: 'We are told there was a dog involved.', sjaan: 'You smell like soap, hon. It\'s an improvement.', cora: 'Too late. She ate it.', hank: 'Clothesline? I heard "close to nine."', lou: 'It needs one more line.', vera: 'Good day for drying. For now.' })) D.GESPREK.vrij12.los[id].push(t); Object.assign(Y.later, { pet: 'No? Then I\'ll reach a little longer.', bloemen: 'That\'s all right. They\'re used to waiting.' });
Object.assign(D.OPEN_EN.nogeens, { pet: 'It\'s still up there. Want to give that tree a bounce?', bloemen: 'They\'re still thirsty. Do you have any water in you?' });
Object.defineProperty(Y.vraag, 12, { enumerable: true, get: () => { const n = D.S.vrij?.twaalf; return !n || n.fase !== 'klaar' ? '' : L.vraag.droom; } });
}
