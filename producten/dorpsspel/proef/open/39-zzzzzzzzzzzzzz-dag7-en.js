// Versie D, dag 7: vragen, briefjes en hints in de vorm van dag 2 tot en met 6. De verhaallijn zelf staat in src/39-werkdagen9f-en.js (D.GESPREK.vrij7)
// Nieuwe zinnen van 29 december, de schrijver heeft ze nog niet nagelezen
if (D.GESPREK.vrij7 && D.DAG6_EN) {
const { bol: BO, kaat: KA, mina: MI, sjaan: SJ, otis: OT, ivo: IV, vera: VE, nell: NE } = D.NAMEN_EN, V = D.GESPREK.vrij7, Y = D.DAG23_EN;
// "he" was Gloop zelf: dat las een speler verkeerd
D.DAG7_EN = {
  // over de grot, zonder iets te verraden. Tilda zegt hier bewust weinig
  zeg: {
    vraagdot: [['dot', 'Nobody with any money.']],
    vraagivo: [['ivo', 'Me. Once. I mean, I went in and came right back out.']],
    vraagnell: [['nell', 'Nothing grows in there. I tried moss.']],
    vraagcora: [['cora', 'My goats won\'t go in. And they\'ll go in anywhere.']],
    vraagvera: [['vera', 'It never rains in there. So what would I do there?']],
    vraaghank: [['hank', 'What\'s in it? Nothing? Then I don\'t have to count it.']],
    vraaglou: [['lou', 'Me, sometimes. It sings back. A little flat, but it does try.']],
    vraagotis: [['otis', 'It\'s uphill.']],
    vraagprul: [['prul', 'We have a sign planned for that cave. We have not decided what it will say.']],
    vraagtruus: [['truus', 'Not me.']],
    vraagkaat: [['kaat', `Nobody. And ${MI} knows that.`]],
    vraagbol: [['bol', 'I don\'t like places without a window. Or an oven.']],
    vraagsjaan: [['sjaan', 'I\'ve got a cellar, hon. That\'s dark enough for me.']],
    vraagriek: [['riek', 'In my day, we went there to kiss. Don\'t write that down.']],
    vraagteun: [['teun', 'Is it quiet there? Oh... That sounds nice.']]
  },
  knop: { vraag7: 'Does anybody go up to the cave?', vet: 'Show the candle wax.', kaatspeel: `${MI}'s looking for someone to play with.`, sjaandag: 'How long do your candles burn?', stenen: 'Do you need any help?' },
  nogeens: { vraag: 'Should I look at those two candles again?', ja: 'Yes. Something\'s off.', nee: 'Not now.' },
  vraag: 'Where was I at lights-out?', antwoord: { grot: 'In the cave', onderweg: 'On my way', plein: 'On the square' }, open: 'I still can\'t prove where I was when the lights went out.', spoor: 'There\'s chalk on the road. I could follow it first.', spelen: `${MI} wanted to play. I could do that first.`,
  terug: { vraag: 'I never found out where those chalk marks go.', knop: 'Go back to this afternoon, and look.', slaap: 'Leave it.', dag: 'It\'s still light out. There\'s chalk on the road.' },
  roze: ['Pink apples. That\'s my color.', 'Pink apples. I\'d look like one of them.'], krijt: { 3: 'This one has a face on it.', 7: 'This one\'s crooked. She was running.', 11: 'This one has crumbs on it.' },
  avond: `${SJ}'s door is open a crack.`,
  ding: { d7vet: 'Candle wax in the cave. It ran down to where I was, and then it stopped.', d7streep: `The candle in the cave had a blue stripe. ${SJ}'s candles have one, too.`, d7tijd: '' },
  brief: { grot: 'You wrote down what you saw in the cave.', sal: `You wrote down what ${SJ} said.`, vera: `You wrote down what ${VE} said.` },
  hint: { ochtend: 'I should hold still. A and D, one after the other.', mina: `${MI} is by the town hall. She can't stand still.`, otis: `${OT} is hiding. "Something with squares," it says on her map.`, bol: `${BO} is hiding. "A very thin tree," it says on her map.`, zmina: `${MI} is hiding, too. A basket of apples, in the orchard.`, orch: `That's everybody. ${MI} is in the orchard, in the fields.`,
    appel: 'Those pink apples. Nobody would notice me in there.', stilzit: 'This is a good spot. I should hold still.', hek: `${MI} gave up. She\'s sitting on the fence.`,
    spoor: 'Chalk marks. They must go somewhere.', minagrot: `${MI} is in here. I could talk to her.`, grot: 'This is where I was sleeping. I could look closer.', kaarsen: 'I could go back to that cave, and work out what time it was.', kaat: `${KA} counts everything. I could show her that wax.`, sal: `${SJ} knows how long her candles burn. I could ask her.`, vera: `${VE} writes everything down. I could show her that wax, too.`,
    ivo: `${IV} is on the roof of the old wagon shed. He's been up there a while.`, bank: 'I know enough for today. I could sit on the bench until it\'s dark.', eruit: 'I should go back outside.', klop: `${SJ}'s door is open a crack. I could knock.` },
  // Dot: een van de twee onschuldige zinnen over hoeden voor dag 10 (PAPIER-DAG12-31.md, punt 2)
  praat: { dot: ['The mayor wants a new hat. I told him nobody here makes those anymore.', 'You don\'t have to buy anything. But you could.', 'I counted the teapots. Then I counted them again, for Hank.', 'If it\'s in the window, it\'s for sale. The cat isn\'t.'], hank: ['Did you see anybody by my warehouse? No? Good.'], cora: ['I bet you a cheese you don\'t know where the goat is. I don\'t, either.'], lou: ['I\'m writing a song about yesterday. It\'s very short.'], bol: ['I didn\'t sleep much. The bread didn\'t, either.'], kaat: ['Two buckets. And nobody to carry them, of course.'], mina: ['I won. I won the whole village.'], truus: ['Watch the nails.'] }
};
Object.assign(Y.knop, { vraag7: D.DAG7_EN.knop.vraag7, stenen: D.DAG7_EN.knop.stenen });
Object.defineProperty(Y.vraag, 7, { enumerable: true, get: () => { const n = D.S.vrij?.zeven; return n && (n.spoor || n.zag.ingrot) ? D.DAG7_EN.vraag : ''; } });
}
