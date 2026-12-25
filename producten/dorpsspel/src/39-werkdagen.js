// HET NIEUWE BEGIN: elke dag help je één bewoner. Dag 1 smidse (w1), dag 2 boerderij (w2), dag 3 bakkerij en nacht 1 (w3), dag 4 de goot (w4).
// Volgorde, doelen en handelingen: inhoud/bouwklaar/DAG-1.md, DAG-2.md, DAG-3.md. De zinnen hier gaan voor. Laden na 35 en 36. Verder is er niets uit gesprekken/ nodig voor dag 1 tot en met 4.
// Vorm: [wie, zin, keuzes]. Een keuze is [antwoord, geloofwaardig, reactie of rij zinnen, 'wie.wat'], en 'wie.wat' komt in S.zei. { als, dan, anders } kijkt daarnaar (D.kies).
// Elk blokje hieronder is één stukje tussen twee handelingen. Er wordt niet gepraat terwijl de speler moet mikken of kijken.
// D.RUZIE: ballonnen terwijl jij gewoon doorloopt. De bewoners praten tegen elkaar. Hooguit 70 tekens.
D.kies = (regels, zei = {}) => regels.flatMap(r => { if (Array.isArray(r)) return [r]; const [w, q] = r.als.split('.'); return D.kies((zei[w] === q ? r.dan : r.anders) || [], zei); });

D.onthoud = (zei, wat) => { const [w, q] = wat.split('.'); zei[w] = q; };

D.RUZIE = {
  // DAG 1. Je komt het plein op. Ze zien je nog niet. Bij de laatste zin draait iedereen zich om, en dan G.w1.plein.
  iemand: [['prul', 'Iemand moet het hem zeggen.'], ['sjaan', 'En wie is iemand, burgemeester?'], ['prul', 'Wij dachten aan Bol.'], ['bol', 'Aan mij? O. Nou ja. Ik ben nu al kwijt wat ik wou zeggen.'], ['kaat', 'Niet Bol. Die stond vannacht achter mij te bibberen.'], ['truus', 'Zeg wat je zag. Klaar.'], ['kaat', 'Zeg jij het dan. Jij hebt thuis niemand om bang voor te zijn.'], ['mina', 'Hij staat er al.']],
  // meteen na G.w1.plein, terwijl Truus wegloopt en niet omkijkt
  nietbesproken: [['prul', 'Daar hebben wij niets over besproken.'], ['sjaan', 'Ga je haar tegenhouden?']],
  // DAG 1, avond. Onder de twee lantaarns.
  onderlicht: [['bol', 'Kijk nou. Je ziet eigenlijk weer wie er naast je staat.'], ['kaat', 'Truus heeft ze opgehangen. Netjes.'], ['bol', 'Samen met hem. Dat zag ik door het raam. Nou ja. Toevallig.'], ['sjaan', 'En waarom zeg je dat zo zacht, Bol?']],
  // DAG 2. Bij de deken. Kaat en Truus zien je nog niet.
  deken: [['kaat', 'Zijn deken. Hij lag hier om zes uur al.'], ['truus', 'Het is een deken, Kaat.'], ['kaat', 'Ik ben vannacht twee keer opgestaan. Kijken of de deur dicht was.'], ['truus', 'En?'], ['kaat', 'Dicht. Twee keer.'], ['truus', 'Wie viste Mina uit de vijver, toen ze vijf was?']],
  // DAG 2, avond, op de terugweg. Truus staat voor haar deur. Kaat blijft staan.
  zondag: [['kaat', 'Gisteren zei ik dat jij thuis niemand hebt.'], ['truus', 'Klopt.'], ['kaat', 'Het was lelijk van me. Kom zondag soep eten.'], ['truus', 'Goed.']],
  // DAG 3, tussen plaat 2 en 3. De rij voor de bakkerij. Jij staat binnen en hoort ze door het raam.
  rij: [['prul', 'Bakt Gloop vandaag mee? Dan nemen wij een halve koek.'], ['sjaan', 'En wat is er mis met de andere helft?'], ['kaat', 'Mijn eieren zitten erin. Dus schuif op, Prul, of koop wat.'], ['sjaan', 'Bol! Hoor je ons wel?']],
  // dag 3, met het raam open. Bol staat nu bij ze
  zing: [['kaat', 'Je zong weer niet vanochtend, Bol.'], ['bol', 'O. Horen jullie dat dan altijd?'], ['prul', 'Wij staan ervoor op.'], ['sjaan', 'Waarom heeft niemand hem dat ooit verteld?'], ['kaat', 'Ik vertel het nu. Morgen weer, goed?']]
};

Object.assign(D.GESPREK, {
  // DAG 1. EEN DAG IN DE SMIDSE
  w1: {
    grot: [['gloop', 'De kaars is op. Van wie zou die zijn?']],
    eend: [['gloop', 'Goedemorgen.']],
    // de hond, op het pad naar het dorp. Hij kwispelt. De enige die blij is
    hond: [['gloop', 'Goedemorgen, Bobbel.']],
    plein: [['gloop', 'Goedemorgen. Wat is hier gebeurd?'], ['bol', 'Jij stond hier, vannacht. We hebben je allemaal gezien. Dat weet je toch?'], ['gloop', 'Ik was bij de grot. Er brandde licht. Ik dacht dat er iemand verdwaald was.'], ['bol', 'En?'], ['gloop', 'Ik viel in slaap. Er was niemand, dus ik heb gewacht.'], ['prul', 'Moet Gloop weg? Daar gaan wij over stemmen.'], ['truus', 'Hij werkt bij mij. Tot de stemming. Kom, Gloop.']],
    deur: [['gloop', 'Die roze vlekken op je deur zitten er nog. Sorry.'], ['truus', 'Acht jaar schrobben. Ze blijven.']],
    // Truus trekt haar hoofddoek strak. Ze draagt hem de hele dag
    vuur: [['gloop', 'Je hebt altijd die doek om.'], ['truus', 'Zonder doek herkent Bol me niet eens. Hij is voor de vonken.'], ['truus', 'De blaasbalg is lek. Jij niet.']],
    vuurklaar: [['gloop', 'Ben jij niet bang voor me?'], ['truus', 'Jij loopt tegen mijn deur en zegt sorry. Tegen de deur. Dus nee.']],
    // haak één op het aambeeld
    haak1: [['gloop', 'Je vader floot altijd terug als ik goedemorgen zei.'], ['truus', 'Dat wist ik niet.']],
    // drie slagen. Haak één sist, haak twee gaat het vuur in. Tien tellen niets, alleen vuur
    vader: [['truus', 'Toen hij dood was, bracht Bol brood. Prul hield een toespraak, voor mijn dichte deur.'], ['truus', 'En jij stond er. Elke ochtend. Goedemorgen, en verder niks.']],
    // ze legt de haak terug in het vuur. Hij was nog warm
    waarom: [['truus', 'Waarom eigenlijk?'], ['gloop', 'De eerste ochtend kwam ik voor je vader. Niemand had het me verteld.'], ['gloop', 'Ik zei goedemorgen, en er floot niemand. Toen zei ik het nog een keer. Harder.'], ['truus', 'Dat heb ik gehoord.']],
    // drie tellen stilte, geen knop
    waarom2: [['truus', 'De dag erna wist je het. Je zei er niets over.'], ['gloop', 'Ik wist niet wat je dan zegt. Goedemorgen wist ik wel.']],
    // de laatste drie slagen. Ze legt de hamer snel weg en slaat haar armen over elkaar
    hamerweg: [['truus', 'Vanochtend zei je het ook, op het plein. Niemand zei iets terug. Ik ook niet.', [
        ['Morgen zeg ik het weer.', 1, [['truus', 'Ja. Dat dacht ik al.']], 'smidse.groet'],
        ['Ik wil weten wie daar stond.', 1, [['truus', 'Vraag het me vanavond. Nu heb ik werk.']], 'smidse.wie'],
        ['Ik wil hier gewoon blijven.', 1, [['truus', 'Dat zeg je nu pas?'], ['gloop', 'Niemand vroeg het.']], 'smidse.blijf']]]],
    paal: [['truus', 'Zonder licht komt er vanavond niemand buiten. Die daar. Op de paal.']],
    paal2: [['truus', 'Zo. Nu die op de steiger. Er zit een eend op.'], ['gloop', 'Wil die eend eraf?'], ['truus', 'Nee. Neem brood mee.']],
    palenklaar: [['truus', 'Ze houden.']],
    kraamvraag: [['gloop', 'Wat heb je nodig?'], ['truus', 'Twee planken. En iets dat plakt.'], ['gloop', 'Ik plak.'], ['truus', 'Weet ik. Aan mijn deur ook.']],
    kraam: [['truus', 'Jouw slijm houdt alles. Dus koopt niemand spijkers. Elf, dit jaar.', [
      ['Waarom zei je dat nooit?', 1, [['truus', 'Tegen jou? Jij had sorry gezegd.'], ['gloop', 'Sorry.'], ['truus', 'Zie je.']], 'kraam.nooit'],
      ['Zal ik iets stuk maken?', 1, [['truus', 'Dat is het domste aanbod van dit jaar.'], ['truus', 'Ook het enige.']], 'kraam.stuk'],
      ['Komt dat door mij?', 1, [['truus', 'Door jou. En door goed hout.'], ['truus', 'Ik ben niet kwaad. Ik heb alleen niks te doen, om negen uur \'s ochtends.']], 'kraam.mij']]],
      ['truus', 'Van die spijkers weet niemand iets. Dat blijft zo.'], ['gloop', 'Bol ook niet?'], ['truus', 'Bol juist niet. Die gaat spijkers kopen.']],
    // Prul met het papier. Kaat en Bol op afstand. Hij plakt het tegen de natte kraam en krijgt het er niet meer af. S.zei.roet = 'ja' als de roetwolk er was.
    papier: [['gloop', 'Goedemiddag, burgemeester.'], ['prul', 'Wij komen niet groeten. Wij komen iets ophangen.'], { als: 'roet.ja', dan: [['prul', 'Je bent zwart.'], ['gloop', 'Dat gaat eraf.'], ['prul', 'Dat hopen wij.']] },
      ['prul', 'Nog dertig dagen, Gloop. Op het oogstfeest stemmen we of je mag blijven.'], ['gloop', 'Ik zoek uit wie het wel was.'], ['prul', 'Vóór het feest dan. Daarna is het te laat.']],
    papierna: [['truus', 'Het hangt scheef.']],
    avond: [['gloop', 'Jij zag mij ook, vannacht.'], ['truus', 'Ik zag iets. De lantaarns gingen uit. Toen kwam die bliksem.'], ['gloop', 'Wat zag je precies?'], ['truus', 'Een rug. Groot. Toen was het weer donker.']],
    avond2: [{ als: 'smidse.groet', dan: [['truus', 'Begin morgen bij Kaat. Dat is de moeilijkste.']] }, { als: 'smidse.wie', dan: [['truus', 'Vraag het ze één voor één. Samen praten ze elkaar na.']] }, { als: 'smidse.blijf', dan: [['truus', 'Blijf dan. Plakken kun je.']] }],
    // ze loopt weg. Niemand kan het horen. Bij haar deur, met haar rug naar je toe
    groet: [['truus', 'Goedenavond, Gloop.']]
  },
  // DAG 2. EEN DAG OP DE BOERDERIJ
  w2: {
    deken: [['kaat', 'Gloop. Dat weet ik heus wel. Daarom is het ook zo erg.'], ['gloop', 'Goedemorgen. Ik ben niet buiten geweest. Ik sliep.'], ['kaat', 'Dat zei je gisteren ook.'], ['gloop', 'Toen was het ook zo. Wie legt mijn deken nou hier neer?'], ['kaat', 'Dat vraag ik me ook af.'],
      { als: 'smidse.groet', dan: [['truus', 'Hij zei goedemorgen, Kaat. Zeg eens iets terug.'], ['kaat', 'Goedemorgen. Zo. En nu?']] },
      { als: 'smidse.wie', dan: [['truus', 'Hij zoekt uit wie het was. Wie doet dat nog meer?'], ['kaat', 'Ik heb een boerderij, Truus.']] },
      { als: 'smidse.blijf', dan: [['truus', 'Hij wil blijven. Heb jij het hem gevraagd?'], ['kaat', 'Nee. Daar had ik geen tijd voor.']] },
      ['truus', 'Neem hem een dag mee. Dan zie je het zelf.']],
    // Truus loopt weg zonder op antwoord te wachten
    mee: [['kaat', 'Drie kippen weg, sinds jij daar stond. En de storm trok mijn kolen eruit.'], ['kaat', 'Ik heb ze net opnieuw gezet. Als ze vandaag geen water krijgen, zijn ze dood.'], ['gloop', 'Ik kan helpen.'], ['kaat', 'Eén dag. En geen woord tegen Mina.'], ['gloop', 'En als zij begint?'], ['kaat', 'Dan ook niet.']],
    // Mina met Gerda op schoot. Gloop houdt zijn mond dicht, ook als je op E drukt
    gerda: [['mina', 'Mag je niks zeggen? Handig. Dan praat ik.'], ['mina', 'Gerda was niet weg. Gerda logeerde bij mij.'], ['mina', 'Ze slaapt slecht. Dat heeft ze van mama.'], ['mina', 'Als mama vraagt waar ze was, dan was ze in een struik.']],
    kippen: [['kaat', 'Drie. Ik heb gezien hoe je dat deed. Daar gaan we het nooit over hebben.'], ['kaat', 'Waar zat Gerda?'], ['gloop', 'In een struik.'], ['kaat', 'Mina heeft veren op haar trui. Maar goed. Een struik.']],
    eieren: [['kaat', 'Twee eieren. Voor Bol, morgen. Lopend, Gloop.']],
    // even rondkijken op het erf, niet verplicht: aan een spijker bij de keukendeur hangt een kinderstrik
    strik: [['gloop', 'Een strik van Mina. Heel klein. Die ken ik.']],
    // bij de put, na rij 1 (die van Kaat)
    rand: [['mina', 'Ik kan de hele rand rond. Niet tegen mama zeggen.']],
    stoepje: [['mina', 'Ga daar eens staan. Dan stap ik op jou.']],
    // terug bij de rij. Kaat plukt slakken en kijkt niet op
    put: [['kaat', 'Waarom stond jij daar zo opgeblazen?', [
      ['Mina liep over de rand.', 1, [['kaat', 'En jij ging eronder staan.']], 'put.rand'],
      ['Voor als er iemand misstapt.', 1, [['kaat', 'Iemand. Ik heb er maar één.']], 'put.mis'],
      ['Vraag dat maar aan Mina.', 1, [['kaat', 'Dan weet ik al genoeg.']], 'put.vraag']]],
      ['kaat', 'Bij de vijver zei ze later: ik viel niet, ik stapte mis.']],
    // na rij 2
    knijpers: [['gloop', 'Denk je daar nog vaak aan?'], ['kaat', 'Ik hing de was op. Ik telde de knijpers. Bij elf keek ik om, en ze was weg.'], ['gloop', 'Ik zag haar strik drijven.'], ['kaat', 'Jij dronk die vijver leeg, tot ze kon staan. Je was toen zo groot als een emmer.'], ['kaat', 'Je was drie dagen doorzichtig. En je vroeg steeds of Mina het warm had.']],
    // na rij 3. Kaat werkt nu naast je
    nietnogeens: [['gloop', 'Dan weet je toch dat ik haar niets doe?'], ['kaat', 'Ik weet wat je toen deed. En ik weet wat ik op het plein zag.'], ['kaat', 'Ik krijg dat niet bij elkaar. Ik ben er al twee nachten mee bezig.'], ['gloop', 'Ben je nu bang?'], ['kaat', 'Toen ik daar met die knijpers stond, was ik ook niet bang, Gloop.'], ['kaat', 'Dat doe ik niet nog een keer.']],
    // vijf tellen niets
    kolenklaar: [['kaat', 'Allemaal nat. Kom, er is soep.']],
    soep1: [['kaat', 'Dat kippenhok stond al open. Vóór het feest. Ik had het zelf niet dichtgedaan.'], ['gloop', 'Vanochtend kwam het door mij.'], ['kaat', 'Ja. Dat was makkelijker.']],
    soep2: [['kaat', 'Wat deed je daar nou, bij die grot?'], ['gloop', 'Er brandde een kaars. Ik dacht dat er iemand verdwaald was. Weet jij van wie die was?'], ['kaat', 'Mina speelt daar weleens. Met kaarsjes. Dat mag ze niet.'], ['gloop', '\'s Nachts ook?'], ['kaat', 'Dat hoop ik niet. Begin er niet over, dan gaat ze er juist weer heen.']],
    // Kaat haalt de deken van het hek en vouwt hem op, twee keer
    soep3: [['kaat', 'Die deken heb je van mij. Na de vijver. Je bleef maar rillen.'], ['gloop', 'Hij is een beetje kort.'], ['kaat', 'Jij was kleiner.'], ['kaat', 'Als Mina gedag zegt, mag je knikken. Meer niet.'], ['gloop', 'En vannacht?'], ['kaat', 'Vannacht sta ik één keer op.']],
    gedag: [['mina', 'Dag, Gloop.']],
    // daarna 'zondag' (D.RUZIE), G.dicht bij Sjaan (onderaan), en als haar deur dicht is, begint het praten binnen weer
    pasweg: [['gloop', 'Ze praten pas als ik weg ben.']]
  },
  // DAG 3. EEN DAG IN DE BAKKERIJ, EN NACHT 1
  w3: {
    borstel: [['gloop', 'Goedemorgen.'], ['bol', 'Goedemorg... O. Jij bent het.'], ['bol', 'Ik krijg dit niet van de stenen. Prul is al twee keer uitgegleden. Hij zei dat hij even wilde zitten.'], ['bol', 'Misschien lukt het jou wel. Jij bent zelf ook... nou ja. Zo.'], ['gloop', 'Roze?'], ['bol', 'Nat, wou ik zeggen.'], ['gloop', 'Dit is niet van mij, Bol.'], ['bol', 'Nee? Nou ja. Van wie dan?']],
    borstelklaar: [['bol', 'Kijk nou, ik zie de stenen weer. Dank je wel, Gloop.'], ['gloop', 'Je kijkt de hele tijd naar je borstel.'], ['bol', 'O ja? Nou ja. Het is ook een goede borstel.'],
      ['bol', 'Ik heb elke ochtend je broodje in mijn hand. Zoals altijd. En dan leg ik het weer terug.', [
        ['Ik had wel honger.', 1, [['bol', 'Ja. Dat dacht ik al. Dat denk ik al drie ochtenden.'], ['bol', 'Acht jaar lang een broodje, en dan is er één nacht, en dan doe ik zo.']], 'bol.honger'],
        ['Waarom?', 1, [['bol', 'Omdat Prul gisteren keek. Hij zei niets, hij keek alleen.'], ['gloop', 'Hij kijkt altijd zo.'], ['bol', 'Ja! En dat bedacht ik pas toen het broodje alweer in de mand lag.']], 'bol.waarom'],
        ['Ben je bang voor me?', 1, [['bol', 'Nee! Ja. Toen wel. Ik stond achter Kaat, en ik ben twee koppen groter dan Kaat.'], ['bol', 'En nu schaam ik me. Als ik je zie. Nou ja. Ook als ik je niet zie.']], 'bol.bang']]]],
    plek: [['bol', 'Hier stond je. Precies hier. En ik stond daar, bij die tafel.'], ['bol', 'Zou jij er eens willen gaan staan?']],
    // Bol kijkt omhoog, dan omlaag, naar jou. Drie tellen stilte. Niemand zegt wat hij ziet
    plekna: [['bol', 'Kom. Het deeg wacht niet.']],
    beslag: [['gloop', 'Twee eieren, van Kaat. Ik heb gelopen.'], ['bol', 'Allebei heel? Van Kaat krijg ik ze eigenlijk altijd met een barst.'], ['bol', 'Nu honing, meel, en roeren tot je arm moe is.'], ['gloop', 'Ik heb geen arm.'], ['bol', 'Nee. O. Hoe wou je dat dan doen?']],
    beslagklaar: [['bol', 'Het is beter dan dat van mij. Er blijft zelfs wat over.'], ['bol', 'Daar verzin ik morgen wel iemand voor.']],
    // plaat 1. Jij haalt hem eruit, Bol wijst wanneer
    plaat1: [['bol', 'Niet tellen. Kijken. Hij zegt het zelf wel, als hij klaar is.'], ['bol', 'Goeie deur, hè? Van Truus. Eigenlijk nog steeds van Truus.']],
    // dan D.RUZIE.rij, terwijl plaat 2 klaarstaat. Bol doet het raam open, verkoopt brood, en doet het weer dicht
    raam: [['bol', 'Dag allemaal! Het zijn gewoon koeken, hoor. Van mij.']],
    // en dan D.RUZIE.zing. Daarna het raam dicht
    raamna: [['gloop', 'Je zei: van mij.'], ['bol', 'Ja. Dat hoorde ik zelf ook.']],
    // plaat 2 gaat erin. Bol gaat op een meelzak zitten. Jij ook. Even niets, de oven tikt
    kijken: [['gloop', 'Wat heb jij gezien, die nacht?'], ['bol', 'Dat weet je toch. Jou.'], ['gloop', 'Je kijkt vandaag naar alles. Behalve naar mij.'], ['bol', 'Ik kijk naar de oven.'], ['gloop', 'Daar zit je met je rug naartoe.']],
    // hij legt zijn doek neer
    weerstaan: [['bol', 'Als ik je aankijk, zie ik dat weer staan. En als ik niet kijk, zit jij hier gewoon.'],
      ['bol', 'En dan is het de leukste dag van de week. Dat is toch raar?', [
        ['Dan draai ik me wel om.', 1, [['bol', 'Dat hoeft niet, hoor. Nou ja. Heel even dan.']], 'oven.om'],
        ['Dat vind ik jammer.', 1, [['bol', 'Ik ook. Je hebt een aardig gezicht. Dat weet ik nog van vorige week.']], 'oven.jammer'],
        ['Probeer het eens.', 1, [['bol', 'Twee tellen. Dat is niet zo veel, hè? Morgen doe ik er drie.']], 'oven.probeer']]]],
    // rook. Plaat 2 is zwart, en dat is niemands schuld. Die gaat mee naar Prul
    rook: [['bol', 'O. O nee. Dat is me in twintig jaar niet gebeurd.'], ['bol', 'Die is voor Prul. Prul zegt er nooit iets van. Nou ja. Bijna nooit.']],
    vanavond: [['gloop', 'Wat doe je vanavond?'], ['bol', 'Naast Truus zitten, bij Sjaan. Haar vertel ik alles. Die vertelt het nooit door.']],
    // drie deuren
    bijkaat: [['gloop', 'Goedemiddag. Van Bol.'], ['kaat', 'Zes. Heb jij er zelf al een gehad?'], ['gloop', 'Nee.'], ['kaat', 'Vijf dan. Hier. Niet op mijn stoep kruimelen.'],
      { als: 'put.rand', dan: [['kaat', 'Mina wiedt vandaag. Ver van de put.']] }, { als: 'put.mis', dan: [['kaat', 'Eén keer opgestaan. Zoals ik zei.']] }, { als: 'put.vraag', dan: [['kaat', 'Ik heb het haar gevraagd. Ze zei: welke put?']] }],
    bijprul: [['gloop', 'Goedemiddag, Prul.'], ['prul', 'Wij zijn er niet.'], ['gloop', 'Zal ik ze dan weer meenemen?'], ['prul', 'Zet maar neer.']],
    bijtruus: [['gloop', 'Goedemiddag. Koeken van Bol.'], ['truus', 'Koek is geen geld. Hij moet nog vier munten. Voor de ovendeur.'], ['truus', 'Vanavond praten ze er weer over, bij Sjaan. Over die nacht. Ik ga niet. Ik slaap om tien uur.'], ['gloop', 'Bol zit graag naast je.'], ['truus', 'Ik zeg daar nooit iets.'], ['gloop', 'Daarom, zei hij.']],
    terug: [['bol', 'Deden ze open? Alle drie?'], ['gloop', 'Prul was er niet. Hij had wel trek.'], ['bol', 'Er ligt daar een kapot broodje. Dat is zomaar kapotgegaan. Ik kan er ook niks aan doen.'],
      { als: 'bol.honger', dan: [['bol', 'Je had honger, zei je. Dat was vanochtend. Ik weet het nog, hoor.']] }, { als: 'bol.waarom', dan: [['gloop', 'Prul kijkt.'], ['bol', 'Ja. Ik zie het. Pak het nou maar, voor ik me bedenk.']] }, { als: 'bol.bang', dan: [['bol', 'En zie je waar ik sta? Naast je. Niet achter iemand.']] },
      ['bol', 'Morgen begin ik weer vroeg. Je hoeft niet te komen, hoor. Ik zeg alleen dat ik er ben.'], ['gloop', 'Dan kom ik.'], ['bol', 'O. Zomaar ja? Ik had al drie dingen bedacht voor als je nee zei.']],
    // avond: G.herberg en G.minaraam uit 35, en dan dit
    wachten: [['gloop', 'Tegen mij zeggen ze het niet. Tegen Truus wel.'], ['gloop', 'En Bol zit op haar te wachten.']],
    // NACHT 1, in plaats van G.bolNacht. Overdag keek hij weg, nu kijkt hij je recht aan. Niemand zegt daar iets over. Daarna G.raar of G.raarKort
    nacht: [['bol', 'Fijn dat je er bent. Thuis is het zo stil. De kraam staat weer, hè? Van jou en Gloop samen.', [['Hij staat scheef.', 1, 'O ja? Dat zie ik dus nooit. Ik was allang blij dat hij stond.'], ['Knap gedaan van Gloop.', 0, 'Knap? Dat woord heb ik van jou nog nooit gehoord.'], ['Hij staat.', 1, 'Ja, hè? Hij staat. Daar was ik ook zo blij mee.']]],
      ['bol', 'Ik krijg die ovendeur maar niet betaald. Hoeveel was het ook alweer?', [['Niets. Vergeet het.', 0, 'Vergeten? Jij hebt een lei naast je deur hangen.'], ['Je weet hoeveel.', 1, 'Vier. Ja. Ik hoopte dat jij het vergeten was. Morgen, goed?'], ['Drie munten.', 0, 'Het zijn er vier. Ik loop elke dag langs je lei, Truus.']]],
      ['bol', 'En bij jou? Loopt het een beetje, met de zaak?', [['Druk. Heel druk.', 0, 'O? Ik hoor je hamer bijna nooit meer.'], ['Elf spijkers.', 1, 'Dit hele jaar? Ach, Truus. Had dat dan eerder gezegd.', 'spijkers.gezegd'], ['Mag niet klagen.', 0, 'Dat houdt je anders nooit tegen.']]],
      { als: 'bol.honger', dan: [['bol', 'Ik geef hem al drie dagen geen broodje. "Ik had wel honger," zei hij. Niet eens boos. Gewoon, honger.']] },
      { als: 'bol.waarom', dan: [['bol', 'Hij vroeg waarom hij geen broodje kreeg. Omdat Prul keek, zei ik. Hoor je dat? Omdat Prul keek!']] },
      { als: 'bol.bang', dan: [['bol', 'Hij vroeg of ik bang voor hem ben. En toen zei ik ja, Truus. Recht in zijn gezicht.']] },
      ['bol', 'Vanmiddag heb ik er een voor hem kapotgemaakt. Met opzet, Truus.', [['Hmpf.', 1, 'Ja. Zo voelde het ook.'], ['Lief van je.', 0, 'Lief? Heb je koorts, Truus?'], ['Je eigen brood?', 1, 'Mijn eigen brood! Ik schrok er zelf van.']]],
      ['bol', 'En door het raam riep ik dat alles van mij was. Hij stond ernaast. Hij had de hele ochtend geholpen.'],
      { als: 'oven.om', dan: [['bol', 'Hij ging met zijn rug naar me toe zitten. Zodat ik niet hoefde te kijken.']] },
      { als: 'oven.jammer', dan: [['bol', 'Ik kijk hem niet aan. Hij vond het jammer, zei hij. En ik maar naar die oven kijken.']] },
      { als: 'oven.probeer', dan: [['bol', 'Ik heb hem vandaag aangekeken. Twee tellen. Jou kan ik gewoon aankijken, Truus.']] },
      ['bol', 'Zou jij hem wegsturen, na het feest?', [['Nee. Hij is aardig.', 0, 'Aardig. Zo praat jij over niemand. Ook niet over mij.'], ['Meteen.', 0, 'Jij? Jij nam hem mee, die eerste ochtend. Slaap er nog een nachtje over. Dat probeer ik ook steeds.', 'weg.meteen'], ['Kan altijd nog.', 1, 'Ja. Zo praat jij over alles. Daar word ik eigenlijk rustig van.']]]],
    // terug in je hol. Boven je zingt iemand, heel zacht. Eén regel. Dan houdt hij op, en luistert weer
    welterusten: [['gloop', 'Welterusten, Bol.']]
  },
  // DAG 4. DE GOOT. Zet S.zei.nacht = 'goed' als de nacht zonder argwaan ging en de doek terughangt. Anders eerst G.ochtendZorg, ochtendLaat of ochtendMis uit 35, en wis dan S.zei.spijkers en S.zei.weg.
  w4: {
    bol: [['gloop', 'Goedemorgen, Bol. Heb je geslapen?'], { als: 'nacht.goed', dan: [['bol', 'Drie uur! Achter elkaar. Dat is voor mij eigenlijk heel veel.']], anders: [['bol', 'Niet zo. Truus deed raar, vannacht. Nou ja. Ik misschien ook.']] },
      ['bol', 'Kijk, een koek. Van het beslag dat over was. Voor Truus.'],
      { als: 'nacht.goed', dan: [{ als: 'weg.meteen', dan: [['bol', 'Ze zei iets heel hards. Zo is ze nooit. Er is vast iets.']], anders: [['bol', 'Ze zei bijna niets. Maar ze bleef wel zitten.']] }], anders: [['bol', 'Er is vast iets met haar. Dan helpt een koek.']] },
      ['gloop', 'Breng je hem niet zelf?'], ['bol', 'Dan ga ik weer praten. Dan is hij koud voor ze hem heeft.'], ['bol', 'Zeg maar dat hij van ons is. Van jou en mij.'], ['gloop', 'Gisteren zei je: van mij.'], ['bol', 'Ja. Dat weet ik. Daar lag ik vannacht nog aan te denken.']],
    // Truus voor haar deur. Haar doek hangt nog nat aan de haak
    koek: [['gloop', 'Goedemorgen. Een koek. Van Bol en mij.'], { als: 'nacht.goed', dan: [['gloop', 'Omdat je bleef zitten, vannacht.'], ['truus', 'Vannacht sliep ik.'], ['sjaan', 'En wie betaalt dan die vier glazen melk?'], ['truus', '...']] },
      // ze kijkt naar haar doek, en dan naar Gloop. Ze zegt het niet
      ['truus', 'Hier. De helft. Daar heb jij ook voor gewerkt.'], ['gloop', 'Vannacht?'], ['truus', 'Aan het beslag, Gloop.']],
    goot: [{ als: 'kraam.stuk', dan: [['truus', 'Er is iets stuk. Jij was het niet. Ik heb het nagekeken.']] }, { als: 'kraam.nooit', dan: [['truus', 'Je vroeg waarom ik nooit iets zeg. Dus. Er is iets stuk.']] }, { als: 'kraam.mij', dan: [['truus', 'Goed hout houdt, zei ik. Dit is geen goed hout.']] },
      ['truus', 'De goot. Hoor je dat? Dat tikt al dagen.'], ['gloop', 'Zal ik er even naar kijken?'], ['truus', 'Je hebt geen handen.'], ['gloop', 'Nee. Maar ik plak wel.'], ['truus', 'Links zit hij nog vast. Rechts niet. Ik had het zelf allang moeten doen.']],
    // de ton is weg. Jij werkt, zij staat ernaast
    ernaast: [['truus', 'Nu sta ik hier maar.'], ['gloop', 'Dat doe ik vaak. Het helpt als er iemand praat.'], ['truus', '...'], ['truus', 'Mooi weer.'], ['gloop', 'Dank je.']],
    // de plank met slijm zit, het moet even drogen
    snel: [['gloop', 'Denk je nog aan die rug?'], ['truus', 'Nee.'], ['gloop', 'Dat zei je snel.'], ['truus', 'Houd die plank vast.']],
    gootklaar: [['truus', 'Hij zit recht.'], ['gloop', 'En hij is stil.'], ['truus', 'Ja. Het is wel erg stil nu.'], { als: 'spijkers.gezegd', dan: [['truus', 'Bol was hier vanochtend, voor jou. Hij kocht twaalf spijkers.'], ['gloop', 'Waar heeft hij die voor nodig?'], ['truus', 'Voor het brood, zei hij. En toen liep hij weg.'], ['truus', 'Drieëntwintig, dit jaar.']] },
      ['gloop', 'Zal ik nog even blijven?'], ['truus', 'Even.']],
    // het gebogen ijzer onder de goot
    ijzer: [['truus', 'Oud ijzer.'], ['gloop', 'Het is nieuw. Het glimt nog. En het is rond gebogen.'], ['truus', 'Oud ijzer, zeg ik toch.'], { als: 'smidse.wie', dan: [['gloop', 'Jij zei: vraag het ze één voor één.'], ['truus', 'Ze. Niet mij.']] }]
  }
});

// Uit 35, met kleine wijzigingen, zodat dit bestand op zichzelf werkt: de deur van Sjaan (dag 2), Mina bij haar raam (dag 3), en de nacht.
Object.assign(D.GESPREK, {
  dicht: [['sjaan', 'Gloop. Moet dat nou, vanavond?'], ['gloop', 'Ik kom altijd rond deze tijd.'], ['sjaan', 'Weet ik toch? Maar hoor je hoe stil het werd toen je klopte?'], ['gloop', 'Zijn ze bang?'], ['sjaan', 'Zou jij dat niet zijn? Er zitten er een paar die zeggen: hij erin, dan wij eruit.', [
      ['Dan wacht ik buiten.', 1, [['sjaan', 'Waarom word je nou niet gewoon kwaad?'], ['sjaan', 'Daar had ik tenminste een antwoord op.']], 'sjaan.wacht'],
      ['Wie zijn dat dan?', 1, [['sjaan', 'Wil je dat weten? Van mensen die je morgen weer tegenkomt?'], ['gloop', 'Nee.'], ['sjaan', 'Nee, hè? Ik had het ook liever niet geweten.']], 'sjaan.wie'],
      ['Het is toch jouw herberg?', 1, [['sjaan', 'Is dat zo? En als ze allemaal weglopen, wat heb ik dan nog? Stoelen?']], 'sjaan.baas']]],
    ['sjaan', 'Ga maar slapen. Vraag je het morgen nog eens?']],
  minaraam: [['mina', 'Psst. Gloop! Je mocht niet naar binnen, hè?', [['(Knikken.)', 1, 'Je mag best praten. Mama telt de kippen.'], ['Ik mag alleen knikken.', 1, 'Dat zei je hardop. Dan mag de rest ook.']]], ['mina', 'Ze hebben het daar over die nacht. De hele avond. Wil jij niet weten wat ze gezien hebben?'], ['gloop', 'Ja. Want ik was het niet.'], ['mina', 'Met haar doek om ben jij Truus. Niemand kijkt daar goed.'], ['mina', 'En Truus slaapt om tien uur. Dan hangt hij aan de haak.'], ['gloop', 'Dat is stelen.'], ['mina', 'Lenen. Als je hem terughangt, is het lenen. Ik zeg niks, hoor.']],
  sjaan: [['sjaan', 'Truus! Jij, zo laat nog? Is er iets?', [['Hmpf.', 1, 'Dat dacht ik al. Warme melk, zoals altijd?'], ['Ik kon niet slapen.', 0, 'Jij? Jij slaapt toch door een brand heen?'], ['Schenk maar in.', 1, 'Zie je mij stilstaan?']]], ['sjaan', 'Niet die kruk, hè? Die hou ik vrij voor Gloop.', [['Waarom?', 1, 'Moet ik er dan na acht jaar ineens een plant op zetten?'], ['Hij is krom.', 1, 'De kruk of Gloop?'], ['(Niets zeggen.)', 1, 'Ja, ik word zacht. Vertel jij het aan iemand?']]],
    { als: 'sjaan.wacht', dan: [['sjaan', 'Weet je wat hij gisteren zei, aan de deur? "Dan wacht ik buiten." Hoe moet ik daar nou van slapen?']] },
    { als: 'sjaan.wie', dan: [['sjaan', 'Hij vroeg wie er weggaan als hij binnenkomt. Weet je dat ik ze niet durfde te noemen? Ik?']] },
    { als: 'sjaan.baas', dan: [['sjaan', '"Het is toch jouw herberg," zei hij gisteren. Had hij nou gelijk, of niet?']] },
    ['sjaan', 'Ga je bij Bol zitten? Die kan wel iemand gebruiken.']],
  raar: [['bol', 'Mag ik je iets geks vertellen? Over die nacht.', [['Nee.', 1, 'Nou ja. Ik doe het toch.'], ['(Niets zeggen.)', 1, 'Goed. Dan zeg ik het.']]], ['bol', 'Hij zei geen goedenavond.'], ['bol', 'Hij zegt het tegen iedereen. Tegen de eenden, Truus. En nu tegen niemand.'], ['bol', 'Mijn oom liep in zijn slaap. Die herkende ons dan ook niet. Ik hoop dat het zoiets was.']]
});

// Niet verplicht: Prul op dag 2, als je hem zelf aanspreekt.
D.GESPREK.prulplein = [['prul', 'Wij willen dat je weet dat het niet persoonlijk is, die stemming.'], ['gloop', 'Het gaat toch over mij?'], ['prul', 'Ja. Dat maakt het zo vervelend.', [
  ['Wat vind je zelf?', 1, [['prul', 'Wij vinden... Dat vraagt ons nooit iemand.'], ['prul', 'Ik vond het altijd gezellig als jij er was. Dat hoef je niet rond te vertellen.']], 'prul.zelf'],
  ['Waar moet ik dan heen?', 1, [['prul', 'Over de brug, dachten wij.'], ['gloop', 'Die is kapot.'], ['prul', 'Ja. Dat vond ik stiekem niet zo erg.']], 'prul.heen'],
  ['Ik zoek uit wie het was.', 1, [['prul', 'Dat mag. Maar de mensen willen vooral weer slapen, Gloop.'], ['gloop', 'Ook als ze de verkeerde wegsturen?'], ['prul', 'Daar hebben wij nog geen antwoord op.']], 'prul.zoek']]],
  ['prul', 'Nog negenentwintig dagen. Dan weten we het allemaal.']];

// Bewoners onder elkaar, als ballonnen, terwijl jij langsloopt. Elk één keer. wie: de eerste blijft staan, de tweede loopt erheen.
D.OPVANG = [
  { id: 'nek', dag: 1, na: 'paal', wie: ['bol', 'kaat'], g: [['bol', 'Het spijt me dat ik achter je stond.'], ['kaat', 'Je bibberde in mijn nek, Bol.'], ['bol', 'Het was koud.'], ['kaat', 'Je had twee truien aan.']] },
  { id: 'achter', dag: 1, na: 'kraam', wie: ['mina', 'bol'], g: [['mina', 'Als er weer zoiets komt, ga ik achter jou staan.'], ['bol', 'Dat is lief. Dan sta ik alleen zelf al achter je moeder.'], ['mina', 'Dan staan we in een rij.']] },
  { id: 'stem', dag: 2, na: 'mee', wie: ['truus', 'prul'], g: [['prul', 'En hoe ga jij stemmen, Truus?'], ['truus', 'Rechtop.'], ['prul', 'Wij bedoelen: voor of tegen?'], ['truus', 'Vraag het over negenentwintig dagen.']] }
];

// wat er gezegd wordt als het misgaat, en de losse reacties
D.LOS = D.LOS || {};
Object.assign(D.LOS, {
  w1: { roet: ['truus', 'Nu zijn we allebei zwart.'], kraamzakt: ['truus', 'Nog eens.'], eend: 'kwaak' },
  w2: { ernaast: ['kaat', 'In de ren, Gloop. Niet erlangs.'], stil: ['kaat', 'Sta eens stil. Dan komt ze.'], natgespoten: ['kaat', 'De kolen, Gloop. Niet ik.'],
    // terugweg: je rent vooruit. Om en om, hooguit één keer per tien tellen. Daarna lopen ze naar je toe
    vooruit: [['kaat', 'Wacht even, Gloop! Wij hebben korte benen.'], ['mina', 'Hij wacht wel, mama. Kijk maar.'], ['kaat', 'Samen uit, samen thuis!']] },
  w3: { binnen: ['bol', 'Binnen!'], zwart: ['prul', 'Wij hebben hem bewaard. Voor de kachel.'],
    // nacht 1, gedachten van Gloop. Bij het eerste en tweede foute antwoord, en buiten na het derde (in plaats van alleen "Buitengezet.")
    fout1: ['gloop', 'Zo praat Truus niet.'], fout2: ['gloop', 'Truus zegt minder. Of niets.'], buiten: ['gloop', 'Nu weet ik nog niets. Morgen probeer ik het nog eens.'] }
});

// boven in beeld, en in het boekje voor wie het kwijt is
Object.assign(D.DOEL, {
  // de grote opdracht, het hele spel klein in beeld vanaf het plein. {n} telt af
  groot: ['Zoek uit wie het was. Nog {n} dagen.', 'Op het oogstfeest stemmen ze of je mag blijven.'],
  nTruus: ['Leen de doek en luister als Truus', 'Met haar doek om denken ze dat jij Truus bent. Ze slaapt om tien uur.'],
  w1: { dorp: ['Loop naar het dorp', 'Het pad gaat naar beneden, langs het water.'], plein: ['Vraag wat er gebeurd is', 'Iedereen staat op het plein.'], mee: ['Loop met Truus mee', 'Ze heeft werk.'], vuur: ['Blaas het vuur aan', 'Spatie vasthouden, en loslaten. Rustig, dan rookt het niet.'], haak: ['Houd de haak vast', 'Schuift hij opzij, duw hem dan terug.'], paal: ['Zet de lantaarn op zijn paal', 'Hij ligt op het pad. Truus wees ernaar.'], eend: ['Haal de lantaarn bij de eend', 'De eend gaat niet uit zichzelf weg. Lokken kan, met brood. Verplaatsen kan ook.'], naarkraam: ['Ga naar de blauwe kraam', 'Truus houdt hem omhoog.'], kraam: ['Zet de kraam recht', 'Twee planken, en iets dat plakt. Dat ben jij.'], avond: ['Ga bij Truus zitten', 'Ze zit op het bankje. De lantaarns gaan aan.'], hol: ['Ga slapen in je hol', 'Onder de herberg.'] },
  w2: { deken: ['Zoek je deken', 'Er loopt een spoor vanaf je deur.'], mee: ['Loop met Kaat mee', 'Naar de akkers.'], kippen: ['Breng drie kippen terug', 'De ren staat op het erf. Slikken met E, neerzetten met Q.'], kipklaar: ['Ga naar Kaat', 'Ze zitten er alle drie in.'], eieren: ['Ga naar Kaat bij de put', 'Ze is vast vooruit gelopen. Kijk gerust rond.'], kolen: ['Geef de kolen water', 'Drinken bij de put, spuiten bij een rij.'], mina: ['Ga naast Mina staan', 'Ze loopt over de rand van de put. Houd spatie vast.'], soep: ['Ga bij Kaat zitten', 'Er is soep, op het bankje.'], thuis: ['Loop met ze mee terug', 'Kaat loopt in het midden.'], sjaan: ['Klop aan bij Sjaan', 'De herberg, onder het plein. Daar zat je acht jaar elke avond.'], slaap: ['Ga slapen', 'Je hol ligt onder de herberg.'] },
  w3: { borstel: ['Kijk wie er schrobt', 'Het komt van boven, van het plein.'], plassen: ['Ruim de vijf plassen op', 'Voor de deur van Bol.'], plek: ['Loop met Bol mee', 'Naar het midden van het plein.'], beslag: ['Maak beslag voor de koeken', 'Eieren, honing en meel. Dan schudden, met spatie.'], oven: ['Haal de koeken er goudbruin uit', 'Kijk naar de kleur.'], kaat: ['Breng koeken naar Kaat', 'Links van het plein, bij het groene dak.'], prul: ['Breng koeken naar Prul', 'Het raadhuis.'], truus: ['Breng koeken naar Truus', 'De smidse.'], bol: ['Ga terug naar Bol', 'Alle mandjes zijn weg.'], sjaan: ['Klop aan bij Sjaan', 'Het wordt pas nacht als jij dat doet.'] },
  w4: { bol: ['Ga langs bij Bol', 'Hij zei dat hij er is.'], koek: ['Breng de koek naar Truus', 'Van Bol en jou.'], goot: ['Maak de goot van Truus', 'Hij hangt rechts los. Een plank die plakt.'], ijzer: ['Kijk wat eronder ligt', 'Onder de goot, tegen de muur.'], schaduw: ['Loop nog even langs Truus', 'Er brandt licht in de smidse.'] }
});
Object.assign(D.DOEL, { rust: ['Kijk gerust rond', 'Er is even niets. Op het bankje kun je zitten.'] });
D.DAGVRAAG = { 1: 'Wat hebben ze gezien?', 2: 'Van wie was die kaars?', 3: 'Wat zeggen ze als ik weg ben?', 4: 'Wat verbergt Truus?' };
// in je hol. Dag 1 schrijft Gloop zelf, regel voor regel
Object.assign(D.BOEK, { oud1: 'Dak van Kaat. Houdt.', oud2: 'Mina uit de vijver. Nat, verder heel.', oud3: 'Deur van Truus. Sorry gezegd.',
  een1: 'Ik woon hier acht jaar.', een2: 'Vannacht stond er iets op het plein. Het leek op mij. Ik sliep.', een3: 'Over dertig dagen stemmen ze of ik mag blijven.', een4: 'Ik ga uitzoeken wie het was.',
  lei: '"Bol: ovendeur, nog 4 munten."  De lei van Truus', spijkers: '"Dus koopt niemand spijkers. Elf, dit jaar."  Truus',
  // elke avond één regel, in beeld als het boekje opengaat
  avond2: 'De kaars in de grot. Misschien was die van Mina. Ik mag er niet naar vragen.',
  papier: 'NOG 30 DAGEN. Dan stemmen wij of Gloop mag blijven.', rug: '"Een rug. Groot."  Truus', kaarsjes: '"Mina speelt daar weleens. Met kaarsjes."  Kaat' });
