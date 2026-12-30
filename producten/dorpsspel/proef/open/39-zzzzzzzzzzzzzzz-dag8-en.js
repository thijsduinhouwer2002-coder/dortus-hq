// Versie D, dag 8: vragen, briefjes en hints in de vorm van dag 2 tot en met 7. De verhaallijn zelf staat in src/39-werkdagen9g-en.js (D.GESPREK.vrij8)
// Nieuwe zinnen van 29 december, de schrijver heeft ze nog niet nagelezen
if (D.GESPREK.vrij8 && D.DAG7_EN) {
const { bol: BO, kaat: KA, sjaan: SJ, prul: PR, teun: TE, riek: RI, vera: VE, cora: CO, hank: HA } = D.NAMEN_EN, Y = D.DAG23_EN;
D.DAG8_EN = {
  // ben je 's nachts weleens op? Niemand liegt, en niemand zegt iets over een ander
  zeg: {
    vraagbol: [['bol', 'I\'m a baker. It\'s always night when I get up.']], vraagtruus: [['truus', 'When there\'s work.']], vraagkaat: [['kaat', 'Only when I hear something. It\'s usually the pig.']],
    vraagsjaan: [['sjaan', 'I run an inn, hon. When am I not up?']], vraagprul: [['prul', 'At night, we think. It is quieter.']], vraagmina: [['mina', 'You know I am. Don\'t tell Mom.']],
    vraagwim: [['wim', 'When somebody knocks. It\'s never for tea.']], vraagotis: [['otis', 'I play until it\'s dark. After that, I play slower.']], vraagivo: [['ivo', 'My mom thinks I\'m not. I mean, I\'m not.']],
    vraagdot: [['dot', 'The shop closes at six. I don\'t always.']], vraaghank: [['hank', 'At night? I sleep like a crate.']], vraagvera: [['vera', 'I\'m in bed by eight. The weather gets up early.']],
    vraagnell: [['nell', 'For the moths. You can see them from my window.']], vraagcora: [['cora', 'The goats are. So I am.']], vraaglou: [['lou', `At the inn, until ${SJ} puts the chairs up.`]],
    vraagriek: [['riek', 'At my age, you\'re up at five. Does that count?']], vraagteun: [['teun', 'I have the watch a lot. So on paper, yes...']]
  },
  knop: { vraag8: 'Are you ever up at night?', sok: 'What\'s wrong?', lap: 'Do you need any help?', kar: 'Do you need a hand with those?', naai: 'I\'ll hold the sack again.' },
  vraag: { molen: 'Why did the mill stop?', schaduw: 'Whose shadow is that?', nacht: 'Who goes out at night?' },
  open: 'I haven\'t looked into that mill yet.', kijker: `I never looked through ${TE}'s telescope.`,
  beginzin: 'It smells like nothing this morning. It always smells like bread.', avond: `${TE} has the watch tonight. I said I'd come by.`, nogl: `There's a light on in the mill. I told ${TE} I'd come by.`,
  ding: { d8bol: `The shadow in ${TE}'s notebook: ${BO}, in ${KA}'s straw hat.`, d8boek: `${TE}'s logbook, the night of the party: "Eleven to twelve: quiet. Nothing happened."`, d8pand: 'A light behind the boards, in the middle of the night. Somebody was in there.' },
  brief: { bol: 'You wrote down whose shadow it was.', wacht: `You wrote down what ${PR} said.`, bel: `You wrote down what ${TE} said.`, nacht: 'You wrote down what you saw from the mill.' },
  hint: { ochtend: 'I should go outside. Something\'s different.', rij: 'Everybody\'s standing in line at the bakery. I could stand there, too.', teun: `The mill stopped. ${TE} is standing under it, in the fields.`, wiek: 'One of the sails is bare. I could hang on there.', molen: `${TE} has a telescope. All the way up, in the mill.`, ladder: 'I could climb the ladder, to the telescope.', luister: `I should hear what ${TE} has to say.`,
    schaduw: `I still don't know whose shadow ${TE} drew. I could look again.`, bank: 'I could sit on the bench until it\'s dark.', wacht: 'I could wait for the dark up here. Or help somebody first.', eruit: 'I should go back outside.', waak: `${TE} has the watch. I could go up to the telescope, in the mill.` },
  praat: { otis: ['No bread. I\'ve been eating a pawn. Not really.'], bol: ['My hat\'s drying over the oven. There was a frog in it.'], dot: ['I have crackers. Suddenly everybody likes crackers.'], hank: ['Flour? That\'s Tuesday. Is it Tuesday?'], lou: ['I wrote a song about bread. It made everybody hungry.'], mina: ['I had an onion for breakfast. I\'d do it again.'], truus: ['It needs a bracket. I said tomorrow.'], prul: ['We had a cracker. We shared it with nobody.'], kaat: ['Seven coins, and nothing to spend them on.'], sjaan: ['Soup without bread is just wet, hon.'], wim: ['One day without bread won\'t hurt you. Two, come and see me.'], teun: ['Go ahead, look through it...'], nell: ['The mill\'s so quiet. The plants don\'t like it.'], ivo: ['I could fix a mill. I mean, not that one.'], cora: ['Bet you a cheese it turns by noon.'], vera: ['There\'s plenty of wind. I don\'t know what the mill\'s problem is.'], riek: ['Sit with me a while, dear.', 'That tall hat of the mayor\'s was made right here in the village, dear. It must be ten years old by now.'] }
};
Object.assign(Y.knop, D.DAG8_EN.knop);
Object.defineProperty(Y.vraag, 8, { enumerable: true, get: () => { const n = D.S.vrij?.acht, q = D.DAG8_EN.vraag; return !n || !n.zag.rij ? '' : n.zag.gebeld ? q.nacht : n.zag.uitleg ? q.schaduw : n.zag.zakken ? '' : q.molen; } });
}
