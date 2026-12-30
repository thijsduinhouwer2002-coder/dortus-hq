// DAG 28, VRIJ: "In case", 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-27.md, deel 6 tot 10. Laden NA engels/dag-27-en.js. Nog niet gezien door Thijs.
// Losse letters: G O O D B Y E L U C K (elf), plus één vel GLOOP. Bij "You made both": geen melding, geen muziek, vijf tellen gras.
// "Good Gloop" (niets ertussen) stelt het spel niet zelf voor.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, nell: NE, otis: OT, dot: DO, hank: HA, vera: VE } = D.NAMEN_EN;

D.GESPREK.vrij28 = {
  // ---- DE OCHTEND: het halve dorp zit onder de blauwe spetters
  ochtend: [['ada', 'Good morning! We\'re... it\'s for the party. Don\'t look.'], ['mina', 'He\'s looking.']],
  poot: [['gloop', 'There\'s a blue paw on my belly.'], ['mina', 'That\'s from Bobble. He did the dots.']],

  // ---- DE LETTERS. Kijken is genoeg, je hoeft ze niet te brengen
  dot: [['dot', 'Blue paint? For eleven letters and a name. That\'s all I\'m saying. Did I say that out loud?']],
  kind1: 'I did the K. It\'s for the nice one.', kind2: 'We did the other one first.', kind3: 'The goat has a U on her.',
  adajurk: [['ada', 'These? These are still...'], ['gloop', '...wet?'], ['ada', 'Yes. Let\'s say wet.']], // ze houdt de laatste paar tegen haar jurk
  // ---- LEGGEN. Twee regels, met GLOOP aan het eind
  leg: { luck: 'Good luck, Gloop. And then there\'s a B, a Y, and an E left over.', bye: 'Goodbye, Gloop. And then L, U, C, K. That\'s four left over.', luckbye: 'Good luck, bye. That\'s polite. But they did the other one first. So there are two.', half: 'There are still letters left.' },
  onzin: ['Good yecklub.', 'Duck bogey lo.', 'Bucky do gole.', 'Lucky bodge o.', 'I don\'t know that word. It sounds wet.'],
  beide: [['gloop', 'You made both.'], ['ada', '...In case.'], ['gloop', 'Which one\'s better?'], ['mina', 'The goodbye one. We had more time for that one.']], // voor Mina's zin kijkt Ada naar de grond

  // ---- JIJ BENT DE LIJN. Zij geeft je GOOD en GLOOP, en houdt de rest omhoog
  lijn: [['truus', 'Well? What goes in between?']],
  hang: {
    luck: [['truus', 'Fine.'], ['truus', 'That K\'s crooked. Leave it.']],
    bye: [['truus', 'You sure?'], ['gloop', 'They had more time for it.']],
    niets: [['truus', 'Good Gloop.'], ['truus', 'That\'s what you say to a dog.']] }, // tussen haar zinnen lang stil. Ze laat het hangen
  verhang: [['truus', 'Changed your mind?'], ['gloop', 'Yes.'], ['truus', 'It\'s up till Sunday.']],
  // wie eronderdoor loopt, ballonnen, tot het feest
  onder: {
    luck: { kaat: 'Four letters. He\'ll need them.', bol: 'That\'s nice. It is, actually.', sjaan: 'Luck with what?', prul: 'Luck is not in the rules.', teun: 'Who\'s lucky? Oh...', joop: 'Good word.', otis: 'You don\'t need luck in checkers.', nell: 'The K leans. I like the K.', wim: 'Since when does that help?', mina: 'I did the U!' },
    bye: { kaat: 'We haven\'t counted yet.', bol: 'Oh. Oh no. Is he leaving?', sjaan: 'Who hung that up?', prul: 'That is a little early.', teun: 'Bye... oh, it\'s not for me...', joop: 'Hm.', otis: 'Resigning? In this position?', nell: 'I\'d rather it said nothing.', wim: 'That doesn\'t look healthy.', mina: 'It\'s the pretty one. But I don\'t like it now.' },
    niets: { kaat: 'There\'s a word missing.', bol: 'It\'s true, actually.', sjaan: 'Is that all of it?', prul: 'It is not a sentence.', teun: 'Good Gloop... yeah...', joop: 'True.', otis: 'Short. Hard to argue with.', nell: 'I\'d hang that over my door.', wim: 'I\'d say so.', mina: 'We didn\'t make that one! It made itself!' } },

  // ---- HET FEEST OPBOUWEN. Drie van de vijf, dan wordt het avond
  vooraf: [['truus', 'You won\'t get around to everyone. Nobody does.']],
  hankwerk: [['hank', 'Tables! From the boat! You go underneath, I\'ll push from over here.'], ['gloop', 'You\'re very far away.'], ['hank', 'No thanks, I\'ve eaten.']],
  hankklaar: [['hank', 'I\'m not telling you what I put in. I\'m just rolling tables.']],
  nellwerk: [['nell', 'One splash for every pot, please. Not too hard. They\'re nervous about Sunday.']],
  nellklaar: [['nell', 'Two years I\'ve lived here. They never held a vote about me. I sort of wish they had.']],
  otiswerk: [['otis', `We're building the box ${PR}'s going to stand on. Hold this leg.`], ['gloop', 'It\'s shorter than the others.'], ['otis', 'Is it?']],
  otisklaar: [['otis', 'Three votes, seven years ago. I\'ll find out someday.']],
  dotwerk: [['dot', 'Will you carry the chairs? I\'ll count.'], ['gloop', 'That\'s one too many.'], ['dot', 'Oh? How did that happen?']],
  dotklaar: [['dot', 'Leave it. Somebody always brings somebody.']],
  verawerk: [['vera', 'My weather book has to go to the square. Both volumes. It\'s heavier than it looks. We\'ve had a lot of rain.']],
  veraklaar: [['vera', 'The night of the party. Clear. Half moon. Then, quarter past eleven, wind, rain, and lightning. All at once.'], ['vera', 'And under that, what you told me. I wrote it down the way you said it.']], // jouw regel van dag 7 staat in beeld, met de tijd die jij gaf
  veravraag: [['vera', 'The night of the party. Clear. Half moon. Then, quarter past eleven, wind, rain, and lightning. All at once.'], ['vera', 'Where were you? I never wrote it down.', [['In the cave, asleep.', 1, 'In the cave. Asleep. There. Now it\'s in there.'], ['I\'d rather not say.', 1, 'Then I\'ll leave the line open.', 'leeg']]]], // als je op dag 7 niets zei
  veraniet: [['vera', 'I\'ll carry it over myself. It\'s only paper.']],
  verslaap: [['gloop', 'Don\'t you go to bed at eight?'], ['vera', 'Not when there\'s a party. Weather doesn\'t, either.']],

  // ---- DE AVOND
  teun: ['All quiet...', 'Still quiet...', 'Zzz.'], // drie rondes, de derde slapend
  truus: [['truus', 'Town hall\'s still got a light on.'], ['truus', 'That hat\'s too big for him. Seven years.']], // er brandt licht boven. Ze loopt door
  slapen: [['gloop', 'What does the mayor do at a draw?']]
};
D.DOEL.vrij28_EN = { letters: ['Look at the letters', 'They\'re drying all over the place. E: look.'], leg: ['What does it say?', 'Lay them out on the grass. There\'s room for two lines.'], lijn: ['Be the line', 'Between the town hall and the inn. Pick what goes in between.'], opbouw: ['Help set up the party', `${HA}, ${NE}, ${OT}, ${DO}, and ${VE} could use a hand.`] };
D.LOS.vrij28_EN = { vel: ['GOOD', 'LUCK', 'BYE', 'GLOOP'] };
D.BOEK.vrij28 = {
  vraag: { doek: 'What does it say?' },
  weet: { doek: { letters: 'G, O, O, D, B, Y, E, L, U, C, K.', naam: 'One long sheet that says GLOOP. There\'s a little face in the second O.', dot: `${DO}: "For eleven letters and a name."`, k: '"I did the K. It\'s for the nice one."', eerst: '"We did the other one first."' } },
  hulp: { hank: `${HA} has tables on the boat.`, nell: `${NE} has flowers in every pot.`, otis: `${OT} is building a box.`, dot: `${DO} is counting chairs.`, vera: `${VE}'s book has to go to the square.` }
};
}
// ---- toegevoegd bij het bouwen (30 december), nog niet nagelezen door de schrijver
Object.assign(D.GESPREK.vrij28, { te_vroeg: D.GESPREK.vrij19.te_vroeg, eerst: { letters: 'Everybody\'s got blue paint on. I want to know what they\'re painting.', leg: 'I have all the letters. I want to know what they say.', lijn: 'There\'s a line missing between those two lamps. I\'m stretchy.' }, watnou: 'LUCK? BYE? You pick.', genoeg: 'That\'s three. The bench by the town hall looks nice.', goodeerst: 'That\'s a word. But it doesn\'t go in front.', goed: 'Good. Good what?', naam: 'GLOOP. That\'s me. There\'s a little face in the second O.',
  hankroep: ['Left! No, the other left!', 'Mind the water! That\'s my side of it!', 'Yes, I\'d love some soup!'], pot: ['It came up.', 'It\'s less nervous now.', 'Hello.', 'That\'s all of them.'], otisroep: ['Steady.', 'Don\'t look at the hammer.', 'One more.', 'There.'], veralaag: '"Gloop: in the cave, asleep." In my handwriting.' });
D.KNOP28 = { kijk: 'look at the letters', kind: 'say hello', leg: 'lay out the letters', zet: 'put it down', terug: 'take one back', lijn: 'be the line', hang: 'hang it like this', verhang: 'change the banner', tafel: 'get under the table', pot: 'splash', poot: 'hold the leg', vasthouden: 'hold it down', goedzo: 'keep holding', stoel: 'take two chairs', stoelneer: 'put the chairs down', boekneer: 'put the book down' };
Object.assign(D.DOEL.vrij28_EN, { opbouw: ['Help set up the party', 'Look for the "!". I can\'t help everybody.'], schuif: ['What does it say?', 'A and D: pick a letter. E: put it down.'], tak: ['Good... what?', 'W and S: choose a branch. Use every letter.'], hang: ['What goes in between?', 'A or D: pick up a sheet. E: hang it.'], rol: ['Roll the table', 'Hold A.'], poot: ['Hold the leg', 'Keep E pressed until he\'s done.'], potten: ['One splash for every pot', 'They\'re around the well.'], stoelen: ['Carry the chairs', 'From the shop to the well.'], stoelneer: ['Carry the chairs', 'Put them down by the well.'], boek: ['Carry the weather book', 'There\'s a stand near the town hall.'], lijn: ['Be the line', 'Between the two lamps at the town hall.'], leg: ['What does it say?', 'Lay them out on the grass, next to the children.'] });
D.SLOT28 = { luck: 'Good luck, Gloop.', bye: 'Goodbye, Gloop.', niets: 'Good Gloop.' };
D.BOEK.vrij28.weet.doek.beide = 'They made both. In case.';
