// Bron: gesprekken/engels/dag-5-en.js. Dag 5, vrij: "Who walks through the warehouse at night?"
if (D.RAAR) {
// DAG 5, VRIJ: "Who walks through the warehouse at night?", 25 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-5.md, versie 3 (26 dec). Laden NA engels/dag-4-en.js. Nog niet gezien door Thijs.
// Joop heet in het Engels Joe (zoals in 03-taal-en.js), hooguit vier woorden per zin. De ochtend na het luik (d5bol, d5fout, d5truus, d5nell, d5bloem) staat in dag-4-en.js.
D.NAMEN_EN.joop ||= 'Joe'; D.NAMEN_EN.fenna ||= 'Fenna';
{
const { bol: BO, prul: PR, sjaan: SJ, dot: DO, hank: HA, joop: JO, fenna: FE, kaat: KA, cora: CO } = D.NAMEN_EN;

D.GESPREK.vrij5 = {
  // ---- DE OCHTEND: de pont hangt scheef, iedereen loopt naar het water
  pont: [['bol', 'Is it going to sink? It looks like it wants to sink.'], ['fenna', 'She does this. The rope came off the post.'], ['ivo', 'I could pull her in by myself. I mean, with a longer rope.'],
    ['cora', 'Bet you a cheese she hits the pier!'], ['fenna', 'She already hit the pier.'], ['cora', 'Then I win.'],
    ['hank', 'I\'ll pull from back here.'], // twee stappen van de rand
    ['fenna', `${D.NAMEN_EN.gloop || 'Gloop'}, take the loose end and stick to the post. When I say "pull," make yourself round.`]],
  trek: 'Pull!', // ballon van Fenna, vier keer
  boltrek: 'I\'m pulling. My eyes are just closed.', // ballon, alleen als de nacht van het luik is overgeslagen
  pontklaar: [['fenna', 'There. Over and back. Mostly back, today.'], ['cora', `I owe ${FE} a cheese, or she owes me one. We'll figure it out.`]],

  // ---- HANK TELT. Hij wijst de kisten aan. Bij "Morning, Cora" loopt hij er één voorbij. Niemand zegt er iets over
  hank: [['hank', `Nine. Ten. Morning, ${CO}. Eleven.`], ['hank', 'Eleven? The list says twelve. I\'ve been robbed. Again.'], ['gloop', 'Who would steal a crate?'], ['hank', 'Lou said pirates. Or parrots. He was playing his accordion at the time.']],
  hankbang: [['hank', `If I lose any more crates, ${PR} gives the warehouse to somebody else. I hope I heard that wrong.`]], // tweede keer aanspreken
  // ---- ZELF TELLEN: een tik per kist
  tel: [['gloop', 'Twelve. Three of them were behind the sail.'], ['gloop', `${HA} only got to eleven. I should tell him.`]],
  achterzeil: n => `Three more. That's ${n}.`, // ballon, als het zeil opzij gaat
  vloer: [['gloop', 'All the labels face the front.'], ['gloop', 'And every crate is a little bit to the left.']],
  brief: [['gloop', 'The list said eleven. Somebody changed it to twelve.']], // mag, telt niet mee
  hanktwaalf: [['gloop', 'I counted twelve crates.'], ['hank', 'Twelve? Then he brought it back. That\'s even worse.'], ['gloop', 'Why is that worse?'], ['hank', 'Because now he knows the way.']],
  hankskip: [['gloop', 'I think you skipped one.'], ['hank', 'Skipped? I wrote down eleven last night, too. This morning the list said twelve.'], ['hank', 'In a different pencil. So who did that?']], // voor wie goed keek
  hankvraagt: [['hank', 'Somebody should set a trap and wait. I can\'t. I\'m in bed by nine.']], // na allebei
  // Thijs, 31 december: een hint moet klinken als iets wat iemand toch al zou zeggen, geen lijstje met oplossingen
  hankval: [['hank', 'Somebody kept eating my herring once. Then I spilled flour by the door. By accident.'], ['hank', 'Next morning, guess who had white boots?'], ['gloop', 'Who?'], ['hank', 'Me. I was so mad at him.'],
    ['hank', 'My aunt just hung a bell on her pantry. We all got very thin.'], ['gloop', 'So I need flour. Or a bell.'],
    ['hank', 'I wouldn\'t move anything, though. I turned a crate around once, and by morning it was straight again. I slept at my aunt\'s for a week.']],

  // ---- DE VAL: drie dingen halen, je mag er ook geen
  bol: [['gloop', 'Can I have some flour? It\'s for a trap.'], ['bol', 'A trap? For who? No, don\'t say. Just take some from the barrel.']], // dan bolboek
  bolroep: [['bol', 'Gloop? Could you watch the counter for a minute? Nothing on it. I mean, nothing special.']], // geen meel gehaald, je loopt langs. Dan bolboek
  bolboek: [['bol', 'I have to check the oven. It takes one minute. So don\'t read anything.']], // hij gaat met zijn rug naar je toe staan. Dan D.SCHRIFT, groot
  kringen: [['gloop', 'Rings in the dust on the shelf. Two rows of twenty.']],
  bolvraag: [['gloop', 'What was in the jars?'], ['bol', 'You read it? Oh no. Well, they had lids. That\'s all I can say.']], // hooguit één keer
  fenna: [['gloop', 'Can I borrow a bell? It\'s for a trap.'], ['fenna', 'There\'s one on the ferry. Catch my rope three times, and you can have the bell till tomorrow.']],
  fennamis: 'That\'s okay. The river caught it.', // ballon
  fennaklaar: [['fenna', 'That\'s three. Hang it low, by the way. People always look up.']],

  // ---- DE AVOND
  kist: [['gloop', 'An empty crate. I fit, if I don\'t breathe out.']],
  water: [['gloop', 'Just the water. And a rope.']],
  kat: [['gloop', 'That\'s a cat.']],
  fluister: ['Nine. Ten.', 'Eleven. There you are.', 'Twelve.'], // ballonnen zonder naam. Je ziet schoenen, een schort, een hand en een lampje
  lampweg: [['gloop', 'The lamp is leaving. Where is it going?']],

  // ---- VOLGEN. Ballonnen van Dot als ze je ziet, en als je ver achter bent
  volg: ['Is somebody there?', 'Just a puddle.', 'Just a bucket.', 'Just the wind. With eyes.'],
  volgtel: ['Forty-one. Forty-two.', 'Sixty. Good. Sixty.'], // ze telt haar stappen
  volgpaal: ['Six posts. Seven.', 'Eight. All there.'], // alleen van dichtbij, op de kade: ze telt de meerpalen, fluisterend
  volgkwijt: [['gloop', 'It saw me. Next time I\'ll be a puddle as soon as the lamp stops.']],
  // ---- HET RAAM
  raam: [['gloop', `It's ${DO}.`]],
  raamkoppen: [['gloop', 'Two cups.'], ['gloop', 'No. One.']], // na het terugzetten
  raamslot: [['gloop', 'She fixed his list. And then she just went home.']],

  // ---- WAT JE ERMEE DOET. Nu, morgen of nooit
  hankja: [['gloop', `There's no thief. You skip one when you count, and ${DO} fixes your list at night.`], ['hank', 'Every night?'], ['gloop', 'Last night, anyway.'], // hij is lang stil
    ['hank', 'She always did count faster.'], ['hank', 'Then I\'d better not learn how.']],
  hankhalf: [['gloop', 'There\'s no thief. Nobody took anything.'], ['hank', 'Then who\'s in my warehouse at night?'], ['gloop', 'Somebody who can count.'], ['hank', 'Huh. Do you think they drink tea?']],
  hankfout: ['One. Two. Five. Nine.', 'Was that nine? Let\'s say nine.'], // ballonnen, elke avond na hankja, heel hard, met de deur open
  dotweet: [['gloop', `Somebody's been counting ${HA}'s crates at night.`], ['dot', 'Oh? I hope they get it right.'], ['gloop', 'They do.'], ['dot', 'Well. Good. Did you want to buy something?']],
  // gewoon praatje in haar winkel, vóór het raam. Ze schuift onder het praten iets een klein stukje naar links
  dot: [['dot', `${BO} owes me for a broom, two buckets and a teapot. It's fine. Really.`], ['gloop', `Did you hear about ${HA}'s crates?`], ['dot', 'He\'ll find them. He always does.']],

  // ---- JOE
  joopgroet: 'Mm.',

  // ---- LAATSTE GEDACHTE VOOR HET SLAPEN
  slapen: [['gloop', `Do I tell ${HA}?`]],
  slapenniet: [['gloop', 'There\'s a little lamp, all the way over by the harbor.']], // niet gevolgd

  // ---- DE OCHTEND VAN DAG 6
  d6theepot: [['gloop', 'A teapot by my door. No note.']], // na dotweet
  d6dot: [['gloop', 'Is this teapot yours?'], ['dot', 'No. Somebody must have lost it. You should keep it, though.']],
  d6hank: [['hank', 'I still count eleven. But the list says twelve, so I\'ve decided to trust the list.']], // niets gezegd
  d6hankja: [['hank', 'I stayed up and counted out loud, really badly. She was here a whole hour.']], // na hankja
  d6hankhalf: [['gloop', 'There\'s a cup of tea on crate twelve.'], ['hank', 'That\'s for whoever comes by.']] // na hankhalf
};

// HET SCHRIFT VAN BUN, groot in beeld. Regel voor regel
D.SCHRIFT = ['The night before the party.', 'Gloves. Smelled like smoke.', 'Forty jars.', 'Carried them out in four trips.', 'Didn\'t count them.'];

// DE VAL. `zet`: als je het neerzet. `zie`: wat je er 's avonds aan ziet
D.VAL = {
  zet: {
    meel: { deur: 'Flour by the door. Anyone who comes in will leave footprints.', water: 'Flour by the water. Nice and smooth.', raam: 'Flour under the window. There\'s some cat hair here.' },
    bel: { deur: 'A string across the door, with a bell on it.', water: 'A string by the water, with a bell on it.', raam: 'A string under the window, with a bell on it.' },
    kist: 'One crate, turned backward. And a chalk line next to it.', kistkaal: 'One crate, turned backward.',
    geen: 'No trap. Just me, in a crate.' },
  zie: {
    meel: { deur: 'Footprints. Small, neat ones.', water: 'Nobody stepped in it. Except a cat.', raam: 'Paw prints.' },
    bel: { deur: 'The bell. Somebody\'s coming from the village.', water: 'The bell\'s quiet. So nobody came over the water.', raam: 'The bell\'s quiet. So nobody came through the window.' },
    kist: 'My crooked crate is straight again. And nothing\'s gone.' }
};

// AAN DE RAND VAN HET DORP, één keer. Zegt niet of het goed is, je ziet het zelf bij het raam
D.WIEISDAT = {
  vraag: 'Who is it?',
  knop: { dot: `${DO}.`, fenna: `${FE}.`, sjaan: `${SJ}.`, kaat: `${KA}.` },
  zeg: { dot: `${DO}? Those are small, neat steps. Maybe.`, fenna: `${FE}? She counts trips, not steps.`, sjaan: `${SJ}? She'd be humming.`, kaat: `${KA}? She's always counting, too. Maybe.` }
};

D.BOEK.vrij5 = {
  vraag: { pakhuis: 'Who walks through the warehouse at night?', vertel: `Do I tell ${HA}?`, potten: 'Who buys forty jars the night before a party?' },
  weet: {
    pakhuis: { hank: `${HA}'s list says twelve crates. He counts eleven.`, tel: 'I counted the crates myself. Twelve.', vloer: 'All the crates are a little bit to the left.', brief: `Somebody changed ${HA}'s list from eleven to twelve.`,
      meel: 'Footprints by the door. Small, neat ones.', bel: 'They came in by the door, on the village side.', kist: 'Somebody straightened my crooked crate. Nothing was gone.',
      opgelost: `${DO} was there last night, and fixed ${HA}'s list.` },
    potten: { boek: `Someone in gloves picked up forty jars from ${BO}, the night before the party.` } },
  hulp: { bol: `${BO} has flour for a trap. At the bakery.`, fenna: `${FE} has a bell for a trap. At the ferry.` }
};

Object.assign(D.RAAR, {
  kisten: { dag: 5, dicht: 'pakhuis.opgelost', a: `${HA}: "Eleven?"`, b: 'I counted them myself. Twelve.', vraag: 'How can we both be right?',
    na: {
      dot: [['gloop', `${HA} counts eleven crates. I counted twelve.`], ['dot', 'Then I\'d go with yours.']] } }, // bij Hank zelf: hanktwaalf
  potten: { dag: 5, a: `${BO}'s book: "Forty jars." The night before the party.`, b: 'I was at the party until I left. I didn\'t see a single jar.', vraag: 'Who buys forty jars the night before a party?',
    na: {
      bol: [['gloop', 'I didn\'t see any jars at the party.'], ['bol', 'No. Me neither.']] } }
});

D.OPVANG5 = [
  { id: 'varen', wie: ['fenna', 'joop'], g: [['fenna', 'You could come along sometime.'], ['joop', 'Fish are biting.'], ['fenna', 'You haven\'t caught one all day.'], ['joop', 'Any minute now.']] },
  { id: 'huur', wie: ['lou', 'sjaan'], g: [['lou', 'I\'d like to pay my rent.'], ['sjaan', 'Weren\'t you leaving tomorrow, hon?'], ['lou', 'Yes.'], ['sjaan', 'Then why not pay me tomorrow?']] }
];
Object.assign(D.PRAAT, {
  joop: ['Tide\'s turning.', 'Could be worse.', 'Quiet. Fish.'],
  fenna: ['Over, back, over, back. I sleep the same way.', `${HA} waves at me every day. From very far away.`, 'It\'s two minutes across. Five, if you talk to me.']
});
}
}
