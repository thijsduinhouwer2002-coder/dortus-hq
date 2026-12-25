// Dag 15, nacht 8 en dag 16. Truus. Ze weet het al sinds de eerste nacht, en hangt haar doek voor je klaar.
// Bron: inhoud/bouwklaar/N8.md. Raadsels, tijden en gevolgen zijn gelijk gebleven, de zinnen zijn nieuw.
// Vierde deel van een keuze = wat het spel onthoudt.
//   wie op een plek de schuld krijgt (n8_lijst): bol, joop, otter, gloop.  melden: ga, wacht.
//   mond en briefje, wie er praat: gloop (toets Q), truus (toets E), niemand.  krom (kaat_hand): gezegd, gezwegen.
// '' als reactie: het spel kiest daarna zelf het vervolg, uit goed of maar.
// Nieuw in beeld, boven op de lijst van N8.md: de haan is 's nachts niet in het hok (hij zit in de keuken bij Riek, dat hoeft niet getekend).
// Nieuw in het spel: Prul laat Truus voorop lopen. Dat zegt in gewone woorden dat de tijd stilstaat als jij stilstaat.
D.GESPREK.n8 = {
  // DAG 15, ochtend. Bij het raadhuis, Prul plakt het vel op (tekst: D.LOS.n8.vel1 tot vel4). Na de laatste zin loopt Bobbel achter je aan.
  vel: [['prul', 'Lees maar. Vanavond gaan wij zoeken.'], ['gloop', 'Wat zoeken jullie?'], ['prul', 'Iets nats. Het komt binnen en het neemt niets mee. Dat vind ik nog het ergste.'], ['gloop', 'En daarna volgen jullie een hond.'], ['prul', 'Bobbel, ja. Die slaapt toch bij jou?'], ['gloop', 'Elke nacht.'], ['prul', 'Mooi. Dan is hij uitgerust.']],
  // In de smederij. Truus houdt met rechts een lantaarn op, het licht danst over de muur. Bij de laatste zin knikt ze naar een leren riem.
  riem: [['truus', 'Niet kijken.'], ['gloop', 'Het licht danst over je muur.'], ['truus', 'Dat bedoel ik. Ieder een eigen lamp, vanavond. Van Prul.'], ['gloop', 'Kan het met links?'], ['truus', 'Dan vraagt Kaat waarom. Kaat gelooft alleen wat ze ziet liggen. Maar dit ziet ze ook.', [['Zeg dat je ziek bent.', 1, 'Dan komt Bol. Met soep. En die blijft.'], ['Ik kan de lamp aan je vastplakken.', 1, 'Dan trilt hij nog. Alleen vaster.'], ['Zal ik het tegen Prul zeggen?', 1, 'Nee.']]], ['truus', 'Die riem is te slap geworden. Gooi jij hem weg?']],
  // Na je eerste schot. Je zit tegen de tangen geplakt, er vallen er twee.
  tangen: [['gloop', 'Sorry.'], ['truus', 'Buiten.']],
  // Op het plein. Prul staat met drie lantaarns in zijn armen.
  ophangen: [['prul', 'Op elke plek een lantaarn, en zo hoog mogelijk. Zou jij dat willen doen?'], ['gloop', 'Is er een ladder?'], ['prul', 'Kaat heeft er een. Maar dan moet iemand het haar vragen.'], ['gloop', 'Durf je dat niet?'], ['prul', 'Wij hebben het vanochtend overwogen.']],
  // Bij de bakkerij, zodra het licht aangaat. Je eigen spoor glimt van binnen naar buiten, met touw eromheen. Twee zinnen komen in het boekje.
  haakbakkerij: [['bol', 'O. Er glimt iets op mijn vloer. Dat had ik liever niet geweten.'], ['gloop', 'Ik wil het best opruimen.'], ['bol', 'Mag niet, van Prul. Ik mag niet eens dweilen waar de vis van Joop heeft gelegen.'], ['gloop', 'Krijg jij vis van Joop?'], ['bol', 'Zo betaalt hij. Door het luik. En dan moet ik wisselen, maar hoe wissel je een vis?', [['Met een kleinere vis.', 1, 'Dat... ja. Maar dan moet ik die eerst vangen, en bij het water kom ik nooit.'], ['Breng hem terug.', 1, 'Naar het water? Nee. Daar kom ik nooit.']]], ['bol', 'Ik zit altijd onder de bloem. Eén golf en ik ben deeg.']],
  // In het kippenhok, zodra het licht aangaat. Twee plakplekken glimmen op het plafond. Kaat wijst met een lege eierschaal.
  haakhok: [['kaat', 'Twee plekken. Daar kom ik zelf alleen met de ladder bij.'], ['gloop', 'Staat die altijd buiten?'], ['kaat', 'Ja. Vorig jaar stond Bol erop, midden in de nacht. Op tree elf, en maar snurken.'], ['gloop', 'Slaapwandelt Bol?'], ['kaat', 'Als hij slaapt. Dat is niet zo vaak.'], ['kaat', 'En weer een leeg ei, met een gaatje. Dat doet een otter, zegt Joop.'], ['gloop', 'Geloof je dat?'], ['kaat', 'Ik mis er acht deze maand. Van mij mag het een otter zijn.']],
  // Op de steiger, zodra het licht aangaat. Een natte sleep loopt het water in. Joop kijkt ernaar met zijn pijp in zijn mond.
  haaksteiger: [['joop', 'Nat spoor. Zo het water in.'], ['gloop', 'Weet jij wat dat is?'], ['joop', 'Otter. Elk jaar.'], ['gloop', 'Heeft iemand anders hem ook gezien?'], ['joop', 'Nee.', [['Lachen ze je uit?', 1, 'Beetje. Zachte wind, vandaag.'], ['Hoe ziet hij eruit?', 1, 'Plat. Riet op zijn kop.'], ['Ik wil hem ook graag zien.', 1, 'Vroeg opstaan. Mond dicht.']]]],

  // NACHT 8. Voor het raadhuis. Je hebt de doek op. Speelt alleen als je niets in je buik hebt, vóór 'ploeg'.
  melden: [['prul', 'Je hebt niets bij je, Truus. Zeker weten?', [['Zeker.', 1, 'Goed. Dan ook geen klachten onderweg.', 'ga'], ['Nog even.', 1, 'Wij wachten. Teun zit toch al.', 'wacht']]]],
  // Vier lampen. Kaat kijkt niet naar jou, maar naar jouw lamp. Vóór "Goed zo" een stilte. Ze zegt het zacht en kijkt dan weer vooruit.
  ploeg: [['prul', 'Dan zijn wij compleet. Je bent wel laat, Truus.'], ['teun', 'Ik was er al. Ik ben hier vanmiddag gaan zitten, en toen...'], ['kaat', 'Je lamp hangt stil.', [['Hij is niet zwaar.', 1, ''], ['(Niets zeggen.)', 1, '']]], ['kaat', 'Goed zo.'], ['prul', 'Truus loopt voorop. Staat zij stil, dan staan wij ook stil.'], ['kaat', 'Waarom Truus?'], ['prul', 'Omdat ik het niet wil.']],

  // Vóór 'vraag' kijkt Kaat naar elk ding dat er ligt en noemt het, een voor een: D.LOS.n8.ziet. Bij de bakkerij is er geen tijdgrens.
  // Op elke plek: na 24 tellen, of als je Kaat aantikt. Eerste keer 'vraag', na een 'maar' en 12 tellen 'weer'.
  vraag: [['kaat', 'Wie, Truus?', [['Bol.', 1, '', 'bol'], ['Joop.', 1, '', 'joop'], ['De otter.', 1, '', 'otter'], ['Gloop.', 1, '', 'gloop']]]],
  weer: [['kaat', 'Kijk nog eens goed. Wie?', [['Bol.', 1, '', 'bol'], ['Joop.', 1, '', 'joop'], ['De otter.', 1, '', 'otter'], ['Gloop.', 1, '', 'gloop']]]],
  // Twee keer mis. Prul schrijft.
  onduidelijk: { bakkerij: [['prul', 'Dan schrijven wij: onduidelijk.']], hok: [['prul', 'Onduidelijk. Met een d, denk ik.'], ['kaat', 'Met twee.']], steiger: [['prul', 'Onduidelijk.'], ['joop', 'Dat ben ik vaker.']] },
  // Kaat schrijft "Gloop?" op de lijst. klodder: ze neemt je naam aan, maar er hangt nog iets roze. De rest: twee keer mis, na 'onduidelijk'.
  vraagteken: { klodder: [['kaat', 'Alleen die roze klodder nog. Die past daar niet bij.'], ['kaat', 'Ik zet er "Gloop?" achter.']], bakkerij: [['kaat', 'Dan zet ik er "Gloop?" achter. Iemand moet het zijn.']], hok: [['kaat', 'En daarachter: "Gloop?". Voorlopig.']], steiger: [['kaat', 'Nou. "Gloop?" erachter. Met potlood.']],
    // buiten, vlak voor de uitspraak, naar hoe vaak het er staat
    een: [['prul', 'Hier staat nog "Gloop?".'], ['kaat', 'Dat is een vraag, Prul. Geen antwoord.']], twee: [['prul', 'Hier staat twee keer "Gloop?".'], ['kaat', 'Dat is een vraag, Prul. Geen antwoord.']], drie: [['prul', 'Hier staat drie keer "Gloop?".'], ['kaat', 'Dat is een vraag, Prul. Geen antwoord.']],
    // bij Truus aan tafel, na 'wiewas'
    melk: [['gloop', 'Er staat "Gloop?" op de lijst.'], ['truus', 'Met een vraagteken. Dan mag je nog antwoorden.']],
    // DAG 16, ochtend, één keer, als n8_twijfel niet leeg is. Kaat, vóór 'haakje'. Ze zag hem die nacht zelf in bed liggen.
    ochtend: [['kaat', 'Je staat op de lijst, Gloop. Met een vraagteken.'], ['gloop', 'Is dat beter dan zonder?'], ['kaat', 'Je lag in bed. Dat heb ik zelf gezien. Daarom staat het er.'], ['gloop', 'Dank je.'], ['kaat', 'Het is potlood. Meer kan ik er vandaag niet van maken.']] },
  // Heb je overdag misgeschoten: Kaat licht de afdrukken op de muur bij. Eén keer, op de eerste plek waar er een zit.
  afdruk: { een: [['kaat', 'En hier is hij tegen de muur gevlogen.'], ['teun', 'Dat heb ik ook weleens...']], twee: [['kaat', 'En hier is hij tegen de muur gevlogen. Twee keer.'], ['teun', 'Dan wilde hij wel graag...']], drie: [['kaat', 'En hier is hij tegen de muur gevlogen. Drie keer.'], ['teun', 'Drie keer. Zo vaak sta ik niet eens op...']], meer: [['kaat', 'En hier is hij tegen de muur gevlogen. Vaak. Ik tel het morgen na, bij daglicht.'], ['prul', 'Moet dat?']] },

  bakkerij: {
    // Prul stapt in het spoor. Zijn schoen blijft staan, hij niet. Hij grijpt jouw arm.
    begin: [['prul', 'Hier liep iets. Het plakt. Mijn schoen staat er nog.'], ['kaat', 'En jij?'], ['prul', 'Ik hou me even vast aan Truus.'], ['teun', 'Staat hier ook ergens een stoel...']],
    // Kaat keurt goed. joopvis en jooptouw: wat er ligt. Ligt er allebei, dan joopvis.
    goed: {
      bol: [['kaat', 'Van binnen naar buiten. En hij heeft de sleutel. Arme man.'], ['prul', 'Bol. Dat is snel geschreven.']],
      joopvis: [['kaat', 'Een vis, bij de bakker. Ja. Dan is Joop hier geweest.']], jooptouw: [['kaat', 'Dat touw ruikt naar vis. Ja. Dat is van Joop.']],
      otter: [['kaat', 'Hij heeft zijn eten laten liggen. Dan is hij ergens van geschrokken.'], ['teun', 'Van de prijs...']],
      gloop: [['kaat', 'Nat, en het plakt. Ja. Ik dacht het ook, maar ik wilde het niet als eerste zeggen.'], ['prul', 'Daar gaan wij straks langs.']] },
    // Kaat keurt af. naam_wat er schuurt.
    maar: { bol_vis: [['kaat', 'Maar dan ligt daar nog een vis. Zit die in het brood?']], bol_touw: [['kaat', 'Maar dat touw dan? Bol krijgt zijn eigen schort niet eens vast.']], joop_niets: [['kaat', 'Maar wat moet Joop hier? Ik zie niets van hem liggen.']], otter_niets: [['kaat', 'Maar wat moet een otter met brood?']], otter_touw: [['kaat', 'Maar dat touw dan? Ik ken geen otter die knopen legt.']], gloop_vis: [['kaat', 'Maar Gloop laat geen eten liggen.']], gloop_touw: [['kaat', 'Maar dat touw dan? Gloop heeft niet eens een veter.']] } },

  hok: {
    // Binnen bij de kippen, iedereen gebukt. Ze slapen.
    begin: [['kaat', 'Zachtjes. De haan logeert bij mijn moeder in de keuken. Anders kraait hij op die lampen.'], ['teun', 'Heeft ze nog plek...']],
    goed: {
      bol: [['kaat', 'Een witte hand. Op mijn ladder, alweer.'], ['kaat', 'Nou. Dan heeft hij tenminste geslapen.']],
      joop: [['kaat', 'Touw aan mijn balk. Dan is Joop daaraan omhoog gegaan. Met die knieën.']],
      otter: [['kaat', 'Een leeg ei, met een gaatje. Dan had hij gelijk, die Joop.'], ['kaat', 'Dat zal ik hem dan moeten zeggen ook.']],
      gloop: [['kaat', 'Twee plekken op het plafond. Ja. Ik zou ook niet weten wie anders.'], ['kaat', 'Schrijf erbij dat er geen kip is wakker geworden.']] },
    // _niets: er ligt niets, de plekken zitten er nog. _leeg: er ligt niets en de plekken zijn weg.
    maar: { bol_niets: [['kaat', 'Maar hij kan niet vliegen, Truus. Hoe kwam hij daar?']], bol_leeg: [['kaat', 'Maar dan had het hier wit gezien. Die man stuift als hij niest.']], bol_touw: [['kaat', 'Maar Bol klimt niet in een touw. Hij hijgt al van mijn stoep.']], bol_schaal: [['kaat', 'Maar Bol slaat een ei stuk op de rand. Die prikt geen gaatje.']],
      joop_niets: [['kaat', 'Maar hoe kwam Joop zo hoog? Hij had niets om aan te hangen.']], joop_leeg: [['kaat', 'Maar wat is er hier dan van Joop? Ik zie alleen kip.']], joop_meel: [['kaat', 'Maar van Joop krijg je schubben op je ladder. Geen meel.']], joop_schaal: [['kaat', 'Maar Joop betaalt zijn eieren. In vis, maar hij betaalt.']],
      otter_plekken: [['kaat', 'Een otter. Op het plafond.'], ['teun', 'Het zou kunnen. Als hij erg schrok...']], otter_leeg: [['kaat', 'Maar wat heeft hij dan gegeten? Ik zie nergens iets liggen.']], otter_meel: [['kaat', 'Maar wie heeft er dan met meel gemorst? De otter?']], otter_touw: [['kaat', 'Maar wie heeft dat touw dan opgehangen? Zijn vrouw?']],
      gloop_schoon: [['kaat', 'Maar het is hier schoon. Na Gloop plakt zelfs de haan.']], gloop_meel: [['kaat', 'Maar dat meel dan? Gloop is roze.']], gloop_touw: [['kaat', 'Maar Gloop heeft geen touw nodig. Die blijft vanzelf hangen.']], gloop_schaal: [['kaat', 'Maar Gloop eet een ei met schaal en al.']] },
    // Altijd, bij het weggaan. Haar lamp blijft hangen op de spijker waar haar hoed hoort. Wie nacht 5 kent, weet waar ze bang voor was. Niets uitleggen.
    spijker: [['kaat', 'Dus ik was het niet.'], ['prul', 'Wat niet?'], ['kaat', 'Niets. Loop eens door.']] },

  steiger: {
    // Joop ligt in zijn boot en rookt. Hij hoort alles wat er gezegd wordt.
    begin: [['prul', 'Joop. Wij doen hier onderzoek.'], ['joop', 'Ga je gang.'], ['prul', 'Het gaat misschien ook over jou.'], ['joop', 'Ik lig hier goed.']],
    goed: {
      bol: [['kaat', 'Meel, op de steiger. Dan was hij hier toch. Wakker durft hij dat niet.']],
      // Na "Avond" vijf tellen niets. Hij zegt niet dat het niet waar is. Na zijn tweede zin kijkt niemand hem aan.
      joop: [['kaat', 'Hij ligt daar, Truus. Zeg het maar tegen hem.', [['Jij was het, Joop.', 1, ''], ['(Naar hem wijzen.)', 1, '']]], ['joop', 'Avond.'], ['joop', 'Het koelt af.']],
      // Je bent terug onder de planken vandaan, nat, met de doek weer op. Kaat zegt haar zin tegen het water. Bij "Dank je" kijkt Joop niet naar Kaat maar naar jou.
      otter: [['teun', 'Daar! Ik ben wakker, en daar zwemt een otter!'], ['joop', 'Zeg ik al jaren.'], ['prul', 'Was hij niet wat roze?'], ['kaat', 'Dat is jouw lamp.'], ['kaat', 'Wij zagen hem alle drie, Joop. Dat zijn er drie meer dan vorig jaar.'], ['joop', 'Dank je.']],
      gloop: [['kaat', 'Een nat spoor, zo het water in. Ja, dat kan Gloop zijn.'], ['joop', 'Gloop zegt altijd gedag.'], ['prul', 'Dat hoeft er niet bij.']] },
    // _kop: ze hebben net de otter gezien.
    maar: { bol_niets: [['kaat', 'Maar Bol komt nooit bij het water. Dan wordt hij deeg, zegt hij.']], bol_kop: [['kaat', 'Maar daar zwom net een otter. Of wou je zeggen dat dat Bol was?']], joop_meel: [['kaat', 'Maar dat meel dan? Joop bakt alleen vis.']], joop_kop: [['kaat', 'Maar er zwom net iets, Truus. En Joop ligt hier droog.']],
      otter_niets: [['kaat', 'Maar ik zie geen otter. Ik zie Joop.']], otter_meel: [['kaat', 'Maar die otter was kletsnat. En dat meel is droog.']], gloop_meel: [['kaat', 'Maar Gloop en meel, dan had hier nu een brood gelegen.']], gloop_kop: [['kaat', 'Maar dat was een otter, daarnet. Teun zag hem zelfs.']] },
    // Alleen als 'fenna' uit nacht 7 op gebeld staat. Ze zit naast de boot en wijst voor jou naar het water. Ze kijkt je niet aan.
    fenna: [['fenna', 'Wat zwemt daar?']] },

  // JE EIGEN HOL. Geen muziek. Bobbel loopt kwispelend recht naar jouw deur.
  deur: [['prul', 'Dit is de deur van Gloop.'], ['teun', 'O, fijn. Die heeft een bed...']],
  // Bobbel op de bult, na vier keer ademen. Q is Gloop onder de deken, E is Truus in de deur. Allebei tegelijk: oogje en D.LOS.n8.echo.
  slaap: [['prul', 'Gloop. Slaap je?', [['Ja.', 1, 'Mooi. Dan storen wij niet.', 'gloop'], ['Hij slaapt.', 1, 'Dat zie ik. Ik vroeg het voor de zekerheid.', 'truus'], ['(Niemand zegt iets.)', 1, 'Die ligt er lekker bij.', 'niemand']]]],
  // Alleen na "Ja". Eerst drie tellen niets.
  slaapja: [['kaat', 'Prul.'], ['prul', 'Wat?'], ['kaat', 'Laat maar.']],
  // Prul staat buiten zijn schoen te schrapen. Kaat doet de kist open: een mandje en een briefje. Ze pakt het briefje pas na haar tweede zin.
  kist: [['kaat', 'Hij heeft bijna niets. Wist jij dat, Truus?', [['Nee.', 1, 'Ik ook niet.'], ['Hij vroeg nooit iets.', 1, 'Nee. Dat vond ik altijd wel makkelijk.']]], ['kaat', 'Acht jaar. En er is hier niet eens een haakje.']],
  // DE ENIGE AANWIJZING. Eerste zin leest ze op. Dan vouwt ze het briefje dicht, langzaam, over de oude vouwen. De tweede zin zegt ze met het briefje dicht. Daarna legt ze het terug. Nergens op wijzen.
  briefje: [['kaat', '"Zes hoepels van ijzer, aan elkaar. Licht, maar sterk. Leg het onder de brug."'], ['kaat', '"Praat er niet over."', [['Gevonden.', 1, 'Slaap maar door. Dat hoef ik niet te weten.', 'gloop'], ['Dat is van mij.', 1, 'Dat hoef ik niet te weten.', 'truus'], ['(Niemand zegt iets.)', 1, 'Nou. Dat hoef ik niet te weten.', 'niemand']]], ['prul', 'Ligt er iets in?'], ['kaat', 'Een mandje. Verder niets.']],
  // Buiten, Prul met zijn lijst. zaak: drie gelijk. half: twee gelijk. Alles anders: bel.
  zaak: { bol: [['prul', 'Zaak gesloten. Het was Bol.'], ['kaat', 'Ik zeg het hem zelf wel. Als hij gegeten heeft.']], joop: [['prul', 'Zaak gesloten. Het was Joop.'], ['kaat', 'Hij zei er niets op.'], ['prul', 'Nee. Dan hoeft er ook niets bij.']], otter: [['prul', 'Zaak gesloten. Het was de otter.'], ['teun', 'En wie gaat het hem zeggen...']] },
  half: { bol: [['prul', 'Zaak gesloten. Het was Bol. Waarschijnlijk.'], ['kaat', 'Schrijf dat er dan bij.'], ['prul', 'Dat past niet meer op de regel.'], ['kaat', 'Dan schrijf je kleiner.']], joop: [['prul', 'Zaak gesloten. Het was Joop. Waarschijnlijk.'], ['kaat', 'Waarschijnlijk?'], ['prul', 'Hij zei er zelf niets op. Dat telt half.']], otter: [['prul', 'Zaak gesloten. Het was de otter. Waarschijnlijk.'], ['teun', 'Ik heb hem half gezien. Met één oog, geloof ik...']] },
  bel: [['prul', 'Dan hangen wij een bel aan zijn deur. Voor zijn eigen rust.'], ['kaat', 'Slaapt hij daar beter van?'], ['prul', 'Wij wel.']],

  // TWEE GLAZEN MELK. De waslijn is weg, binnen brandt een kaars. Truus zit aan tafel. Alles mag hier langzaam.
  melk: [['truus', 'Hang hem maar op. Je weet waar.'], ['truus', 'Dan kan ik ophouden met snurken. Dat is zwaar werk.', [['Sinds wanneer weet je het?', 1, 'Sinds de eerste keer.'], ['(Gaan zitten.)', 1, 'Voor je het vraagt: ik weet het al sinds de eerste keer.']]], ['truus', 'Hij hing recht. Ik hang hem altijd scheef.'], ['gloop', 'Ik dacht dat hij zo netter hing. Waarom zei je niets?'], ['truus', 'Je bracht hem terug.'], ['truus', 'Sindsdien praat Bol tegen me. Hij denkt dat ik zo goed luister.'], ['gloop', 'Ga je hem zeggen dat jij het niet was?'], ['truus', 'Durf ik niet. Ik luister nu echt. Elke dag. Hij praat zo veel, Gloop.']],
  // Ze pakt haar glas met twee handen. Het tikt tegen haar ring. Na de laatste zin blijft alleen het tikken over: E om de voet vast te plakken, of niets doen.
  glas: [['truus', 'Ik lust geen melk.'], ['gloop', 'Waarom neem je het dan?'], ['truus', 'Een warm glas pak je met twee handen. Dan ziet niemand iets.'], ['truus', 'En jij dronk er vier. Op mijn naam. Vier.']],
  // geplakt: eerst een stilte, het tikken is weg. niet: je hebt een tijdje zitten luisteren.
  geplakt: [['truus', 'Dank je.']], nietgeplakt: [['truus', 'Zo klinkt dat. Elke avond.']],
  // Na de vraag kijkt ze in haar glas. Bij de otter een lange stilte tussen de twee zinnen van Truus.
  wiewas: { bol: [['truus', 'Wie heeft het gedaan, vannacht?'], ['gloop', 'Bol.'], ['truus', 'Die gelooft dat ook nog. Dat weet je toch?'], ['gloop', 'Ja.']], joop: [['truus', 'Wie heeft het gedaan, vannacht?'], ['gloop', 'Joop. Hij zei niets terug.'], ['truus', 'Nee. Dat doet hij nooit. Dus dat was makkelijk.']], otter: [['truus', 'Wie heeft het gedaan, vannacht?'], ['gloop', 'Een otter.'], ['truus', 'Een otter.'], ['truus', 'Daar heb je moeite voor gedaan.']], bel: [['truus', 'Wie heeft het gedaan, vannacht?'], ['gloop', 'Ik, denk ik. Ik krijg een bel.'], ['truus', 'Dan draai je er zelf voor op. Dat mag. Eerlijk is het niet.']] },
  // wieook: na 'wiewas'. belna: een ander genoemd en toch de bel. joop: op de steiger noemde je hem niet.
  wieook: { belna: [['truus', 'En wie krijgt de bel?'], ['gloop', 'Ik.'], ['truus', 'Een ander aanwijzen en zelf de bel. Dat is dubbel werk.']], joop: [['gloop', 'Hij weet het nog niet.'], ['truus', 'Morgen wel. En dan zegt hij niets terug.']] },
  // Ze zet haar glas neer.
  krom: [['truus', 'Toen ze jou aanwezen, zei ik alleen dat ik werk had. Dat was krom van me.', [['Kaat weet het, van je hand.', 1, 'Hoe lang al?', 'gezegd'], ['Ik mocht wel mee.', 1, 'Als blaasbalg. Ja.', 'gezwegen'], ['(Niets zeggen.)', 1, '', 'gezwegen']]]],
  // Alleen na 'gezegd'.
  kaatweet: [['gloop', 'Dat zei ze niet. Ze zag dat je lamp stil hing. Goed zo, zei ze.'], ['truus', 'Dan is ze aardiger dan ik dacht.']],
  // Alleen als je in nacht 2 het kaarsje aanstak.
  kaarsje: [['truus', 'Die dinsdag. Dat kaarsje. Dat was Bol ook niet.'], ['gloop', 'Nee. Nog gefeliciteerd.'], ['truus', 'Ik heb het stompje bewaard.']],
  // Opstaan. Ben je buiten, dan hoor je haar echt snurken: heel anders, en veel harder.
  drinkop: [['truus', 'Staat er een kaars voor mijn raam, dan hangt hij buiten.'], ['gloop', 'Dan hoef je niet te snurken.'], ['truus', 'Drink op. Het wordt licht.']],

  // DAG 16. Wie het gedaan heeft. Speel er één. Bol zit op de stoep met een stuk touw om zijn enkel, het luik is dicht.
  nabol: [['bol', 'Eigenlijk was ik het dus. Ik heb er niets van gemerkt.'], ['bol', 'Ik bind vannacht mijn enkel vast aan het bed. Kijk, zo.', [['Ik denk niet dat jij het was.', 1, 'Dat zeg je omdat je aardig bent. Prul heeft het opgeschreven.'], ['Zal ik je knoop nakijken?', 1, 'Graag. Niet te los, alsjeblieft.']]], ['gloop', 'En het luik van vier uur?'], ['bol', 'Dat blijft dicht. Straks doe ik in mijn slaap iets geks in die zakken.'], ['bol', 'Ze zullen wel denken dat ik kwaad ben.']],
  // Joop vist van de kant, zijn boot ligt aan de ketting. Hij groet je gewoon.
  najoop: [['joop', 'Dag, Gloop.'], ['gloop', 'Je boot ligt aan de ketting.'], ['joop', 'Ja. Stevig ding.', [['Dat komt door mij.', 1, 'Het wordt droog vandaag.'], ['Bijten ze hier ook?', 1, 'Nee. Wel een krab.'], ['Waarom zei je niets?', 1, 'Ze hadden het koud.']]], ['joop', 'Ga zitten. Plek zat.']],
  // Het bord "Verboden voor otters" staat bij de steiger. Mina loopt ervoor heen en weer over de rand.
  naotter: [['mina', 'Ik ben de otterwacht. Eén knikker per uur. Eerst betalen.'], ['prul', 'Wij betalen liever achteraf.'], ['mina', 'Dan kijk ik ook achteraf.'], ['prul', 'Eén knikker. Hier.']],
  // Joop is de hele dag bijna vrolijk. Bij zijn laatste zin kijkt hij je net iets te lang aan.
  otterjoop: [['joop', 'Iedereen vraagt naar hem.'], ['gloop', 'Naar de otter?'], ['joop', 'Hoe groot. Hoe bruin.'], ['gloop', 'En wat zeg je dan?'], ['joop', 'Ongeveer zo groot.']],
  // De bel hangt aan je deur, scheef.
  nabel: [['prul', 'En, hangt hij goed? Ik heb hem zelf opgehangen. Truus had geen tijd, zei ze.'], ['gloop', 'Hij hangt scheef.'], ['prul', 'Dat riep ze ook, vanuit haar deur.'], ['gloop', 'Moet hij lang blijven?'], ['prul', 'Twee nachten. Ik slaap hier vlakbij.']],
  // Dag 18, alleen bij twee gelijke namen. Kaat houdt de lijst van Prul vast. Daarna gaan luik, ketting of bord weer weg.
  bewijs: [['kaat', 'Drie plekken, Prul. Hier staan er twee.'], ['prul', 'Die derde wees een andere kant op.'], ['kaat', 'Dan was hij het niet. Streep maar door. Ik wacht wel.']],

  // DE TRAP. Onderaan de heuvel, half het dorp loopt langs. Truus komt gewoon naast je staan.
  trap: [['truus', 'Zes treden. Acht stenen. Kom.'], ['gloop', 'Iedereen kijkt naar ons.'], ['truus', 'Dan zien ze ook dat er nog stenen liggen.']],
  // Dag 16, als de trap ligt. Kaat komt langs met een emmer en loopt daarna door. Ze zegt niet dat ze vannacht in zijn kist keek. Vanaf morgen hangt er een haakje in zijn hol, met zijn deken eraan.
  haakje: [['kaat', 'Hier. Een haakje. Ik had er nog een over.'], ['gloop', 'Ik heb niets om op te hangen.'], ['kaat', 'Nee. Begin maar met een haakje.']],
  // Bij de eerste kromme tree.
  kromtree: [['truus', 'Die is krom.'], ['gloop', 'De steen of de tree?'], ['truus', 'De heuvel.']],
  // Halverwege, alleen na 'gezegd'. Kaat geeft stenen aan. Na de eerste zin wordt het even stil om hen heen. Bij 'gezwegen' geen tekst: Kaat pakt haar de zwaarste steen uit handen.
  links: [['truus', 'Geef maar links aan, Kaat. Rechts trilt.'], ['kaat', 'Links dan. Heb je hem?'], ['truus', 'Heb hem.'], ['kaat', 'Nog drie. En dan ga jij even zitten, want dan mag ik het ook.']],
  // Prul opent de trap, steeds rechts voor en links bijtrekken: alleen beeld, geen tekst, niet in het boekje.

  // AVOND. Het raam van de herberg gaat van binnen open, Truus zit ernaast. Voor haar laatste zin zet Sjaan het glas in de vensterbank. Het raam blijft open.
  raam: [['truus', 'Twee melk.'], ['sjaan', 'Twee? Voor wie is die andere?'], ['truus', 'Voor het raam.'], ['sjaan', 'Heeft het raam ook een rekening?'], ['truus', 'Zet maar op die van mij.'], ['gloop', 'Dank je, Truus.'], ['truus', 'Hij is heet. Twee handen.'], ['gloop', 'Ik heb geen handen.'], ['truus', 'Dan wacht je even.']]
};
D.DOEL.n8 = {
  vel: ['Lees het vel', 'Er hangt iets nieuws bij het raadhuis.'],
  riem: ['Ga langs bij Truus', 'Er danst licht achter haar raam.'],
  rek: ['Oefen buiten', 'Hou Shift vast en loop weg. Laat dan los.'],
  lantaarns: ['Hang drie lantaarns op', 'Bakkerij, kippenhok, steiger. Rek naar achteren en laat los.'],
  haan: ['Hang drie lantaarns op', 'De haan zit op de haak. Hij schrikt pas als er iets langs vliegt.'],
  n8Hoed: ['Leen de hoofddoek', 'Hij hangt achter de smederij te drogen. Wel wat hoog.'],
  n8Meld: ['Meld je als Truus', 'De ploeg vertrekt pas als jij er bent. Kijk eerst wat er in je buik zit.'],
  n8Plek: ['Geef Kaat een naam', 'Kaat gelooft wat ze ziet liggen. Sta je stil, dan staat iedereen stil.'],
  n8Steiger: ['Geef Kaat een naam', 'Onder de planken ziet niemand je.'],
  n8Kruip: ['Zorg dat er iemand in bed ligt', 'De doek blijft in de deur. De rest van jou niet.'],
  n8Adem: ['Slaap', 'Bobbel ademt voor. Hou W vast als zijn buik omhoog gaat.'],
  n8Terug: ['Breng de hoofddoek terug', 'Er brandt een kaars bij Truus.'],
  trap: ['Leg de trap naar de heuvel', 'Elke steen kan liggen of staan. Spring in de lucht en hij kantelt in je buik.'],
  raam: ['Ga naar de herberg', 'Er gaat een raam open.']
};
D.BOEK.n8 = {
  vis: '"Zo betaalt hij. Door het luik."  Bol, over de vis van Joop', deeg: '"Eén golf en ik ben deeg."  Bol, over het water', ladder: '"Op tree elf, en maar snurken."  Kaat, over Bol', ei: '"En weer een leeg ei, met een gaatje."  Kaat', otter: '"Otter. Elk jaar."  Joop',
  zaakbol: '"Zaak gesloten. Het was Bol."  Prul', zaakjoop: '"Zaak gesloten. Het was Joop."  Prul', zaakotter: '"Zaak gesloten. Het was de otter."  Prul', bel: '"Voor zijn eigen rust."  Prul',
  briefje: '"Praat er niet over."  Kaat, met het briefje dicht', recht: '"Hij hing recht."  Truus'
};
D.LOS.n8 = {
  // het vel op het raadhuis, vier regels onder elkaar
  vel1: 'ZOEKPLOEG. Er komt \'s nachts iets nats binnen.', vel2: 'Vanavond, tien uur. Bakkerij, kippenhok, steiger.', vel3: 'Daarna volgen wij de hond. Vier man, ieder een eigen lamp.', vel4: 'Prul, Kaat, Teun, Truus.',
  // dag 15, bij het schieten. muur: Bol. hooi: Kaat, je hebt een kip op je hoofd. plons: Joop. vogel: Gloop, na vijf keer mis.
  muur: 'Doet dat pijn? Het klinkt alsof het pijn doet.', hooi: 'Die kip hoort in het hok. Jij niet.', plons: 'Water is die kant. Gevonden.', vogel: 'Dag, vogel. Blijf even zo zitten.',
  // Kaat noemt wat er ligt, in haar lamp. Alleen wat er echt ligt. niets: er ligt niets meer.
  ziet: { spoor: 'Een spoor, door de kier.', plekken: 'Twee plekken, daarboven.', sleep: 'Een natte streep, het water in.', vis: 'Een vis.', touw: 'Een stuk touw.', meel: 'Meel.', schaal: 'Een leeg ei, met een gaatje.', joop: 'En Joop.', klodder: 'Een roze klodder, aan de muur.', niets: 'Niets. Alleen vloer.' },
  // Truus vraagt wie het deed, Gloop noemt wie hij aanwees. A, b en c zijn de namen. bel: niemand twee keer. Speelt samen met G.n8.wiewas
  wieook: { bel: { 1: 'A, zei ik. Eén keer.', 2: 'A of b. Het lag eraan waar je keek.', 3: 'A, b of c. Elke plek een ander.' }, eens: { bol: 'Eén keer Bol.', joop: 'Eén keer Joop.', otter: 'Eén keer een otter.', gloop: 'Eén keer mezelf.' }, twee: { bol: 'En twee keer Bol.', joop: 'En twee keer Joop.', otter: 'En twee keer een otter.' }, stil: 'Hij zei niets terug.' },
  // briefje aan de knijper
  knijper: '"Kaat praat. Jij niet."',
  // nacht. teun: zijn lamp schijnt op je nek van drie meter. tenen: Kaat, oogje. bleek: Kaat, drie oogjes. vis: Kaat, de kippen eten hem op. kaal: Prul, otter te lang boven.
  teun: 'Ik droom weer...', tenen: 'Truus, sta je op je tenen?', bleek: 'Je ziet bleek, Truus. Ga even zitten.', vis: 'Wat eten ze daar? Het kraakt.', kaal: 'Hij is kaal.',
  // het hol. plint: Kaat, licht op je lijf. koud: Kaat, drie keer fout geademd, ze trekt de deken hoger. echo: Teun. schoen: Prul, buiten. blaf: Kaat, drie oogjes.
  plint: 'Er loopt iets langs de plint.', koud: 'Hij is koud.', echo: 'Mooi. Een echo...', schoen: 'Het gaat er niet af. Kaat? Het gaat er niet af.', blaf: 'Bobbel, stil. Er ligt hier iemand te slapen.',
  // dag 16. bord bij de steiger. rinkel: de bel aan je deur.
  bord: 'Verboden voor otters.', rinkel: 'rinkel',
  // de trap. tok: goede tree. scheef: Truus, als alles recht is. teunstruikel, minaspring en prulpardon: elke dag bij een kromme tree.
  tok: 'tok', scheef: 'Zo. Anders gelooft niemand dat wij het waren.', teunstruikel: 'O. Die was er gisteren ook...', minaspring: 'Deze sla ik over. Daarom ben ik eerder boven.', prulpardon: 'Pardon.'
};
