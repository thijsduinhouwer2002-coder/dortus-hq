// RONDE 2: zinnen na het spelen door de zus (26 december). Laden na engels/dag-1-kaars-en.js.
// Op dag 1 groet niemand Gloop terug. Hij zegt goedemorgen, en ze beginnen ergens anders over. Sal komt daar later op terug: laat dat dus zo.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, sjaan: SJ, kip: KI } = D.NAMEN_EN;
D.RONDE2_EN = {
  // 1. HET EERSTE GESPREK VAN DE DAG
  kennis: {
    prul: [['gloop', 'Good morning, Mr. Mayor.'], ['prul', 'Three votes, Gloop. That is how many we won by.'], ['prul', 'We count all of them as friends.']],
    sjaan: [['gloop', `Good morning, ${SJ}.`], ['sjaan', 'Did you eat yet, hon?'], ['gloop', 'Not yet.'], ['sjaan', 'Then you know where the soup is. Nobody leaves my inn hungry. Broke, maybe.']],
    kaat: [['gloop', `Good morning, ${KA}.`], ['kaat', 'Thirty-eight. Thirty-nine.'], ['gloop', 'Cabbages?'], ['kaat', 'Forty. If I don\'t count them, somebody eats one.']],
    truus: [['gloop', 'What are you making?'], ['truus', 'A pan.'], ['gloop', 'Is it going well?'], ['truus', 'It\'s a pan.']],
    bol: [['bol', 'Oh! It\'s you.'], ['gloop', 'Did I scare you?'], ['bol', 'A little. But so does my oven, and I\'ve been a baker for twenty years.']],
    mina: [['mina', 'Do you want to buy a secret? It\'s one cookie.'], ['gloop', 'I don\'t have a cookie.'], ['mina', 'Then no secret. I\'m nine. I have to think about my future.']]
  },

  // 2. NA "WHERE CAN I FIND...?", boven de keuzes. Past bij mensen en bij plekken. Het antwoord met de weg blijft D.VRIJ1_EN.weg
  waarheen: {
    truus: 'Find what?', bol: 'Oh, I might know that. What are you looking for?', kaat: 'What did you lose?', mina: 'I know where everything is. What do you want?',
    prul: 'Certainly. What are you looking for?', sjaan: 'What do you need, hon?',
    teun: 'Find... sorry, what was it you said?', riek: 'Tell me, dear. Where do you need to be?', joop: 'Looking for what?', fenna: 'I only know the way across. But try me.',
    ada: 'Are you looking for a person, or for a...', wim: 'Since when do you ask me? Well, what is it?', dot: 'Sorry, find what?', otis: 'Take your time. Where are you headed?',
    ivo: 'Sure. I mean, where to?', lou: 'Are you leaving, too? Where to?', nell: 'Where would you like to go?', cora: 'Bet I know it. What are you looking for?',
    hank: 'Where can you hide what?', vera: 'It\'s good weather for a walk. Where to?'
  },

  // 3. BOVEN DE KEUZES, als er geen vraag over die nacht meer openstaat
  anders: {
    truus: 'Something else?', bol: 'Was there something else? It\'s fine if there wasn\'t.', kaat: 'What else? My cabbages are waiting.', mina: 'You can ask me other stuff, too.',
    prul: 'Is there anything else? We have a whole minute.', sjaan: 'Anything else, hon?', otis: 'Go ahead. It\'s the other fellow\'s turn.', dot: 'Did you need anything else? You don\'t have to buy something.'
  },

  // 4. BOVEN DE KEUZES, als er na een ontwikkeling weer over die nacht gevraagd mag worden
  weer: {
    truus: 'Fine. Ask about that night.', bol: 'Okay. I sat down for a bit. You can ask about that night again.', kaat: 'All right. That night. What do you want to know?',
    mina: 'I\'m not bored of that night anymore. Go.', prul: 'We are willing to discuss that night again. Briefly.', sjaan: 'All right, hon. Back to that night. What is it?'
  },

  // 5. DOORVERWIJZEN. Alleen laten zeggen zolang de klus nog open is
  stuurt: {
    truus: [['sjaan', `All the lamps came down, hon. ${TR} could use somebody to hold her hooks.`], ['bol', `${TR} is making new hooks for the lamps. Somebody has to hold them. I'd rather not.`]],
    kaatpomp: [['mina', 'Mom\'s missing three pumpkins. She counted twice, and now she\'s counting again.'], ['bol', `${KA} had fourteen pumpkins, and now she has eleven. I'm staying out of her way.`]],
    kip: [['sjaan', `${KA}'s missing three chickens, hon. She won't ask you for help, so I'm telling you.`], ['mina', `Three of our chickens are gone. Even ${KI}.`]],
    bol: [['kaat', `${BO} can't get his cake table back up. He's been pushing it all morning.`], ['truus', `${BO}'s table fell over. Go lift it.`]],
    sjaan: [['truus', `One of ${SJ}'s stools lost a leg. Yours, I think.`], ['prul', `${SJ} has a stool with a leg missing. We found out by sitting on it.`]],
    mina: [['sjaan', `${MI}'s lantern blew into the reeds, hon. She can't reach it.`], ['bol', `${MI}'s lantern is in the reeds by the pond. I wanted to get it, but there are geese.`]]
  }
};
}
