// Zinnen die met de dag meelopen. Uit de speeltest (testpunten.md, A tot en met E). Laden na 35, 36 en 37.
// Alles hier klopt bij elke afloop van nacht 1 en 2: wie buitengezet werd, hoort niets wat niet gebeurd is.

// A. Het plein is leeg na de brief op het prikbord. Ieder een eigen zin, één keer.
D.LEEGWIE = {
  truus: 'Kramen dicht. Dan zie je pas hoe scheef het plein is.',
  bol: 'Het is zo stil. Ik heb al twee keer hallo gezegd tegen niemand.',
  kaat: 'Bijna alles dicht. Aan wie moet ik dan mijn kolen kwijt?',
  mina: 'Nu kan ik wel overal rennen. Alleen doet er niemand mee.',
  prul: 'Er is weer volop plaats op het plein. Zo kun je het ook zien.',
  sjaan: 'Waarom is het hier leeg, denk je, en bij mij elke avond vol?'
};

// B. Over gisteren. Sleutel = de dag in het VERHAAL, niet S.dag: na een mislukte nacht 1 loopt S.dag een dag voor. Haal de dag dus uit de stap. Deze komen eerst, dan pas D.PRAATWARM en D.PRAAT.
// Vanaf dag 6 nemen D.PRAATNA.<naam>.n3, n5, n7 en n9 het over (dag 6, 10, 14 en de dag na nacht 9).
D.GISTEREN = {
  2: {
    truus: ['Twee lantaarns recht. Ik heb zitten wachten tot ze omvielen.', 'De plassen zijn weg. Nu is het weer gewoon vuil.'],
    bol: ['Het was stil zonder jou, gisteravond. Dat mag ik best zeggen.', 'De lantaarns branden weer. Ik zag van ver al waar ik woon.'],
    kaat: ['Vijf plassen, en alle vijf weg. Ik had ze van tevoren geteld.', 'Mina sliep weer bij mij. Dat bed is te smal voor ons allebei.'],
    mina: ['Waar heb je dat slijm gelaten? Zit het nou weer in jou?', 'Loop jij weleens in je slaap? Dat weet je dan zelf niet, hè.'],
    prul: ['Er kwamen gisteren elf mensen klagen. Twee ervan over jou.', 'Het plein is weer verlicht. Daar waren wij erg voor.'],
    sjaan: ['Weet je wie er gisteravond steeds naar de deur zat te kijken?', 'Heb je gisteren nog gegeten? Of ben je zo gaan liggen?']
  },
  3: {
    truus: ['Ik sliep vannacht. Niemand wil het geloven.', 'De kraam staat er nog. Ik ben vanochtend even gaan kijken.'],
    bol: ['Ik heb gisteravond te veel verteld, geloof ik. Aan Truus nog wel.', 'Truus was anders, gisteravond. Of lag dat nou aan mij?'],
    kaat: ['Alle kippen op stok. Ik ben er maar één keer voor opgestaan.', 'Gerda loopt nu achter iedereen aan die nat is.'],
    mina: ['Truus zegt dat ze gisteravond in bed lag. Bol zegt van niet.', 'De kippen ruiken naar jou. Mama zegt van niet, maar ze snoof wel.'],
    prul: ['Er zit een eend op het bankje. Wij staan dus even.', 'De kraam staat weer. Wij willen hem graag nog een keer openen.'],
    sjaan: ['Wie laat er nou een natte vloer achter als het droog is?', 'Truus was hier gisteravond. Weet je wie dat niet gelooft? Truus.']
  },
  4: {
    truus: ['De goot tikt niet meer. Ik werd er wakker van.', 'Zit goed vast, die goot. Ik heb eraan getrokken.'],
    bol: ['Ze vroegen wat er in het brood zat. Ei, zei ik. En honing. Klaar.', 'Weer de halve nacht wakker. Toen heb ik de oven maar gepoetst.'],
    kaat: ['Ik mis een ei. Ik zeg niet wie. Ik kijk alleen.', 'Nu Truus haar goot stil is, hoor ik de haan nog beter. Fijn is dat.'],
    mina: ['Truus lachte gisteren bijna. Om een goot. Ik heb het gezien.', 'Jij ruikt naar vis. Of ben ik dat?'],
    prul: ['Wij wilden net iets schrijven over die goot. Nu hoeft het niet meer.', 'Het brood was gisteren lekker. Wij hebben niet gevraagd waarom.'],
    sjaan: ['Bol was gisteren vrolijk. Moet ik mij nou zorgen maken?', 'Heb jij die goot gemaakt? Doe je ook daken?']
  },
  5: {
    truus: ['Bol heeft geslapen. Nu praat hij nog meer.', 'Bol heeft zijn mand weer. Nu liggen mijn spijkers op de grond.'],
    bol: ['Ik droomde dat ik gewoon bleef liggen. En dat was ook zo!', 'Zes manden aan de haak. Ik loop er steeds even langs.'],
    kaat: ['Bol heeft uitgeslapen. Op een doordeweekse dag. Dat kan dus.', 'Zonder die mand weet ik niet waar ik de eieren moet laten.'],
    mina: ['Bol zijn ogen zijn helemaal open. Hij lijkt wel iemand anders.', 'Die mand had ik nog willen ruilen. Jij kreeg hem voor niks.'],
    prul: ['Kaat vroeg hoe laat wij opengaan. Om negen uur. Het was elf uur.', 'Wij hadden die mand voor de post. Niet dat er post kwam.'],
    sjaan: ['Zie je hoe Bol loopt? Zo loopt iemand die geslapen heeft.', 'Bol sliep, en toch was er brood. Snap jij dat?']
  }
};

// C. Aankloppen bij de herberg op avond 3 en 4. Daarna mag de deur die avond weer "Gesloten." zeggen.
D.GESPREK.dicht3 = [['gloop', 'Je zei dat ik het morgen weer mocht vragen.'], ['sjaan', 'En nu is het morgen, hè? Je bent wel precies.'], ['sjaan', 'Nog niet, Gloop. Is het een beetje warm, daar beneden?', [['Best warm.', 1, 'Mooi. Ik hoor je \'s avonds weleens schuiven, onder de vloer.'], ['Ik hoor jullie lachen.', 1, 'Ja? Dan zal ik zeggen dat ze wat zachter moeten. Of juist niet?']]]];
D.GESPREK.dicht4 = [['gloop', 'Mag het vandaag?'], ['sjaan', 'Wat denk je zelf?'], ['gloop', 'Nee.'], ['sjaan', 'Nee. Maar je blijft het wel vragen, goed?']];

// D. Je herstelt iets en er staat iemand binnen zo'n 100 stappen. Eerste keer de eerste zin, daarna de tweede.
D.HERSTELD = {
  truus: ['Heb je dat met slijm gedaan? Hm. Het zit.', 'Weer een. Straks heb ik niets meer te mopperen.'],
  bol: ['O, wat fijn! Dat was al zo lang kapot.', 'Mooi hoor. Bij mij was het plafond er dan bij gekomen.'],
  kaat: ['Dat stond al weken op mijn lijst. Dank je.', 'Nog een? Dan kan ik weer iets doorstrepen.'],
  mina: ['Mag ik erop springen? Of moet het nog drogen?', 'Doe je ook speelgoed? Ik heb een paard met drie poten.'],
  prul: ['Zagen wij dat goed? Dat was al jaren aan de beurt.', 'Weer iets heel. Zo houden wij niets over voor de vergadering.'],
  sjaan: ['Kijk aan. Wat krijg je daarvoor van Prul? Niks zeker?', 'Wie heeft jou dat geleerd? Truus toch niet?']
};

// E. Een mengsel dat niets wordt. Om de beurt.
D.MENGFOUT = ['Dat wordt niets.', 'Het ligt nu alleen naast elkaar.', 'Dat borrelt. Laat ik het maar weer uit elkaar halen.', 'Die twee willen niet.', 'Nee. Daar krijg ik het alleen warm van.'];

// F. Gloop weet dat hij sliep. Hij wil weten wat de anderen dan gezien hebben. Eén keer twijfelt hij, bij de deken op dag 2 (D.DENK.deken in 35). Erbij plakken in D.DENK.
D.DENK.hol.push('Zes mensen zeggen dat ze mij zagen. Wat hebben ze dan gezien?');
D.DENK.holLaat.push('Er stond iemand op het plein, en ze noemden hem Gloop.', 'Morgen vraag ik het gewoon nog een keer. Netjes.');
D.DENK.grot.push('Ik ging even liggen. Dat werd wat langer.');
// Wat iemand op een gewone dag zegt: eerst twee zinnen over gisteren (elk één keer), daarna de vaste lijst met wat er later bij kwam.
// Het nieuwe begin (w1 tot en met w3) heeft zijn eigen rijtjes: daar gebeurde een dag eerder iets anders. Vanaf dag 4 (w4) kloppen de nummers hierboven weer.
D.GISTEREN.w1 = {};
D.GISTEREN.w2 = {
  truus: ['Twee lantaarns recht. Ik heb zitten wachten tot ze omvielen.', 'De kraam staat er nog. Ik ben vanochtend even gaan kijken.'],
  bol: ['Het was stil zonder jou, gisteravond. Dat mag ik best zeggen.', 'De lantaarns branden weer. Ik zag van ver al waar ik woon.'],
  kaat: ['Mina sliep weer bij mij. Dat bed is te smal voor ons allebei.'],
  mina: ['Loop jij weleens in je slaap? Dat weet je dan zelf niet, hè.'],
  prul: ['Er kwamen gisteren elf mensen klagen. Twee ervan over jou.', 'Het plein is weer verlicht. Daar waren wij erg voor.'],
  sjaan: ['Weet je wie er gisteravond steeds naar de deur zat te kijken?', 'Heb je gisteren nog gegeten? Of ben je zo gaan liggen?']
};
D.GISTEREN.w3 = {
  kaat: ['Alle kippen op stok. Ik ben er maar één keer voor opgestaan.', 'Gerda loopt nu achter iedereen aan die nat is.'],
  mina: ['De kippen ruiken naar jou. Mama zegt van niet, maar ze snoof wel.'],
  prul: ['Er zit een eend op het bankje. Wij staan dus even.', 'De kraam staat weer. Wij willen hem graag nog een keer openen.']
};
D.gisteren = (m, dag) => { const w = D.S?.nieuwbegin && /^w[123]/.exec(D.S.stap)?.[0]; if (w) dag = w; const l = D.PRAATNA[m.id]?.[{ 6: 'n3', 10: 'n5', 14: 'n7' }[dag]] || D.GISTEREN[dag]?.[m.id]; if (!l) return null; if (m.gdag !== dag) { m.gdag = dag; m.gn = 0; } return l[m.gn++] || null; };
D.gewoon = m => { const id = m.id, warm = m.hart >= 2, l = [...(warm && D.PRAATWARM[id] || []), ...(warm && D.PRAATERBIJWARM[id] || []), ...(D.PRAAT[id] || []), ...(D.PRAATERBIJ[id] || [])]; return l.length ? l : ['...']; };
// de koek van Bol, voor dag 4. Hoort bij het begin: 40-spel.js maakt van alle spullen een klein plaatje voor in de buik
if (!D.SPUL.koek) D.SPUL.koek = { naam: 'Koek', een: 'een koek', c: doe(14, 10, p => p.rect(3, 1, 8, 8, '#d6923e').rect(2, 2, 10, 6, '#d6923e').rect(3, 1, 7, 2, '#f0bd6a').rect(2, 3, 2, 3, '#f0bd6a').rect(4, 8, 7, 1, '#a8642c').rect(5, 4, 1, 1, '#7d4636').rect(8, 3, 1, 1, '#7d4636').rect(9, 6, 1, 1, '#7d4636').rect(6, 7, 1, 1, '#7d4636')) };
