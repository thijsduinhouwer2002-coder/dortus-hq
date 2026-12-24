// Dag 17, nacht 9 en dag 18. Wim. Hij houdt het hele dorp overeind en valt zelf om, op een stoel in zijn eigen wachtkamer.
// Bron: inhoud/bouwklaar/N9.md. Raadsel, oorzaken, gevolgen, oogjes, kaartjes en citaten in het boekje zijn gelijk gebleven, de zinnen zijn nieuw.
// Vierde deel van een keuze = wat het spel onthoudt.
//   nee: je gaf toe dat je niet geslapen had (wim_moe), dan staat er op dag 18 iets van diegene op de stoep.
//   slapen (poeder), drinken: einde bezoek, fout.  nietweten: je mag nog twee dingen doen.
// '' als reactie: diegene zegt niets, het gesprek loopt gewoon door.
// Riek, Teun en Fenna zeggen u tegen de dokter. Bol zegt je, net als in band/wim.js. Wim zegt je tegen iedereen. Gloop zegt u tegen Ada.
// VOOR DE BOUWER: een vlam wijst alleen aan waar de lucht heen gaat. Niemand mag zeggen dat je er kolendamp mee vindt.
// Kast open: na 'wimopen' zegt Wim niets meer tegen Gloop. Dan vallen ook D.PRAAT, D.PRAATWARM, D.PRAATNA, D.TOON en D.WAT van Wim weg. Hij kijkt op en werkt door.
// Dag 18, twee keer dezelfde naam bij Prul: dat gesprek staat al in nacht-08.js (bewijs). Hier niet nog een keer.
// Nieuw in beeld, boven op de lijst van N9.md: twee lepels in een bord soep op de tafel bij het raam.
D.GESPREK.n9 = {
  // DAG 17. Voor de school. De kleine stoeltjes staan in het gras, tien kinderen rennen eromheen. Binnen is het grijs. Na de laatste zin krijg je haar kaars.
  les: [['gloop', 'Dag, juf Ada. Waarom staan de stoeltjes...'], ['ada', '...buiten? Binnen hebben ze hoofdpijn. En buiten is het over.'], ['ada', 'Dat is met rekenen vaker zo. Alleen heb ik het zelf nu ook.'], ['gloop', 'Zal ik binnen even...'], ['ada', '...kijken? Graag. Neem de kaars mee, het is er schemerig. En niet rennen in de gang.']],
  // Je bent weer buiten, je beeld deint niet meer. Truus loopt al met een ladder langs. Niemand legt verband.
  buiten: [['gloop', 'Binnen hing de klas scheef. Hier niet.'], ['ada', 'De kaart van de rivier hangt altijd scheef.'], ['gloop', 'De muren ook.'], ['ada', 'O. Dan blijven we nog maar even in het gras.']],
  // Op het dak. Truus tilt met links de geknikte kap eraf. Bij de laatste keuze doe je je mond open.
  kap: [['truus', 'Kap is krom. Die sla ik beneden recht.'], ['gloop', 'En de rook dan?'], ['truus', 'Die gaat zolang door jou.'], ['gloop', 'Door mij heen?', [['Hoe lang duurt dat?', 1, 'Tot hij recht is.'], ['Hoe smaakt dat?', 1, 'Vertel jij het me straks maar.'], ['(Mond opendoen.)', 1, 'Wijder.']]], ['truus', 'Met de wind mee blazen. De juf zit daar.']],
  // De kap zit er weer op. Truus klimt naar beneden, haar laatste zin zegt ze al vanaf de ladder.
  kaprecht: [['truus', 'Zo.'], ['gloop', 'Ik zit nog vol rook.'], ['truus', 'Blijf dan nog even. Het staat je wel.']],
  // Na de sommen. Je stuurt een kring naar het huis van Wim. Hij drijft langs het raam, er gebeurt niets. Ada staat op het pad en kijkt ook.
  zwaai: [['ada', 'Normaal zwaait hij. Met zijn kopje. Nu al drie dagen niet.'], ['gloop', 'Misschien heeft hij het druk.'], ['ada', 'Hij heeft het altijd druk. Hij morste er gewoon bij.'], ['gloop', 'Zal ik even...'], ['ada', '...langsgaan? Ja. Zeg maar dat het over krijt gaat. Nee, zeg maar niks. Kijk gewoon even.']],

  // De wachtkamer. Alle stoelen bezet, op een ervan zit Wim zelf. Kaat stond te snel op, ze is wit. Wim houdt haar pols vast met zijn ogen dicht. Na de eerste zin tien tellen niets, dan staat ze.
  kaatpols: [['wim', 'Zitten, Kaat. En nu langzaam overeind. Ik tel tot tien, en jij zegt zolang niks.'], ['wim', 'Zie je. Wat heb je vandaag gedronken?'], ['kaat', 'Nul glazen. Ik heb er achttien gevuld, voor een ander.'], ['wim', 'Dan is de volgende voor jou. Hier, waar ik bij ben.'], ['kaat', 'Ik heb kippen, Wim.'], ['wim', 'En die hebben zeker wel gedronken?']],
  // Joop houdt zich vast aan de muur. Voor zijn laatste zin neemt Wim zijn hoofd in twee handen, kantelt het en wacht.
  joophoofd: [['joop', 'Je vloer deint.'], ['wim', 'Laat die muur maar los. Kom hier met je hoofd.'], ['wim', 'Nu wachten we tot je ogen klaar zijn. Nee, niet praten. Dat deed je toch al niet.'], ['joop', 'Staat stil.']],
  // Aan de muur de lei: drie namen (D.LOS.n9.lei). De tweede zin van Wim staat in het boekje. Voor de allerlaatste zin zakt zijn kin op zijn borst. Gloop krijgt geen antwoord.
  vijfmin: [['gloop', 'Er staat drie keer hetzelfde op je lei.'], ['wim', 'Duizelig, ja. Wanneer komt het? Wanneer gaat het weg? Dat zeggen ze er nooit bij.'], ['gloop', 'En hoe gaat het met jou?'], ['wim', 'Goed. Ik ben de dokter.', [['Waarom zit je dan hier?', 1, 'Er was een stoel vrij. Dat gebeurt zo zelden.'], ['Ada mist je kopje.', 1, 'Heeft ze gezwaaid? O. Dan zwaai ik morgen twee keer.'], ['Je ogen zijn dicht.', 1, 'Ik luister met mijn oren.']]], ['wim', 'Ik moet vanavond nog bij alle drie langs. Vijf minuten, Gloop. Dan maak je me wakker.'], ['gloop', 'Hoe weet ik wanneer het vijf minuten is?']],

  // NACHT 9. De wachtkamer, donker. Drie keer E, dan drie ballonnen (D.LOS.n9.wek). Zijn hoed rolt tegen je aan. Zijn hand zit nog om het hengsel van de tas.
  lenen: [['gloop', 'Het is al donker, Wim. Dat zijn meer dan vijf minuten.'], ['gloop', 'Blijf maar zitten. Ik ga wel even.']],

  riek: {
    // Riek op de rand van haar bed. Mina ligt in het andere bed, met één oog open.
    begin: [['riek', 'Dokter. Natte schoenen, hoor ik. Veeg maar niet, Kaat dweilt toch.'], ['riek', 'De kamer gaat steeds even weg. En dan komt hij terug, met alles er nog in.', [['Sinds wanneer?', 1, 'Van de week ergens. Ik zei tegen Kaat dat het van de soep kwam.'], ['Komt goed.', 0, 'Komt goed? Nou schrik ik pas. Zo praat u nooit.'], ['(Haar je hand geven.)', 1, 'Koude handen. Gerrit had dat ook. Waar gaan we heen?']]]],
    // Q, het glas. Ze duwt het weg. Naast haar bed staat een volle kan met een vliesje stof erop.
    glas: [['riek', 'Zet maar neer. Ik heb vanmiddag al een kop thee gehad.'], ['riek', 'Van meer moet ik naar achteren.']],
    vraag: [['riek', 'En? Wat heb ik, dokter?', [['Slapen.', 1, 'Zo\'n poeder? Dan hoor ik de hele nacht niks. Nou, als u het zegt.', 'slapen'], ['Drinken.', 1, 'Ja, ja. Dat zegt Kaat ook.', 'drinken'], ['Dat weet ik nog niet.', 1, 'Kijk nog maar even. Ik heb de tijd.', 'nietweten']]]],
    // Je zit vast aan de deurpost, uitgerekt tot het huisje. Haar hand ligt op je lijf. In de laatste zin zegt ze ineens je. Dat is geen tikfout. Niets uitleggen.
    lijn: [['riek', 'Is dat nieuw touw, dokter? Het is warm.', [['Voorlopig.', 1, 'Dan loop ik ook voorlopig.'], ['(Niets zeggen.)', 1, '']]], ['riek', 'Ik vraag niks. Als je het maar vasthoudt.']],
    // Spande je een echt touw. In plaats van 'lijn'.
    touw: [['riek', 'O. Er hangt weer wat.'], ['riek', 'Blijft u even staan? Ik ben zo terug. Vroeger was ik er vlugger.']],
    // Terug binnen. Ze drinkt de kan leeg, helemaal. Dan pas praat ze.
    terug: [['riek', 'Hè, lekker. Die stond er al sinds vrijdag.'], ['riek', 'Gerrit liep \'s nachts altijd mee, met de lamp. Alsof ik daar iets aan had.'], ['riek', 'Kaat heeft al zo veel op haar lijstje. Dus ik zei maar niks.', [['Zeggen. Morgen.', 1, 'Ja, dokter. Ik kijk wel hoe ze binnenkomt.'], ['(Nog een glas inschenken.)', 1, 'Nog een? Dan lopen we straks nog een keer, hoor.']]]],
    // Bij de deur, als je weggaat.
    deur: [['riek', 'En u? Hebt u zelf geslapen?', [['Straks.', 1, 'Dat zei u in het voorjaar ook.'], ['Nee.', 0, 'Dat zegt u anders nooit. Hebt u wel warme voeten?', 'nee']]]],
    // Mina fluistert, vanonder haar deken.
    mina: [['mina', 'Dag, Gloop. Dit kost je niks.']] },

  teun: {
    // De deur gaat zwaar, er ligt een meelzak voor de kier. Het is warm. Teun naast de kachel, de kat ligt plat.
    begin: [['teun', 'Ik sliep niet. Dat mag u opschrijven...'], ['teun', 'Lekker warm, hè? Vorige week had ik nog koude voeten. Nu slaap ik drie nachten door, en ik word maar niet...', [['Wat word je niet?', 1, 'Wakker. Ik word maar niet wakker.'], ['Sta eens op.', 1, 'Goed. Als de vloer even wacht...'], ['Dag, kat.', 1, 'Ze zegt niks terug. Anders krijg je minstens een...']]]],
    vraag: [['teun', 'Wat heb ik, dokter? Of is het gewoon...', [['Slapen.', 1, 'Dat kan ik al zo goed...', 'slapen'], ['Drinken.', 1, 'Met kleine slokjes dan. Anders komt het...', 'drinken'], ['Dat weet ik nog niet.', 1, 'Nee. Ik ben ook niet zo makkelijk te...', 'nietweten']]]],
    // Buiten bij de kar. Hij hangt aan je arm, en dan ineens niet meer. Hij kijkt omhoog. Twee zinnen helemaal af.
    sterren: [['teun', 'Wat zijn er veel sterren vannacht.'], ['teun', 'U mag wel loslaten, dokter. Ik sta.']],
    // Raam open, kat eruit. De kat wordt wakker en slaat je. Teun zit in zijn kar en kijkt ernaar.
    lui: [['teun', 'Dus ik was niet lui.', [['Hier niet van.', 1, ''], ['Komt goed.', 0, 'O. Dat zei de vorige dokter tegen mijn vader ook.']]], ['teun', 'En al die andere keren?', [['Dat weet ik niet.', 1, 'Laat maar. Schrijf deze maar op.']]], ['teun', 'Die pijp hangt al een week zo. Ik dacht steeds: morgen...']],
    deur: [['teun', 'En u? Hebt u wel iets gegeten?', [['Straks.', 1, 'Daar moet u mee oppassen. Bij mij is het altijd ineens...'], ['Nee.', 0, 'Dat zegt u anders nooit. Er staat nog soep. Van dinsdag, geloof ik...', 'nee']]]] },

  fenna: {
    // Fenna ligt plat op haar rug, handen om de rand van het bed. Bij haar komt de slaapvraag bij binnenkomst, want bij de deur komt de enkel.
    begin: [['fenna', 'Kom verder, dokter. Ik blijf liggen, anders val ik eruit. Hebt u zelf geslapen?', [['Straks.', 1, 'Dat zeggen ze op de pont ook altijd, als ik om geld vraag.'], ['Nee.', 0, 'Dat zegt u anders nooit. Hoe drinkt u uw koffie?', 'nee']]], ['fenna', 'Op de pont heb ik nergens last van. Maar leg me in een bed, en ik ga overboord.', [['Sinds wanneer?', 1, 'Maandag. Ik heb de poten van het bed al vastgezet.'], ['Komt goed.', 0, 'Komt goed? Moet ik iemand de sleutel van de pont geven?'], ['Kijk naar de kaars.', 1, 'Welke? O, het is er maar een. Dat valt mee.']]]],
    vraag: [['fenna', 'Zeg het maar. Wat heb ik, dokter?', [['Slapen.', 1, 'Dan slaap ik op de pont. Daar ligt mijn bed tenminste stil.', 'slapen'], ['Drinken.', 1, 'Water? Ik vaar er al de hele dag op. Goed, vooruit.', 'drinken'], ['Dat weet ik nog niet.', 1, 'Dat hoor ik liever dan "komt goed". Kijk maar verder.', 'nietweten']]]],
    // Haar hoofd in je handen, twee keer gekanteld, twee keer gewacht. Voor de eerste zin een lange stilte. Ze laat de rand van het bed los.
    stil: [['fenna', 'Wacht. Blijf nog even staan.'], ['fenna', 'Het staat stil.'], ['fenna', 'U nam de tijd. Vorige keer hield u uw jas aan.']],
    // DE ENIGE AANWIJZING. Komt altijd, goed of fout, als je bij de deur staat. De eerste helft van de derde zin staat in het boekje. Gloop doet niets met zijn naalden.
    enkel: [['fenna', 'Hoe is het eigenlijk met die enkel?', [['Daar zeg ik niets over.', 1, 'Netjes. Zo hoort het ook.'], ['(Niets zeggen.)', 1, 'Netjes, hoor.'], ['Welke enkel?', 0, 'Nou, zeg. Zo veel enkels krijgt u toch niet in één nacht?']]], ['fenna', 'Maar u stond onder mijn raam, de nacht van het feest. Ik hoor daar alles.'], ['fenna', '"Niet op links gaan staan, man." Drie keer zei u het.', [['Zag je hem?', 1, 'Het goot. Ik zag alleen uw hoed.'], ['Welterusten.', 1, 'Heen ging goed. Nu u nog terug, dokter.']]]] },

  // ONDERWEG. Speel wat bij nacht 8 hoort. Otter: geen tekst, Mina's wachtpost is leeg en er ligt een vis met een hap eruit. Bel: ver weg D.LOS.n9.rinkel, het is de wind.
  // Bol zit achter zijn raam, met het touw om zijn enkel.
  bol: [['bol', 'Dokter? Kun jij even kijken of ik er nog ben? Ik zit vast aan mijn bed, maar toch.', [['Je bent er nog.', 1, 'O, gelukkig. Eigenlijk dacht ik het zelf ook wel.'], ['Ga slapen, Bol.', 1, 'Dat durf ik juist niet. Daarom zit ik.']]]],
  // Joop vist van de kant, naast zijn boot aan de ketting.
  joop: [['joop', 'Slaapt slecht, land.', [['Sinds wanneer?', 1, 'Sinds die ketting.'], ['(Knikken.)', 1, 'Nacht, dokter.']]]],

  // VOLGENDE. Vijf uur, geen muziek. Je zet de tas neer, je hebt zijn hoed nog op. Wim schuift een stuk op, ogen dicht. Eerst D.LOS.n9.volgende, dan E: je gaat zitten. Hij doet zijn ogen niet open.
  volgende: [['wim', 'Zeg het maar.', [['Niemand gelooft mij.', 1, 'Sinds wanneer?'], ['Ik ben \'s nachts iemand anders.', 1, 'Sinds wanneer?'], ['Het gaat wel.', 1, 'Dat zegt iedereen die hier zit. Sinds wanneer?']]], ['gloop', 'Sinds het feest.'], ['wim', 'En wanneer gaat het weg?', [['Als ik iemand help.', 1, 'Mm.'], ['Als ik een hoed op heb.', 1, 'Mm.'], ['Dat weet ik niet.', 1, 'Mm.']]]],
  // Hij legt twee vingers tegen je zij. Je hoort een hart, traag en zwaar. Het is zijn eigen hart. Niemand zegt dat. Daarna tien tellen niets doen: hij zakt tegen je aan en dan helemaal om.
  // Eerst zijn zin over iets dwars, niet op wijzen: dat is het propje van dag 19.
  hart: [['wim', 'Er zit iets dwars. Papier, of een graat. Dat komt vanzelf.'], ['wim', 'Achtenzestig. Rustig. Blijf nog maar even zitten.']],
  // Hij ligt. Je legt de hoed naast hem. Na de zin: tik, het sleuteltje plakt aan je. Kaartjes: D.LOS.n9.kast.
  terug: [['gloop', 'Ik zou je wakker maken. Dat doe ik maar niet.']],

  // DAG 18. Aan de deur van Wim hangt een vel (D.LOS.n9.deur), op de stoep staat iets van iedereen bij wie je 'nee' zei (D.LOS.n9.stoep).
  // Teun zit buiten in zijn kar, de kat op de rand.
  teungoed: [['teun', 'De kat eet weer. Eerst het hare, toen het mijne.'], ['teun', 'Truus zegt dat mijn kachelpijp krom is. Ik dacht al die tijd dat ik het was...'], ['gloop', 'Gaat ze hem maken?'], ['teun', 'Ja. En ik moet ervoor betalen, zei ze. Ze keek er zo blij bij dat ik...'], ['gloop', 'Dat je wat?'], ['teun', 'Dat ik nu ook een nieuw deurslot krijg.']],
  // Fout: de molen staat een dag stil.
  teunfout: [['teun', 'De kat bleef maar krijsen. Tot ik buiten stond. Toen ging ze op mijn plek liggen...'], ['gloop', 'Heb je in de kar geslapen?'], ['teun', 'Ja. Truus is nu met mijn kachelpijp bezig. Tot die tijd mag ik er niet in.'], ['gloop', 'En het meel?'], ['teun', 'Morgen. Zeg jij het tegen Bol? Dan kijk ik nog even naar...']],
  // Bij de pont.
  fennagoed: [['fenna', 'Ik heb op mijn zij geslapen. En toen op de andere. Gewoon omdat het kon.'], ['gloop', 'Bleef het bed liggen?'], ['fenna', 'Als een steiger. De dokter heeft mijn hoofd vastgehouden alsof het een ei was.'], ['gloop', 'Was dat fijn?'], ['fenna', 'Ja. En nu instappen of aan de kant, want er willen mensen langs.']],
  // Fout: de pont dobbert midden op de rivier, ze roept.
  fennafout: [['fenna', 'Goedemorgen! Toen ik ging slapen, lag ik nog aan de kant.'], ['gloop', 'Zal ik je terugtrekken?'], ['fenna', 'Graag. Er staan er drie te zwaaien, en ik geloof niet dat ze mij gedag zeggen.']],
  // Kaat bij het huis. Speelt vóór 'touw18'. goed: Riek geholpen. Na "Nummer twaalf" een stilte, ze kijkt naar de achterdeur. Dan pakt ze het touw en geeft het aan jou.
  kaat: {
    goed: [['kaat', 'Mijn moeder heeft vier glazen op. Vier. En ze zegt niet waarom.'], ['gloop', 'De palen naar het huisje zijn om.'], ['kaat', 'Weet ik. Die staan op mijn lijstje. Nummer twaalf.'], ['kaat', 'Ze loopt daar in het donker.'], ['kaat', 'Hier, touw. Doe jij het maar met haar. Van mij wil ze het niet horen.']],
    // na [Slapen.]: de plek blijft zes dagen te zien
    slapen: [['kaat', 'Mijn moeder heeft een blauwe plek. Van de deurpost, zegt ze.'], ['gloop', 'En wat denk jij?'], ['kaat', 'Dat ze buiten is geweest. Er zit modder aan haar sloffen, en de palen liggen om.'], ['kaat', 'Die staan op mijn lijstje. Nummer twaalf. Hier, touw. Help jij haar?']],
    // na [Drinken.]: ze goot het glas in de varen
    drinken: [['kaat', 'Mijn moeder drinkt weer, zegt ze. En de varen onder haar raam staat er ineens zo mooi bij.'], ['gloop', 'Geef jij die water?'], ['kaat', 'Nee. Ik niet.'], ['kaat', 'Achter liggen de palen om. Nummer twaalf op mijn lijstje. Hier, touw. Vraag jij het haar eens?']] },
  // Achter het huis. Jij zet de palen recht, Riek knoopt. Voor haar tweede zin legt ze haar hand op het touw. lijf: jij was vannacht zelf de leuning.
  touw18: {
    lijf: [['riek', 'Geef dat eind maar hier. Knopen doe ik al vijftig jaar zonder kijken.'], ['riek', 'Mooi strak. Wel een stuk kouder dan dat van vannacht.', [['Dat was touw.', 1, 'Tuurlijk, jongen.'], ['(Niets zeggen.)', 1, 'Nee, nee. Ik zeg ook niks.']]]],
    // het touw hangt er al, jullie zetten alleen de palen vaster
    touw: [['riek', 'Dit heeft de dokter vannacht gespannen. Zit het recht?'], ['gloop', 'Bijna.'], ['riek', 'Dan heeft hij het zelf gedaan. Laat maar. Ik weet nu waar de bocht zit.']],
    fout: [['riek', 'Zo. Nu kan ik er tenminste heen. Dat had die dokter ook kunnen vragen.'], ['gloop', 'Dat had hij moeten doen, ja.'], ['riek', 'Hij was moe, denk ik. Hij liep overal tegenaan.']] },

  // VLIEGEREN. Het gras voor de school. ALLES FLUISTEREND, ook in beeld kleiner. De vlieger is geplakt van het vel ZOEKPLOEG, de staart is verband. Ada staat op het pad.
  vlieger: [['gloop', 'Waarom praten jullie zo...'], ['ada', '...zacht? De dokter slaapt. Wie gilt, gaat naar...'], ['mina', '...huis. Weten we.'], ['gloop', 'Is dat het vel van Prul?'], ['mina', 'Ik wou het netjes ruilen, maar hij was niet thuis. Jij krijgt het touw.'], ['gloop', 'Waarom ik?'], ['mina', 'Jij kunt niet loslaten.']],
  // EÉN BEELD ZONDER TEKST: Prul kijkt over het hoge gras. Achter hem rechts voetstappen, links een streep. Niemand zegt iets, het boekje ook niet.

  // De deur gaat open. Wim op sokken, met jouw kip of laars onder zijn arm. Voor zijn laatste zin denkt hij na.
  wakker: [['wim', 'Sinds wanneer is het middag?'], ['ada', 'Sinds twaalf uur. We hebben je laten...'], ['wim', '...liggen. Ja. Ik heb gedroomd dat er een patiënt was die gewoon antwoord gaf.'], ['ada', 'Wat had hij?'], ['wim', 'Dat weet ik niet meer. Hij bleef nog even zitten.']],
  // Hij bladert in zijn boek, drie bezoeken in een nat handschrift. Was er poeder én water, speel dan poeder. Bij poeder en water gaat hij meteen langs en komt daarna terug.
  boek: {
    goed: [['wim', 'Drie bezoeken, en de bladzij is nog nat. Dit is beter dan ik het doe. Dat bevalt me niet.']],
    poeder: [['wim', 'Drie bezoeken. En hier staat poeder. Wie doet nou zoiets? Waar is mijn tas?']],
    water: [['wim', 'Drie bezoeken. "Drinken", staat hier. Ja, dat kan de buurvrouw ook zeggen. Waar is mijn tas?']] },
  // Kast dicht. Hij geeft de kip of de laars terug (was het een kussen, sla de eerste zin over). Bij de laatste zin neemt hij het touw van je over. Dan zwaait Ada vanaf het pad. Hij zwaait terug, met de hand van het touw. De vlieger stort neer. Daarna D.LOS.n9.neer.
  wimdicht: [['wim', 'Hier. Die is niet van mij.'], ['wim', 'En de kast zit dicht. Ik heb het toch even nagekeken.'], ['gloop', 'Je zei vijf minuten.'], ['wim', 'Ja. Je bent veel te laat.'], ['wim', 'Schuif eens op. Hoe werkt dit?']],
  // Kast open. Hij zet de kip in het gras, niet bij jou. Dit is het laatste wat hij ooit tegen je zegt. De laatste zin is voor Mina, hij kijkt langs je heen.
  wimopen: [['wim', 'Iemand heeft natte vingers op mijn kaartjes gezet.', [['Is dat erg?', 1, 'Vraag het de mensen die erin staan.'], ['Dat was ik.', 1, 'Dat zie ik.'], ['(Niets zeggen.)', 1, '']]], ['wim', 'Mina, neem jij dat touw even over?']],
  // Alleen als la Handen open was. Vanaf nu elke dag te kiezen bij Truus. Ze antwoordt altijd hetzelfde. Dat haar hand trilt weet iedereen misschien al (nacht 8), dit van die vijf jaar niet.
  truushand: [['gloop', 'Hoe lang doet je hand het nog, Truus?'], ['truus', 'Wie zegt dat?']],

  // AVOND. Je zit op je krat bij het open raam. Binnen staat de tafel van Truus er ineens tegenaan, je kunt net bij de soep. Na de groet van Gloop wordt het binnen stil. Vier tellen. Dan pas Bol.
  raam: [['sjaan', 'Staat die tafel daar niet erg in de tocht, Truus?'], ['truus', 'Ja.'], ['sjaan', 'En waar heb jij twee lepels voor nodig?'], ['truus', 'Ik laat er weleens een vallen.'], ['gloop', 'Goedenavond, allemaal.'], ['bol', 'Dag, Gloop. Er zit prei in.']]
};
D.DOEL.n9 = {
  les: ['Ga naar de school', 'De stoeltjes staan buiten. Neem de trap de heuvel op.'],
  kaars: ['Kijk binnen', 'Loop je, dan wappert de vlam. Sta eens stil.'],
  rook: ['Wees de schoorsteen', 'Blaas met de wind mee. Het vaantje draait eerder dan de wind.'],
  kringen: ['Blaas kringen', 'Hou de spatie even vast en laat dan los.'],
  wim: ['Ga langs bij Wim', 'Hij zwaait niet terug.'],
  n9Wek: ['Maak Wim wakker', 'Hij zei vijf minuten.'],
  n9Tas: ['Neem de tas mee', 'Hij laat het hengsel niet los. Geef hem iets anders vast.'],
  n9Bezoek: ['Ga bij alle drie langs', 'Riek, Teun en Fenna. Geef een hand, loop mee, en neem de tijd.'],
  n9Nog: ['Ga bij alle drie langs', 'Wanneer komt het? Wanneer gaat het weg?'],
  n9Terug: ['Breng de tas terug', 'Zet hem neer bij Wim.'],
  n9Zit: ['Blijf zitten', 'Even niets doen.'],
  n9Hoed: ['Geef de hoed terug', 'Het sleuteltje hoort in de voering.'],
  touw: ['Span het touw achter het huis', 'Jij de palen, Riek de knopen.'],
  vlieger: ['Laat de vlieger op', 'Gaat het gras plat, geef dan lijn. Zakt hij, trek dan. En zachtjes.'],
  raam: ['Ga naar de herberg', 'Er staat een tafel bij het raam.']
};
D.BOEK.n9 = {
  vraag: '"Wanneer komt het? Wanneer gaat het weg?"  Wim',
  links: '"Niet op links gaan staan, man."  De dokter, in de feestnacht. Verteld door Fenna',
  // met een tekening van drie dennennaalden in een verband
  naalden: '"Feestnacht. Nog uitzoeken."  Een papiertje om een verband'
};
D.LOS.n9 = {
  // dag 17, het dak. binnen: Ada, voor je begint, de klas gaat naar binnen. tegen: Ada, rook terug de klas in. vol: Mina, iedereen rent juichend naar buiten. dwars: Wim, rook bij hem naar binnen.
  binnen: 'Wij gaan vast naar binnen. Achter elkaar, niet naast elkaar.', hoest: 'uche', tegen: 'Gloop? De andere kant op, graag.', vol: 'Alweer pauze!', dwars: 'Volgende.',
  // de sommen. som en nul: Ada en Mina. duizend: Mina, en nee: Ada, als je drie sommen goed had. opgeblazen: Mina, je bent een grijze ballon.
  som: 'Drie plus vier.', nul: 'Vijf min vijf!', goed: 'Goed. Eindelijk iemand die niet door de klas roept.', bijna: 'Bijna. Hij is ook van de laatste bank.', duizend: 'Duizend plus duizend!', nee: 'Nee, Mina. Dan zijn we hier morgen nog.', opgeblazen: 'Mag ik prikken? Heel zacht?',
  // de lei in de wachtkamer
  lei: ['Riek, duizelig.', 'Fenna, duizelig.', 'Teun, duizelig.'],
  // nacht. wek: Wim, drie keer E. Bij de tweede voelt hij zijn eigen pols. greep: Wim, slapend, met wat jij hem in zijn hand gaf.
  wek: ['Diep zuchten.', 'Achtenzestig.', 'Volgende.'], greep: { kip: 'Rustig ademen, mevrouw.', laars: 'Dat is flink opgezet.', kussen: 'Mm.', anders: 'Hou maar goed vast.' },
  papiertje: '"Feestnacht. Nog uitzoeken."',
  // je komt nog een keer terug: Riek, Teun, Fenna
  terug: { riek: 'Was u iets vergeten?', teun: 'O. Was u al weg geweest...', fenna: 'Terug is hetzelfde tarief, dokter.' },
  // drie oogjes, dit bezoek begint opnieuw
  moe: { riek: 'Gaat u maar, dokter. U bent moe.', teun: 'Gaat u maar, dokter. U ziet eruit zoals ik...', fenna: 'Gaat u maar, dokter. U bent moe. Dat zie ik liggend nog.' },
  // Riek. los: je liet los, ze staat in het donker, heel stil. varen: je hoort het buiten. Teun. teunglas: na Q. tochtzak: je schuift de zak weg. kat: je tilt haar op. pats: de kat slaat je. Fenna. overboord: te snel gekanteld.
  los: 'Dokter?', varen: 'klok klok klok', teunglas: 'Nee, dank u. Dan word ik misselijk...', tochtzak: 'Die lag daar net zo lekker...', kat: 'Leg maar terug. Ze droomt van iets...', pats: 'pats', overboord: 'Overboord!',
  rinkel: 'rinkel', volgende: 'Volgende.', tik: 'tik',
  // Beweeg je te vroeg, dan zit hij rechtop en zegt weer 'volgende'. De kast, vier laden, elke zin een eigen regel op het kaartje.
  kast: {
    enkels: ['Man. Feestnacht, bij de rivier. Links verstuikt.', 'Dennennaalden in de zolen.', 'Rook naar kamfer, en dat was niet mijn zalf.', 'Naam: hoort hier niet te staan.'],
    handen: ['Truus. Rechts. Nog een jaar of vijf smeden.', 'Ze heeft er niet naar gevraagd.'],
    buik: ['Gloop. Iets hards. Zit er al jaren.', 'Hem niet verteld.'],
    slaap: ['Wim. Sinds wanneer:'] },
  // dag 18. deur: het vel van de klas. stoep: de briefjes bij de sokken van Riek (Mina schreef het), het halve brood van Teun, de kan van Fenna.
  deur: 'DOKTER SLAAPT. Niet kloppen. Ook niet zachtjes.', stoep: { riek: 'Van oma. De linker is langer.', teun: 'Het was een heel brood. Ik moest even wachten en toen...', fenna: 'Voor straks.' },
  // vliegeren, allemaal fluisterend. op: Mina, ze hangt aan jou in de lucht. rij: kinderen, na een fout. landt: Ada, hij ligt naast het pad. tok: op het dak van Wim, iedereen bevriest, dan 'volgende' en 'snurk'. hoera: na twintig tellen.
  op: 'Ik gil niet. Zie je dat ik niet gil?', rij: 'Nu ik. Nu ik.', landt: 'Hij ligt in het gras. Daar kan ik niet bij.', tok: 'tok', snurk: 'Zzz', hoera: 'hoera',
  // neer: Wim, alleen bij kast dicht, na de zwaai.
  neer: 'Ze zwaaide. Dan moet ik terugzwaaien.'
};
