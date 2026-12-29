// Versie D, dag 9: vragen, briefjes en hints in de vorm van dag 2 tot en met 8. De verhaallijn zelf staat in src/39-werkdagen9h-en.js (D.GESPREK.vrij9)
// Nieuwe zinnen van 29 december, de schrijver heeft ze nog niet nagelezen
if (D.GESPREK.vrij9 && D.DAG8_EN) {
const { prul: PR, teun: TE, truus: TR } = D.NAMEN_EN, Y = D.DAG23_EN;
D.DAG9_EN = {
  // is er bij jou iets stuk? Niemand weet waarom Tilda "tomorrow" zegt, en niemand begint daar dus over
  zeg: {
    vraagbol: [['bol', 'The oven door. It only closes if you talk to it.']], vraagtruus: [['truus', 'Everything in here is broken. That\'s why it\'s here.']], vraagkaat: [['kaat', 'The gate. And the fence. The pig isn\'t sorry.']],
    vraagsjaan: [['sjaan', 'Two glasses and a chair. That\'s a quiet week, hon.']], vraagprul: [['prul', 'Nothing is broken. Some things are between repairs.']], vraagmina: [['mina', 'Not yet.']],
    vraagwim: [['wim', 'My scale. According to that thing, everybody\'s fine.']], vraagotis: [['otis', 'My record. I\'ve lost forty in a row.']], vraagivo: [['ivo', 'A clock. I took it apart to see why it worked. I mean, it did work.']],
    vraagdot: [['dot', 'Nothing in my shop is broken. Some of it is half price.']], vraaghank: [['hank', 'My pencil. I\'ve been counting out loud ever since.']], vraagvera: [['vera', 'The barometer. It\'s been predicting yesterday.']],
    vraagnell: [['nell', 'One pot. I planted something in both halves.']], vraagcora: [['cora', 'Ask the goat. She knows before I do.']], vraaglou: [['lou', 'One string. I just don\'t play that song anymore.']], vraagada: [['ada', 'Only the chalk. It is always the chalk.']],
    vraagriek: [['riek', 'My knee, dear. But they don\'t make those.']], vraagteun: [['teun', 'My sleep. It\'s always been like that...']]
  },
  knop: { vraag9: 'Is anything of yours broken?', bel: 'Do you need any help?', dam: 'How\'s the game going?', zet: 'I\'ll make that move for you.' },
  vraag: { morgen: `Why does ${TR} say "tomorrow"?`, hoepels: 'Who ordered six hoops?' },
  antwoord: 'You have to hold it and hit it',
  open: `I haven't asked why ${TE}'s standing outside the forge.`, beugel: `${TE} still doesn't have his bracket.`,
  ding: { d9briefje: 'A note, without a name: "Six iron hoops for a barrel. Leave them under the bridge. Don\'t talk about it."', d9hamer: `${TR} won't do anything you have to hold and hit at the same time.` },
  brief: { hamer: `You wrote down what ${TR} won't do.`, glas: `You wrote down what ${TR} said. And the note.`, jij: `You wrote down what ${TR} said. And the note.`, ton: 'You wrote down where that barrel came from.' },
  hint: { ochtend: 'Somebody\'s hammering out there.', pand: 'That hammering is coming from the boarded-up house.', poster: `${PR}'s hanging something up, at the town hall.`, teun: `${TE}'s standing outside the forge. Awake.`, rij: 'There\'s a line outside the forge, and nobody goes in.', neem: 'The three of them in line all have something broken. I could take it in for them.', bankt: `I could put it on ${TR}'s bench, in the forge.`,
    nogeen: 'I should bring her one more thing. Somebody in line still has something.', denk: `What does ${TR} fix, and what doesn't she? I could stand next to her and think.`, blijf: `${TE}'s iron is still lying there. I could stay with ${TR} for a bit.`, hamer: 'The hammer\'s on the floor.', geef: `I should give ${TR} her hammer back.`, smeed: `${TR} needs me at the anvil.`, molen: `I have the bracket. ${TE}'s waiting at the mill, in the fields.`,
    cora: 'The milk bucket is fixed. I could bring it back.', ada: 'The hand bell is fixed. I could bring it back.', otis: 'The cane is fixed. I could bring it back.', bank: 'I could sit on the bench by the notice board until it\'s dark.', eruit: 'I should go back outside.', raam: 'There\'s a light in the window of the inn.' },
  praat: { otis: ['Seven moves behind. That\'s one better than yesterday.'], bol: ['That flour will last until Friday. After that, I\'ll bake something flat.'], dot: ['I sell glue. It fixes most things for a day.'], hank: ['A hammer? I thought that was my head.'], lou: ['I tried to write a song with a hammer in it. It hurt.'], mina: ['I know seven hiding places. Six are taken.'], truus: ['Next.'], prul: ['We like a wall that looks finished.'], kaat: ['The goat ate a hat. Mine\'s staying on my head.'], sjaan: ['Soup\'s on, hon. And there\'s bread again.'], wim: ['I have one patient today. He says he isn\'t one.'], teun: ['She says tomorrow. I\'m just resting my eyes until then...'], nell: ['The bees are back at work. That makes one of us.'], ivo: ['I\'m not waiting for anything. I mean, I\'m sitting.'], cora: ['The goat says the hat was dry.'], ada: ['They are late. I have started without them.'], vera: ['It\'ll stay dry tonight. I checked twice.'], riek: ['Sit down, dear. You look like you\'ve been carrying things.'] }
};
Object.assign(Y.knop, D.DAG9_EN.knop);
Object.defineProperty(Y.vraag, 9, { enumerable: true, get: () => { const n = D.S.vrij?.negen, q = D.DAG9_EN.vraag; return !n || !n.zag.teun ? '' : n.weet.hoepels.briefje ? q.hoepels : q.morgen; } });
}
