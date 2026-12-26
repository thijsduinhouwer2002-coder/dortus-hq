// DAG 15, VRIJ, na nacht 7, 31 december: een dag waarop niets hoeft. Inhoud: inhoud/bouwklaar/VRIJE-DAG-14.md, deel 7, en N7.md dag 14. Laden NA engels/dag-14-en.js. Nog niet gezien door Thijs.
// JOE ZEGT HOOGUIT VIER WOORDEN PER ZIN, behalve bij ketsen: daar zegt hij precies zoveel woorden als jouw steen sprongen maakt.
{
const { bol: BO, kaat: KA, prul: PR, teun: TE, joop: JO, fenna: FE } = D.NAMEN_EN;

D.GESPREK.vrij15 = {
  niet: [['fenna', 'It sailed right past. I rang and rang.'], ['gloop', 'Is it coming back?'], ['fenna', 'Tomorrow. And so is the fog. They\'re both stubborn.']], // je sliep door. Joe zegt alleen "Fog."
  nietjoop: [['joop', 'Fog.']],
  joopthuis: [['gloop', 'Where were you, the night of the party?'], ['joop', 'Home.'], ['gloop', 'Did anybody see you there?'], ['joop', 'No. Raining, huh?']],

  haven: [['kaat', 'Nineteen crates. I ordered eighteen.'], ['gloop', 'Are you going to tell them?'], ['kaat', 'In a minute. When I\'ve opened it.'], ['prul', 'We organized the fog watch very well. People are saying so.'], ['kaat', 'What people?'], ['prul', `We just said it to ${BO}.`]],
  // terloops, niets in het boekje
  klep: [['teun', 'The brim of my cap came loose. Now the sun gets in...'], ['gloop', 'Should I stick it back on?'], ['teun', 'Then it\'s stuck to my head. There used to be a place you could take it...'], ['gloop', 'Where?'], ['teun', 'The boarded-up house. Now I just walk around like this...']],
  stemming: [['prul', 'These are for the vote, at the harvest festival. "Stay" on the left, "go" on the right.'], ['gloop', 'Where do I stand?'], ['prul', 'You? We had not thought of that.'], ['gloop', 'I can stand in the middle.'], ['prul', 'The paint is still wet. We will finish them later.']],

  // ---- JOE EN FENNA, naar wat je vannacht deed
  samen: [['fenna', 'You\'re not interrupting. We\'re just sitting here.'], ['joop', 'Coffee\'s gone.'], ['fenna', 'Hear that? It\'s been like this all morning. I can\'t get a word in.'], ['gloop', 'Should I go?'], ['joop', 'No need.'], ['fenna', 'Two whole sentences. Lucky you.']],
  slijm: [['fenna', 'There was slime on my bell last night.'], ['gloop', 'Sorry. Are you mad?'], ['fenna', 'I was, for about half an hour. Then I had a boat to tie up.'], ['fenna', 'I wiped it off. If anybody asks, it was a fish.'], ['fenna', 'Want to come across later? You can sit up front.']],
  gesmeerd: [['fenna', 'Hear that?'], ['gloop', 'No.'], ['fenna', 'Exactly. One drop of oil. I could have done that years ago.'], ['gloop', 'Now you can\'t hear if anybody\'s there.'], ['fenna', 'If they want something, they can yell.']],

  pont: [['fenna', 'A ticket with a hole in it. Hop on.'], ['gloop', 'There\'s a tree across the path.'], ['fenna', 'Yes. You can\'t get off. Over and back is still a ride.'], ['gloop', 'I liked over.'], ['fenna', 'Back is the same thing, the other way around. Stay in your seat.']], // de eerste zin voor vertrek, de rest aan de overkant
  ketsen: [['gloop', 'That was seven.'], ['joop', 'Your turn.'], ['gloop', 'I can\'t throw. Everything sticks to me.'], ['joop', 'Spitting\'s fine.']],
  ketsvraag: [['joop', 'So what did you tell her?', [['That you overslept.', 1, ''], ['(Say nothing.)', 1, '']]], ['joop', 'I say that, too.']], // bij los, zes sprongen
  bankje: [['bol', 'I always used to scoot over, didn\'t I? When you sat down.'], ['gloop', 'I thought that was nice of you. It gave me more room.'], ['bol', 'Yes. That\'s not actually why I did it.'], ['gloop', 'Oh.'], ['bol', 'I\'m staying put now. You\'re pretty cold on this side, though.']],
  slapen: [['gloop', 'Who was rowing?']]
};
// KETSEN. De hoeveelste regel = het aantal sprongen = het aantal woorden
D.KETS_EN = {
  gezegd: ['Coffee.', 'Three sugars.', 'At her place.', 'That was my line.', 'I always snore, Gloop. Always.', 'I should have said it myself.'],
  // regel 3 en 4 pas nadat Joe op de kade bij het hek is geweest: elf jaar geleden keek Fenna niet om, nu wel
  gebeld: ['Cold.', 'Returned it.', 'The gate squeaked.', 'This time, she looked.', 'I always snore, Gloop. Always.', 'Not long enough, I told her.'],
  los: ['Quiet.', 'Oiled gate.', 'She said "morning."', 'Same as to everybody.', 'I always snore, Gloop. Always.'],
  steil: 'Plop.', lager: 'Lower.', geit: 'Whose goat is that, anyway?'
};
D.DOEL.vrij15_EN = { haven: ['Take a look at the harbor', 'The ship is in.'], ketsen: [`Skip stones with ${JO}`, 'He\'s on the beach. Flat stones work best.'] };
}

// ---- losse regels van de bouwer: knoppen, het bord, het mistscherm en de korte zinnen bij het spelen
{
const { joop: JO, fenna: FE, kaat: KA, teun: TE, prul: PR } = D.NAMEN_EN, V = D.GESPREK.vrij15, N7 = D.LOS.n7_EN, K = D.KETS_EN;
Object.assign(V, {
  bel: 'A bell. It\'s still dark. That\'s fog watch.', knop: D.GESPREK.vrij14.wakker.knop, te_vroeg: ['It\'s still light out. I could wait on a bench.'], eerst: 'I want to see the harbor first.', stil: 'It\'s so quiet here.' });
D.KNOP15 = { pont: 'ask about the ferry', thuis: 'ask where he was', kets: 'skip stones' };
D.BOEK.vrij15 = { vraag: {}, weet: {}, regel: { samen: `${JO} and ${FE} are sitting on the dock.`, slijm: `${FE} is at the ferry. ${JO}'s there, too. With a mug.`, gesmeerd: `${FE} is doing something to the ferry gate.`, pont: 'My ticket still works. The ferry\'s at the end of the path.', klep: `${TE} is in the village, with his hand over his eyes.`, stemming: `${PR} is painting something at the town hall.`, ketsen: `Skip stones with ${JO}, on the beach.`, thuis: `Ask ${JO} where he was, the night of the party.` } };
Object.assign(D.DOEL.vrij15_EN, { klep: [`Stop by ${TE}`, 'He\'s in the village, with his hand over his eyes.'], stemming: [`Stop by ${PR}`, 'He\'s painting something at the town hall.'],  niet: ['Take a look at the harbor', 'The bell stopped a while ago.'], vrij: ['You don\'t have to do anything today', 'Look around, or sit on a bench until it\'s dark.'], bed: ['Go to sleep', 'Your hole is back in the village, by the inn.'], bank: [`Sit down with ${D.NAMEN_EN.bol}`, 'He\'s on the bench by the water.'] });
D.SLOT15 = ['The ship is in, and the harbor is open again.', 'Nobody knows who was in that rowboat.', 'That\'s the end of day 15. There\'s no day 16 yet.'];
D.SLOT15_NIET = ['It\'s quiet at the harbor.', 'The fog will be back tomorrow at five.', 'That\'s the end of day 15. There\'s no day 16 yet.'];
Object.assign(N7, { kets: { gezegd: K.gezegd, gebeld: K.gebeld, los: K.los, niet: ['Fog.'] }, steil: K.steil, lager: K.lager, geit: K.geit });
Object.assign(D.GESPREK.n7_EN, { ketsen: V.ketsen, ketsVraag: V.ketsvraag });
Object.assign(D.DOEL.n7_EN, { n7Beker: [`Put the mug down at ${JO}'s`, `${FE} wants him to bring it back himself.`], n7Kaartje: [`Put ${JO}'s ticket back`, 'Behind the band of his cap, or on the table.'], n7Uit: [`Leave ${JO}'s house`, 'It\'s getting light.'] });
// het mistscherm (58-mist.js) leest zijn woorden uit D.MIST. De gesprekken komen uit n7_EN, de rest staat hier
D.MIST_EN = {
  begin: 'Five o\'clock.', stem: N7.schipper.twee, veel: N7.veel, drijft: N7.los, eend: N7.eend, zand: N7.schipper.zand, palen: 'Old posts. It doesn\'t like those.', opzij: N7.koffie, komt: 'It\'s already coming.', isdaar: 'It\'s already there.', eromheen: `Around it, ${JO}.`,
  tip: { zand: 'The sand\'s right in the middle. It can\'t go over that.', palen: 'There are posts below the buoy. You can\'t see them, but the ship will find them.', meer: ['Get out the map. Draw a line from the ship to you.', `It doesn't have to get here in one go, ${JO}.`, 'A scratch on the map is a line that doesn\'t work.', 'It goes straight. You can go around things.'] },
  wijs: { start: N7.wijsriet, tink: N7.wijsboei, rammel: N7.wijskade, glok: N7.wijssteiger, krak: N7.wijskade },
  geluid: { tok: 'tock', tink: 'tink', rammel: 'rattle', glok: 'glug', krak: 'creak', kwak: 'quack', toeter: 'HOOONK', bel: 'DING', hek: 'squeak', schuur: 'SCRRRAPE', tik: 'KNOCK KNOCK KNOCK', antwoord: 'HONK', bons: 'BONK' },
  bij: { tok: 'the yellow boat', tink: 'the reeds', rammel: 'the buoy', glok: 'the wharf', krak: 'the dock', start: 'where it was' },
  meld: { goed: 'Good. It\'s now at', zand: 'No. Sand. It goes back to', palen: 'No. Posts. It goes back to', vaart: 'It\'s coming toward your bell', hard: 'Too fast. You bounced off.', weg: 'Row out of the way, it\'s coming right at you!', touw: 'A rope!' },
  knop: { e: 'Ring the bell', plak: 'Stick to it', vang: 'Catch it', b: 'Map', s: 'Brake', kies: 'Choose', hard: 'Slow down' }, links: ['left', 'oar'], rechts: ['right', 'oar'], verder: 'Space', wijzer: N7.scherm.wijs, wijzerbel: N7.scherm.antwoord,
  hulp: [N7.scherm.peddel, N7.scherm.muis, N7.scherm.geluid, N7.scherm.recht], hier: 'last stop' };
D.MIST_EN.antwoord = { bel: ['(ring the bell)'] };
Object.assign(D.TALEN.en.zinnen, { 'onder de deur door': 'slip under the door', 'langs het plafond': 'climb along the ceiling', grijpen: 'grab', 'houd vast: grijpen': 'grab', oprapen: 'pick it up', 'pet terugleggen': 'put the cap back', 'beker neerzetten': 'put the mug down', 'achter de band': 'behind the band', 'op tafel leggen': 'put it on the table', 'terug achter de band': 'back behind the band', 'Droog.': 'Dry.', 'Hier niet.': 'Not here.',
  'Kwart over zes': N7.kaartjejoop[0], 'Enkele reis': N7.kaartjejoop[1], '1 persoon': '1 person', 'Alleen geldig met gat.': N7.kaartjejoop[2], TOEOET: 'HOOONK', BLIJFT: 'STAY', GAAT: 'GO', 'Mèh.': 'Maaa.', 'inhouden, en los': 'hold, and let go', 'hoger, lager': 'higher, lower', Genoeg: 'Done' });
}
