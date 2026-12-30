// DAG 27, VRIJ: "Eighteen people, nineteen beans", 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-27.md, deel 1 tot 5. Laden NA engels/dag-26-en.js. Nog niet gezien door Thijs.
// Niemand verraadt wat hij stemt, behalve Cora, en die zegt het zelf. "The mayor decides" valt één keer, na de telling. Niet noemen: dat het dorp zich ergens schuldig over voelt, een man, een pak, een hoedenwinkel.
// In de rij wijst niemand op de wisser en de ketting van Mina. Joe zegt hooguit vier woorden per zin.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, riek: RI, joop: JO, ivo: IV, lou: LO, cora: CO, otis: OT, ada: AD } = D.NAMEN_EN;

D.GESPREK.vrij27 = {
  // ---- DE STEMBUS, dat ben jij
  bus: [['prul', 'A practice vote. So nobody gets it wrong on Sunday.'], ['kaat', 'You can\'t put the votes in him. It\'s about him.'], ['prul', 'He is sealed. He is transparent. He is practically ideal.'], ['gloop', 'What happened to the real box?'], ['riek', 'I\'ve got onions in it, dear.']],
  regels: [['prul', 'White is "stay". Black is "go". And the ballot box does not look.'], ['gloop', 'I\'m not looking.'], ['prul', 'The ballot box does not talk, either.']],
  kinderen: [['prul', 'Nine and sixteen. You may not vote. Eighteen people may.'], ['ivo', 'I didn\'t want to anyway. I mean, I did.']], // Mina zegt niets, en dat is raar
  // iedereen één zin terwijl hij stemt
  stem: { kaat: 'One white, one black. The one you don\'t use stays in your pocket.', truus: 'Open up.', bol: 'Sorry. Is this the right way? Sorry.', sjaan: 'Is this going to hurt, hon?', teun: 'I\'ve decided. I think. Wait...', riek: 'I can\'t see which is which, dear. I asked. Twice.', joop: 'In it goes.', fenna: 'Over. And no back.', wim: 'Say "ah".', ada: 'Don\'t swallow. Well, do...', prul: 'We are voting in secret. Do not look at our glove.', dot: 'Is this one free? Oh. They all are.', hank: 'I\'m voting for the...wait, what was the question?', nell: 'Hello, Gloop. Mind the roots. I mean beans.', otis: 'Your move.', lou: 'I\'m only here till tomorrow. Does it still count?', cora: 'There. Bet you a cheese you can\'t guess!', vera: 'Dry inside. Good.' },
  bobbel: [['prul', 'The dog may not vote.'], ['kaat', 'He didn\'t. That was a biscuit.']],
  laag: [['gloop', 'That one came from very low down.']], // één duw, twee vingers, dan rennende voeten. Piffle kijkt naar zijn affiche
  // ---- DE TELLING
  tel: [['kaat', 'Ten white. Nine black.'], ['kaat', 'Eighteen people. Nineteen beans.'], ['prul', 'Then one of them voted very hard.'], ['kaat', 'Take out a white one, and it\'s nine to nine. Take out a black one, and it\'s ten to eight.']], // na haar eerste zin is het stil

  // ---- WELKE BOON HOORT ER NIET BIJ? Je buik, van dichtbij
  boon: { wolk: 'There\'s a white cloud around this one.', rood: 'It\'s red under there.', gat: 'It has a hole in it. It rolls funny.', gewoon: 'Just a bean.' },
  // leg de boon voor iemand neer
  mis: {
    ada: [['ada', 'Chalk? That\'s not from me. I\'ve been here since eight, and somebody else wiped my board. Ask who had the...'], ['gloop', '...eraser?'], ['ada', 'Exactly.']],
    riek: [['riek', 'That\'s one of mine. Has somebody been in my beans? They\'re for Thursday.'], ['gloop', 'It\'s white now.'], ['riek', 'Is it? You\'d have to tell me, dear.']],
    teun: [['teun', `I was in line twice. I fell asleep in it. ${KA} sent me back out...`], ['gloop', 'Your hands are white.'], ['teun', 'That\'s flour. That\'s just what I look like...']],
    bol: [['bol', 'That\'s a kidney bean, Gloop. I\'m a baker.']], kaat: [['kaat', 'Mine are white all the way through. I checked. All thirty-six.']], prul: [['prul', 'Red? We only ordered two colors.']], truus: [['truus', 'Too small for me.']], sjaan: [['sjaan', 'Is that for the soup?']], joop: [['joop', 'Not bait.']], ivo: [['ivo', 'I\'d have put in ten. I mean, none.']], anders: ['That\'s not mine.', 'No. Mine was still in my pocket.'] },
  mina: [['mina', 'It\'s not cheating. I only did one. Everybody did one.'], ['gloop', 'You weren\'t allowed.'], ['mina', 'I\'m nine. Nobody asked me anything.']],

  // ---- DE PRIJS. Kate wacht op het bordes
  prijs: [['kaat', 'Well? Nineteen isn\'t right.', [['Take out a white one.', 1, 'Then it\'s nine to nine.', 'eerlijk'], ['I couldn\'t find it.', 1, 'Hm. Then I\'ll count again tomorrow. And the day after.', 'niets'], [`It was ${MI}'s.`, 1, `${MI}. She used my mother's beans.`, 'mina']]]], // bij de eerste kijkt ze je lang aan. Bij de derde is ze eerst stil, en stopt ze de boon in haar zak
  gelijk: [['otis', 'A draw. You know what happens at a draw.'], ['prul', '...The mayor decides.'], ['otis', 'The mayor decides. Good luck with that.']],

  // ---- WAAROM IEMAND ZWART LEGT. Niet te missen. Geen melding, geen muziek
  cora: [['cora', 'I put in a black one. You should hear it from me.'], ['gloop', 'Do you think it was me?'], ['cora', 'No. Not anymore.'], ['gloop', 'Then why?'], ['cora', 'If it was you, it\'s over. If it wasn\'t, it isn\'t.'], ['cora', 'You\'re good at pushing, by the way.']],

  // ---- KLUSSEN
  riekwerk: [['riek', `Will you get my onions out of that box, dear? ${PR} wants it back, and it makes everybody else cry.`]],
  riekklaar: [['riek', 'Not one tear?'], ['gloop', 'I\'m always wet.'], ['riek', 'That\'s true. How would we know?']],
  d28riek: [['prul', 'The ballot box is back. We will leave the door open for a while.']],
  ivowerk: [['ivo', 'I\'m practicing what I would have said. I mean, if they\'d let me. You\'re the crowd.'], ['gloop', 'What does the crowd do?'], ['ivo', 'Nothing. I mean, listen.'], ['ivo', 'Friends! Neighbors! I think... I mean, I don\'t think... Thank you!']],
  ivoklaar: [['gloop', 'What would you have voted?'], ['ivo', 'White. I mean, white.']],
  d28ivo: [['ivo', `I told ${MI} what I would've voted.`], ['mina', 'I already knew.']],

  // ---- DE AVOND IN DE HERBERG: jij bent de zak van zijn trekharmonica. De laatste toon is van jou (d27_lied: hoog, laag, in)
  lied: [['lou', 'It\'s leaking again. Hold the air in for me, will you?'], ['lou', 'It\'s for Sunday. It has to work either way. If you stay, and if you don\'t.'], ['gloop', 'How does it end?'], ['lou', 'It doesn\'t. I don\'t have an ending.']],
  liedroep: { goed: ['Hold on to your hats!', 'Again! From the top!', 'That\'s not the words, but okay...'], mis: ['Was that a duck?', 'Too much air, Gloop!'] }, // de tafel zingt mee
  liedeind: { hoog: [['lou', 'Up. Huh. Then it sounds like somebody\'s coming in.']], laag: [['lou', 'Down. Okay. Then you can go home after that one.']], in: [['lou', 'Nothing? You just hold it? Then they\'ll all be sitting there, waiting.'], ['lou', 'I like that.']] }, // hij schrijft op wat je deed

  // ---- DAARNA BUITEN, op de drempel. Ze legt het in het lege vak. Daarna zeggen ze allebei niets
  steentje: [['mina', 'Can I do one? Just one?']],
  slapen: [['gloop', 'Nine to nine.']]
};
D.LOS.vrij27_EN = { affiche: 'PRACTICE VOTE. White: stay. Black: go.', bord: '9 : 9', bordniets: '9 : 9. One bean missing its owner.' };
D.DOEL.vrij27_EN = { bus: ['Be the ballot box', 'Mouth open. Don\'t look.'], boon: ['Which one doesn\'t belong?', 'Swallow the beans and look at them up close.'], wie: ['Whose bean is it?', 'Put it down in front of somebody.'], prijs: [`Talk to ${KA}`, 'She\'s waiting on the steps of the town hall.'], cora: [`Help ${CO} push`, 'Her cart is across the path. The goat isn\'t in the mood.'], lied: ['Go to the inn', `${LO} is practicing. W: air in. S: air out. On the beat.`] };
D.BOEK.vrij27 = {
  vraag: { boon: 'Which one doesn\'t belong?' },
  weet: { boon: { tel: `${KA}: "Eighteen people. Nineteen beans."`, wolk: 'One of the white beans leaves a white cloud.', rood: 'Under the white, it\'s red.', gat: 'There\'s a hole in it, as if it was on a string.', ada: `${AD}: "Somebody else wiped my board."`, riek: `${RI}: "Has somebody been in my beans?"` } },
  hulp: { riek: `${RI} has onions in the ballot box.`, ivo: `${IV} has a speech, and no crowd.` }
};
D.OPVANG27 = [
  { id: 'bonen', wie: ['vera', 'fenna'], g: [['vera', 'What did you put in?'], ['fenna', 'A bean.'], ['vera', 'Me, too.']] }
];
}
// ---- toegevoegd bij het bouwen (30 december), nog niet nagelezen door de schrijver
Object.assign(D.GESPREK.vrij27, { te_vroeg: D.GESPREK.vrij19.te_vroeg, eerst: { boon: 'There\'s a bean in my belly that doesn\'t belong to anybody.', prijs: 'Kate\'s waiting on the steps. She doesn\'t like nineteen.', cora: 'Cora\'s stuck on the path below the square. I could push.' }, liednog: 'There\'s music in the inn. It stops halfway, every time.', kijkt: 'The ballot box is looking.', tweekeer: 'You\'ve had yours, Ted.', veeg: 'Excuse me. Behind you.', trek: 'I\'ll pull, you push! From the back, Gloop.', bordje: 'Nine to nine. She pressed hard.',
  // "Wat heb jij erin gedaan?" Niemand verraadt het
  over: { bol: [['bol', 'A bean. Actually, that\'s all I\'m going to say.']], truus: [['truus', 'If I wanted you to know, I\'d have told you.']], teun: [['teun', 'The one I meant to. I hope. It was dark in my...'], ['gloop', '...pocket?'], ['teun', 'That\'s the one.']], riek: [['riek', 'I voted with my heart, dear. I couldn\'t see the beans.']], wim: [['wim', 'That\'s between me and your belly.']], hank: [['hank', 'What did I put in the tin? Nothing. It was a slime.']], dot: [['dot', 'Two coins, and I\'ll tell you. Three, and I won\'t.']], nell: [['nell', 'You\'d have to plant it to find out.']], lou: [['lou', 'I\'m leaving tomorrow. It hardly counts. I thought about it all night.']], ivo: [['ivo', 'Nothing. I mean, I wasn\'t allowed to.']], otis: [['otis', 'You don\'t ask a man his next move.']], vera: [['vera', 'I didn\'t write it down. I write everything down.']], ada: [['ada', 'It\'s secret. That\'s the whole point of a...'], ['gloop', '...ballot box?'], ['ada', 'And you\'re a good one.']], fenna: [['fenna', 'It\'s in. That\'s all.']], joop: [['joop', 'It went down fine.']], sjaan: [['sjaan', 'Ask me something else, hon.']], prul: [['prul', 'We voted with dignity. That is all we wish to announce.']] } });
D.KNOP27 = { open: 'open up', look: 'look closer', rub: 'rub it', roll: 'roll it', neem: 'take this one', duw: 'push', loslaten: 'let go', ui: 'take out an onion', inn: 'go into the inn', in: 'air in', uit: 'air out' };
Object.assign(D.DOEL.vrij27_EN, { zoek: ['Which one doesn\'t belong?', 'Look at the beans up close. WASD to choose.'], anders: ['There\'s something about this one', 'Keep looking at it.'], cora: [`Help ${D.NAMEN_EN.cora} push`, 'Get behind the cart, on the left. Then walk into it.'], duw: ['Push the cart', 'Hold D. Keep going.'], uien: ['Empty the ballot box', 'Six onions.'], ritme: ['Be the bellows', 'W: air in. S: air out. On the beat.'], eind: ['The last note is yours', 'W: up. S: down. Or hold it in.'], boven: [`Go to the inn`, `${D.NAMEN_EN.lou} is practicing.`] });
D.SLOT27 = ['That was day 27.', 'Nine to nine.']; D.SLOT27_NIET = ['That was day 27.', 'Nine to nine. And a song without an ending.'];
