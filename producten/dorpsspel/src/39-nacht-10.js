// Dag 19, nacht 10 en dag 20. Ada. Ze herkent de hand op het briefje half, en hoopte dat het iemand uit het dorp was.
// Bron: inhoud/bouwklaar/N10.md. Raadsels, volgorde, oogjes en citaten in het boekje zijn gelijk gebleven, de zinnen zijn nieuw.
// Vierde deel van een keuze = wat het spel onthoudt.
//   eerste zin van het dictee: pot (Bol stopt), stempel (Kaat stopt), slaapt (Teun stopt).  n10_ham: joop, mina, gedeeld.
// '' als reactie: het spel gaat zelf verder. Overdag zegt Gloop u tegen Ada, en Ada je tegen hem. In de herberg zegt iedereen u tegen de juf.
// Bol zegt hier één keer "echt", op dag 20: hij heeft dus niet goed geslapen. Niet uitleggen.
// Anders dan N10.md: Sjaan schrijft staand, aan het eind van de tafel. In haar band zit ze pas na het oogstfeest voor het eerst.
//   Bij tel 10 van de stilte staat ze dus niet op: ze legt haar potlood neer en loopt naar het raam, de rivierkant.
// Nieuw in beeld, boven op de lijst van N10.md: Bol met een kussen onder zijn arm (dag 20, avond), Ada die op de rand van het pad zit.
D.GESPREK.n10 = {
  // DAG 19, ochtend. Ada staat op het pad onder de klokkentoren. Het afgeknapte touw hangt drie meter te hoog.
  klok: [['ada', 'Sinds de storm komt de halve klas te laat. En ik kan er niets van zeggen, want er is geen...'], ['gloop', '...klok?'], ['ada', 'Ja. Dat was mijn beurt, maar goed. Het touw is geknapt.'], ['gloop', 'Ik kan wel een touw zijn.'], ['ada', 'Heb je dat weleens gedaan?', [['Nee. Wel een pijp.', 1, 'O ja. Dat ging. Dan kan dit ook.'], ['Nee.', 1, 'Ik heb ook nog nooit een touw gevraagd. We zien wel.']]], ['ada', 'Drie slagen, dan is het schooltijd. Geen vier. Vier is brand.'], ['gloop', 'En vijf?'], ['ada', 'Dat weet niemand. Bij vier rennen ze al.']],
  // Vier of meer slagen, de eerste keer. Het halve dorp komt met emmers de trap op. Na haar zin kijkt Truus naar jou, en gooit toch.
  brand: [['prul', 'Waar?'], ['ada', 'Nergens. Het was er een te veel.'], ['truus', 'Vol is vol.']],
  // Nog een keer te veel. Alleen Bobbel komt, en achter hem de klas.
  brandweer: [['ada', 'Geen emmers meer. Alleen de klas. Dan heeft het toch gewerkt.']],
  // Precies drie. De klas rent het pad op. Hierna kruip je omhoog, naar de omloop: drie tellen het hele dorp, geen tekst. Op de lamp op de reling niet wijzen. Bij de derde slag kwam er een propje los in je buik, daar zegt niemand iets over.
  // Op de omloop, E: het propje vouwt nat open, groot in beeld (D.LOS.n10.propje). Dan zegt Gloop D.LOS.n10.daarom. Vijf tellen wind, dan pas weer lopen en pas daarna naar Ada.
  drie: [['ada', 'Drie. En kijk eens, ze rennen.'], ['gloop', 'Mina niet.'], ['ada', 'Mina zat al binnen. Die wil zien wie er het laatst is.']],

  // Middag, in de klas. Na zijn derde zin spuugt hij het briefje uit. Vóór "Ik weet het niet zeker" geeft ze het te snel terug. Na "Nee" veegt ze een schoon bord schoon.
  briefje: [['gloop', 'Mag ik u iets laten...'], ['ada', '...lezen? Graag. Meestal komen ze hier alleen vragen of het met een d of een t is.'], ['gloop', 'Het is maar kort. En een beetje nat.'], ['ada', 'Er zitten geen fouten in.'], ['ada', 'Ik weet het niet zeker.'], ['gloop', 'Ik had nog niets gevraagd.'], ['ada', 'Nee.'], ['gloop', 'Dat bord was al schoon.'], ['ada', 'Ik heb hoofdpijn. Het dictee gaat vanavond niet door.'], ['gloop', 'Zal ik Wim halen?'], ['ada', 'Nee. Wil jij deze over de affiches plakken? Het zijn er drie. Jij plakt toch.']],
  // Bij een affiche zonder strook, na het oefenen in je buik. Prul leest met zijn neus erop. Klopt ook als er elders wel een strook hangt.
  ham: [['prul', 'Vanavond, negen uur. Dan gaat het door. Wij lezen wat er hangt.'], ['bol', 'Schrijft dan eigenlijk iedereen mee? Ook wie er nooit zo goed in was?'], ['prul', 'Iedereen. Er is een ham.'], ['bol', 'Een hele?'], ['prul', 'Ik ben even gaan kijken. Een hele.']],

  // NACHT 10. De herberg, je hebt de strohoed op. Tien mensen met een potlood, en iedereen gaat rechtop zitten. Achter je staat jouw kruk, leeg.
  binnen: [['prul', 'Juf! Wij hebben de hele middag...', [['...uitgesteld.', 1, 'Hoe weet u dat?'], ['...geoefend? Wat knap van je!', 0, 'Knap? Mag ik dat op papier?']]], ['sjaan', 'Als ik ook moet schrijven, wie gaat er dan...', [['...schenken? Niemand.', 1, 'Horen jullie dat? Wie wil er dan gauw nog een?'], ['Schenk maar lekker door.', 0, 'Mag dat ineens? Vorig jaar mocht ik niet eens een glas afdrogen.']]], ['mina', 'U bent laat op, juf. Voor uw doen.'], ['kaat', 'Mina. Potlood.']],
  // Riek komt als laatste, met haar hand langs de muur. Ze voelt aan de kruk van Gloop. Na de zin van Sjaan is het even stil. Jij staat ernaast, als Ada.
  kruk: [['riek', 'Ik schrijf alleen nog met een naald. Maar luisteren kan ik wel. Is deze vrij?'], ['sjaan', 'Nee, Riek. Dat is die van Gloop. Kom je naast Mina?'], ['riek', 'O ja. Ik voelde al dat hij zo koud was.']],
  // Drie oogjes. Je gaat zitten, de oogjes sluiten, en je gaat verder waar je was.
  roze: [['wim', 'U ziet wat roze, juf. Sinds wanneer? Ga maar even zitten.']],
  // Je kiest zin een uit het boek van Ada. De woorden komen daarna een voor een, met E: D.LOS.n10.zin.
  begin: [['prul', 'Wij zitten klaar. Zegt u het maar.', [['Wie goed telt, mist geen pot.', 1, '', 'pot'], ['Een goed brood heeft een stempel.', 1, '', 'stempel'], ['Een goed wachter slaapt niet.', 1, '', 'slaapt']]]],
  // Pas als de hele zin gezegd is. Tijdens de zin hoor je alleen dat één kras wegvalt. Bol heeft een gebroken punt, Kaat telt haar vingers, Teun kijkt gauw naar zijn blad.
  stopt: { pot: [['bol', 'Mijn punt brak. Het ligt aan het potlood.']], stempel: [['kaat', 'Stempel. Zeven letters. Ik tel ze even na.']], slaapt: [['teun', 'Ik luisterde wel. Ik had alleen mijn ogen...']] },
  // Na zin twee (D.LOS.n10.zin.brief). De muziek is weg, tien potloden krasten door. Ze praten heel gewoon, met hun hoofd boven hun blad.
  punt: [['prul', 'Komt er een punt na "grot"?'], ['bol', 'Alleen. Dat is toch met twee l\'en?'], ['joop', 'Klaar.']],

  // Kaat haalt op en legt vier bladen open op tafel. Prul zit met zijn arm om zijn blad.
  ophalen: [['kaat', 'Truus en Joop drukken, Mina tekent er gezichtjes in en bij Teun zakt alles weg.'], ['kaat', 'Die vier zie ik zo wel. Deze vijf zijn voor u, juf. Die van Wim ligt onderop. Sterkte.'], ['mina', 'Dat zijn er negen, mama.'], ['prul', 'Wij zijn nog bezig. Wij zijn bij de punt.'], ['mina', 'Welke?'], ['prul', 'De eerste.']],
  // In de keuken, na vijf bladen. Prul in de deur, zijn blad achter zijn rug. Daarna nakijken zonder tekst, bij de krullen ook zonder geluid.
  // In beeld: naast zijn blad ligt het vel van de zoekploeg uit nacht 8, met dezelfde krul. Zo zie je dat hij zijn hand niet verdraait. Geen tekst erbij.
  prulblad: [['prul', 'Wij hebben het mooi gemaakt. Let u daar vooral op.'], ['prul', 'En dat vlekje is soep. Dat hoort er niet bij.']],
  // Terug aan tafel. V wijst iemand aan, E legt het briefje neer.
  wie: [['kaat', 'En? Wie krijgt de ham?']],
  // Je wees iemand aan. Die legt zijn blad naast het briefje, iedereen ziet dat het niet klopt. Kost een oogje. Bol kijkt tussen zijn twee zinnen.
  aangewezen: { prul: [['prul', 'Dat is de onze niet. Wij maken hem mooier.']], bol: [['bol', 'Heb ik het gedaan?'], ['bol', 'O. Nee. Kijk maar, die van mij is veel dikker.']], wim: [['wim', 'Dat briefje kan ik lezen. Dus nee.']], fenna: [['fenna', 'Ik schrijf geen briefjes. Als ik iets wil, kom ik het zeggen.']], sjaan: [['sjaan', 'Ziet u ergens een bedrag staan?']], kaat: [['kaat', 'Ik maak er een hokje van. Leg er maar naast.']], mina: [['mina', 'En waar is mijn gezichtje dan?']], truus: [['truus', 'Nee.']], joop: [['joop', 'Te lang, voor mij.']], teun: [['teun', 'Nee. Zo\'n heel briefje, dat krijg ik nooit...']] },
  // Na twee keer mis.
  geefhier: [['kaat', 'Geef dat briefje eens hier, juf.']],

  // NA DE TWAALF TELLEN STILTE. Het briefje ligt in het midden, tien bladen eromheen. Na de zin van Bol vier tellen niets, dan pas Mina. Na "Waarmee?" lacht niemand en gaat Prul zitten.
  niemand: [['kaat', 'Het is nat. Dan is het van Gloop.'], ['bol', 'Dus er was een briefje.'], ['mina', 'Dus iemand wilde hem in de grot hebben.'], ['prul', 'Dan heeft hij het zelf geschreven.'], ['truus', 'Waarmee?'], ['teun', 'Dus het was niemand van ons.'], ['bol', 'Dat is eigenlijk goed nieuws.']],
  // Alleen als er bladen op 'misschien' bleven (n10_misschien), na 'niemand'. W zijn de namen. Staat Kaat er zelf bij, dan zegt ze achteraan "mij": "Bij Bol en mij".
  open: [['kaat', 'Juf. Bij W staat nog een vraagteken.'], ['prul', 'Dan houden wij die nog even in de gaten.']],
  // DAG 20, als n10_gezeten 1 of meer is. Mina op het plein, één keer.
  gezeten: [['mina', 'De juf ging gisteren ineens zitten. Midden in de les.'], ['gloop', 'Misschien was ze moe.'], ['mina', 'Als wij moe zijn, moeten we juist gaan staan.']],
  // Stoelen schuiven, iemand schenkt in. Sjaan droogt bij het raam een pan af die al droog is.
  hamvraag: [['joop', 'En de ham?', [['Voor Joop. Geen enkele fout.', 1, 'Ham. Eindelijk geen vis.', 'joop'], ['Voor Mina.', 1, 'Goed. Die groeit nog.', 'mina'], ['Men deelt.', 1, 'Ik haal een mes.', 'gedeeld']]]],
  // HET LICHT: geen tekst. Bij de trap D.LOS.n10.overkant, bij het dichte pand D.LOS.n10.plek.

  // DAG 20, ochtend, voor de school. Bol komt langs met zijn mand en loopt na zijn laatste zin door.
  streng: [['bol', 'Mooie avond, juf. Streng, hoor. Maar ik heb echt goed geslapen, nu het niemand is.'], ['ada', 'Gisteravond?'], ['bol', 'Ja. Toen u... nou ja. U was er zelf bij.']],
  // Bol is weg. Ada houdt het potlood van haar hoed omhoog.
  stomp: [['ada', 'Ik slijp het altijd voor ik ga slapen. En nu is het stomp.'], ['gloop', 'Sorry.'], ['ada', 'Waarvoor?'], ['gloop', 'Dat het stomp is.']],
  // De blaadjes liggen op haar stoep, of zitten nog in je buik. Speel er één, daarna altijd 'hoop'.
  terug: [['ada', 'Er lagen tien blaadjes op de stoep. Ik heb ze nagekeken. Alle tien.'], ['gloop', 'Zaten er veel fouten in?'], ['ada', 'Negentien. Bij Joop niet een. Dat had ik nooit gedacht.']],
  gehouden: [['ada', 'Er zijn tien blaadjes weg. Ik hoef niet te weten waar.'], ['gloop', 'Mist u ze?'], ['ada', 'Ik had ze graag even gezien.']],
  // Het hart van deze dag. Vóór haar eerste zin een stilte. Bij "U kent die g" kijkt ze niet op.
  hoop: [['ada', 'Ik had gehoopt dat het een van hen was.', [['Waarom?', 1, 'Dan had ik hem na laten blijven. En dan was het klaar.'], ['U kent die g.', 1, 'Ik ken er zo veel. Dat is mijn vak.'], ['(Naast haar gaan zitten.)', 1, 'Je zit op mijn jas. Laat maar. Blijf maar zitten.']]]],
  // Op het plein. Kaat rekent op haar vingers. Joop en Prul staan met hun rug naar de rivier.
  nul: [['kaat', 'Tien man, en nul. Dat komt bij mij nooit uit.'], ['gloop', 'Heb je Riek ook geteld?'], ['kaat', 'Elf dan. Elf keer niemand. Zoveel niemand had ik nog nooit bij elkaar.']],
  // Kaat, als je haar daarna nog eens aanspreekt. Voor haar laatste zin zet ze de emmer neer.
  zienstaan: [['gloop', 'Geloof je me nu?'], ['kaat', 'Ik heb je zien staan. Dat zeg ik nog steeds.'], ['kaat', 'Ik zeg het alleen niet meer zo hard.']],
  geenlicht: [['prul', 'Aan de overkant is geen licht. Voor wie dat denkt.'], ['gloop', 'Ik keek naar de eend.'], ['prul', 'Dan zijn wij het eens.']],
  // Alleen als Bol in nacht 8 de schuld kreeg en het luik op dag 18 nog dicht was.
  luik: [['bol', 'Het luik is weer open. Vannacht stonden er meteen vier.'], ['gloop', 'Waren ze kwaad?'], ['bol', 'Nee. Er lag een munt te veel.']],

  // AVOND. Je krat bij het raam is weg. Naast de deur staat een stoel. Na het laatste antwoord ga je zitten. De deur blijft open, je hoort alles.
  stoel: [['gloop', 'Mijn krat is weg.'], ['sjaan', 'Had je daar nog plannen mee?'], ['gloop', 'Nee. Van wie is die stoel?'], ['sjaan', 'Zie je iemand anders?', [['Alleen de eend.', 1, 'Heeft die ooit om een stoel gevraagd?'], ['Mag ik erop druppen?', 1, 'Waarom denk je dat hij buiten staat?'], ['(Gaan zitten.)', 1, 'Zit je goed? Dan laat ik de deur open.']]], ['gloop', 'Ik ben vergeten te vragen of ik naar binnen mag.']],
  // Truus gaat op de drempel zitten en zegt een hele tijd niets.
  stoep: [['truus', 'Hij staat krom.'], ['gloop', 'De stoel?'], ['truus', 'Ja. Blijf zitten. Dan valt het niet op.']],
  // Wie blijft zitten. Ze komen een voor een, met veel tijd ertussen: Bol, Kaat, Mina, Ada. Aan de rivierkant laat Sjaan het gordijn dicht, geen tekst.
  erbij: { bol: [['bol', 'Ik blijf maar heel even, hoor.'], ['gloop', 'Je hebt een kussen bij je.'], ['bol', 'Ja. Voor heel even.']], kaat: [['kaat', 'Ik blijf staan, hoor. Ik wacht alleen tot Mina moe is.']], mina: [['mina', 'Dat zei ze net ook al. Niks zeggen, dan mag ik opblijven.']],
    // Ada staat op het pad en gaat dan op de grond zitten, precies op de rand.
    ada: [['gloop', 'Zal ik een stoel voor u...'], ['ada', '...halen? Nee. Dank je. Ik zit.'], ['gloop', 'Half in het gras.'], ['ada', 'Ja. Niet kijken.']] }
};
D.DOEL.n10 = {
  klok: ['Ga langs bij de school', 'Ada staat onder de toren. Er hangt een touw te hoog.'],
  touw: ['Luid de klok, drie keer', 'Duw mee met A en D. Onderin spatie vasthouden remt.'],
  omloop: ['Kruip naar boven', 'Je hangt er toch al.'],
  propje: ['Er zit iets los in je buik', 'E, dan spuug je het uit.'],
  lezen: ['Laat Ada het briefje zien', 'Zij leest alles wat hier geschreven wordt.'],
  strook: ['Plak de stroken, of niet', 'In je buik kun je ze over iets anders heen leggen.'],
  avond: ['Vanavond schrijft iedereen', 'Als er ergens een affiche zonder strook hangt. Ada slaapt om acht uur.'],
  n10Hoed: ['Leen de strohoed', 'Hij hangt aan haar raam, vlak bij de omloop. De klok slingert nog.'],
  n10Binnen: ['Ga naar de herberg', 'Ada maakt ieders zin af. Complimenten geeft ze nooit.'],
  n10Dictee: ['Geef het dictee', 'E is het volgende woord. Jij bepaalt hoe snel het gaat.'],
  n10Kijk: ['Kijk de bladen na', 'De keuken is leeg. Leg ze over het briefje in je buik.'],
  n10Wijs: ['Wie schreef het?', 'V wijst iemand aan. Je kunt het briefje ook op tafel leggen.'],
  n10Terug: ['Hang de strohoed terug', 'Het raam van Ada, naast de klok.'],
  n10Slaap: ['Ga slapen', 'Over het plein, naar je hol.'],
  leeg: ['', ''],
  stoel: ['Ga naar de herberg', 'De deur staat open.']
};
D.BOEK.n10 = { propje: '"Kom naar de grot. Alleen."  Uit mijn buik', zeker: '"Ik weet het niet zeker."  Ada', niemand: '"Dus het was niemand van ons."  Teun' };
D.LOS.n10 = {
  // DAG 20, ballon, één keer: wie in n10_misschien staat. Prul kan er nooit bij staan. Wim zegt niets als hij na nacht 9 niet meer tegen Gloop praat.
  vraagteken: { bol: 'Ik heb een vraagteken. Ik weet eigenlijk niet wat de vraag is.', kaat: 'Een vraagteken, bij mij. Ik heb het er zelf achter gezet.', sjaan: 'Een vraagteken? Bij mij? Vind je dat nou raar?', fenna: 'Een vraagteken. Op het water heb je daar geen last van.', wim: 'Een vraagteken. Dat schrijf ik ook op, als ik het niet weet.', truus: 'Een vraagteken. Krom ding.', joop: 'Vraagteken. Net een vishaak.', teun: 'Er staat iets achter mijn naam. Ik wilde nog vragen wat...', mina: 'Ik heb een vraagteken! Dat klinkt best gevaarlijk, hè?' },
  // op de omloop, dag 19. De speler ziet het briefje hier voor het eerst
  propje: 'Kom naar de grot. Alleen.', daarom: 'Dus die kaars stond daar voor mij.',
  // de affiche, drie regels onder elkaar, in een net, rond handschrift. strook: wat Ada eroverheen wil
  affiche1: 'Het dorpsdictee.', affiche2: 'Vanavond, negen uur, in de herberg.', affiche3: 'Hoofdprijs: een ham.', strook: 'gaat niet door. Ada',
  // te weinig slagen, van onder de toren
  een: 'Eén. Daar kijkt niemand van op.', twee: 'Twee. Dat is geen tijd. Dat is een vergissing.',
  // in je buik. dicht: na het oefenen. hierniet: je vinger wijst een plek die niet klopt. klopt: Gloop, na een boer, die plek is zwart
  dicht: 'Die van haar is dicht.', hierniet: 'Hier niet.', klopt: 'Daar klopt hij wel.', plop: 'plop',
  // zolder. watten: op het doosje naast haar bed. klok1 tot klok3: Ada in haar slaap, als je de klok raakt
  watten: '"Tegen het snurken. Hele dorp."', klok1: 'Zitten.', klok2: 'Nee, eerst je vinger.', klok3: 'Ik slaap, ik sliep, ik heb geslapen. Jij slaapt, met een t...',
  // het dictee, een woord per druk op E
  zin: { pot: ['Wie', 'goed', 'telt,', 'mist', 'geen', 'pot.'], stempel: ['Een', 'goed', 'brood', 'heeft', 'een', 'stempel.'], slaapt: ['Een', 'goed', 'wachter', 'slaapt', 'niet.'], brief: ['Kom...', 'naar...', 'de...', 'grot.', 'Alleen.'] },
  // Gloop. overkant: bij de trap, na het licht. plek: bij het dichte pand, na twee tellen kijken. Verder niets zeggen
  overkant: 'Daar woont niemand.', plek: 'Daar maakte iemand hoeden.',
  // dag 20, wie je aanwees groet kort. Alleen die persoon, een keer. Ging in nacht 9 de kast open, dan zegt Wim niets. water: Joop, als hij in nacht 8 de schuld had is de ketting eraf
  groet: { prul: 'Goedemorgen. Wij hebben haast.', bol: 'Dag. Ik... dag.', wim: 'Dag. Volgende.', fenna: 'Dag. Ik moet terug.', sjaan: 'Morgen. Moest jij niet ergens heen?', kaat: 'Dag. Ik ben aan het tellen.', mina: 'Dag. Ik praat nu even niet.', truus: 'Dag.', joop: 'Wind draait.', teun: 'Dag. Ik was net...' },
  water: 'Rustig water.',
  // Kaat, alleen als het op dag 19 brand was. brand2: na twee keer
  brand1: 'Vier slagen. En nu heb ik nog drie emmers.', brand2: 'Twee keer brand. De tweede keer heb ik mijn koffie opgedronken.',
  // avond, Kaat, na een hele tijd staan. Ze gaat zitten en blijft
  nogvijf: 'Nou. Even zitten dan.'
};
