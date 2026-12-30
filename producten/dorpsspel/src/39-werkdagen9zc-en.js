// DAG 29, VRIJ: "Not now. Later. Never.", en NACHT 15, VIER LADEN, 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-29.md, versie 3. Laden NA engels/dag-28-en.js. Nog niet gezien door Thijs.
// Piffle zegt nog "we". De vierde zin van Ted is niet harder of plechtiger dan de rest, en het spel zegt niet dat het een keuze is.
// DE BRIEF is van dezelfde hand als het briefje van dag 20: er moeten kleine g's in blijven ("Nothing urgent.", "walking").
// Niet noemen: wat er vijf jaar geleden op het feest gebeurde. Gloop zegt de naam van het vak niet. Bij de brief zegt hij niets over de g.
{
const { truus: TR, kaat: KA, mina: MI, prul: PR, teun: TE, ivo: IV, riek: RI } = D.NAMEN_EN;

D.GESPREK.vrij29 = {
  // ---- DE OCHTEND: Tilda loopt meteen door, jij erachteraan
  deur: [['truus', 'Come on. Town hall. I need a stamp.']],
  bed: [['prul', 'We are not sleeping here. We are guarding.'], ['gloop', 'What?'], ['prul', '...In general.']], // veldbed, hoed op
  spandoek: [['prul', 'We read the banner. We have no comment.']], // als eerste, voor 'bed'
  stempel: [['truus', 'Five planks. One stamp. Then it\'s done.'], ['prul', 'The papers are here. Somewhere.'], ['truus', 'You said that three days ago.'], ['prul', 'They are still here.']],
  kaat: [['kaat', 'He carries papers in. I\'ve never seen him carry one out.'], ['gloop', 'There\'s nothing in the cabinets but cups.'], ['kaat', 'Then where does he put them?']],

  // ---- STAMPEN. Overal dof, op één plek hol
  stamp: { dof: 'tok', hol: 'BOOM', muis: 'Squeak!' },
  muis: [['gloop', 'Sorry. I didn\'t know anybody lived there.']],
  hol: [['prul', 'That is an old building. It has... an underneath.'], ['gloop', 'What\'s in it?'], ['prul', 'It is mostly underneath.']], // na drie keer op de goede plek. Hij kijkt niet naar jou, hij kijkt naar de plek

  // ---- DE WIG: in tweeën
  wig: [['truus', 'Here. A wedge. It\'s for wood.'], ['gloop', 'I\'m not wood.'], ['truus', 'I know what you are.']],
  wigna: [['truus', 'Huh. That works on you, too.']],
  wip: [['mina', 'We need somebody on the other side. And in the middle.'], ['ivo', 'I\'m too heavy. I mean, too strong.']],
  wipna: [['mina', 'Which one of you is Gloop?'], ['gloop', 'Yes.']],

  // ---- TED, bang dat hij slaapt
  teunwerk: [['teun', 'I\'ve got the watch tonight. On top of that hatch. And I\'m scared I\'ll...'], ['gloop', 'Fall asleep?'], ['teun', 'Don\'t say it out loud. Then I get tired...']],
  teunklaar: [['teun', 'You\'re really cold. Can you stay on my neck? Oh. That\'s awful. Thank you...']],

  // ---- DE AVOND: een reep vilt
  vilt: [['truus', 'I\'m putting a strip of felt in that hat. Tonight. At my place.'], ['gloop', 'Does he want that?'], ['truus', 'Nobody ever offered.']],
  haalt: [['truus', 'Come on. There\'s milk.'], ['prul', 'We cannot leave our post.'], ['truus', `${TE}'s got it.`], ['prul', 'Is it warm milk?']],
  leen: [['truus', 'He said thank you. Twice.'], ['truus', 'Don\'t do anything mean with it.']], // hij slaapt aan haar tafel, met zijn wang op een servet
  slapenniet: [['gloop', 'Still no stamp.']],
  schuift: [['dot', 'Is it Saturday again? It was Saturday yesterday. Wasn\'t it?']] // nacht overgeslagen, het feest schuift mee
};

// ---- NACHT 15: de hoed van Piffle, en jij zit er niet altijd onder
D.GESPREK.n15_EN = {
  teunbegin: [['teun', 'Mr. Mayor. I wasn\'t sleeping. I...', [['We can see that.', 1, 'Oh. Good. Thank you...'], [`Go home, ${TE}.`, 0, 'Home? You never send anybody home...']]], ['teun', 'Your hat fits.']],
  luik: [['teun', 'I\'ll hold it open. And then I\'ll turn around. That\'s how you do it, I think...']],
  // drie gewone zinnen. Het maakt niet uit of er iemand onder de hoed zit
  teun1: [['teun', 'It\'s quiet tonight.']],
  teun2: [['teun', 'Good quiet. Or the other kind...']],
  teun3: [['teun', 'My father used to sit here, too. He never slept. That...']],
  teun4: [['teun', 'Mr. Mayor. Can I stay? As the watchman, I mean.']], // twintig tellen. Geen klok in beeld
  teunja: [['prul', '', [['You can stay.', 1, 'Thank you. We knew that, actually. No, we did not...'], ['Why do you ask?', 1, 'Because nobody ever says anything.']]]],
  // de hoed zwijgt: geen tekst. Hij knikt, speldt iets van zijn jas en legt het naast de hoed
  tip: [['teun', 'I once talked to your coat rack for an hour, Mr. Mayor. Good talk...']], // na twee minuten, met zijn rug naar je toe
  tocht: [['teun', 'Draft, Mr. Mayor.']], // het luik viel dicht. Na tien tellen doet hij het open
  hoed: [['gloop', 'I promised to bring it back.']] // aambeeld, of de put midden op het plein. Het spel zegt niet welke
};
D.LOS.n15_EN = {
  la: { dank: 'Thank you', nietnu: 'Not now', later: 'Later', nooit: 'Never' },
  dank: `A card from ${RI}. "I hear everybody's glad you're here."`,
  nietnu: ['A piece of pink fabric, with seams.', '"Found, morning after the party. Look into it."', 'Bridge. Building permit. One stamp needed.'],
  later: ['"About the gutter."', '"About the gutter (2)."', '"About the smell by the well."', '"Second request."', '"Never mind, fixed it myself."', '"About the gutter (3)."'],
  nooit: ['"I hereby resign as mayor."', '"I hereby resign as mayor." Last year\'s.', 'Seven of them. All signed.'],
  veer: 'It snaps shut as soon as I let go.', boek: 'RULES. All of them.',
  envelop: 'To the Mayor. Nothing urgent.', post: 'Postmark: five years ago.',
  brief: ['The bridge is broken. I did that myself.', 'I thought somebody would come and ask why.', 'I\'m fine. No need to tell everybody.', 'If anybody happens to be walking by: I\'m usually home.', 'M., hats.'],
  knop: { open: 'Open it', dicht: 'Take it with me, closed', terug: 'Put it back', wissel: 'Tab: the other half', samen: 'One again' }
};
D.DOEL.vrij29_EN = { bed: ['Go to the town hall', `Follow ${TR}. She walks fast.`], stamp: ['Where does he keep them?', 'Space: jump. The higher, the harder. Then listen.'], wijs: ['Show him where', 'Stomp on it three times.'], wig: [`Talk to ${TR}`, 'She\'s got something for wood.'], wip: [`Play with ${MI} and ${IV}`, 'Tab: be the other half.'], vilt: [`Go see ${TR}`, 'The light\'s on in the forge.'] };
D.DOEL.n15_EN = { meld: ['Go to the town hall as Piffle', 'Push the hat up. He always does.'], luik: ['Find the papers', 'The hatch closes by itself. Somebody has to stay up here.'], zoek: ['Four drawers', 'He doesn\'t sort by date. He sorts by how he feels.'], later: ['"Later" won\'t stay open', 'If you\'re holding it, you can\'t look in it.'], hoed: ['Bring back the hat', 'The anvil. Or the well, in the middle of the square.'] };
D.BOEK.vrij29 = { vraag: { papier: 'Where does he keep them?' }, weet: { papier: { kaat: `${KA}: "He carries papers in. I've never seen him carry one out."`, kopjes: 'I stomped. The cups in the cabinet danced.', kleed: 'Four deep dents in the rug. Something heavy stood there.', prul: `${PR}: "It has... an underneath."` } }, hulp: { teun: `${TE} is scared he'll fall asleep.` } };
D.BOEK.n15_EN = { lap: '"Found, morning after the party. Look into it."', open: 'A letter. "M., hats." Nobody ever read it.', dicht: 'A letter. Still closed. "Nothing urgent."' };
}
// ---- toegevoegd bij het bouwen (30 december), nog niet nagelezen door de schrijver
Object.assign(D.GESPREK.vrij29, { te_vroeg: D.GESPREK.vrij19.te_vroeg, eerst: { bed: 'Tilda\'s waiting for me at the town hall.', stamp: 'There\'s no stamp, so there\'s no bridge. The papers must be in there somewhere.', wig: 'Tilda\'s holding something behind her back.', wip: 'Mina and Ivo are short one person. Or two.' }, kleed: 'Four deep dents in the rug. Something heavy stood there.', luisterniet: 'Tok. That\'s a floor.', kopjes: 'The cups danced.', heen: 'His hat fits. Now I look like the mayor. Sort of.' });
Object.assign(D.GESPREK.n15_EN, { nietweg: [['gloop', 'If I crawl out now, there\'s a coat and no mayor.']], valtdicht: [['gloop', 'It\'d shut behind me. Something thick has to hold it open.']], stempel: [['gloop', 'The stamp. It was under everybody.']], klopt: [['teun', 'Draft, Mr. Mayor.']], terug: 'It goes back where it was. Yellow side down.', dicht: 'Still closed. It\'s going in my belly.' });
D.KNOP29 = { inn: 'go in', kleed: 'look at the rug', buiten: 'go outside', hoed: 'push the hat up', splits: 'split in two', open: 'open "@"', houd: 'hold "Later" open', los: 'let go', blader: 'look through the letters', brief: 'the yellow letter', onder: 'look underneath', stapel: 'put the hat on the folders', boek: 'put the book under the hatch', af: 'climb down', op: 'climb up', klop: 'knock', onderhoed: 'get under the hat', raam: 'look in at the forge', aambeeld: 'put the hat on the anvil', put: 'put the hat on the well', koud: 'lie on his neck' };
Object.assign(D.DOEL.vrij29_EN, { drie: ['It\'s hollow here', 'Stomp on it three times. Space.'], wipspel: ['Be both sides', 'Space: jump. Tab: be the other half.'], mee: ['Follow them to the forge', 'Not too close.'], raam: ['The light\'s on in the forge', 'Look in at the window.'] }); Object.assign(D.DOEL.n15_EN, { splits: ['Find the papers', 'E, at the hatch: split in two. One half stays up here.'], laden: ['Four drawers', 'E: open. Tab: be the other half.'], lees: ['"Later" is open', 'Look through the letters.'], stempel: ['It\'s under the letters', 'One half holds it. The other looks.'], tweede: ['The hatch has to stay open', 'Something thick would do.'], beide: ['The hat can manage alone', 'The other half can climb down, too.'], houd: ['"Later" won\'t stay open', 'One half holds it. Tab. The other half looks.'], weg: ['I have the stamp', 'Climb back up.'] });
D.SLOT29 = { aambeeld: 'His hat is back on the anvil.', put: 'His hat is on the well, in the middle of the square.', niet: 'Still no stamp.' };
