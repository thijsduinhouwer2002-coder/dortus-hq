// Dag 9, nacht 5 en dag 10. Kaat en Teun, die al drie jaar via een ander met elkaar praten. Nu ben jij die ander.
// Bron: inhoud/bouwklaar/N5.md. Raadsel, trekjes, aanwijzing, oogjes en citaten zijn gelijk gebleven, de zinnen zijn nieuw.
//
// DRIE TREKJES, NIET BREKEN. Ze gelden overdag net zo goed als 's nachts.
//   Teun: ogen wijd open = niet waar, half dicht = waar. Zuchten betekent niets.
//   Bol: zegt "echt" = niet waar. In dit hele bestand zegt hij het nergens als het wel waar is. "Eigenlijk" en kneden betekenen niets.
//   Prul: trekt zijn handschoen strak = niet waar. Zijn hoed omhoog duwen betekent niets.
//
// Vierde deel van een keuze = wat het spel onthoudt. kar_dank: ja, nee, stil.  muts: grap, muts, stil.  speel, zit = meedoen of niet.  zitten = Bol krijgt morgen een stoel.
// {uren} = verschil met acht bonen, in letters: "één", "twee", tot en met "acht".
// Nieuw in beeld, naast de lijst in N5.md: stoel achter het raam van de bakkerij (dag 11), Bol zonder muts, drie zakken meel, het hars van Mina.
D.GESPREK.n5 = {
  // DAG 9. Ochtend, bij het raam van de bakkerij. Gloop tikt met het brood tegen de vensterbank: het klinkt als een deur.
  brood: [['bol', 'Deze is voor jou. Vers. Echt vers.'], ['gloop', 'Hij klinkt als een deur.'], ['bol', 'Dat is de korst. Heb jij tanden?'], ['gloop', 'Nee.'], ['bol', 'Dan merk je er ook niks van. Nou ja. Geef maar terug. Je keek zo blij, toen durfde ik het niet te zeggen.']],
  // Bij het grote hok op de akkers. Kaat aan de ene kant van de kar, Teun aan de andere kant tegen het wiel, ogen dicht.
  hok: [['kaat', 'Drie gaten in het dak, en negen natte kippen. Die kijken mij aan alsof ik het heb laten regenen.'], ['kaat', 'Zeg tegen Teun dat zijn kar voor de deur van het hok staat.'], ['gloop', 'Hij zit aan de andere kant van die kar. Hij kan je horen.'], ['kaat', 'Dat weet ik. Zeg het toch maar.']],
  // Je tikt Teun aan. Zijn ogen schieten wijd open, er zit stro op zijn wang. Bij de laatste zin zijn ze weer half dicht. Daarna schuift hij de kar een meter op.
  teunkar: [['teun', 'Ik sliep niet.'], ['gloop', 'Er zit stro op je wang.'], ['teun', 'Wat zei ze nou? Ik hoorde haar wel, maar ik wist niet of het voor mij...', [['Je kar staat voor de deur.', 1, 'Zeg maar dat ik dat... ja. Hij gaat al opzij.'], ['Ze is blij met de planken.', 1, 'Zei ze dat? Nee, hè? Aardig van je. Ik zet de kar wel vast opzij.'], ['Vraag het haar zelf eens.', 1, 'Dat deed ik vorig jaar. Toen ging ze de kippen tellen. Ik zet hem wel opzij.']]]],
  // Teun zucht bij de eerste zin, niet bij de derde. Beide keren ogen half dicht. Kaat telt met haar duim. Iedereen kan zien dat het droog is.
  planken: [['teun', 'Zeg maar dat het drie planken zijn. Ze telt ze toch na.'], ['kaat', 'Drie. Zeg maar dat het klopt.'], ['teun', 'Het is droog buiten. Zeg dat ook maar. Dan kan ze aan het dak beginnen.'], ['kaat', 'Ik sta buiten, Gloop. Dat had ik gezien.'], ['gloop', 'Moet ik dat ook doorgeven?'], ['kaat', 'Nee. Dat laatste niet.']],
  // Niet verplicht. Als je Kaat nog eens aanspreekt.
  drieKaat: [['gloop', 'Waarom praat je niet gewoon met Teun?'], ['kaat', 'Dat is van drie jaar geleden.'], ['gloop', 'Is het dan niet over?'], ['kaat', 'We zouden het uitpraten als de oogst binnen was. Er is altijd weer een oogst.']],
  // Niet verplicht. Als je Teun nog eens aanspreekt. Ogen half dicht.
  drieTeun: [['gloop', 'Weet jij waarom Kaat niet met je praat?'], ['teun', 'Dat weet zij beter.'], ['gloop', 'Vind je het erg?'], ['teun', 'Zij kon altijd zo goed mopperen op het weer. Dat doe ik nu zelf. Maar dan val ik...']],
  // Prul komt aanlopen. Bij "niet bang" trekt hij zijn handschoen strak en stapt achteruit. Bij "schrijven het op" duwt hij zijn hoed omhoog, en hij schrijft het ook op.
  keuren: [['prul', 'Goedemorgen. Wij komen het dak keuren.'], ['gloop', 'Pas op, ze lopen los.'], ['prul', 'Wij zijn niet bang voor kippen.'], ['gloop', 'Je staat nu wel in de kolen.'], ['kaat', 'Drie gaten, Prul. Meer valt er niet te keuren. Uit mijn kolen.'], ['prul', 'Drie gaten. Wij schrijven het op.']],
  // Naast het hok. Mina geeft een klont hars. Voor "O." slikt Gloop hem door.
  hars: [['mina', 'Hars. Dat plakte onder mijn tafel, al sinds de winter. Nu mag jij het.'], ['gloop', 'Wat moet ik ermee?'], ['mina', 'Aan het plafond hangen. Als je maar niet slikt.'], ['gloop', 'O.'], ['mina', 'Heb je het doorgeslikt? Goed, dan zit het tenminste ergens. Loop eens tegen die muur op.']],
  // Het laatste gat is dicht, Prul is met zijn lamp weer weg. Kaat zit op haar kussen, een kip klimt op haar hoed. Haar hand voelt veren, klopt twee keer, zakt weer.
  kussen: [['gloop', 'Er zit een kip op je hoed.'], ['kaat', 'Dat doet ze altijd. Ik voel het niet eens meer.'], ['gloop', 'Slaap je hier?'], ['kaat', 'Als Mina bij mijn moeder is. Thuis kraakt er iets, en dan denk ik dat zij uit bed is.'], ['kaat', 'Terwijl er dan niemand in dat bed ligt. Hier hoor ik alleen kippen. Dat slaapt beter.'], ['kaat', 'Zeg het niet tegen Mina. Die denkt dat ik van de rust geniet.']],
  // Mina en Bol zitten op een kist naast het hok. Uitleg voor potje 1. Daarna klop je alleen.
  kraaien: [['mina', 'Dit heet Kraaien. Je krijgt twee kaarten, een kool en een kraai. Eén leg je er neer, dicht.'], ['mina', 'En dan zeg je "kool". Altijd. Ook als het een kraai is.'], ['gloop', 'Dat is liegen.'], ['mina', 'Nee, dat is Kraaien.'], ['mina', 'Geloof je iemand niet, dan klop je. Wie ongelijk heeft, betaalt een knikker.'], ['bol', 'En die vertelt iets wat waar is. Dat is de huisregel van Sjaan.'], ['gloop', 'Wat vertel jij dan?'], ['bol', 'Ik begin meestal over brood. Dan zijn ze snel tevreden.'], ['mina', 'Eerst mag je alleen kijken en kloppen. Bol, leg neer.']],
  // Alleen als je op een kool klopte.
  gloopwaar: [['mina', 'Mis! Nu moet jij iets zeggen wat waar is.', [['Ik mis de herberg.', 1, 'Dat wist ik al. Maar het telt.'], ['Ik heb je hars doorgeslikt.', 1, 'Daar stond ik bij, Gloop. Vooruit. Het telt.'], ['Ik ben bang voor de stemming.', 1, 'Ik ook. En ik mag niet eens stemmen.']]]],
  // Potje 2. Je legt voor het eerst zelf een kraai, er hangt een druppel onder je rand.
  druip: [['mina', 'Je druipt. Dus je liegt.'], ['gloop', 'Ik druip altijd.'], ['mina', 'Ja. Maar dat weten zij niet.'], ['bol', 'Wie niet?'], ['mina', 'De kippen. Jij bent, Bol.']],
  // Avond, Gloop op zijn krat bij het open raam. Aan de kaarttafel Teun, Bol, Prul en een stoel met stof. De klok slaat negen, Prul houdt zijn handen stil. Sjaan zet een vol glas bij de lege stoel.
  glas: [['prul', 'Het is negen uur. Wij delen.'], ['gloop', 'Voor wie is dat glas?'], ['sjaan', 'Voor wie zou jij het neerzetten?'], ['teun', 'Zeg tegen Kaat dat het kaartavond is.'], ['gloop', 'Zal ik ook zeggen dat haar glas er al staat?'], ['teun', 'Zeg maar dat we... nee. Alleen dat het kaartavond is.']],
  // In het hok, bijna donker. Kaat ligt op haar kussen met haar hoed op. Na haar laatste zin trekt ze hem over haar ogen.
  slaapt: [['gloop', 'Het is kaartavond, zegt Teun.'], ['kaat', 'Zeg tegen Teun dat ik slaap.'], ['gloop', 'Je praat nog.'], ['kaat', 'Dat doet hij ook in zijn slaap.'], ['gloop', 'Ze hebben een glas voor je neergezet.'], ['kaat', 'Vol?'], ['gloop', 'Ja.'], ['kaat', 'Zonde.']],

  // NACHT 5. Je komt binnen als Kaat. Iedereen kijkt op en doet of dit gewoon is. Bol veegt met zijn mouw over de stoel, er ligt nog steeds stof.
  binnen: [['sjaan', 'Kaat? Weet je de weg nog?'], ['bol', 'Ga zitten, ga zitten. Hij is schoon. Nou ja. In het midden.'], ['teun', 'Dag Kaat.', [['Dag Teun.', 0, 'Zei ze dat... tegen mij?'], ['Zeg tegen Teun dat ik hem hoor.', 1, 'Dat is meer dan vorig jaar.'], ['(Knikken.)', 1, 'Dat is meer dan vorig jaar.']]], ['prul', 'Is er iets met de kolen? Nee? Dan zit je hier gewoon. Dat mag natuurlijk.'], ['sjaan', 'Heb je geen bonen bij je? Dan leen je er acht van Teun. Eén boon is een uur werk, weet je nog?'], ['teun', 'Ik had ze al voor haar geteld.']],
  // Meteen daarna. Er liggen twaalf bonen in de schaal. Tijdens ronde 1 ligt alles op tafel zoals in potje 2 met Mina.
  regels: [['sjaan', 'Een kool of een kraai, dicht op tafel, en je zegt altijd "kool". Of was je dat vergeten?'], ['prul', 'Eén keer per ronde mag je kloppen. Wie ongelijk heeft, betaalt een boon en zegt iets wat waar is.'], ['sjaan', 'En een kraai waar niemand op klopt, pikt een boon uit de schaal. Wie legt er eerst?'], ['bol', 'Wij kloppen niet op elkaar, hoor. Wij kennen elkaar eigenlijk te goed. Dan kunnen we net zo goed gaan breien.']],
  // Na ronde 1. Sjaan heeft alle kaarten omgedraaid. Bij 'zit' spelen de mannen snel verder en komt waar.teun1 toch, daarna de kar.
  speel: [['sjaan', 'Zo, nu weet je het weer. Speel je, of zit je?', [['Ik speel.', 1, 'Pas dan maar op je bonen.', 'speel'], ['Ik zit.', 1, 'Ook goed. Zal ik er een kussen bij pakken?', 'zit']]]],
  // Wie ongelijk heeft, zegt iets wat waar is. 1 = eerste keer, 2 = tweede keer. Een derde keer betaalt hij alleen de boon.
  waar: {
    // Ogen half dicht.
    teun1: [['teun', 'Ik schuif die stoel elke week aan. Dan lijkt het alsof je er zo weer...'], ['prul', 'Ik dacht dat Sjaan dat deed.'], ['sjaan', 'En ik dacht Bol.']],
    // Ogen half dicht. "Hoeveel?" is rechtstreeks, en er gaat geen oogje open. Na "drie" schenkt Sjaan in, bij alle vier. Niemand pakt zijn kaarten. Drie tellen niets.
    teun2: [['teun', 'Het was mijn duim, Kaat. Op de weegschaal.', [['Hoeveel?', 1, 'Aan meel, bedoel je. Ja...'], ['(Niets zeggen.)', 1, 'Je wist het zeker al.']]], ['teun', 'Twee zakken.', [['(Niets zeggen.)', 1, 'Drie.'], ['Twee?', 1, 'Drie.']]]],
    bol1: [['bol', 'Ik eet staand. Dan telt het eigenlijk niet als alleen eten.'], ['teun', 'Wat eet je dan?'], ['bol', 'Een boterham, bij het raam. Soms zwaai ik naar iemand. Dan lijkt het of ik net wegga.']],
    // Zwijg je, dan drinkt hij uit een leeg glas.
    bol2: [['bol', 'Je lachte laatst, Kaat. Was dat om de grap, of om mijn muts?', [['Om de grap.', 1, 'O. Nou. Dan bewaar ik hem.', 'grap'], ['Om je muts.', 1, 'Dat dacht ik eigenlijk al.', 'muts'], ['(Niets zeggen.)', 1, '', 'stil']]]],
    // Handen stil.
    prul1: [['prul', 'Ik lees de klachten \'s avonds pas. Anders slaap ik de hele dag slecht.'], ['sjaan', 'Zijn het er zoveel?'], ['prul', 'Vandaag één. Over de eend. Die had ik zelf geschreven.']],
    // Handen stil. Hij kijkt pas op bij wat Bol zegt.
    prul2: [['prul', 'Zeven jaar terug was er één kandidaat. Ik heb op mijzelf gestemd. Ik was toch zenuwachtig.'], ['bol', 'Ik heb ook op je gestemd, Prul.'], ['prul', 'O. Dat heeft nog nooit iemand gezegd.']] },
  // Jij hebt ongelijk, dus Kaat moet iets zeggen. Bij de leugen kijkt niemand je aan.
  kaat1: [['teun', 'Nu moet zij iets zeggen. Hoeft niet lang, hoor. Als het maar waar is...', [['Ik slaap bij de kippen.', 1, 'Zeg maar dat ik dat weet. Ik zie haar lamp.'], ['Ik mis hier niemand.', 0, '']]]],
  kaat2: [['bol', 'Nog een keer, Kaat. Sorry. Ik vind dit ook altijd het moeilijkste stuk.', [['Ik ben niet kwaad. Ik ben moe.', 1, 'Dat hadden we eigenlijk kunnen vragen.'], ['Ik slaap prima.', 0, 'O. Ja. Dat zeg ik ook altijd.']]]],
  // Drie oogjes. Sjaan pakt je glas. De kaarten zijn klaar, het gesprek over de kar komt gewoon.
  moe: [['sjaan', 'Ben je moe, Kaat? Kom, geef dat glas maar. Blijf nog even zitten tot je jas droog is.']],
  // VERPLICHT, hoe je ook speelde. Prul haalt zijn jas, Bol zet de stoelen op tafel. Teun kijkt naar zijn bonen, ogen half dicht. Bij 'ja' gaat hij rechtop zitten, maar teken geen wijd open ogen.
  kar: [['teun', 'Zeg tegen Kaat dat ik het netjes vond. Van de kar.'], ['sjaan', 'Welke kar, Teun?'], ['teun', 'De mijne. De nacht van het feest. Ik wilde erin gaan liggen.'], ['teun', 'Hij was er niet. \'s Ochtends wel. Schoon. Ik maak hem nooit schoon.'], ['teun', 'Ik dacht: dat is Kaat. Die zegt geen sorry, die pakt een emmer.', [['Zeg tegen Teun: graag gedaan.', 1, 'Dat dacht ik al. Ik heb er de hele ochtend naast gezeten. Niet erin. Ernaast.', 'ja'], ['Zeg tegen Teun dat ik het niet was.', 1, 'O. Nou. Dan was het iemand anders die netjes is.', 'nee'], ['(Niets zeggen.)', 1, 'Laat maar. Het was gewoon fijn om te denken.', 'stil']]]],
  // Buiten, donker. Prul loopt voorop en steekt drie lantaarns aan. Na zijn laatste zin gaat hij tevreden naar huis. Dan kraait de haan, om drie uur.
  lantaarns: [['prul', 'Een dame loopt niet alleen in het donker. Wij gaan voorop.'], ['prul', 'Zo. Drie lantaarns. Nu zie je tenminste de kuilen.'], ['prul', 'Ik vond het gezellig, Kaat. Wij, bedoel ik. Welterusten.']],
  // Alleen als je te laat bent. Kaat zit rechtop met een kip op haar hoofd, Gloop ligt plat in het stro. Ze gaat weer liggen.
  droom: [['kaat', 'Acht op stok, en één op mijn hoofd. Dan klopt het. Ik droom dit.']],

  // DAG 10. Op de akkers, bij de kar. Gloop staat tussen Teun en Kaat in. Kies op bonen: onder de acht, erboven, precies acht.
  schuld: {
    onder: [['teun', 'Zeg tegen Kaat dat ze me {uren} uur schuldig is. Er is geen haast bij.']],
    boven: [['teun', 'Zeg tegen Kaat dat ik haar {uren} uur schuldig ben. Dus ik ben er al.']],
    // Ogen wijd open.
    acht: [['teun', 'Zeg tegen Kaat dat we gelijk staan. Ik was toevallig in de buurt.']] },
  // Direct daarna. Aan het eind kijkt ze lang in haar hoed. Zit er een ei in, dan haalt ze het eruit en zegt niets.
  sliep: [['kaat', 'Zeg tegen Teun dat ik sliep.'], ['teun', 'Zeg dat het gezellig was.'], ['kaat', 'Ik sliep, Gloop. Ik heb negen kippen geteld, en toen sliep ik.', [['Had je willen gaan?', 1, 'Ik had het druk. Met slapen.'], ['Dat weet ik.', 1, 'Fijn. Dan ben jij de enige.'], ['Hij zegt dat het gezellig was.', 1, 'Dat hoorde ik. Met wie dan?']]]],
  // Teun, na zijn blik op de kar. 'ja' als kar_dank ja was, anders 'anders'. Bij "o." valt hij stil.
  poetsen: {
    ja: [['teun', 'En zeg nog dank je wel. Voor het poetsen.'], ['kaat', 'Welk poetsen? Ik heb zijn kar niet gehad.'], ['teun', 'Maar vannacht zei ze... o.'], ['teun', 'Dan heeft iemand voor niks staan poetsen.']],
    anders: [['teun', 'Vraag nog eens of zij mijn kar had. Die nacht van het feest.'], ['kaat', 'Ik heb zijn kar niet gehad.'], ['teun', 'Nee. Dat dacht ik al.'], ['teun', 'Dan heeft iemand voor niks staan poetsen.']] },
  // Bij het hek van veld 1.
  oogst: [['kaat', 'De kolen moeten eraf. Allemaal, voor er nog een slak bij komt.'], ['gloop', 'Zal ik erlangs schuiven? Dan plakken ze vanzelf.'], ['kaat', 'Aan jou? Die eten we nog, Gloop.', [['Ik was me eerst wel.', 1, 'In de ton. Niet in het drinkwater. Goed, begin maar.'], ['Je kookt ze toch?', 1, 'Lang, vanaf nu. Goed, begin maar.']]], ['kaat', 'En zeg tegen Teun dat hij wakker blijft. Alles moet op zijn kar.'], ['teun', 'Zeg maar dat ik nu al...']],
  // Onderweg, bij het hek. Bol legt een doek over een mand. Terloops, niemand gaat erop in.
  bolfeest: [['bol', 'Gisteravond stond Sjaan de hele tijd met die kan achter ons. Dat was wel fijn.'], ['bol', 'Eigenlijk schonk er niemand, op het feest. Na elven moesten we het zelf doen.'], ['gloop', 'Ging dat goed?'], ['bol', 'Joop morste niks. Ik wel. Een halve kan, zo mijn klomp in. Ik sopte bij elke stap.']],
  // Als je Mina iets geeft. Niet spelen als D.BAND.mina 3 al geweest is, want daar zegt ze dit ook. En andersom.
  minastamp: [['mina', 'Is dat voor mij? Dan krijg jij ook iets. Iets van die nacht.'], ['mina', 'Het stampte. Jij maakt nauwelijks geluid.'], ['gloop', 'Ik heb ook geen voeten.'], ['mina', 'Zo. Nu staan we gelijk.']],
  // Hangt af van wat Kaat 's nachts tegen Bol zei. Kaat staat erbij en lacht bij 'grap' niet. Bij 'muts' staat Bol vandaag zonder muts, morgen heeft hij hem weer op.
  bolmuts: {
    grap: [['bol', 'Komt er een ei bij de bakker. Zegt de bakker: wat kan ik voor u breken?'], ['kaat', 'Wat kostte dat ei?'], ['bol', 'Dat... dat komt er niet in voor.'], ['kaat', 'Dan weet ik niet of hij eraan verdient.']],
    muts: [['kaat', 'Waar is je muts?'], ['bol', 'Thuis. Dan hoef je er niet om te lachen.'], ['kaat', 'Heb ik gelachen?'], ['bol', 'Laatst. Eén keer.'], ['kaat', 'Zet hem dan maar weer op.']] },
  // VERPLICHT. Veld 3, jij staat aan de overkant met kolen aan je vast. Kaat en Teun bij de kar, die zakt scheef. Na zin 1 kijkt ze naar jou, je bent te ver weg.
  // Na zin 2 drie tellen niets, Teun met zijn ogen half dicht. Speler kan schuiven, maar komt nooit op tijd.
  verweg: [['kaat', 'Zeg tegen Teun...'], ['kaat', 'Teun. Je kar staat scheef.'], ['teun', 'Dat weet ik.'], ['kaat', 'Mooi.']],
  // Alleen als je vannacht over de duim hoorde. Hij zet drie zakken meel naast haar neer. Na zijn zin veegt ze haar handen af. Ze telt ze niet na.
  zakken: [['kaat', 'Drie.'], ['teun', 'Tel maar na.']],
  // Avond, Gloop op zijn krat. Sjaan schuift de kaarttafel tegen het open raam. De vierde stoel is leeg, het stof is weg.
  raam: [['sjaan', 'Tocht het hier, of ligt dat aan mij?'], ['bol', 'Je zet de tafel nou precies voor het open raam.'], ['sjaan', 'O ja? En wie zit daar?'], ['prul', 'In de regels staat niet dat je binnen moet zitten. Ik heb het vanmiddag nagekeken.'], ['sjaan', 'Hier, twee kaarten. Doe je mee, Gloop?', [['Graag.', 1, 'Kun jij dan liegen?'], ['Ik heb geen bonen.', 1, 'Wil je knikkers? Mina leent je er vijf. Maar ze wil er zes terug, goed?']]], ['gloop', 'Komt Kaat ook?'], ['teun', 'Ze zei: misschien. Tegen mij...']],
  // Na het kaarten, Bol staat bij het raam. Zeg je dat van het zitten, dan kijkt hij je lang aan en zegt niets.
  bolnaarhuis: [['bol', 'Zo. Ik ga maar eens. Ik moet nog eten.', [['Eet smakelijk.', 1, 'Dank je. Er ligt nog een halve boterham op me te wachten.'], ['Je mag er best bij gaan zitten.', 1, '', 'zitten'], ['Tot morgen, Bol.', 1, 'Tot morgen. Neem jij die laatste koek nog? Hij is een beetje kapot.']]]],
  // DAG 11, alleen na 'zitten'. Achter het raam van de bakkerij staat een stoel.
  bolstoel: [['bol', 'Ik heb gisteren gezeten bij het eten.'], ['gloop', 'Hoe was dat?'], ['bol', 'Het was zo op. Toen ben ik nog even blijven zitten. Naar buiten kijken. Er kwam een kat langs.']]
};
D.DOEL.n5 = {
  hok: ['Ga langs bij het kippenhok', 'Kaat en Teun staan er allebei. Ze hebben iemand nodig die ertussen loopt.'],
  dak: ['Maak het dak dicht', 'Drie planken, drie gaten. Aan een balk kun je uitrusten.'],
  kraaien: ['Leer Kraaien', 'Mina en Bol zitten op een kist naast het hok.'],
  stoel: ['Er is een stoel vrij naast Teun', 'Kaat ligt in het hok, met haar hoed op.'],
  n5Hoed: ['Leen de hoed van Kaat', 'Haar hand voelt of er iets op haar hoofd zit. Veren is ook goed.'],
  n5Tafel: ['Ga kaarten', 'Kijk goed naar de anderen. Zij kijken ook naar jou.'],
  n5Terug: ['Breng de hoed terug', 'De haan kraait zolang hij licht ziet.'],
  kolen: ['Breng de kolen naar de kar', 'Achteruit mag altijd. Dan ligt de laatste kool er weer.'],
  raam: ['Kom naar het raam', 'Er is kaartavond, en de tafel staat ineens ergens anders.']
};
D.BOEK.n5 = {
  drie: '"Dat is van drie jaar geleden."  Kaat', sliep: '"Ik sliep niet."  Teun', vers: '"Vers. Echt vers."  Bol', kippen: '"Wij zijn niet bang voor kippen."  Prul',
  kar: '"Hij was er niet. \'s Ochtends wel. Schoon."  Teun, over zijn kar', karkaat: '"Ik heb zijn kar niet gehad."  Kaat',
  // alleen wat je echt hoorde, bij het gezicht
  teun1: '"Ik schuif die stoel elke week aan."  Teun', teun2: '"Het was mijn duim, Kaat. Op de weegschaal."  Teun',
  bol1: '"Ik eet staand."  Bol', bol2: '"Was dat om de grap, of om mijn muts?"  Bol',
  prul1: '"Ik lees de klachten \'s avonds pas."  Prul', prul2: '"Ik heb op mijzelf gestemd. Ik was toch zenuwachtig."  Prul'
};
D.LOS.n5 = {
  // Dag 9, op het dak. plankmis, plankmis2, plakkip en dakklaar zijn van Kaat, licht is van Prul in de deur met zijn lamp
  plankmis: 'Dat is een plank tegen de zon.', plankmis2: 'Het gat zit ernaast, Gloop.', plakkip: 'Waarom staat die stil?', dakklaar: 'Drie planken, drie gaten, nul licht. Goed.', licht: 'Is het hier altijd zo... O. Pardon.',
  // Oefenen op de kist. Bij een kraai hangen de benen van Mina stil. Bol zegt alleen bij een kraai "echt".
  oefenMina: 'Kool.', oefenBol: { kool1: 'Kool.', kool2: 'Eigenlijk gewoon een kool.', kraai1: 'Echt een kool, hoor.', kraai2: 'Eigenlijk is dit echt een kool.' },
  oefenwaarMina: 'Er zit een gat in mijn zak. Daarom ruil ik zo snel.', oefenwaarBol: 'Ik eet deeg. Rauw. Best vaak.', goedgezien: 'Hoe zag je dat? Nee, niet zeggen.',
  // Nacht, in het hok. Kaat praat in haar slaap.
  telt: 'Acht... negen...', mina: 'Mina?',
  // Aan tafel. Elke man legt twee keer een kraai in vier rondes. De woorden van Teun en Prul verraden niets, hun ogen en handen wel. Bij Bol zit het in het woord.
  teunlegt: ['Kool...', 'Kool. Ja.', 'Dat is een kool. Denk ik...', 'Kool. Wie is er nu?'],
  bollegt: { kool: ['Kool.', 'Eigenlijk gewoon een kool.', 'Kool. Alweer, eigenlijk.'], kraai: ['Dit is echt een kool.', 'Het is eigenlijk echt een kool.', 'Echt een kool, Kaat.'] },
  prullegt: ['Wij leggen een kool.', 'Een kool. Wij staan erom bekend.', 'Een kool, uiteraard.', 'Kool.'],
  omdraaien: 'Voor wie er lang niet was.',
  // Ze zien een druppel onder je hoed. Daarna de tweede keer, als ze erin getrapt zijn: dan kloppen ze niet meer.
  klop: { teun: 'Klop, klop...', bol: 'Je zweet, Kaat. Ik klop!', prul: 'Wij zien een druppel. Wij kloppen.' },
  kloptniet: { teun: 'Ze heeft het gewoon warm...', bol: 'Nee, nee. Daar trap ik niet nog eens in.', prul: 'Wij laten die druppel voor wat hij is.' },
  // Sjaan, als jij voor de derde keer ongelijk hebt, en als je geen bonen meer hebt
  waarheid: 'Zal ik nog eens inschenken? Dat praat makkelijker.', krijt: 'Zijn je bonen op? Zal ik het opschrijven?',
  // Dag 10, op het veld. Mina zegt pijl, bij de derde poging. De andere drie zijn van Kaat.
  au: 'Au. Namens de kool.', geit: 'Achter je, Gloop. De geit eet mee.', pijl: 'Die pijl staat er al jaren. Sinds net.', geteld: 'Drieënveertig. De rest was van de slakken.',
  // Vanaf nu praten ze zelf, twee woorden per keer. Speel steeds een paar.
  samen: [['kaat', 'Je slaapt.'], ['teun', 'Bijna wel...'], ['kaat', 'Het regent.'], ['teun', 'Al lang.'], ['kaat', 'Zak open.'], ['teun', 'Is open...']],
  // Kraaien op een vrije avond, als Gloop, om knikkers. Dit zegt Prul
  knikkers: 'Gloop druipt altijd. Dat is niet eerlijk.'
};
