// Dag 11, nacht 6 en dag 12. Riek, die denkt dat ze iets verkeerd zag. En in het andere bed Kaat, die sinds nacht 5 hetzelfde denkt, door jou.
// Bron: inhoud/bouwklaar/N6.md. Raadsel, geuren, volgorde, oogje, gevolgen en citaten zijn gelijk gebleven, de zinnen zijn nieuw.
//
// NIET BREKEN: Bol zegt "echt" alleen als iets niet waar is (nacht 5). Hij doet dat hier twee keer: over het brood en over het kussen.
// Riek zegt "meisje" tegen Kaat. Dat hoor je overdag drie keer, en 's nachts kost de naam Kaat een oogje.
//
// Vierde deel van een keuze = wat het spel onthoudt.
//   riek: waarheid, troost, zweeg.  kaat_slaap: sliep, telt, zweeg.  kaat_geteld: ja, nee.
//   teun_langs: ja bij 'langs', anders nee ('moe' en 'zakken').  Bij kaat_slaap 'sliep' hangen er op dag 12 geen briefjes.
// Overdag loopt Kaat met hooi langs de slapende Riek, zonder tekst. Riek haar hand gaat dan van lap 4 terug naar lap 2.
// Nieuw in beeld, naast de lijst in N6.md: Mina slaapt deze nacht in de stoel van Riek (hoeft niet getekend). Op dag 12 zeven briefjes op het erf.
//   En op de avond van dag 12 een beker melk op de vensterbank buiten, want D.BAND.sjaan 3 rekent daarop. Niemand noemt hem.
D.GESPREK.n6 = {
  // DAG 11. Het erf van Riek. Eén paal ligt om, drie natte lakens in het gras, Bobbel zit bij de linkerpaal met het touw in zijn bek. Kaat staat met de knijpers in haar schort.
  erf: [['kaat', 'Drie lakens in het gras. Die waren om zeven uur schoon.'], ['riek', 'Ben jij dat, Gloop? Mooi. Er is hier iets omgevallen, hoor ik.'], ['gloop', 'Een paal. En Bobbel heeft de waslijn in zijn bek. Hij geeft hem niet terug.'], ['kaat', 'Niet aan trekken. Dan denkt hij dat je meedoet.'], ['riek', 'Laat hem toch lopen, meisje. Als hij maar de goede kant op gaat.'], ['gloop', 'Weet hij welke kant dat is?'], ['riek', 'Welnee, het is een hond. Die gaat gewoon zijn neus achterna.'], ['kaat', 'Vierentwintig knijpers. Of had ik deze net ook al?']],
  // De lijn hangt, één laken blijft scheef. Zo weet je waarom Kaat vannacht in de kamer van Riek ligt. Bij haar laatste zin kijkt ze naar de knijpers.
  wasklaar: [['gloop', 'Eén laken hangt scheef.'], ['kaat', 'Scheef droogt ook. Anders begint die hond opnieuw.'], ['kaat', 'Ma, ik slaap vannacht bij jou. Mina leent me haar bed, voor twee knikkers. Zij wil in jouw stoel.'], ['riek', 'Gezellig, meisje. Is er iets?'], ['kaat', 'Nee. Dan is er gewoon iemand bij. Die kan zeggen dat ik er was.'], ['gloop', 'Waar zou je anders zijn?'], ['kaat', 'Ja. Dat vraag ik me dus ook af.']],
  // Riek in haar stoel, de deken op schoot. Daarna ruikt de speler zelf (E). Wat ze per lap zegt, staat in D.LOS.n6.ruik.
  deken: [['riek', 'Kom, dan mag je aan mijn deken ruiken. Alleen ruiken. Niet likken.'], ['gloop', 'Waarom heeft elk stuk een andere kleur?'], ['riek', 'Het zijn allemaal andere dagen. Links was ik nog jong. Rechts is van kort geleden.'], ['gloop', 'Welke is de fijnste?'], ['riek', 'Geen idee. Ik zit meestal aan het wit te friemelen.']],
  // Bij lap 7. Eén zin komt letterlijk in het boekje.
  dubbel: [['gloop', 'Deze ligt dubbel.'], ['riek', 'Daar was iets mee. Die heb ik \'s nachts genaaid, bij de lamp.'], ['gloop', 'Weet je niet meer wat?'], ['riek', 'In mijn slaap kom ik er bijna. En dan word ik wakker, en is het weer weg.', [['Is dat erg?', 1, 'Voor een ander niet. Ik loop er de hele ochtend mee rond.'], ['Vraag het eens aan Kaat.', 1, 'Dan zegt ze: het zal wel goed zijn, ma. En dan geeft ze me thee.'], ['Misschien komt het vanzelf.', 1, 'Dat zeg ik elke avond. En dan ga ik er eens goed voor liggen.']]], ['riek', 'Ik denk dat ik iets verkeerd heb gedaan. Dat zou ik graag weten.']],
  // Als je lap 7 openvouwt. Ze legt haar hand erop, er is geen kleur te zien.
  openvouwen: [['riek', 'Nee, jongen. Die is niet af.']],
  // Riek slaapt, hand op lap 1. Mina houdt een olielamp bij haar: de hand schuift naar lap 4. Voor de laatste zin zwaait ze nog eens met de lamp, en de hand blijft liggen.
  dutten: [['mina', 'Kijk. Oma slaapt, maar haar hand niet.'], ['riek', 'Hou hem hoger, Gerrit.'], ['gloop', 'Ze praat met je.'], ['mina', 'Nee, met opa. Dat doet ze vaker. Dan zeg ik gewoon ja.'], ['mina', 'Hij schoof zo naar de lamp toe, zag je dat? Net Bobbel.'], ['gloop', 'Doe nog eens.'], ['mina', 'Nu doet hij niks meer. Saai.']],
  // De deur slaat open, de hand glijdt naar lap 3, Kaat roept (D.LOS.n6.eten) en komt in de deur staan. Riek schrikt wakker.
  bijna: [['riek', 'Ach, meisje. Ik was er bijna.'], ['kaat', 'Waar?'], ['riek', 'Ja. Dat dus.']],

  // NACHT 6. Gloop zit met de slaapmuts op de rand van het roze bed. In het blauwe bed zie je alleen de schouder van Kaat, haar hoed ligt op haar buik.
  wakker: [['kaat', 'Ma? Slaap je?', [['Nee, meisje.', 1, 'Ik ook niet.'], ['Nee, Kaat.', 0, 'Kaat? Ben je boos op me?'], ['(Niets zeggen.)', 1, 'Je snurkt niet. Dus je bent wakker.']]], ['kaat', 'Ze zeggen dat ik heb zitten kaarten. De hele avond.'], ['kaat', 'Teun, Bol, Prul én Sjaan. Dat verzinnen ze niet met zijn vieren.'], ['kaat', 'Ik weet nog dat ik de kippen telde. Daarna weet ik niks meer. Ik heb het drie keer nagerekend.']],
  // Alleen bij kaat_wakker5, tussen 'wakker' en 'begon'.
  kip: [['kaat', 'En er zat een kip op mijn hoofd. Dat heb ik maar aan niemand verteld.']],
  // Voor de vraag een lange stilte. Geen antwoord maakt het goed. Daarna tien tellen stil, tot ze zwaar ademt.
  begon: [['kaat', 'Begon het bij jou ook zo?', [['Je sliep, meisje.', 1, 'Hoe weet jij dat nou?', 'sliep'], ['Je telt nog heel goed.', 1, 'Vandaag niet. Drieëntwintig knijpers. En toen weer vierentwintig.', 'telt'], ['(Niets zeggen.)', 1, 'Laat maar, ma. Jij kunt er ook niks aan doen.', 'zweeg']]]],
  // Alleen na 'sliep'. Na het antwoord zakt haar schouder.
  nogeens: [['kaat', 'Zeg het nog eens.', [['Je sliep.', 1, '']]]],

  // DE LAATSTE LAP. Eerst gaat alles uit beeld: buik, boekje, doel, knoppen, muziek. Riek zit rechtop met een naald en ziet zichzelf op de rand van haar bed. Na de tweede zin: E vasthouden.
  naald: [['riek', 'O. Je bent nog op.'], ['riek', 'Hou eens even vast.']],
  // Je bent uit de mouw gekropen. Drie tellen niets. Haar hand gaat van de schouder naar de zoom, en ze knikt. DEZE ZIN STAAT VAST. Daarna vijf tellen niets, en je kunt alleen kijken. Klikken slaat de stilte niet over.
  mouw: [['riek', 'Een tent heeft geen mouwen.']],
  // Pas als je de tweede mouw hebt gezien, of na twaalf tellen. De naald gaat weer verder terwijl ze praat. Voor de vraag houdt hij stil.
  vraag: [['riek', 'Ik dacht: ik zie het vast verkeerd. Ik zie zo veel verkeerd.'], ['riek', 'Dus ik heb ze er maar netjes aan gezet.'], ['riek', 'Heb ik iets verkeerd gedaan?', [['Nee. Maar het was geen tent.', 1, 'Nee. Nou. Fijn dat iemand het zegt.', 'waarheid'], ['Het is mooi genaaid.', 1, 'Ja, hè? En ik had nog stof over ook.', 'troost'], ['(Niets zeggen.)', 1, 'Nee. Ik weet het ook niet.', 'zweeg']]]],
  // Je blaast de zeep. Haar hand laat jouw arm los en gaat terug naar lap 3. In het andere bed draait Kaat zich om. In je hand zit een klosje roze garen: na de stilte zegt ze de tweede zin.
  boos: [['riek', 'Daar ben je. Boos kind.'], ['riek', 'Hou dat garen maar. Voor als het losgaat.']],

  // DAG 12. Riek voor het huis, naar wat je vannacht koos.
  ochtend: {
    // Ze legt een lint om hem heen. Na haar derde zin rolt ze het op en stopt ze het in haar schort.
    waarheid: [['riek', 'Blijf eens staan, dan leg ik dit lint om je heen. Zo. Negen.'], ['gloop', 'Negen wat?'], ['riek', 'Hoofden. Zo stond de maat op het briefje, bij die tent. Het moesten er zestien zijn.'], ['gloop', 'Moet ik breder worden?'], ['riek', 'Nee, jongen. Jij bent klaar. Maar wat ik toen naaide, was geen tent. Dat weet ik nu ineens weer.'], ['riek', 'En tegen wie moet ik dat zeggen? Ze vinden mij oud.', [['Tegen mij.', 1, 'Dat heb ik nu gedaan, ja. Dat scheelt al.'], ['Tegen Kaat.', 1, 'Die slaapt al zo slecht. Ik hoorde haar vannacht wel.'], ['Zo oud ben je niet.', 1, 'Jawel, hoor. Alleen mijn vingers niet.']]]],
    // Ze zit onder een berg stof en knipt.
    troost: [['gloop', 'Wat maak je?'], ['riek', 'Een nieuwe tent, voor het oogstfeest. Iemand zei dat de vorige zo mooi genaaid was.'], ['gloop', 'Wie zei dat dan?'], ['riek', 'Dat ben ik kwijt. Het was in elk geval iemand met smaak.'], ['riek', 'Deze keer doe ik hem zonder.'], ['gloop', 'Zonder wat?'], ['riek', 'Zit je op mijn stof? Ik voel nattigheid.']],
    // Kaat komt langs met een emmer. Haar laatste zin zegt ze zacht, met haar rug naar Riek.
    zweeg: [['riek', 'Meisje, weet jij nog van die doek? Die grote, van voor het feest.'], ['kaat', 'Welke doek, ma?'], ['riek', 'Ik heb er nachten aan gezeten. Je bracht me nog thee.'], ['kaat', 'Thee, ja. Maar een doek...'], ['riek', 'Laat maar. Ik weet het zelf ook niet zeker.'], ['kaat', 'Dan ben ik dat dus ook al vergeten.']] },
  // Kaat op het erf. 'sliep': er hangt niets. 'briefjes': bij telt en zweeg, zeven papiertjes (D.LOS.n6.briefje). Het hek staat open tot Gloop het zegt, en gaat dan achter hem dicht.
  kaat: {
    sliep: [['kaat', 'Mijn moeder zegt dat ik sliep, die avond.'], ['gloop', 'Dan geloof ik haar.'], ['kaat', 'Mijn moeder weet niet eens welke dag het is.'], ['gloop', 'Welke dag is het?'], ['kaat', 'Woensdag. Dat heb ik vanochtend nagevraagd.']],
    briefjes: [['gloop', 'Er hangt een briefje aan je hek. "Dicht."'], ['kaat', 'Dan hoef ik dat niet te onthouden.'], ['gloop', 'Het staat open.'], ['kaat', 'Daar moet dan nog een briefje bij.'], ['gloop', 'Ik doe het wel even dicht. Hoeveel heb je er nou?'], ['kaat', 'Dat staat op het laatste.']] },
  // Bij de waslijn. Bobbel ligt eronder met een knijper in zijn bek. Na de eerste zin tel je mee, E bij elke knijper.
  meetellen: [['kaat', 'Tel je mee? Ik hardop, en jij in je hoofd. Dan kan ik niet smokkelen.']],
  geteld: [['kaat', 'Drieëntwintig aan de lijn en één in de hond. Vierentwintig. Heb jij dat ook?', [['Vierentwintig.', 1, 'Mooi. Dan is er van ons twee nog één goed.', 'ja'], ['Ik dacht drieëntwintig.', 1, 'Zie je wel. Vannacht zei ik het nog tegen ma.', 'nee']]]],

  // De molen. Teun bovenaan de glijbaan, tegen een zak geleund. Er staat niets op de zakken.
  glijbaan: [['teun', 'Mijn wiel loopt aan. Eerst de zakken weg, van zolder. Dan kan de kar leeg op zijn kant...'], ['gloop', 'Er staat niks op.'], ['teun', 'Hoeft niet. Ik weet welke welke is. Als ik ze hoor...'], ['gloop', 'En als je slaapt?'], ['teun', 'Dan hoor jij ze. Meel naar links, voor Bol. Voer naar rechts, voor Kaat.'], ['gloop', 'En als het geen zak is?'], ['teun', 'Dan mag het door. Ik ben al een poos een laars kwijt.']],
  // Onder het werk. Antwoord je, dan liggen je handen drieënhalve tel stil. Wie niet kiest, werkt door. 'praat2' is de vraag die telt.
  praat1: [['teun', 'Ik droomde vannacht dat ik wakker was.', [['Was het leuk?', 1, 'Druk. Ik was blij toen ik weer...'], ['Wat deed je dan?', 1, 'Zakken. Van een zolder. Zeg, is dit nou...'], ['(Doorwerken.)', 1, '']]]],
  praat2: [['teun', 'Kaat vroeg me gisteren twee keer of het ging regenen. Zij vraagt nooit iets twee keer...', [['Misschien is ze moe.', 1, 'Ja. Dat zeggen ze van mij ook...', 'moe'], ['Ga eens bij haar langs.', 1, 'Zomaar? Nee. Voor het hek, dan. Ik zeg gewoon dat ik kom voor het hek.', 'langs'], ['(Doorwerken.)', 1, 'O. Nou ja, ik zei het ook meer tegen de zakken...', 'zakken']]]],
  praat3: [['teun', 'Vroeger stond ik daar beneden. En mijn vader boven. Die gooide door.', [['Miste je er weleens een?', 1, 'Eén. Op mijn voet. Die voet slaapt nu nog...'], ['Was hij streng?', 1, 'Hij zei nooit iets. Er kwam gewoon nog een zak.'], ['(Doorwerken.)', 1, '']]]],
  // De kar ligt op zijn kant. Tussen wiel en bodem zit een plat mandje klem, met roze vlekken. Teun kijkt er even naar. Niemand noemt de vlekken, ook later niet.
  mandje: [['gloop', 'Er zit een mandje klem, achter je wiel.'], ['teun', 'Niet van mij. Ik heb alleen zakken.'], ['teun', 'Neem maar mee. Dan kan de kar weer op zijn wielen...']],
  // Avond, alleen bij 'langs'. Teun houdt het hek van Kaat vast. Na de laatste zin blijft hij er een uur staan, met de emmer.
  hek: [['kaat', 'Wat doe jij met mijn hek?'], ['teun', 'Vasthouden. Het leek me een beetje...'], ['kaat', 'Er is niks mis met dat hek.'], ['teun', 'Nee. Dat zie ik nu ook.'], ['kaat', 'Als je er toch staat, hou dan ook even deze emmer vast.']],
  // Avond, bij het open raam van de herberg. Op je krat ligt een kussen. Bol zit achter Sjaan aan tafel.
  avond: [['sjaan', 'Lag dat er gisteren ook al?'], ['gloop', 'Dat kussen? Nee.'], ['sjaan', 'Wat raar, hè?'], ['gloop', 'Het ruikt naar jouw zeep.'], ['bol', 'Ik weet van niks. Echt niet.'], ['sjaan', 'Vroeg iemand jou iets, Bol?']]
};
D.DOEL.n6 = {
  was: ['Help met de waslijn', 'Bobbel moet met het touw naar de rechterpaal. Trekken vindt hij een spelletje.'],
  deken: ['Ga bij Riek zitten', 'Ze heeft een deken op schoot. Je mag eraan ruiken.'],
  lap: ['Help Riek bij haar laatste lap', 'Zeep, hooi, een appel, brood en een olielampje. Wat je mist, staat vannacht onder haar raam.'],
  n6Muts: ['Leen de slaapmuts', 'Hij hangt aan de lamphaak. Het raam staat open.'],
  n6Kaat: ['Wacht tot Kaat slaapt', 'Ze ligt in het blauwe bed.'],
  // Dit doel gaat uit beeld zodra lap 7 openvalt, en komt niet terug.
  n6Droom: ['Breng haar hand naar de laatste lap', 'Doe eerst het raam dicht. Met het raam open begint ze weer bij het wit.'],
  n6Terug: ['Hang de muts terug', 'Aan de lamphaak. Dan het raam uit.'],
  tellen: ['Ga langs bij Kaat', 'Ze staat bij de waslijn, en ze telt.'],
  zakken: ['Help Teun met de zakken', 'Meel is traag en dof, voer ritselt. Meel naar links, voer naar rechts, de rest mag door.'],
  wiel: ['Kijk onder de kar', 'Hij is leeg. Je kunt hem op zijn kant duwen.'],
  raam: ['Ga naar het raam', 'Je krat staat er nog.']
};
D.BOEK.n6 = {
  dichtst: 'Bobbel liep naar de appels die het dichtst bij lagen.', tweekeer: 'Twee keer hetzelfde rook hij niet.', slaap: '"In mijn slaap kom ik er bijna."  Riek',
  // bij een tekening van een mouw, en van het mandje
  tent: '"Een tent heeft geen mouwen."  Riek', mandje: '"Niet van mij."  Teun'
};
D.LOS.n6 = {
  // Dag 11, de waslijn. appel en tobbe: Riek. hooi en taart: Kaat. Bij taart waait het wolkje langs Bobbel. tobbe pas na drie keer drinken.
  appel: 'Dat laken kan opnieuw, hoor ik.', hooi: 'Stekels in de was. En daar lig ik vannacht op.', taart: 'Wie heeft hier appeltaart?', tobbe: 'Deze tobbe ruikt toch ook ergens naar?',
  // Kaat telt knijpers en begint drie keer opnieuw
  telt: ['Zestien, zeventien... nee.', 'Een, twee, drie...', 'Elf. Stond ik nou op elf?'],
  // Dag 11, Riek, bij elke lap die je ruikt. Op volgorde van links naar rechts. Lap 7 is het gesprek 'dubbel'.
  ruik: { geel: 'Een zomer op de hooizolder. Het prikte overal.', groen: 'Gerrit zijn jasje. Hij viel uit de appelboom, zo in het hooi.', wit: 'Toen was Kaat er net. Ik deed niks dan wassen.', bruin: 'Een kalf, midden in de nacht. Het kwam achterstevoren.', zwart: 'Toen we Gerrit begroeven. Iedereen kwam eten brengen.', rood: 'Een dorpsfeest. Ik danste met Teun zijn vader. Die werd nooit moe.' },
  // Kaat roept
  eten: 'Eten! Zes handen, en ik wil ze alle zes schoon zien.',
  // Nacht. zondermuts: Riek, je begint weer bij het raam. eerstterug: Riek, na drie mislukte pogingen. samen: Riek pakt je hand, na vijf.
  zondermuts: 'Bobbel, naar buiten.', eerstterug: 'Eerst terug.', samen: 'Geef je hand eens. Eerst hierheen. En dan daar.',
  // Riek in haar slaap, één keer per lap. Bij wit draait Kaat zich om. Bij zwart strijkt haar hand daarna vier tellen over de lege kant van het bed, doorklikken kan niet.
  droom: { geel: 'Zeg maar niet dat ik hier was. Ook niet tegen Gerrit.', groen: 'Zo uit de boom. En dan doen alsof hij toch al wilde gaan liggen.', wit: 'Wat een boos kind. Die redt het wel.', bruin: 'Hou de lamp eens hoger. Nee. Geef maar hier.', zwart: 'Zet maar neer, die taart. Daar, bij de andere.', rood: 'Zo gelachen. Ik liep naar huis om het hem te vertellen.' },
  // Dag 12. De briefjes van Kaat, zeven stuks. muts alleen als je de slaapmuts niet terughing, dan hangt die in plaats van emmers. Bij 'sliep' hangt hij er als enige.
  briefje: { hek: 'Hek: dicht.', hoed: 'Hoed: spijker.', emmers: 'Emmers: vier.', haan: 'Haan: gehad.', zeep: 'Zeep: op.', mina: 'Mina: bij oma.', laatste: 'Briefjes: zeven.', muts: 'Muts: haak.' },
  // De glijbaan. plat: Teun, als een zak over je heen rolt. kip: Teun, bij de slapende kip.
  plat: 'O. Lig jij ook even...', kip: 'Die sliep. Laat haar maar...',
  // Gevolgen. voer: Bol, over zijn brood. meel: Kaat, over haar kippen, twee dagen lang.
  voer: 'Lekker knapperig. Echt. Iedereen vraagt erom.', meel: 'Negen kippen. En als ze gaan zitten, stuift het.'
};
