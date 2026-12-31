// DE KAARS: HET RAADSEL VAN DAG 1 (deel H van DAG-1-VRIJ.md). 26 december. Laden NA engels/dag-1-vrij-en.js.
// Gloop zoekt iemand die hem heeft zien slapen. Dat iemand hem weg wilde hebben, zegt of denkt niemand.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ } = D.NAMEN_EN;
D.KAARS1_EN = {
  boek: 'Who lit the candle in the cave? Maybe they saw me.',
  briefje: 'A tall candle in the cave. It was burning when I got there.', // als de speler de stomp opschrijft

  // Wakker in de grot. Geen woord over de streep, en niet over waar het vet ophoudt: dat is dag 7
  stomp: [['gloop', 'The candle burned out. When I got here, it was burning, and still tall.'], ['gloop', 'Somebody lit it. Maybe they saw me.']],

  // Een keer, aan iedereen. Na zijn tweede zin blijft het echt stil: drie tellen, niemand beweegt, Kate kijkt even naar Mina
  plein: [['gloop', 'There was a candle in the cave last night. Who lit it?'], ['gloop', 'If you were there, you saw me sleeping.'],
    ['prul', 'Nobody was at the cave. Everybody was here. And so were you.']],

  vraag: 'Where were you when the lamps were lit?', // wat Gloop zegt. Te lang voor een smalle knop? Dan vraagkort
  vraagkort: 'Ask about when the lamps were lit',
  waar: {
    kaat: [['kaat', `I was in the square, with ${MI} by the hand.`], ['kaat', 'Where else would I be?']],
    truus: [['truus', 'At the party.'], ['gloop', 'Was everybody there?'], ['truus', `${KA} got there last, with her padlock still in her hand.`]], // vervangt vrij.truuskip en truuskipweet
    sjaan: [['sjaan', 'Where I always am, hon. I never left my barrel.'], ['sjaan', 'Do you know what happens to cider when nobody\'s watching it?']],
    prul: [['prul', 'We lit every one of those lamps ourselves. It took eleven matches.'], ['gloop', 'Was everybody there?'], ['prul', 'Almost everybody. We do not name names.']], // hij zag dat Tilda er niet was. Komt terug op dag 2
    bol: [['bol', 'Getting the cake. It takes two hands.'], ['bol', 'So I couldn\'t have been holding a candle. If that\'s what you\'re asking.']],
    mina: [['mina', 'I was with Mom.'], ['gloop', 'When the lamps were lit?'], ['mina', 'I ran ahead. Mom came later.']], // een echte aanwijzing: past tegen Kates "with Mina by the hand"
    otis: [['otis', 'I went to get some cider. There was nobody at the barrel when the lamps were lit.'], ['gloop', 'Are you sure?'], ['otis', 'Yes. Or I was asleep. At my age, it feels the same.']]
  },
  // De vierde is Bun. Nergens laten blijken. Sal maakt haar kaarsen zelf, dat moet zo blijven voor dag 7 en dag 24
  dot: { knop: 'Who buys tall candles?', regels: [['dot', `${PR} buys the long ones, and so does ${KA}. ${SJ} makes her own.`], ['dot', 'And one person still hasn\'t paid me. I\'m not saying who.']] },

  // BETRAPT. Eerst roept Gloop "That's not true!" en komt het briefje in beeld (D.VRIJ1_EN.gloop.roep). Daarna:
  na: {
    // Kate zei dat ze er was. zeg = Gloops zin, hangt af van het briefje
    kaat_laat: { zeg: { truus: ['gloop', `${TR} says you got there last.`], sjaan: ['gloop', `${SJ} says you came running in late.`], mina: ['gloop', `${MI} says she ran ahead of you.`] },
      regels: [['kaat', 'Fine. I was late. I had things to do.'], ['gloop', 'What things?'], ['kaat', 'Things, Gloop. They\'re none of your business.'], ['kaat', `And I wasn't the last one. ${TR} came in right behind me.`]] }, // zo weet je ook wie je nu kunt vragen
    getuige: { truus: [['truus', 'I know what I saw.']], sjaan: [['sjaan', 'She can say what she likes, hon. I swept up the straw.']], mina: [['mina', 'I did run ahead. I\'m faster than Mom.']] },
    kaat_al: [['kaat', 'I was late. I already told you that, Gloop.']], sjaan_al: [['sjaan', 'I was getting the second barrel, hon. I already told you.']], // als ze het al toegaf
    // DE BELANGRIJKSTE VAN DE DAG. Ze stopt met hameren bij de puntjes, en begint weer na de laatste zin. Meer krijg je vandaag niet
    truus_laatst: [['gloop', `${KA} says you came in right behind her.`], ['truus', '...'], ['truus', 'So I was outside.'], ['gloop', 'Doing what?'], ['truus', 'Standing.'],
      ['gloop', 'Why didn\'t you say so?'], ['truus', 'I\'m saying it now.']],
    truus_nogeens: ['truus', 'I told you. Outside. Standing.'],
    kaat_truus: [['kaat', 'I was late. But she came in after me. Ask her.']],
    // Sal. Klinkt als een smoes. Laat haar niets verdachts doen
    sjaan_vat: [['gloop', 'Otis says there was nobody at the barrel.'], ['sjaan', 'I was rolling out the second barrel, hon. From the cellar.'], ['gloop', 'You said you never left yours.'], ['sjaan', 'I was with a barrel. Is that so different?']], // het is waar. Onthoud dat ze betrapt is: dag 11 heeft dan een andere zin
    otis_vat: [['gloop', `${SJ} says she never left.`], ['otis', 'Then I missed her. And she\'s hard to miss.']]
  },

  // In het slot van de kippen, na Kates drie keuzes en voor "I was wrong about the chickens". Ook als Mina net weer buiten is
  slot: [['kaat', 'So that\'s why I was late.'], ['kaat', `But I wasn't the last one. ${TR} came in right behind me.`]],
  // Kate over de kaars. Vervangt in vrij.kaatklaar wat er na Gloops vraag komt, tot en met "Don't bring it up". Ze schrikt
  kaat_kaars: [['kaat', `In the cave? ...${MI} plays there sometimes, with candles. She's not supposed to.`], ['gloop', 'At night, too?'], ['kaat', 'I hope not. Don\'t ask her about it. I\'ll do that myself.']],

  // "TELL ME AGAIN ABOUT THAT NIGHT." Komt achter D.VRIJ1_EN.opnieuw. Alleen wat diegene al zei
  // kaat.was botst met kaat.laat en truus.laatst. truus.laatst botst met truus.laat. sjaan.vat botst met otis.vat
  opnieuw: {
    kaat: [[`I was in the square, with ${MI} by the hand.`, 'kaat.was'], ['I was late. I had things to do.', null], [`${TR} came in right behind me.`, 'truus.laat']], // de tweede in plaats van de eerste zodra ze betrapt is. De derde pas na slot
    truus: [[`${KA} got there last, with her padlock still in her hand.`, 'truus.laatst'], ['I was outside.', null]], // de eerste staat ook in VRIJ1_EN: een keer laten horen, telt voor allebei. De tweede pas na truus_laatst
    sjaan: [['I never left my barrel.', 'sjaan.vat'], ['I was rolling out the second barrel.', null], [`${KA} came running in late, with straw on her dress.`, 'kaat.laat']], // de tweede in plaats van de eerste zodra ze betrapt is. De derde staat ook in VRIJ1_EN, zelfde regel
    prul: [['We lit every one of those lamps ourselves.', null]],
    bol: [['I was getting the cake.', null]],
    mina: [['I ran ahead. Mom came later.', 'kaat.laat']],
    otis: [['There was nobody at the barrel when the lamps were lit.', 'otis.vat']],
    dot: [[`${PR} and ${KA} buy the long candles. ${SJ} makes her own.`, null]]
  },
  opnieuwbegin: { otis: 'Slowly, then.', dot: 'Sorry. It was about candles, mostly.' },

  // HET BANKJE, in Gloops handschrift
  bank: { vraag: 'Who lit that candle? I\'ll keep it to myself for now.' /* zo is het geen beschuldiging: niemand hoort het */, ander: 'Somebody else', weetniet: 'I don\'t know yet', bewijs: 'Why do I think so?', geenbewijs: 'Just a feeling', over: 'Skip' },
  licht: 'That\'s my cave.', lichtweg: 'There was somebody here just now.', // de tweede alleen als hij erheen loopt

  dag2: {
    kaat: [['kaat', 'That light by the cave last night? That was me.'], ['gloop', 'What were you doing there?'], ['kaat', `I wanted to know if that candle was one of ${MI}'s.`], ['gloop', 'Was it?'], ['kaat', 'I couldn\'t tell. There wasn\'t much left of it.']],
    kaat3: ['kaat', 'Did you see a light by the cave, two nights ago? That was me.'], // op dag 3: "last night" klopt dan niet meer, en niet iedereen zag het licht
    kaatlaat: [['kaat', `And before you hear it from somebody else: I was late to the party. But ${TR} came in right behind me.`]], // alleen als de kippen op dag 1 niet opgelost zijn, meteen hierna
    prul: 'We have not told anyone that you were late. For the party.', // na zijn "Good evening, Tilda" en het antwoord daarop
    denk: 'Late?' // ballon van Gloop, als Piffle weg is
  }
};
}
