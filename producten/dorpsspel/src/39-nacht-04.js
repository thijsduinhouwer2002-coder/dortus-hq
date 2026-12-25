// Dag 7, nacht 4 en dag 8. Teun, die niet weet wat hij gemist heeft, en Truus, die weet wat ze niet meer kan.
// Bron: inhoud/bouwklaar/N4.md. Ramen, tijden, oplossing, briefje en logboek zijn gelijk gebleven, de zinnen zijn nieuw.
// Deze nacht kost niets oogjes, dus elke keuze is 1. log_pand, log_ruil, log_sjaan_rivier, bel, beugel en deken komen uit wat je doet, niet uit een keuze hieronder.
// WEL ANDERS DAN N4.md: Gloop vraagt aan het raam naar het bord bij zijn kruk. En: Kaat praat aan de deur niet rechtstreeks met Teun. Dat doen ze al drie jaar niet, en nacht 5 gaat daarover.
// NIEUW IN BEELD (naast de lijst in N4.md): het bord van je kruk dat Sjaan op de vensterbank zet, een ruitje in de deur van Kaat, een speld op het vest van Teun.
D.GESPREK.n4 = {
  // DAG 7. Onder de molen. Drie wieken met doek, een kaal. Teun zit eronder. Bij zijn laatste zin loopt er een golf door het graan.
  zeil: [['teun', 'Met drie zeilen hangt hij scheef. Dan draait hij een halve slag en dan stopt hij. Net als...'], ['gloop', 'Net als jij?'], ['teun', 'Ik wou zeggen: net als een oude klok. Maar jij mag ook.'], ['gloop', 'Kun je geen nieuw zeil kopen?'], ['teun', 'Van het geld van het meel. Dat heb ik zodra hij draait. Daar zit ik nu al de hele ochtend over...'], ['gloop', 'Ik kan bol staan. Als een zeil.'], ['teun', 'Zou je dat willen doen? Kijk dan wel naar het graan, daarginds. Als dat plat waait, komt er een vlaag aan.']],
  // Drie zakken vol. Teun staat ernaast, rechtop, met meel in zijn haar.
  zakken: [['teun', 'Drie zakken! En ik heb ze alle drie vol zien worden. Van onder tot boven.'], ['teun', 'Dat moet jij straks maar vertellen. Mij geloven ze niet, als ik zeg dat ik wakker was.'], ['gloop', 'Mij geloven ze ook niet.'], ['teun', 'O ja. Dan vragen we het aan de zakken. Die waren er alle drie bij...'], ['teun', 'Je kunt daar niet elke dag blijven hangen. Er moet een beugel in, dan houdt nieuw doek ook.'], ['gloop', 'Maakt Truus die?'], ['teun', 'Morgen, zegt ze. En de volgende dag zegt ze het weer. Ik durf het haast niet meer te...']],
  // Boven, langs de trap, bij de kijker.
  kijker: [['teun', 'Kijk er maar door. Voorbij de rivier zit hij vast. Niet trekken, dan heb je hem in je...'], ['gloop', 'Ik zie geen gezichten. Alleen zwarte poppetjes.'], ['teun', 'Ja, het is ver. Mijn vader wist toch altijd wie het was.'], ['gloop', 'Hoe deed hij dat?'], ['teun', 'Dat vroeg ik ook. Kijk maar, zei hij. En dat was dan ons gesprek voor die week.'], ['teun', 'Neem rustig de tijd. Ze lopen niet weg. Prul wel, maar die komt altijd weer terug.']],
  // De muts waait de vijver in, Kaat zet iets op Bols hoofd, en dan hangt er een laken voor. Daarna kiest de speler uit zes namen (stempels, geen keuzelijst).
  laken: [['teun', 'Daar gaat de muts van Bol. Zo de vijver in. En morgen is hij verkouden...'], ['teun', 'Wie is dat nou, daar achter het laken?']],
  // Het laken waait opzij. goed = de speler koos Bol, mis = elke andere naam.
  lakenweg: { goed: [['teun', 'O. Ik had Kaat gezegd.']], mis: [['teun', 'Bol! Ik had het ook mis, hoor. Dat komt door die hoed.']] },
  // Vlak daarna, in de verte bij de waslijn, door de kijker gezien.
  strohoed: [['kaat', 'Eén dag, Bol. Ik heb er twee, dus ik merk het als er een weg is.'], ['bol', 'Staat hij me een beetje?'], ['kaat', 'Hij houdt de zon eruit. Verder zeg ik er niets over.']],
  // Je hoort tik, sleep, tik op de trap. Prul komt boven met een dik boek en moet even bijkomen.
  wacht: [['prul', 'Wat een trap. Wij hebben elke tree gevoeld.'], ['prul', 'Er wordt \'s nachts te veel gelopen in dit dorp. Er wordt zelfs op deuren geschreven.'], ['teun', 'Ik loop bijna nooit, hoor. Ik zit meestal...'], ['prul', 'Daarom. Jij houdt vannacht de wacht. Elk uur schrijf je op wie je waar ziet.'], ['teun', 'Op het feest had ik ook de wacht.'], ['prul', 'Precies. Ervaring.'], ['prul', 'Om vijf uur komen wij het boek lezen. Ik dus. Verder staat er niemand zo vroeg op.']],
  // Prul is weg. Teun legt het boek neer alsof het heet is.
  gebeld: [['teun', 'Ik heb gebeld, die nacht van het feest. Dat neem ik aan.'], ['teun', 'Iedereen zegt dat je de bel niet hoorde door de storm. Dan zal het wel zo...'], ['gloop', 'Weet je het niet meer?'], ['teun', 'Nee. En jij? Weet jij alles nog, van die nacht?', [['Nee. Ik sliep.', 1, 'Dat zeg jij gewoon. Hardop. Hoe doe je dat?'], ['Het begin wel.', 1, 'Ik ook. Er was taart. Ik had een stuk met een roosje.'], ['(Niets zeggen.)', 1, 'Ja. Zo zeg ik het ook altijd.']]], ['teun', 'Als ik vannacht weer wegzak, weet Prul het ook. Dan vragen ze me nooit meer voor...'], ['gloop', 'Waarvoor?'], ['teun', 'Voor iets.'], ['gloop', 'Ik kom vanavond wel even kijken.'], ['teun', 'Niet kloppen, dan schrik ik wakker. O. Nee. Juist wel kloppen.']],

  // NACHT 4. Teun slaapt in zijn stoel, zijn pet met een touwtje aan een bel. De bel is net gegaan en hij slaapt door. Je pakt de pet, de bel gaat weer.
  pet: [['teun', 'Alles rustig.'], ['gloop', 'Ga maar slapen, Teun. Ik kijk wel.']],
  // Door de kijker. Bobbel trekt je deken achteruit over het plein, draait twee rondjes bij de put en gaat erop liggen. Lange stilte tussen de zinnen.
  deken: [['gloop', 'Dat is mijn deken.'], ['gloop', 'Hij slaapt al. Laat maar.']],
  // AANBELLEN, met de pet op. Hooguit twee deuren. Raadhuis en smederij hebben geen gesprek, zie D.LOS.
  // Dichte pand. Het licht gaat uit en dan pas komt de stem. In beeld heet hij "Stem", zonder portret.
  belpand: [['prul', 'Er is hier niemand.']],
  // Herberg. Wim doet open met de doktershoed op, vingers aan zijn pols.
  belherberg: [['wim', 'Teun. Jij bent wakker. Sinds wanneer?', [['Dat weet ik niet precies...', 1, 'Dat hoor ik vaker. Als het pijn gaat doen, kom je maar langs.'], ['Sinds net.', 1, 'Hou dat vol. Nee, niet gaan zitten. Dan ben ik je weer kwijt.'], ['Ik zoek Sjaan...', 1, 'Dan ben je te laat. Of te vroeg, dat ligt eraan.']]], ['wim', 'Ze is even naar haar reigers. Ik pas zolang op de bar.'], ['wim', 'Het loopt goed. Ik heb één glas water verkocht, aan mezelf.']],
  // Bakkerij. Truus met de koksmuts op, half achter de deur. In beeld heet ze "Stem". Na het antwoord kijkt ze lang naar je pet.
  belbakkerij: [['truus', 'Dicht.', [['Goedenacht, Bol.', 1, 'Goedenacht.'], ['Truus?', 1, 'Zie je de muts niet?'], ['Ik kwam voor brood...', 1, 'Vier uur. Luik.']]], ['truus', 'Je pet zit recht.'], ['truus', 'Dat is niks voor jou. Welterusten, Teun.']],
  // Kaat blijft binnen en praat door het ruitje. Ze zegt niets tegen Teun zelf, dat hoort zo. De honderdtwaalf kent de speler van de wandeling in nacht 3. Niets uitleggen.
  belkaat: [['kaat', 'Ik zie een pet. Met die pet praat ik niet.', [['Dag, Kaat.', 1, 'Honderdtwaalf. Dat moet ik nu dus onthouden.'], ['Ik wou alleen even...', 1, 'Nog steeds geen hele zin. Dat kon hij vroeger ook al niet.'], ['(Blijven staan.)', 1, 'Het tocht hier. Dat zeg ik tegen de deur.']]], ['kaat', 'Als iemand Teun ziet: het is hier rustig. Dat kan hij opschrijven.']],
  // VIJF UUR. Jij ligt onder een lege meelzak en ziet alleen lakschoenen en het boek. Teun schrikt wakker van de duw, of van Bobbel.
  vijfuur: [['teun', 'Alles rustig.'], ['prul', 'Dat lezen wij liever zelf.']],
  // Hangt af van wat er bij het dichte pand staat: prul, ander, leeg.
  lezen: {
    // Eerst een lange stilte. Na zijn laatste zin scheurt hij de bladzijde eruit, met een hand die niet helemaal rustig is.
    prul: [['prul', 'Heb jij dit geschreven?'], ['teun', 'Dat moet wel. Er was hier verder niemand.'], ['prul', 'Er zit een vlek op. Jammer. Zo kan het niet bewaard worden.'], ['teun', 'Ik zie geen vlek.'], ['prul', 'Die zit aan de achterkant.']],
    // Zijn eerste zin komt te snel.
    ander: [['prul', 'Kijk aan. Dat is duidelijk. Dat hadden wij niet durven hopen.'], ['teun', 'Hopen?'], ['prul', 'Vrezen. Wij hadden het niet durven vrezen.']],
    leeg: [['prul', 'Dichte pand, geen bericht. Uitstekend gewaakt.'], ['teun', 'Dank je. Ik heb ook echt niets gezien.'], ['prul', 'Dat bedoelen wij.']] },
  // Komt erna als Bol in de smederij staat (bol), of alleen Truus in de bakkerij (truus). Staan ze er allebei, dan bol.
  ruil: {
    bol: [['prul', 'En hier. Smederij: Bol. In haar bed? Bol?'], ['teun', 'Mag dat niet?'], ['prul', 'Jawel. Wij vertellen het aan niemand. Hooguit aan Wim.']],
    truus: [['prul', 'Bakkerij: Truus. Wat doet Truus nou bij een oven?'], ['teun', 'Warm worden?'], ['prul', 'Wij vertellen het aan niemand. Hooguit aan Wim.']] },
  // Prul is weg. Teun kijkt naar de meelzakken, dus naar jou. Na de laatste zin een lange stilte. Gloop zegt niets terug.
  meelzakken: [['teun', 'Goedemorgen, zakken.'], ['teun', 'Het stond in mijn boek. Dan heb ik het gezien.'], ['teun', 'Een hele nacht wakker, en ik weet er niks meer van.'], ['teun', 'Was het mooi?']],

  // DAG 8. Bij het dichte pand. Vier nieuwe planken, scheef. Prul verstopt zijn hand te laat.
  duim: [['gloop', 'Je duim is blauw.'], ['prul', 'Bestuurswerk.'], ['gloop', 'Doet het pijn?'], ['prul', 'Ja. Wij hebben er vanochtend al drie keer op geblazen.']],
  // Wat je pen heeft gedaan. Een van deze, naar log_pand. sjaanweg en ruil komen er los bij, naar log_sjaan_rivier en log_ruil.
  ochtend: {
    prul: [['teun', 'Er is een bladzijde uit mijn boek. Prul had hem nodig. Voor een vlek, geloof ik.'], ['gloop', 'Weet je nog wat erop stond?'], ['teun', 'Nee. Maar het was heel netjes geschreven. Dat zag ik nog net...']],
    // Ze blijft vegen terwijl ze praat. Ze gaat een week niet naar de rivier.
    sjaan: [['sjaan', 'Heb je het al gehoord? Ik breek in. Zie jij mij door zo\'n kier passen?'], ['gloop', 'Het spijt me.'], ['sjaan', 'Hoezo? Heb jij het dan opgeschreven?', [['Het is het boek van Teun.', 1, 'Van Teun, ja. En die geef ik al jaren soep.'], ['(Niets zeggen.)', 1, 'Nou, kijk niet zo. Heb je wel gegeten?']]], ['sjaan', 'Ik blijf deze week maar binnen. Dan kunnen ze me tenminste vinden.']],
    // De speld zit op zijn vest, en zakt mee als zijn hoofd zakt.
    leeg: [['teun', 'Kijk. Een speld, van Prul. Voor waakzaamheid.'], ['gloop', 'Hij glimt mooi.'], ['teun', 'Hij prikt ook. Elke keer als ik weg... au.'], ['teun', 'Daar heb je het al.']],
    kaat: [['prul', 'Er staat in het boek dat jij in het dichte pand was, Kaat.'], ['kaat', 'Ik was thuis. Honderdtwaalf. Tel maar na.'], ['prul', 'Honderdtwaalf wat?'], ['kaat', 'Wil je dat echt weten, Prul?'], ['prul', 'Nee. Nee, dank je.']],
    truus: [['prul', 'Volgens het boek heb jij ingebroken, Truus.'], ['truus', 'Dan hing die deur nu recht.'], ['prul', 'Dat is geen bewijs.'], ['truus', 'Nee. Maar kijk er eens naar.']],
    bol: [['prul', 'Jij was vannacht in het dichte pand, Bol. Zegt het boek.'], ['bol', 'Ik? Ik durf er overdag niet eens langs! Ik lag gewoon in bed. Nou ja. In een bed.'], ['prul', 'Een bed?'], ['bol', 'Wil je een broodje? Ze zijn nog warm.']],
    wim: [['prul', 'Wim, je bent gezien in het dichte pand.'], ['wim', 'Sinds wanneer kan ik op twee plekken zijn? Dat zou veel schelen.'], ['prul', 'Dus je ontkent het.'], ['wim', 'Ik heb vannacht op een lege bar gepast. Laat die duim eens zien.']] },
  // Alleen als je haar stempel bij de rivier zette. Zij liegt hier, en de speler weet dat. Gloop staat erbij en zegt niets.
  sjaanweg: [['prul', 'Jij staat bij de rivier, Sjaan. In het boek dan. Waar was jij om één uur?'], ['sjaan', 'In mijn bed, waar anders?'], ['prul', 'Dat had de wacht dan moeten zien.'], ['sjaan', 'Mijn slaapkamer zit aan de achterkant. Wil je mee naar boven om te kijken?'], ['prul', 'Wij geloven het zo ook wel.']],
  // Bij de bakkerij, als het hele dorp het van Prul heeft. Ze staan een armlengte van elkaar.
  ruilpraat: [['bol', 'Iedereen kijkt naar me! Ik sliep, en zij kneedde. Meer was het eigenlijk niet.'], ['truus', 'Hij snurkt.'], ['bol', 'Dat kun jij niet weten. Jij was in de bakkerij.'], ['truus', 'Daar hoorde ik het.'], ['bol', 'O. Was het brood wel goed?'], ['truus', 'Het brood was recht.']],
  // Bij de put. Bobbel ligt op de deken. Bij "Alleen de deken" aait Kaat hem, en ze kijkt er een andere kant bij op.
  dekenkaat: [['kaat', 'Dus de hond doet dat.'], ['gloop', 'Ja. Hij loopt achteruit. Dat trekt makkelijker, denk ik.'], ['kaat', 'Goed. Dan streep ik die deken door.'], ['kaat', 'Alleen de deken, Gloop. De rest blijft staan.'], ['gloop', 'Zal ik hem eens wassen?'], ['kaat', 'De deken of de hond? Doe ze maar allebei.']],
  // Onder de molen.
  vraagbeugel: [['teun', 'Zou jij bij Truus willen vragen naar die beugel? Tegen jou zegt ze misschien geen "morgen".'], ['gloop', 'Wat zegt ze dan?'], ['teun', 'Overmorgen...']],
  // Voor de smederij. Koud vuur. Truus met haar armen over elkaar. Na haar laatste zin blijft Gloop staan. Ze pakt de hamer met rechts, en hij valt voor zijn neus.
  morgen: [['truus', 'Morgen.'], ['gloop', 'Ik heb nog niets gevraagd.'], ['truus', 'Beugel. Voor Teun. Morgen.'], ['gloop', 'Dat zei je tegen hem ook.'], ['truus', 'Klopt.']],
  // Hij spuugt de hamer uit bij haar hand. Ze houdt haar rechterhand vast met haar linker. Na de eerste zin een lange stilte. Gloop vraagt niets over de hand.
  hamer: [['truus', 'Niets zeggen.'], ['truus', 'Eerst was het koffie. Toen spijkers. Nu dit.'], ['gloop', 'Ik kan me om een steel wikkelen.'], ['truus', 'Je hebt geen arm.'], ['gloop', 'Nee. Maar jij hebt er nog een.'], ['truus', 'Hou je vast. Ik maak vuur.']],
  // Na drie rondes. Ze houdt de beugel tegen het licht.
  beugel: { recht: [['truus', 'Recht.'], ['truus', 'Ik heb twee keer gekeken. Hij blijft recht.']], bijna: [['truus', 'Bijna recht. Dat ziet alleen een smid.'], ['truus', 'En die houdt haar mond.']], krom: [['truus', 'Krom. Maar hij past.'], ['truus', 'Teun ligt er toch schuin onder.']] },
  // Direct erna. Voor haar laatste zin veegt ze een schoon aambeeld schoon. Dan legt ze het briefje neer en komt het groot in beeld (D.LOS.n4.briefje).
  glas: [['truus', 'Die avond stond ik buiten. Ik kon mijn glas niet stilhouden.'], ['gloop', 'Waarom zei je dat tegen niemand?'], ['truus', 'Een smid met één hand. Wie koopt daar iets van?'], ['gloop', 'Teun. Vandaag.'], ['truus', 'Dat ijzer was wel van mij. Hier.']],
  // Na het briefje. Niemand zegt iets over het handschrift. De tekenaar geeft de g in "Leg" een krul.
  briefje: [['gloop', 'Van wie is dit?'], ['truus', 'Geen naam. Wel geld. Ik dacht dat het voor het feest was.'], ['gloop', 'Ik vertel het aan niemand, van je hand.'], ['truus', 'Goed. En zeg tegen Teun dat hij mag komen betalen.']],
  // Alleen als de speler op dag 3 de hoepel vond. Komt na briefje.
  hoepel: [['gloop', 'En die onder de goot?'], ['truus', 'Dat was de mislukte.']],
  // Eind van de middag. De beugel zit erin, vier wieken met doek. Teun kijkt omhoog, Gloop staat naast hem. Na zijn laatste zin gaat hij liggen en zet hij zijn pet over zijn ogen.
  draait: [['teun', 'Hij draait. En jij staat gewoon naast me.'], ['gloop', 'Het is raar om te zien. Ik weet nog hoe het daarboven was.'], ['teun', 'De hele nacht gewaakt, en nu dit. Zou ik dan even mogen...'], ['gloop', 'Ja. Nu mag het.']],
  // AVOND. Een luikje in het raam van de herberg gaat open, buiten staat een krat. Binnen zie je zijn kruk, met een leeg bord ervoor.
  // Dat bord staat er elk uur in nacht 4. Voor haar laatste zin loopt ze naar de bar, pakt precies dat bord en zet het vol voor Gloop op de vensterbank. Neem daar de tijd voor.
  krat: [['sjaan', 'Vraag je het vandaag niet?'], ['gloop', 'Mag ik naar binnen?'], ['sjaan', 'Nog niet, nee. Maar zie je die krat? Die heb ik daar niet voor de sier neergezet.'], ['gloop', 'Er staat een bord bij mijn kruk. Wie eet daar?'], ['sjaan', 'Niemand. Ik dek elke avond per ongeluk voor één te veel.'], ['sjaan', 'Vanavond komt dat bord eindelijk van pas. Eet nou maar.']],
  // In plaats van krat, als log_pand sjaan is. Het luik blijft dicht, de soep staat buiten op de stoep. De avond erna speelt krat alsnog.
  luikdicht: [['gloop', 'Sjaan? Dank je wel voor de soep.'], ['sjaan', 'Eet hem maar buiten op. Wie weet wat ze anders weer opschrijven?']]
};
D.DOEL.n4 = {
  zeil: ['Hang aan de kale wiek', 'Houd spatie vast en je staat bol: dan vang je wind. Los is plat, dan draait hij rustiger. Buigt het graan, dan komt er een vlaag.'],
  kijker: ['Kijk door de kijker', 'Zes mensen. Blijf bij ieder even hangen.'],
  laken: ['Wie staat er achter het laken?', 'Kies een naam. Het laken waait zo weer weg.'],
  waak: ['Teun moet wakker blijven', 'Vannacht, in de molen. Hij heeft zelf niet veel vertrouwen in het plan.'],
  n4Pet: ['Leen de pet van Teun', 'Er zit een bel aan. Die is bedoeld om Teun wakker te maken.'],
  n4Kijk: ['Kijk door zes ramen', 'De tijd gaat pas verder als jij de zandloper omdraait. Terug kan ook.'],
  n4Schrijf: ['Schrijf op wie waar was', 'Wat je niet weet, mag leeg blijven. Om vijf uur komt Prul.'],
  n4Bel: ['Bel ergens aan', 'Twee keer, meer niet. Met de pet op ben je Teun.'],
  n4Terug: ['Geef de pet terug', 'Er komt iemand de trap op. Er ligt een lege meelzak.'],
  n4Duw: ['Maak Teun wakker', 'De bel helpt niet. Een duw tegen de stoel misschien wel.'],
  dekenput: ['Je deken ligt bij de put', 'Er ligt een hond op. Je mag hem pakken, of laten liggen.'],
  beugel: ['Haal de beugel bij Truus', 'Ze zegt morgen. Blijf toch even staan.'],
  hamer: ['Geef Truus de hamer aan', 'Hij ligt voor je neus.'],
  smeed: ['Sla op de tik van Truus', 'Haar voet geeft de maat aan. Omhoog, en op de tik laten vallen.'],
  hang: ['Breng de beugel naar Teun', 'Dan hoef je er zelf niet meer aan te hangen.'],
  krat: ['Ga langs bij de herberg', 'Er staat een krat onder het raam.']
};
D.BOEK.n4 = { rustig: '"Eén uur, rustig."  Het logboek, nacht van het feest', pand: 'Er brandde licht in het dichte pand.', deken: 'Bobbel had mijn deken.', briefje: '"Zes hoepels van ijzer, aan elkaar."  Een briefje, van Truus' };
D.LOS.n4 = {
  // aan de wiek, allemaal Teun
  vlaag: 'Het graan buigt, Gloop! Daar komt hij!', goed: 'Hoor je dat geratel? Heerlijk is dat...', snel: 'Hij piept! Doe eens wat minder bol!', staat: 'Hij staat stil. Zo zie ik er dus uit.', vijver: 'Ben je nat geworden? O. Dat was je al.', hooi: 'Daar lig ik ook weleens. Links zit een kuil.', trog: 'Blijf zitten. Ik klop je zo uit.',
  // Teun, als een schaduw in het boekje springt
  zagTruus: 'Zo klopt ze ook op mijn deur.', zagBol: 'Er ligt daar helemaal geen deeg. Dat is een hek.', zagPrul: 'Die hoed is hem te groot. Al zeven jaar...', zagSjaan: 'Wat ze daar veegt, was gisteren al schoon.', zagLicht: 'Daar staat een lampje op de grond. Wie zet dat daar nou...', zagWim: 'Zo zit ik ook vaak. Alleen dan met mijn ogen...', zagKaat: 'O. Dat is Kaat. Draai maar even door.',
  // Bol, begin van de avond, voor de bakkerij. De muts is terug, dus vannacht kan hij weer op
  muts: 'Mijn muts hangt boven de oven. Er zat een kikker in!',
  // nacht 4. bel = Teun in zijn slaap. feest = de oude bladzijde, elke regel lichter van inkt
  bel: 'Ik ben er. Ik ben er...', feest: ['Nacht van het feest.', 'Elf uur, rustig.', 'Twaalf uur, rustig.', 'Eén uur, rustig.'],
  deurraadhuis: 'Er doet niemand open. Hij draait zich niet eens om.', deursmederij: 'Niet kloppen. Hij slaapt. T.',
  // dag 8. dekenlaat en dekenpak zijn van Gloop
  dekenlaat: 'Hou maar. Jij ligt er al op.', dekenpak: 'Sorry, Bobbel. Je mag er straks wel bij.',
  // smeden, allemaal Truus. voet = ronde 1, neurie = ronde 2, stil = ronde 3, als zij het ijzer op jouw maat schuift
  voet: 'Let op mijn voet.', rand: 'Links.', laat: 'Krom.', rust: 'Daar niet.', neurie: 'Ik neurie niet.', stil: 'Ga door.', vuur: 'Terug in het vuur.',
  // het briefje, groot in beeld, vier regels
  briefje: ['Zes hoepels van ijzer, aan elkaar.', 'Licht, maar sterk.', 'Leg het onder de brug.', 'Praat er niet over.'],
  // vanaf dag 8 op het plein. Truus groet hardop, waar anderen bij zijn
  groet: 'Dag, Gloop.', groetBol: 'Zei Truus nou zomaar dag?', hand: 'Niet verder vertellen.',
  // Teun over de beugel, vanaf dag 8
  beugelrecht: 'Zo stil heeft hij nog nooit gedraaid. Je zou erbij...', beugelbijna: 'Eén tikje per rondje. Dat is best gezellig.', beugelkrom: 'Hij hobbelt. Net een wieg...'
};
