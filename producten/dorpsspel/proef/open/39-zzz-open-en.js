// Versie D, dag 1 helemaal vrij: knoppen en losse woorden die niet in de bestanden van de schrijver staan (39-zz en 39-zz1). Niets hiervan wordt hardop gezegd, behalve klusvraag, nogeens en hulp: die zijn VOORLOPIG.
{
const K = D.KAARS1_EN, G = D.GESPREK;
D.OPEN_EN = {
  klusvraag: { bol: ['bol', 'I can\'t lift that table by myself. Could you? I\'ll stand over here.'] }, // Bol vroeg nog nergens om
  nogeens: { bol: 'The table\'s still lying there. So is my cake.', kaat: 'Still three pumpkins short. Could you look for them?', mina: 'It\'s still in the reeds. It\'s getting wet.', sjaan: 'Your stool\'s still one leg short, hon.', kip: 'I\'m still missing three chickens. Would you look for them?' }, // je zei "Maybe later", en vraagt er zelf naar
  namen: { otis: 'Otis', dot: 'Dot', hank: 'Hank', nell: 'Nell', cora: 'Cora', vera: 'Vera', ivo: 'Ivo', lou: 'Lou', ada: 'Ada', wim: 'Wim', joop: 'Joe', fenna: 'Fenna', riek: 'Rita', teun: 'Ted' },
  boek: { leeg: 'Nothing written down yet.', kiezen: 'Which note says otherwise?', laatzien: 'show this', weg: 'throw away', typ: 'write', klaar: 'done writing', dicht: 'close', allemaal: 'show all', alleen: n => `only ${n}` },
  kaat: { kop: 'About that henhouse...' }, // de knop bij Kate, als je haar betrapt hebt en nog niet zei wie het was
  pauze: { kop: 'Paused', verder: 'Keep playing', knop: 'Pause (P)', geluid: uit => `Sound: ${uit ? 'off' : 'on'}`, nieuw: 'New game', zeker: 'Start a new game?', weg: 'Your saved game will be lost.', nee: 'No, go back', ja: 'Yes, start' },
  weg: { plek: 'A place', meer: 'Somewhere else', knop: 'talk' },
  hint: 'Hint (H)', begin: 'Ask about the start of the party', mis: 'Ask about the moment it went wrong',
  vraag1: { kip: 'Did you see a chicken too?', beeld: 'Did the mayor order something?', laatst: 'Were you on time for the party?', nogiets: 'Did you see anything else?', kaars: 'Whose candle was in the cave?', grot: 'Do you ever play in the cave?', praat: 'What do people say about me?', stem: 'Why aren\'t you the mayor anymore?', schuld: 'Does anybody owe you money?' }, // knoppen op dag 1
  werk: { truus: 'Blacksmith', sjaan: 'Innkeeper', kaat: 'Farmer', bol: 'Baker', prul: 'Mayor', mina: 'Kate\'s daughter', teun: 'Miller', riek: 'Kate\'s mother', joop: 'Fisherman', fenna: 'Ferrywoman', ada: 'Teacher', wim: 'Doctor', dot: 'Shopkeeper', otis: 'Used to be the mayor', ivo: 'Collects scrap', lou: 'Musician', nell: 'Gardener', cora: 'Cheese maker', hank: 'Carries crates', vera: 'Weather watcher' }, // achter de naam in een gesprek en in het dagboek
  // wat Gloop denkt als je om een hint vraagt. VOORLOPIG
  raad: {
    terug: 'All three chickens are back. Kate should hear that.', kippen: 'Kate says her henhouse was closed. Then how did a chicken get to the party? I could ask her.', alsnog: n => `You wrote down what ${n} said about that chicken.`, hokvraag: 'So your henhouse was closed all night?', wie: 'Who left that henhouse open? Somebody at the party must have noticed.', wiebewijs: 'I think I have something to show Kate.', hok: 'Kate\'s henhouse. I never looked inside.', hoknog: 'That basket in the henhouse. I should write that down.', schrijf: n => `${n} said something about a chicken that I should have written down. I could ask again.`,
    kaat: 'Kate keeps counting something. I could ask her.', feest: n => `${n} was at the party. I could ask about that.`, praat: n => `I haven\'t talked to ${n} yet today.`, vraag: n => `I could ask ${n} something else.`, smid: 'Tilda is waiting for me at the forge.', klus: n => `${n} could use a hand with something.`, bel: 'That\'s everybody. Piffle can ring his bell now.'
  },
  // E bij de rommel op het plein, op dag 1
  puin: { knop: 'look at the mess', dit: 'look at this', vraag: 'That\'s too much for one slime. I\'ll ask around who needs a hand.', klaar: 'I\'ve helped everybody I could. The rest can wait.', poot: 'A wooden leg. It\'s off a stool, I think. Somebody will want it back.', pompoen: 'A pumpkin. Somebody must have lost it.' },
  hulp: { kring: 'They\'re all waiting for me in the square.', klus: 'I promised somebody something.', bed: 'My hole is just past the inn. The lantern is on.', bank: 'I could sit on the bench in front of the town hall until dark.', kaat: 'I should talk to Kate about those chickens.' }
};
// ---- wat er in de bestaande gesprekken verandert
G.w1.grot = K.stomp;
G.w1.plein.splice(4, 0, ...K.plein);
G.vrij.kaatklaar.splice(3, 3, ...K.kaat_kaars); // Kate schrikt als je over de kaars begint
}
