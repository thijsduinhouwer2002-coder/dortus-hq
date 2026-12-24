// Dag 13, nacht 7 en dag 14. Joop en Fenna, samen in een roeiboot in de mist. Hij heeft vier woorden, zij heeft er elf jaar op gewacht.
// Bron: inhoud/bouwklaar/N7.md. Route, geluiden, oogjes, uitkomsten en het citaat in het boekje zijn gelijk gebleven.
// JOOP ZEGT HOOGUIT VIER WOORDEN PER ZIN. Eén uitzondering: ketsen met zes sprongen (hieronder bij D.LOS.n7.kets en bij ketsVraag).
// In de boot geldt hetzelfde voor de speler: een antwoord van meer dan vier woorden kost een oogje (0). Na twee oogjes vallen de lange antwoorden weg.
// Pas als Fenna weet dat jij het bent (uitkomst gebeld) mag een antwoord weer lang zijn.
// Vierde deel van een keuze: gezegd, los = de uitkomst in `fenna`. spijt, weer = haal alleen dat antwoord weg en laat de rest staan. De derde uitkomst, gebeld, komt van de bel (E), niet van een antwoord.
// De schipper heeft geen naam in het spel. Zijn zinnen staan daarom in D.LOS.n7.schipper: een ballon van boven de boeg, geen portret.
// NIEUW IN BEELD (boven op de lijst in N7.md): niets. De broodjes van Fenna en het vroegere opschuiven van Bol worden alleen genoemd.
D.GESPREK.n7 = {
  // DAG 13. De steiger, vijf gaten erin. Joop zit ervoor met zijn pijp. Fenna staat bij de pont, met haar rug naar hem toe. Bij zijn laatste zin kijkt hij niet haar kant op.
  steiger: [['joop', 'Vijf planken weg. Storm.'], ['gloop', 'Weet je waar ze liggen?'], ['joop', 'Vijf kanten op.'], ['gloop', 'Zal ik ze halen? Ik drijf vanzelf.'], ['joop', 'Ja. Achteruit. Neem de boot.', [['Welke boot?', 1, 'De blauwe. Die drijft.'], ['Ik heb nog nooit gepeddeld.', 1, 'Links. Rechts. Niet omvallen.'], ['Ga je mee?', 1, 'Nee. Pijp is aan.']]], ['gloop', 'Fenna staat daar ook. Zal ik haar vragen?'], ['joop', 'Het waait, hè.']],
  // Bij de pont, voor of na het vorige. Joop zit op gehoorsafstand.
  pontfenna: [['fenna', 'Morgenvroeg komt de boot weer, voor het eerst sinds de storm. Hij kan alleen nergens liggen.'], ['gloop', 'Weet Joop dat?'], ['fenna', 'Joop weet dat. Joop zegt alleen niet dat hij het weet. Wil jij hem zeggen dat ik het gezegd heb?'], ['gloop', 'Hij zit daar. Ik denk dat hij je kan horen.'], ['fenna', 'Vast wel. Maar als ik het zeg, begint hij over de wind.']],
  // Niet verplicht. Terug bij Joop, na pontfenna.
  doorgeven: [['gloop', 'Fenna heeft gezegd dat de boot morgen komt.'], ['joop', 'Komt er een boot?'], ['gloop', 'Ze zei al dat je dat zou zeggen.'], ['joop', 'Wat zei ze nog?'], ['gloop', 'Verder niks.'], ['joop', 'Nee. Wind staat verkeerd.']],
  // De vijfde plank ligt, de steigerkop zegt krak. Ze staan er allebei bij, met jou ertussen, en praten geen van beiden tegen elkaar.
  steigerklaar: [['fenna', 'Kijk, hij ligt recht! Na de storm dreef de helft in het riet, en ik maar vissen naar planken.'], ['joop', 'Hoort zo.'], ['gloop', 'De kop kraakt nog wel.'], ['joop', 'Hoort ook zo.'], ['fenna', 'Die kop zegt meer dan hij.']],
  // Bij het toegangshek van de pont. De tang hangt aan een ketting aan het hek. Na de laatste zin duw je zelf het hek open: het piept hard en valt weer dicht. De was waait, het hek niet. Niemand zegt daar iets over.
  kaartje: [['fenna', 'Hier, een kaartje. Dat heb je wel verdiend, met vijf planken.'], ['gloop', 'Mag ik het thuis knippen? Dan gaat het morgen sneller.'], ['fenna', 'Thuis heb je die tang niet. Je moet hier staan, anders is het gewoon een gaatje.'], ['gloop', 'Het is een ankertje geworden.'], ['fenna', 'Netjes, toch? Duw maar tegen het hek. Het gaat wat zwaar.']],
  // Eind van de middag, de lucht trekt dicht. Joop voor zijn deur, pijp in zijn mond. Het vel hangt al op het raadhuis.
  ziek: [['joop', 'Ik ben ziek.'], ['gloop', 'Wat heb je?'], ['joop', 'Mistwacht.'], ['gloop', 'Doet dat pijn?'], ['joop', 'Vanaf vijf uur.', [['Zal ik iets voor je halen?', 1, 'Nee. Zeg het Fenna.'], ['Fenna rekent op je.', 1, 'Het trekt dicht, hè.'], ['Vanmorgen was je niet ziek.', 1, 'Vanmorgen was het helder.']]], ['joop', 'Ik ga liggen.']],
  // Meteen daarna, bij de pont. Fenna wast twee bekers af. Haar laatste zin zegt ze met haar rug naar je toe.
  fennaziek: [['fenna', 'Ziek. Vorig jaar had hij een begrafenis.'], ['gloop', 'Van wie?'], ['fenna', 'Dat wist hij ook nog niet.'], ['gloop', 'Ik wil wel mee.'], ['fenna', 'Van mij mag je. Maar van Prul moet Joop mee, want die staat op het vel. Anders krijg ik de bel niet.', [['Moet je dan alleen?', 1, 'Alleen mag niet. Vorig jaar voer de boot gewoon door. Heen, en geen terug.'], ['Hij had wel een pijp aan.', 1, 'Dan zal het de longen niet zijn.'], ['Misschien is hij straks beter.', 1, 'Om zeven uur wel, ja. Dan is het voorbij.']]], ['gloop', 'Waarom was je dan twee bekers af?'], ['fenna', 'Voor als ik er een laat vallen.']],

  // NACHT 7. Je ligt naast de boei. Kring van drie bootlengtes, een lamp, twee bekers, de rest is wit. Na "Je bent er" kijkt ze eerst een tijdje naar het water. Daarna pas de beker.
  instappen: [['fenna', 'Je bent er.'], ['fenna', 'Ik had voor de zekerheid toch maar twee bekers bij me. Nog steeds drie scheppen?', [['Drie.', 1, 'Zitten er al in. Roeren moet je zelf doen.'], ['Ik drink het tegenwoordig zonder.', 0, 'O? Dan moet je niet roeren. Misschien proef je er niks van.'], ['Mistig.', 1, 'Ja, Joop. Vandaar de mistwacht.']]]],
  // Direct erachteraan. Bij de laatste zin krijg je de riem.
  uitleg: [['fenna', 'Hij komt van boven, en hij ziet niks. Toetert hij, dan luid jij de bel.'], ['fenna', 'Dan vaart hij in een rechte lijn op je af. Dus bel alleen bij iets wat vastligt.'], ['fenna', 'En altijd antwoorden, ook als je niks te zeggen hebt. Anders denkt hij dat er niemand is.', [['Ja.', 1, 'Kijk, dat ging al goed.'], ['Weet ik.', 1, 'Dat weet ik ook wel. Ik zeg het toch even.'], ['Dichte mist.', 1, 'Vooruit, dat telt ook als antwoord.']]], ['fenna', 'Hij toetert, jij belt. Zo doen we dat hier. Nou, jij roeit, ik luister.']],
  // Terwijl de boot naar het riet vaart. Komt altijd. Ze kijkt het wit in, niet naar jou. De eerste zin staat letterlijk in het boekje.
  zonderlamp: [['fenna', 'In de nacht van het feest voer een roeiboot naar de overkant. Zonder lamp.'], ['fenna', 'Ik zag hem vanuit mijn raam, toen het bliksemde. Ik heb nog gebeld.'], ['fenna', 'Er kwam niks terug. Dus toen dacht ik: o, dat is Joop.', [['Ik was het niet.', 1, 'Dat kan. Je zegt het alleen wel vlug.'], ['Heb je dat aan iemand verteld?', 0, 'Nee. Jij zegt al zo weinig. Dan ga ik het niet voor je doen.'], ['Veel regen, toen.', 1, 'Ja. Daar begon je de volgende dag ook over.']]], ['fenna', 'Nou ja. Ik wou het één keer gezegd hebben.']],
  // De boot glijdt van het riet naar de boei, vlak langs jullie: gele raampjes, een slaper met zijn wang tegen het glas, en één leeg bankje voor twee. Daar zegt niemand iets over. Voor de derde zin is de boot voorbij.
  hek: [['fenna', 'Dat is hem dus. Kwart over zes.'], ['fenna', 'Zag je die ene, met zijn wang tegen het raam? Die komt straks met een platte wang aan.'], ['fenna', 'Ik stond daar, met mijn jas aan. Elf jaar geleden. Je vraagt nooit waarom ik niet ben ingestapt.', [['Waarom niet?', 1, 'In mijn eentje vond ik er niks aan.'], ['Je had toch gewoon kunnen gaan?', 0, 'Ja. Jij ook.'], ['Het was mistig.', 1, 'Het was helder, Joop. Je kon alles zien.']]], ['fenna', 'Ik hoorde het hek piepen. Ik keek niet om. Ik dacht: hij komt zo naast me staan.'], ['fenna', 'En toen er niemand kwam, dacht ik: dan was het de wind.'], ['fenna', 'Ik had twee broodjes met kaas bij me. Die heb ik toen maar allebei opgegeten.']],
  // Bij de steiger, vlak voor je belt. Na de tweede zin: de boot toetert lang, het water wordt stil, geen wind. Ver weg piept het hek, één keer. Fenna kijkt die kant op en dan weer naar jou. DAN PAS komen de antwoorden, en de bel (E) doet het ook. Er loopt geen tijd.
  vraag: [['fenna', 'Ik heb je één ding nooit gevraagd.'], ['fenna', 'Dat doe ik nu ook niet.', [['Ik stond er.', 1, '', 'gezegd'], ['Ik had me verslapen.', 1, '', 'los'], ['Het spijt me.', 1, 'Wat?', 'spijt'], ['Mistig.', 1, 'Ja. Dat zie ik.', 'weer']]]],
  // Uitkomst A. Ze lacht niet en ze huilt niet. De boot toetert nog eens. Voor "Kom" legt ze haar hand op de bel, over die van jou. Na "Kom" luiden jullie samen, en als het geluid weg is, zegt ze de laatste zin.
  gezegd: [['fenna', 'Waar?', [['Bij het hek.', 1, '']]], ['fenna', 'Hoe lang?', [['Te kort.', 1, '']]], ['fenna', 'Kom. Hij daar wacht ook nog op antwoord.'], ['fenna', 'Dus het was niet de wind.']],
  // Uitkomst B. Jij belde, en het geluid hangt lang na. Het derde oogje gaat open, en ze blijft zitten. Voor de laatste zin giet ze de tweede beker leeg, spoelt hem om en geeft hem aan jou.
  gebeld: [['fenna', 'Joop was nu over het weer begonnen.'], ['fenna', 'Nee, blijf maar zitten. Je belt goed.'], ['fenna', 'Weet jij of hij er was?', [['Dat moet hij zelf zeggen.', 1, 'Ja. Dat is nou net het vervelende.'], ['(Niets zeggen.)', 1, 'Je weet het dus. Die pet staat je goed, hoor.']]], ['fenna', 'Deze beker is van hem. Hij mag hem zelf komen terugbrengen.']],
  // Uitkomst C. Na "Ja" piept het hek nog een keer, en nu kijkt ze niet. Na haar laatste zin luidt ze zelf de bel, en daarna gaat de tweede beker leeg over de rand.
  los: [['fenna', 'Verslapen.', [['Ja.', 1, '']]], ['fenna', 'Lig ik er elf jaar wakker van, en jij lag te slapen.'], ['fenna', 'Dan was het de wind. Goed.'], ['fenna', 'Iemand moet dat hek eens smeren.']],
  // De boeg stopt een handbreed voor de steiger, krak. Je vangt het touw. Eerst de ballon D.LOS.n7.schipper.twee van boven, dan Fenna omhoog.
  aanleggen: { gezegd: [['fenna', 'Vandaag niet. Maar vraag het nog eens.']], gebeld: [['fenna', 'Dat weet hij nog niet.']], los: [['fenna', 'Nee hoor. Ik werk hier.']] },
  // Terugbrengen bij Joop: GEEN TEKST. Hij ligt met zijn gezicht naar de muur, geen gesnurk, zijn klompen staan kletsnat naast het bed.

  // DAG 14. De kade, de boot leegt zijn buik: kratten, een geit, een kast. Kaat staat met haar duim langs de kratten.
  haven: [['kaat', 'Negentien kratten. Ik had er achttien besteld.'], ['gloop', 'Ga je dat zeggen?'], ['kaat', 'Zo even. Als ik hem heb opengemaakt.'], ['prul', 'Wij hadden de wacht uitstekend geregeld. Dat zeggen de mensen ook.'], ['kaat', 'Welke mensen?'], ['prul', 'Ik zei het net nog tegen Bol.']],
  // Dag 14, ergens onderweg. Teun met zijn pet in zijn hand, de klep hangt los. Terloops: niets in het boekje, niemand kijkt naar het pand.
  klep: [['teun', 'De klep van mijn pet hangt los. Nu schijnt de zon er zo langs...'], ['gloop', 'Zal ik hem plakken?'], ['teun', 'Dan zit hij aan mijn hoofd vast. Vroeger bracht je dat even weg.'], ['gloop', 'Waarheen?'], ['teun', 'Naar het pand met de planken. Nu loop ik er gewoon mee...']],
  // Dag 14, later op de middag. Prul zit op de stoep van het raadhuis en schildert twee bordjes. Na "daar hebben wij niet aan gedacht" stopt zijn kwast.
  stemming: [['prul', 'Dit is voor de stemming, op het oogstfeest. Links "blijft", rechts "gaat". En dan gaat iedereen ergens staan.'], ['gloop', 'Waar ga ik dan staan?'], ['prul', 'Jij? Daar hebben wij niet aan gedacht.'], ['gloop', 'Ik kan ertussen gaan staan. Dan hoeft niemand om me heen.'], ['prul', 'De verf is nog nat. Ik maak ze straks wel af.']],
  // Alleen bij gezegd, als je naar de steiger loopt. Ze zitten met een plek ertussen, en die wordt in de loop van de ochtend kleiner.
  samen: [['fenna', 'Je stoort niet, hoor. Wij zitten hier maar wat.'], ['joop', 'Koffie is op.'], ['fenna', 'Hoor je dat? Zo gaat het nou de hele ochtend. Ik kom er niet tussen.'], ['gloop', 'Zal ik weer gaan?'], ['joop', 'Hoeft niet.'], ['fenna', 'Twee zinnen. Je boft.']],
  // Alleen bij gebeld, op de kade, als er niemand vlakbij staat. Joop en Fenna bij het hek hebben geen tekst: kom je dichterbij, dan zwijgen ze tot je weg bent.
  slijm: [['fenna', 'Er zat vannacht slijm aan mijn bel.'], ['gloop', 'Sorry. Ben je boos?'], ['fenna', 'Vannacht wel, een halfuurtje. Toen moest ik de boot vastleggen.'], ['fenna', 'Ik heb hem gepoetst. Vraagt er iemand iets, dan was het een snoek.'], ['gloop', 'En Joop?'], ['fenna', 'Die weet waar ik sta. Vaar je straks mee? Dan mag je voorin.']],
  // Alleen bij los. Fenna staat met een oliekannetje bij het hek en fluit. Het hek gaat zonder geluid open en dicht, het hele spel lang.
  gesmeerd: [['fenna', 'Hoor je dat?'], ['gloop', 'Nee.'], ['fenna', 'Precies. Eén druppel olie. Dat had ik jaren geleden al kunnen doen.'], ['gloop', 'Nu hoor je niet meer of er iemand is.'], ['fenna', 'Wie iets wil, roept maar.']],
  // De pont, met jouw kaartje. De eerste zin voor vertrek, de rest aan de overkant, bij de boom over het pad.
  pont: [['fenna', 'Een kaartje met een gaatje. Mooi. Stap maar op.'], ['gloop', 'Er ligt een boom over het pad.'], ['fenna', 'Ja. Eruit kan niet. Heen en terug is ook varen.'], ['gloop', 'Ik vond heen al mooi.'], ['fenna', 'Terug is hetzelfde, maar dan andersom. Blijf maar zitten.']],
  // Het strand. Joop gooit een steen, zeven sprongen, en kijkt naar jou. Bij gebeld pas als hij bij het hek is geweest. Niemand legt uit hoe zijn woorden werken.
  ketsen: [['gloop', 'Dat waren er zeven.'], ['joop', 'Nu jij.'], ['gloop', 'Ik heb geen arm om mee te gooien.'], ['joop', 'Spugen mag.']],
  // Alleen bij los, in plaats van een ballon, bij jouw eerste steen met zes sprongen. Na je antwoord gooit Joop zijn eigen steen. Die zinkt meteen. Dan pas de laatste zin. Die klopt bij allebei de antwoorden.
  ketsVraag: [['joop', 'Wat heb je vannacht toch gezegd?', [['Dat je je verslapen had.', 1, ''], ['(Niets zeggen.)', 1, '']]], ['joop', 'Dat zeg ik ook.']],
  // Avond, het bankje aan de kade. Bol zit er al, en hij schuift niet op. De herbergdeur blijft zoals in N6.
  bankje: [['bol', 'Ik schoof altijd een stukje op, hè, als jij kwam zitten.'], ['gloop', 'Dat vond ik aardig van je. Dan had ik meer plek.'], ['bol', 'Ja. Maar daar was het eigenlijk niet om.'], ['gloop', 'O.'], ['bol', 'Ik blijf nu gewoon zitten. Je bent wel koud, zeg, aan die kant.']]
};
D.DOEL.n7 = {
  planken: ['Haal de vijf planken', 'De blauwe roeiboot ligt klaar. Om en om peddelen is rechtuit.'],
  steiger: ['Leg de steiger', 'Vijf gaten, vijf planken.'],
  kaartje: ['Ga naar de pont', 'Fenna heeft iets voor je.'],
  vel: ['Er hangt een vel', 'Op het raadhuis. Het wordt mistig.'],
  n7Pet: ['Leen de pet van Joop', 'Om vijf uur begint de mistwacht. Onder zijn deur zit een kier.'],
  n7Boot: ['Ga naar de boei', 'Fenna ligt daar met de roeiboot.'],
  n7Loods: ['Haal de boot binnen', 'Hij vaart recht op je bel af. Luister waar je bent.'],
  n7Terug: ['Breng de pet terug', 'Voor het licht wordt.'],
  haven: ['Kijk bij de haven', 'De boot ligt er.'],
  ketsen: ['Ketsen met Joop', 'Hij staat op het strand. Platte stenen springen het best.']
};
// 'lamp' komt altijd na nacht 7. De rest na dag 13, bij de tekening van de haven.
D.BOEK.n7 = { lamp: '"In de nacht van het feest voer een roeiboot naar de overkant. Zonder lamp."  Fenna', kaartje: 'Mijn kaartje. Het gaatje is een anker.', tok: 'Het gele bootje: tok.', tink: 'Het riet: tink.', rammel: 'De boei: rammel.', glok: 'De kade: glok.', krak: 'De steiger: krak.', zand: 'Een zandplaat. Ik kon eroverheen.', palen: 'Oude palen. Je ziet ze pas als je er bent.' };
D.LOS.n7 = {
  // de haven, dag 13 en nacht 7. Dezelfde woorden, zodat je ze herkent.
  tok: 'tok', tink: 'tink', rammel: 'rammel', glok: 'glok', krak: 'krak', kwak: 'Kwak.',
  // dag 13, Joop roept vanaf de kant, Gloop praat tegen de eend
  zand: 'Jij wel. De grote niet.', palen: 'Steken net niet uit.', rondje: 'Nu de andere kant.', stuiter: 'Zachter. Hij wacht wel.', stroom: 'Daar ben je weer.', eendin: 'Ga maar zitten, eend. Waar moet je heen?', eenduit: 'Dag, eend.',
  vel: 'Mistwacht, vijf uur. Fenna en Joop.',
  // nacht 7, Fenna in de boot. De drie wijs-zinnen pas na drie keer mis vanaf dezelfde plek.
  los: 'Je drijft, Joop. Leg eerst ergens vast.', eend: 'Die ligt niet vast, Joop.', boeg: 'Daar is hij. Opzij, Joop.', koffie: 'Bellen, en dan opzij. In die volgorde.', koffieop: 'Dat was de koffie.', veel: 'Je praat veel vanavond.',
  wijsriet: 'Hij wil eerst naar de overkant.', wijsboei: 'Terug naar de boei.', wijskade: 'Laat hem de kade horen.', touw: 'Vang jij het touw?', touwgebeld: 'Vang jij het touw? Jij plakt tenminste.',
  // de stem van boven de boeg, nooit in beeld. palen: na de drie doffe tikken.
  schipper: { zand: 'Wie zet daar nou zand neer?', palen: 'Er wordt geklopt. Ik ga wel terug.', twee: 'Netjes gebeld. Twee personen?' },
  // dag 14
  geit: 'Van wie is die geit eigenlijk?',
  // Ketsen. De hoeveelste regel in de rij = het aantal sprongen, en Joop zegt PRECIES zoveel woorden. Elke regel komt één keer. Meer dan zes sprongen telt als zes. Is een regel op, dan knikt hij.
  kets: {
    gezegd: ['Koffie.', 'Drie scheppen.', 'Bij haar thuis.', 'Dat was mijn zin.', 'Ik snurk altijd, Gloop. Altijd.', 'Ik had het zelf moeten zeggen.'],
    gebeld: ['Koud.', 'Beker teruggebracht.', 'Het hek piepte.', 'Ze keek toch om.', 'Ik snurk altijd, Gloop. Altijd.', 'Te kort, zei ik. Ze knikte.'],
    // zes sprongen bij los is het gesprek ketsVraag
    los: ['Stil.', 'Hek gesmeerd.', 'Ze zei goedemorgen.', 'Zoals tegen iedereen. Goedemorgen.', 'Ik snurk altijd, Gloop. Altijd.']
  },
  steil: 'Plons.', lager: 'Lager.'
};
