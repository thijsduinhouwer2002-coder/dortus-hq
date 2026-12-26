// Versie D, dag 1 helemaal vrij: knoppen en losse woorden die niet in de bestanden van de schrijver staan (39-zz en 39-zz1). Niets hiervan wordt hardop gezegd, behalve klusvraag, nogeens en hulp: die zijn VOORLOPIG.
{
const K = D.KAARS1_EN, G = D.GESPREK;
D.OPEN_EN = {
  klusvraag: { bol: ['bol', 'I can\'t lift that table on my own. Could you do it?'] }, // Bol vroeg nog nergens om
  nogeens: { bol: 'The table\'s still lying there. So is my cake.', kaat: 'Three pumpkins, still gone. Could you look for them?', mina: 'My lantern\'s still in the reeds.', sjaan: 'My stool\'s still one leg short, hon.', kip: 'I\'m still missing three chickens. Would you look for them?' }, // je zei "Maybe later", en vraagt er zelf naar
  namen: { otis: 'Otis', dot: 'Dot', hank: 'Hank', nell: 'Nell', cora: 'Cora', vera: 'Vera', ivo: 'Ivo', lou: 'Lou', ada: 'Ada', wim: 'Wim', joop: 'Joe', fenna: 'Fenna', riek: 'Rita', teun: 'Ted' },
  boek: { leeg: 'Nothing written down yet.', kiezen: 'Which note says otherwise?', laatzien: 'show this', weg: 'throw away', typ: 'write', dicht: 'close', allemaal: 'show all', alleen: n => `only ${n}` },
  kaat: { kop: 'About that henhouse...' }, // de knop bij Kate, als je haar betrapt hebt en nog niet zei wie het was
  pauze: { kop: 'Paused', verder: 'Keep playing', knop: 'Pause (P)' },
  weg: { plek: 'A place', meer: 'Somewhere else', knop: 'talk' },
  hint: 'Hint (H)', waar: 'Where were you when the square got wrecked?',
  werk: { truus: 'Blacksmith', sjaan: 'Innkeeper', kaat: 'Farmer', bol: 'Baker', prul: 'Mayor', mina: 'Kate\'s daughter', teun: 'Miller', riek: 'Kate\'s mother', joop: 'Fisherman', fenna: 'Ferrywoman', ada: 'Teacher', wim: 'Doctor', dot: 'Shopkeeper', otis: 'Mayor before Piffle', ivo: 'Collects scrap', lou: 'Musician', nell: 'Gardener', cora: 'Cheese maker', hank: 'Brings the crates', vera: 'Weather watcher' }, // achter de naam in een gesprek en in het dagboek
  // wat Gloop denkt als je om een hint vraagt. VOORLOPIG
  raad: {
    terug: 'All three chickens are back. Kate should hear that.', kippen: 'Kate says her henhouse was closed until the square got wrecked. Somebody told me something else. I could show her.', wie: 'Kate wants to know who left her henhouse open. Somebody at the party must have noticed something.', wiebewijs: 'I know what I could show Kate about that henhouse.', hok: 'Kate wants to know who left her henhouse open. I could look inside it.', hoknog: 'That basket in the henhouse. I should have written that down.', schrijf: n => `${n} said something I should have written down. I could ask to hear it again.`,
    kaat: 'Kate is missing something. I could ask her.', feest: n => `${n} was at the party. I could ask about that.`, praat: n => `I haven\'t really talked to ${n} today.`, vraag: n => `There\'s something I didn\'t ask ${n} yet.`, smid: 'Tilda is waiting for me at the forge.', klus: n => `${n} could use a hand with something.`, bel: 'I\'ve talked to everybody. Piffle can ring his bell now.'
  },
  hulp: { kring: 'They\'re all waiting for me in the square.', klus: 'I promised something. Better get to it.', bed: 'My hole is under the inn. The lantern is on.', bank: 'There\'s a bench in the square. I could sit down until dark.', kaat: 'I should talk to Kate about those chickens.' }
};
// ---- wat er in de bestaande gesprekken verandert
G.w1.grot = K.stomp;
G.w1.plein.splice(4, 0, ...K.plein);
G.vrij.kaatklaar.splice(3, 3, ...K.kaat_kaars); // Kate schrikt als je over de kaars begint
}
