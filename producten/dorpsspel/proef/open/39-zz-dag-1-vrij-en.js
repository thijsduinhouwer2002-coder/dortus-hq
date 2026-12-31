// DAG 1 HELEMAAL VRIJ: de nieuwe zinnen bij DAG-1-VRIJ.md, deel F. 26 december. Laden NA engels/dag-1-vrijer-en.js.
// Een regel is [wie, zin] of [wie, zin, keuzes], net als in D.GESPREK. Lijsten met losse zinnen: om de beurt.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, kip: KI, hank: HA } = D.NAMEN_EN;
D.VRIJ1_EN = {
  // ---- F1. "THAT'S NOT TRUE!", MAAR HET BRIEFJE SPREEKT DE ZIN NIET TEGEN. Kan bij elke zin, ook bij een grapje. Eerste misser de eerste, tweede misser de tweede, en daarna genoeg
  klopt: {
    kaat: ['That\'s true too, Gloop. What are you getting at?', 'Both of those are true. Is this a test?'],
    bol: ['But it is true. I think. Isn\'t it?', 'You scared me. And they\'re both true.'],
    mina: ['Yes it is. And so is that one.', 'You can\'t just yell that. You have to be right.'],
    prul: ['It is true. And so is that.', 'We have been shouted at before, Gloop. By people with a point.'],
    sjaan: ['Both of those are true, hon. Were you hoping for a fight?', 'Do you shout that at everybody, hon?'],
    truus: ['It is.', 'Both true. Next.'],
    ander: ['But it is true.', 'Both of those are true.'] // iedereen die hierboven niet staat
  },
  // F2. DAARNA, TOT HET AVOND WORDT. Kate en Piffle zeggen erbij dat je met iets goeds terug mag komen, want bij hen kan dat altijd
  genoeg: {
    kaat: 'I\'m done talking about that night. Come back when you\'ve got something better.',
    bol: 'Can we not talk about that night anymore? I\'d like to sleep tonight.',
    mina: 'I\'m bored of that night now. Ask me later.',
    prul: 'We are done with that night for today. Unless it is important.',
    sjaan: 'Can we talk about something else, hon? Anything? Soup?',
    truus: 'Enough about that night. I have hooks to make.'
  },
  // HET GOEDE BRIEFJE, MAAR BIJ EEN ANDERE ZIN VAN DEZELFDE PERSOON. Telt niet als misser: de speler zit er vlakbij
  // Kate, als je bij haar kippen Sals zin over de eieren laat zien
  fouteieren: 'Somebody has to get the eggs, Gloop. That doesn\'t tell you when the henhouse was opened.',
  netniet: {
    kaat: 'Maybe. But that\'s not what I just said.', bol: 'I didn\'t say it wasn\'t. I was talking about something else.', mina: 'I wasn\'t talking about that.',
    prul: 'Perhaps. But we were talking about something else.', sjaan: 'Could be, hon. But that\'s not what I just said.'
  },

  // ---- "TELL ME AGAIN ABOUT THAT NIGHT." begin, en dan alleen de regels die diegene al eens zei (bron = D.BLAD1_EN). De zin is duidelijk genoeg om zelf het briefje te zijn
  // id = wat hij waard is. kip.kaat past bij kip.feest, voor.prul past bij voor.sjaan, wie = bewijs tegen Kate
  // De zinnen over de lampen en de kaars staan in dag-1-kaars-en.js (D.KAARS1_EN.opnieuw) en komen hierachter
  opnieuw: {
    kaat: { begin: 'Again? Fine.', regels: [
      ['My henhouse was closed until the square got wrecked.', 'kip.kaat']] }, // weg zodra het slot van de kippen geweest is
    bol: { begin: 'Do I have to? ...All right.', regels: [['There was a chicken under the cake table.', 'kip.feest']] },
    mina: { begin: 'Okay. But listen this time.', regels: [[`Our chicken ${KI} was on my lap during the dancing.`, 'kip.feest']] },
    prul: { begin: 'Gladly. We tell it better every time.', regels: [['We were in front, of course. Nobody was in front of us.', 'voor.prul'], ['A chicken walked across the stage during our speech.', 'kip.feest']] },
    sjaan: { begin: 'Sure, hon. It\'s still the same story.', regels: [[`${PR}? He was behind me, hanging on to my apron.`, 'voor.sjaan'], [`${KA} came running in late, with straw on her dress.`, 'wie']] },
    truus: { begin: 'Once more.', regels: [
      [`${KA} got there last, with her padlock still in her hand.`, 'wie'],
      ['The lamps went out. Then lightning. I saw a huge back.', null]] },
  },

  // ---- DE VRAAG VAN VANDAAG, een keer hardop als de dag vrij wordt
  vandaag: { w1vrij: 'They all think I did it. So who was really in the square?', v2vrij: 'Somebody brought my blanket back last night. Who does that, and then just leaves?', v3vrij: 'Somebody took my hinge, and left cheese for it. Who trades like that?', netop: 'I just got up.' },

  // ---- WAT GLOOP DENKT OF ROEPT
  gloop: {
    schrijf: 'I won\'t remember all this. I should write it down.', // een keer, bij de eerste zin over de feestnacht
    klopt: 'Wait. I wrote down something else. Press R.', // een keer in het hele spel
    roep: ['gloop', 'That\'s not true!'], // altijd eerst, dan het briefje in beeld, dan het antwoord
    bewijs: 'I\'d need something to show her.', // geen briefje dat tegen Kate past
    leeg: 'I didn\'t write anything down.', // roepen met een leeg dagboek. Telt niet als misser
    halfuur: 'Somebody isn\'t telling it right. I could just say so.' // een keer, na een half uur zonder te roepen
  },

  // ---- F3. KATE BETRAPT. gloop.roep, dan de zin van de getuige (D.ONTKNOPING.kippen.aanwijzing[wie].zeg), dan stil, dan aanwijzing[wie].goed, dan na, dan wie.vraag
  goedpaar: {
    stil: ['kaat', 'It was closed. I always close it.'], // hierna houdt ze op met tellen. Even niets, en dan pas aanwijzing[wie].goed
    na: [['kaat', 'Then it was already open. It had nothing to do with the square.']]
  },

  // ---- C. WIE DEED HET? In het gesprek, meteen na goedpaar.na. De speler kiest een gezicht
  wie: {
    vraag: ['kaat', 'But somebody left that henhouse open. So who was it?'],
    weer: ['kaat', 'So? Who left my henhouse open?'], // als je later terugkomt
    weetniet: ['I don\'t know yet.', 1, 'Then come back when you do. I\'d like to know, too.', 'kip1.weetniet'],
    zeg: { ander: naam => `I think it was ${naam}.`, kaat: 'I think it was you.', gloop: 'I think it was me.' },
    bewijs: ['kaat', 'And how do you know that?'], // nu kiest de speler een briefje. Bij Kate: daarna aanwijzing[..].zeg en .goed, dan het slot
    // Bij Mina, Gloop en de anderen vraagt ze dit NIET. Daar komt meteen mina.beschuldig of fout[wie].kaat
    niets: ['kaat', 'Then don\'t say it, Gloop.'] // Kate gekozen, maar geen bewijs gekozen (weggeklikt)
  },

  // ---- F4. MINA AANWIJZEN. Kate is hier echt boos. Geen grap, geen muziekje, niemand anders zegt iets
  mina: {
    // na "I think it was Mina." Zonder bewijs te vragen. Mina staat bij het hek en heeft het gehoord
    beschuldig: [
      ['kaat', 'What did you say?'], ['gloop', `I think ${MI} left it open.`],
      ['kaat', 'She\'s nine.'],
      ['kaat', 'She wasn\'t even scared of you. And you blame her.'],
      ['kaat', `${MI}. Inside.`], ['mina', 'But I didn\'t...'], ['kaat', 'Now.'], // Mina loopt naar binnen, en kijkt een keer om. Het hek gaat dicht
      ['kaat', 'I knew I should keep her away from you. And I let you stand here.', [
        ['I\'m sorry.', 1, 'Don\'t say it to me.', 'mina1.sorry'],
        ['I was only asking.', 1, 'No. You weren\'t asking.', 'mina1.vraag'],
        ['Then who was it?', 1, `I don't know. But you leave ${MI} out of it.`, 'mina1.wie']]]],
    // Kate daarna, zolang Mina binnen is. kop staat boven haar keuzes. Een ander gezicht kiezen kan altijd nog
    kop: ['Think before you say it this time.', 'What.'],
    nogeens: ['kaat', 'You said that already. Go away, Gloop.'], // als je Mina nog een keer aanwijst. Verder niets
    klusdicht: ['kaat', `Not today. ${MI} stays inside.`], // als je naar Mina of haar klus vraagt
    // Mina achter het raam. langs = ballon, een keer. praat = de eerste keer dat je haar aanklikt. Daarna weer, om de beurt
    langs: 'I heard what you said.',
    praat: [['mina', 'I\'m not allowed to talk to you. This time I don\'t want to, either.', [
      ['I\'m sorry.', 1, 'You said it really loud.', 'mina1.raam'],
      ['Was it you?', 1, 'Now you\'re asking? You\'re supposed to do that first.', 'mina1.eerst'],
      ['...', 1, 'Yeah. That\'s what I thought.', 'mina1.stil']]]],
    weer: ['I\'m still inside.', 'I can see you, you know.', 'Go bother somebody else.'],
    // GOEDMAKEN. Vervangt de eerste twee regels van D.ONTKNOPING.kippen.slot zolang Mina binnen is. Kates keuzes en haar laatste zin ("I was wrong about the chickens...") blijven
    goed: [
      ['kaat', 'Yes. I left the henhouse open myself, and they walked right out.'],
      ['kaat', `And ${MI} is sitting inside.`], // stil. Ze doet het hek open, en loopt naar de deur
      ['kaat', `${MI}? Come outside, please.`], ['mina', 'Am I in trouble?'],
      ['kaat', 'No. I left the henhouse open, not you. I didn\'t even ask you. I\'m sorry.'],
      ['mina', 'I tried to say it.'], ['kaat', 'I know. I heard you.'],
      ['gloop', `I'm sorry too, ${MI}. I said it, and I didn't know.`],
      ['mina', 'Everybody says you did it, and nobody asked you. Then you did that to me.'], ['gloop', 'Yes.'],
      ['mina', 'I\'m still mad. It\'ll probably be over tomorrow.'], // ze gaat weer op haar plek zitten. Niet zwaaien, niet lachen
      ['kaat', 'And I blamed you, because that was easier.', 'KEUZES']], // KEUZES = de drie keuzes die nu al bij deze zin in slot staan
    // De rest van dag 1, als het goedgemaakt is. Vervangt Mina's VRAAGKOP1
    na: ['I\'m still a little mad. What do you want?', 'You can ask me something. Ask it nicely.'],
    // De vergadering, alleen als Mina dan nog binnen zit. Komt voor "I have a child"; dan vervalt "He did ask me if Mina was okay"
    kring: [['kaat', `Today he stood at my gate and blamed ${MI}. She's nine.`], ['gloop', 'I shouldn\'t have said that.'], ['kaat', 'No. You shouldn\'t have.']]
  },

  // ---- F5. HET VERKEERDE GEZICHT. kaat = haar antwoord. avond = wat diegene er 's avonds een keer over zegt
  fout: {
    truus: { kaat: `${TR} made the padlock for that henhouse. Why would she leave it open?`, avond: 'I hear I opened a henhouse. I make locks, Gloop.' },
    bol: { kaat: `Why would ${BO} go near my chickens? He's afraid of geese.`, avond: 'You thought it was me? With all those beaks?' },
    prul: { kaat: `${PR}? He would have made a speech about it first.`, avond: 'We hear we opened a henhouse. We never open anything without a ribbon.' },
    sjaan: { kaat: `${SJ} was pouring cider the whole party. Everybody saw her.`, avond: 'So I let the chickens out? Who was pouring the cider, hon? The barrel?' },
    gloop: { kaat: 'I\'d love that. But you don\'t even know what time it was.', avond: null },
    ander: ['No. Now you\'re just pointing at people.', 'Why would they do that? Try again.'] // iedereen die hierboven niet staat
  },

  // ---- F6. DE KETTING BIJ DE HAVEN
  haven: {
    optillen: 'Hey. Put that down.', // ballon van Hank, als Gloop de ketting probeert zonder met hem te praten
    eerste: [
      ['hank', 'Stop there, Gloop. That chain is for you. Everybody else can just lift it.'], ['gloop', 'Why?'],
      ['hank', 'I have forty crates down there. Or fifty. I can\'t count them and watch you too.'],
      ['hank', 'If somebody vouched for you, that would be different.', [
        ['What does that mean?', 1, 'They say you\'re all right. And if you break something, I get to yell at them.', 'hank1.wat'],
        ['Who should I ask?', 1, 'Somebody you helped. Not a kid. And not me, I\'m the one with the chain.', 'hank1.wie'],
        ['I won\'t break anything.', 1, 'That\'s what I said about the teapots.', 'hank1.heel']]]],
    nog: ['Did anybody vouch for you yet? No? Then it stays up.', 'Still up, Gloop.', 'Thirty-one, thirty-two... Oh, great. Now I have to start over.'],
    // De keuze bij de anderen, pas nadat Hank het uitlegde. Alleen bij wie je op dag 1 echt hielp
    vraag: 'Would you put in a word for me?',
    instaan: {
      kaat: [['gloop', `With ${HA}. At the harbor.`], ['kaat', 'You brought back all three. So I\'ll tell him three good things about you.'], ['kaat', 'I\'ve got two already.']],
      truus: [['gloop', `With ${HA}. At the harbor.`], ['truus', 'Fine.'], ['gloop', 'What will you say?'], ['truus', 'That you\'re fine.']],
      bol: [['gloop', `With ${HA}. At the harbor.`], ['bol', 'Me? Out loud? ...All right. You did put my cake table back up.'], ['bol', 'If he asks whether I\'m scared of you, what should I say?'], ['gloop', 'What do you want to say?'], ['bol', '"Less."']],
      sjaan: [['gloop', `With ${HA}. At the harbor.`], ['sjaan', 'Is he being difficult again? Sure, hon. I\'ll shout it, or he\'ll hear something else.']]
    },
    // op dag 2 tot en met 4: na een klus van die dagen
    instaanlater: {
      kaat: [['gloop', `With ${HA}. At the harbor.`], ['kaat', 'You watered my cabbages without eating one. I\'ll tell him that.']],
      truus: [['gloop', `With ${HA}. At the harbor.`], ['truus', 'You held my sign. So, yes.']],
      bol: [['gloop', `With ${HA}. At the harbor.`], ['bol', 'You helped me in the bakery, and nothing burned. I\'ll tell him. He\'ll hear something else, but I\'ll tell him.']],
      dot: [['gloop', `With ${HA}. At the harbor.`], ['dot', 'For my scale? Of course. Sorry. I\'ll go and tell him.']]
    },
    kaatnee: ['kaat', `Ask me that when ${MI} is outside again.`], // als Mina door jou binnen zit
    prul: [['prul', 'We will take that under consideration.'], ['gloop', 'Is that a yes?'], ['prul', 'It is a consideration.']],
    prulweer: 'It is still under consideration.',
    mina: ['mina', 'I already told him you\'re all right. He says I\'m nine.'],
    // Terug bij de ketting. Eerst de naam, dan dicht (altijd)
    open: {
      kaat: ['hank', `${KA} says three nice things about you. She had to think about the third one.`],
      dot: ['hank', 'Dot says you didn\'t break anything. She checked. Twice.'],
      truus: ['hank', `${TR} says you're fine. That's a lot, coming from her.`],
      bol: ['hank', `${BO} says you're not scary. He said it from behind a door, but he said it.`],
      sjaan: ['hank', `${SJ} says you fixed a stool. Or a mule. I don't think she has a mule.`]
    },
    // dag 5 en later, als niemand voor je instond: hij haalt hem zelf weg en zegt waarom
    later: [['hank', 'You again. Did anybody vouch for you?'], ['gloop', 'No.'], ['hank', 'Well, nothing down there broke while I was watching you. And my arm\'s tired.']],
    laternieuw: [['hank', 'Stop there, Gloop. That chain is for you. Everybody else can just lift it.'], ['gloop', 'Why?'], ['hank', 'In case you broke something. But I\'ve been watching you, and all you do is help people.']],
    laterkort: 'Wait. I\'ll take the chain down.',
    zakt: [['hank', 'All right. The chain\'s down.'], ['hank', 'If you touch a crate, tell me which one. I\'m on twelve.']]
  },

  // ---- F7. DE WEG WIJZEN. Gloop: weg.vraag + naam. Antwoord: begin[wie] + ' ' + plek[waar], in een ballon. Mensen staan op de plek waar ze NU zijn
  // De plekzinnen passen in ieders mond: geen "I", geen samentrekking, geen "hon". Noord is boven op de kaart
  weg: {
    vraag: 'Where can I find...?', mis: 'Never mind.',
    begin: {
      truus: 'There.', bol: 'Oh. That way, I think.', kaat: 'Listen, I\'ll say it once.', mina: 'Easy.', prul: 'We know this village well.', sjaan: 'Lost, hon?',
      teun: 'That way... I think...', riek: 'Of course, dear.', dot: 'Sorry, it\'s that way.', ivo: 'I know that. I mean, I think.', otis: 'Slowly, now.', lou: 'I know every road out of here.',
      nell: 'Mind the daisies.', cora: 'Bet you\'d find it yourself.', hank: 'Find what? Oh.', vera: 'Dry all the way there.', joop: 'That way.', fenna: 'On land? Let me think.', wim: 'Since when are you lost?', ada: 'Well, first you...'
    },
    plek: {
      plein: 'Right in the middle of the village.',
      raadhuis: 'Straight north of the square.',
      bakkerij: 'Northwest of the square. Follow the smell of bread.',
      smederij: 'Northeast of the square. Follow the hammering.',
      herberg: 'South of the square. Look for the barrel.',
      kaat: 'West of the square, all the way to the cabbages.',
      winkel: 'Southwest, right by the square. Look for the brooms.',
      otis: 'East, right by the square. Look for the checkerboard.',
      nell: 'North of the bakery, by the graveyard.',
      cora: 'Southeast, just past the pond. Listen for the goats.',
      vijver: 'Southeast of the square. Stop when it gets wet.',
      dicht: 'East of the square. It is always closed.',
      grot: 'Northeast, far past the forge. Bring a light.',
      hol: 'South, past the inn. But that is your own house.',
      akkers: 'Take the road out in the southwest corner.',
      haven: 'Take the road out in the southeast corner.',
      heuvel: 'North, past the town hall. Then keep climbing.',
      jaagpad: 'Behind the inn, through the gap in the fence.',
      hier: 'Right here. Turn around.' // als het vlakbij is
    }
  },

  // ---- F8. KNOPPEN EN HET BOEKJE
  knop: { pin: 'Pin', unpin: 'Unpin', doe: 'I\'ll do it.', later: 'Maybe later.', schrijf: 'write this down', nietwaar: 'that\'s not true!', verder: 'next', opnieuw: 'Tell me again about that night.', weetniet: 'I don\'t know yet.', vast: 'I\'m stuck', woord: 'Would you put in a word for me?' },
  later: { truus: 'Fine.', bol: 'That\'s okay. I\'ll just stay awake a little longer.', kaat: 'Then I\'ll keep looking myself.', mina: 'Everybody always says "later."', prul: 'We understand. We say that a lot.', sjaan: 'No rush, hon. I\'m not going anywhere.' }, // na "Maybe later."
  boek: { dag: 'Day 1', eigen: 'My notes', leegregel: 'Write whatever you like.', groot: 'Who was in the square?', kaarsvraag: 'Who lit the candle in the cave? Maybe they saw me.', mandje: `${KA}'s basket, in the henhouse. Full of eggs.`, kaars: 'A tall candle in the cave. It was burning when I got there.', kip: `One of ${KA}'s chickens, just walking around.` }
};

// ---- DRIE GESPROKEN ZINNEN IETS ANDERS, zodat het stuk op het briefje op zichzelf te begrijpen is (je ziet: dit was op het feest)
D.GESPREK.vrij.mina[2][1] = `No, our chicken ${KI} was on my lap during the dancing. She wanted my cake.`;
D.GESPREK.vrij.prul[1][1] = 'Badly. You missed it, you were over by the cider. A chicken walked across the stage during our speech.';
D.GESPREK.vrij.prulweet[1][1] = 'Yes. A chicken walked across the stage during our speech. After that, people danced for another hour.';
D.GESPREK.vrij.bolkipweet[1][1] = 'Yes. There was a chicken under the cake table. The square was still in one piece then. So was my cake.';

D.WAAR1.sjaan[3][1] = `${PR}? He was behind me, hanging on to my apron.`; // aan de zin alleen hoor je nu over wie het gaat

// ---- A. DE BRIEFJES. De speler kiest zelf wat hij opschrijft. Staat de zin hieronder, dan komt deze kortere versie op het briefje, anders de zin zelf. Letterlijk wat diegene zegt, hooguit 62 tekens. bron = welk gesprek. Een briefje komt er pas als die zin gezegd is
// Tussen haken mag het boekje zelf invullen over wie het gaat. zin: 1 = nodig voor een raadsel, 0 = mag er gewoon bij. plaat = waar het plaatje over gaat
D.BLAD1_EN = {
  kaat: [
    { t: 'My henhouse was closed until the square got wrecked.', bron: 'kring, kaatvoor', plaat: 'kippenhok', zin: 1 },
    { t: 'Then it was already open. It had nothing to do with the square.', bron: 'goedpaar.na', plaat: 'open deur', zin: 1 },
    { t: `I was in the square, with ${MI} by the hand.`, bron: 'KAARS1.waar.kaat', plaat: 'Mina', zin: 1 },
    { t: `He (${BO}) was shaking so hard that I could feel it.`, bron: 'WAAR1', plaat: 'Bun', zin: 0 },
    { t: 'I was late. I had things to do.', bron: 'KAARS1.na.kaat_laat', plaat: 'Kate', zin: 0 },
    { t: `${TR} came in right behind me.`, bron: 'KAARS1.slot', plaat: 'Tilda', zin: 1 },
    { t: 'It\'s easier to look after twelve chickens than one daughter.', bron: 'kaatklaar', plaat: 'kip', zin: 0 }],
  bol: [
    { t: 'There was a chicken under the cake table.', bron: 'bolkip, bolkipweet', plaat: 'taart', zin: 1 },
    { t: `I was holding on to ${KA}'s sleeve.`, bron: 'WAAR1', plaat: 'mouw', zin: 0 },
    { t: 'Getting the cake. It takes two hands.', bron: 'KAARS1.waar.bol', plaat: 'taart', zin: 0 },
    { t: 'I haven\'t slept since the party. I put salt in the cookies.', bron: 'PRAAT', plaat: 'koek', zin: 0 }],
  mina: [
    { t: `No, our chicken ${KI} was on my lap during the dancing.`, bron: 'mina', plaat: 'kip', zin: 1 },
    { t: `She (${KI}) sat on my lap while everyone was still dancing.`, bron: 'minaweet', plaat: 'kip', zin: 1 },
    { t: 'I ran ahead. Mom came later.', bron: 'KAARS1.waar.mina', plaat: 'Mina', zin: 1 },
    { t: 'Our dog buried four bones.', bron: 'PRAAT', plaat: 'bot', zin: 0 }],
  prul: [
    { t: 'We lit every one of those lamps ourselves.', bron: 'KAARS1.waar.prul', plaat: 'lamp', zin: 0 },
    { t: 'A chicken walked across the stage during our speech.', bron: 'prul, prulweet', plaat: 'kip', zin: 1 },
    { t: 'We were in front, of course. Nobody was in front of us.', bron: 'WAAR1', plaat: 'hoge hoed', zin: 1 },
    { t: `She (${SJ}) has a very broad back.`, bron: 'WAAR1', plaat: 'Sal', zin: 0 },
    { t: 'A man wants money for a dent in his cart.', bron: 'PRAAT', plaat: 'kar', zin: 0 }],
  sjaan: [
    { t: `${PR}? He was behind me, hanging on to my apron.`, bron: 'WAAR1', plaat: 'schort', zin: 1 },
    { t: `She (${KA}) came running in with straw on her dress.`, bron: 'sjaan', plaat: 'stro', zin: 1 },
    { t: `She (${KA}) still had straw from the henhouse on her dress.`, bron: 'sjaanweet', plaat: 'stro', zin: 1 },
    { t: 'I never left my barrel.', bron: 'KAARS1.waar.sjaan', plaat: 'ton', zin: 1 },
    { t: 'Someone has to pay for all this.', bron: 'WAAR1', plaat: 'stoel', zin: 0 },
    { t: `Did you know ${BO} hasn't paid his tab since summer?`, bron: 'PRAAT', plaat: 'munt', zin: 0 }],
  truus: [
    { t: `${KA} got there last, with her padlock still in her hand.`, bron: 'KAARS1.waar.truus', plaat: 'hangslot', zin: 1 },
    { t: `She (${KA}) still had the padlock from her henhouse in her hand.`, bron: 'truuskip', plaat: 'hangslot', zin: 1 }, // telt hetzelfde als de zin hierboven
    { t: 'At the edge of the square.', bron: 'WAAR1', plaat: 'plein', zin: 0 },
    { t: 'So I was outside.', bron: 'KAARS1.na.truus_laatst', plaat: 'Tilda', zin: 0 },
    { t: 'I saw a huge back.', bron: 'truusklaar', plaat: 'rug', zin: 0 },
    { t: `${PR} wants a statue. I told him I'm out of iron.`, bron: 'PRAAT', plaat: 'aambeeld', zin: 0 }],
  otis: [{ t: 'There was nobody at the barrel when the lamps were lit.', bron: 'KAARS1.waar.otis', plaat: 'ton', zin: 1 }],
  dot: [
    { t: `${PR} buys the long ones, and so does ${KA}. ${SJ} makes her own.`, bron: 'KAARS1.dot', plaat: 'kaars', zin: 1 },
    { t: 'And one person still hasn\'t paid me. I\'m not saying who.', bron: 'KAARS1.dot', plaat: 'munt', zin: 0 }]
};
}
