// Wim, de dokter. Vraagt door bij iedereen, vergeet zichzelf, en is alleen aardig als hij te moe is om dat te verbergen.
// Voor de bouwer: ging in nacht 9 de dossierkast open, dan zegt Wim niets meer tegen Gloop. Speel dan geen D.BAND.wim meer af.
D.PRAAT.wim = ['Sinds wanneer heb je dat? Sorry. Dag, Gloop, bedoel ik.', 'Iedereen heeft haast, tot ik zeg dat ze moeten blijven liggen.', 'Achtenzestig. O. Dat was mijn eigen pols.', 'Steek je tong eens uit. Heb je er een?', 'Mijn thee is van vanochtend. Of van gisterochtend. Hij is bruin.', 'Is het dringend? Nee? Ga dan toch maar even zitten. Ik ook.'];
D.PRAATWARM.wim = ['Ik wilde dierenarts worden. Een koe zegt nooit dat het wel gaat.', 'Als ik Bol vraag hoe het gaat, krijg ik brood. Dus ik vraag het.', 'Ada zwaait elke ochtend. Ik zwaai terug, met mijn kopje. Vlekken.', 'Ik ging één keer op vakantie. Op de boot werd er iemand ziek.'];
D.PRAATNA.wim = {
  n3: ['Vergadering? Daar ben ik niet voor gevraagd. Ik lag net even.', 'Ineens wil niemand meer bonen eten. Ik schrijf ze nog voor ook.'],
  n5: ['Kaat en Teun praten weer. Twee woorden per keer, maar toch.', 'Donderdag is het kaarten bij Sjaan. Ik win als de rest afzegt.'],
  n7: ['Na die mist hoest iedereen. Ik ook, maar dat vraagt niemand.', 'Joop zei laatst een hele zin. Ik heb hem even laten zitten.'],
  n9: ['Ze zeggen dat ik de halve nacht op pad was. Ik weet van niets.', 'Truus kijkt naar de kachelpijp van Teun. Die hoest dus ook al.'] };
D.TOON.wim = { steen: 'Kwam die er vanzelf uit? Mooi. Dan hoef ik niets te doen.', bloem: '+Zet maar bij het raam. Dan hebben ze iets te zien als ze wachten.', plank: 'Ik doe alleen mensen. Hout is een ander vak.', stok: 'Ik heb er al drie. Ze komen met een stok en gaan zonder weg.', kip: 'Sinds wanneer legt ze niet meer? O. Ze is op bezoek.', eend: 'Gezond. Dat zie je aan hoe boos hij kijkt.', honing: '+Eindelijk een medicijn waar niemand over klaagt.', jam: 'Van jou, lijkt me.', verf: 'Niet op de huid smeren. Ook niet op die van jou.', brood: '+Is het al middag? Dan is dit mijn ontbijt. Dank je.', deken: 'Leg maar over me heen. Nee, grapje. Of, wacht.', ei: 'Zachtgekookt, graag. O. Hij is nog rauw.', vis: 'Die heeft geen dokter meer nodig.', laars: 'Lek. Daar heb ik geen zalf voor.', hoepel: 'Daar heb ik geen patiënt bij. Vraag Truus eens.', mand: 'Leeg? Jammer. Ik dacht dat ik brood rook.', beslag: 'Rauw beslag. Daar zitten er morgen drie van in mijn wachtkamer.' };
D.WAT.wim = 'Is het ziek? Nee? Dan hoort het niet bij mij.';
D.BAND.wim = {
  // op dag 17 slaapt hij in de wachtkamer, daarom vanaf 18
  2: { vanaf: 18, waar: 'in de wachtkamer, bij een plank met flessen waar de etiketten van loslaten', g: [
    ['gloop', 'De etiketten vallen van je flessen.'],
    ['wim', 'Ach. Ik las ze toch al niet meer. Kun jij dat plakken?'],
    ['gloop', 'Ja. Maar welke hoort waar?'],
    ['wim', 'Dit is hoestdrank en dat is azijn. Ruik maar even. Ik ruik vandaag niks meer.'],
    ['wim', 'De hele ochtend zitten ze hier te kreunen. En daarna lopen ze fluitend de trap af.', [['Misschien vinden ze het gezellig.', 1, 'Op die stoelen? Dan is het thuis erger dan ik dacht.'], ['Luisteren ze wel naar je?', 1, 'Ik zeg: rust houden. Ja dokter, zeggen ze. En dan gaan ze een dak repareren.']]],
    ['gloop', 'Deze fles is leeg.'],
    ['wim', 'Die is van mij. Daar zat koffie in. Plak er maar niks op.']] },
  3: { vanaf: 19, waar: 'in de wachtkamer aan het eind van de middag, alle stoelen zijn leeg, hij zit zelf op een ervan', g: [
    ['wim', 'Ga zitten. Nee, niet als patiënt. Er is toevallig een stoel vrij.'],
    ['gloop', 'Je veters glimmen.'],
    ['wim', 'Die poets ik als ik niet kan slapen. Ze zijn nog nooit zo mooi geweest.'],
    ['wim', 'En jij? Hoe slaap jij?', [['Ik word steeds wakker.', 1, 'Sinds wanneer? Neem de tijd. Ik schrijf niks op.'], ['Goed. Bobbel ligt op me.', 1, 'Hoe zwaar is die hond? Nee, zeg het niet. Als het werkt, blijf ik eraf.']]],
    ['gloop', 'Soms kijk ik \'s nachts even of ik nog in mijn hol lig.'],
    ['wim', 'En? Lig je er dan nog?'],
    // hij leent 's nachts hoeden, dus dit is gewoon waar
    ['gloop', 'Meestal wel.'],
    ['wim', 'Ik voel \'s nachts of mijn hart het nog doet. Dus kijk jij gerust.']] },
  // het pakje mag gewoon een klusje zijn dat in een zwart beeld wordt afgemaakt. Van wie de geranium is, zegt niemand
  4: { vanaf: 20, waar: 'bovenaan de trap naar de heuvel, hij heeft een pakje in zijn hand', g: [
    ['wim', 'Ga jij straks nog naar beneden? Ik breng dit altijd zelf, maar mijn benen willen vandaag niet.'],
    ['gloop', 'Voor wie is het?'],
    ['wim', 'Dat mag ik niet zeggen.'],
    ['gloop', 'Waar moet ik dan heen?'],
    ['wim', 'Ja. Daar sta ik hier nu al een kwartier over na te denken.'],
    ['wim', 'Er is een vensterbank met een geranium in een gebarsten pot. Leg het daar maar neer.', [['Dan weet ik toch wie het is?', 1, 'Van de geranium, ja. Niet van mij.'], ['En als iemand vraagt wat het is?', 1, 'Zeg dat het van de dokter komt. Dan hoeven ze het meestal niet meer te weten.']]],
    ['gloop', 'Ik draag alles in mijn buik. Is dat erg?'],
    ['wim', 'Geef terug. Dan doe ik er nog een doekje omheen.']] },
  // Alleen als de kast in nacht 9 dicht bleef, en alleen vóór de wandeling naar het bos. Daar vraagt hij pas sinds wanneer de klont er zit.
  // Hij vertelt dus niet dat hij iets vermoedt, en Gloop zegt niet hoe lang. Dat hij het al had opgeschreven klopt met het kaartje in de la Buik.
  5: { vanaf: 22, waar: 'op de bovenste tree voor zijn deur, zonder tas, met een houten luistertoeter op zijn knie', g: [
    ['wim', 'Sta eens stil. Nog stiller. Zo, ja.'],
    ['gloop', 'Is er iets mis?'],
    ['wim', 'Er zit iets vast in je buik. Alles klotst, en dat ene stuk doet niet mee.'],
    ['gloop', 'Dat voel ik ook. Vooral op trappen.', [['Wat is het?', 1, 'Dat weet ik niet. Een andere dokter had nu iets in het Latijn gezegd.'], ['Moet het eruit?', 1, 'Niet door mij. Zolang het geen pijn doet, blijf ik er met mijn vingers af.']]],
    ['gloop', 'Waarom zeg je het nu?'],
    ['wim', 'Ik had het al opgeschreven. En toen dacht ik: het is zijn buik, en hij weet van niks.'],
    ['wim', 'Voel je het schuiven, dan klop je aan. Ook \'s nachts. Ik zit toch mijn veters te poetsen.']] } };
D.ONDERLING.wim = [
  { met: 'ada', vanaf: 18, g: [['ada', 'Je vest zit scheef dichtgeknoopt.'], ['wim', 'Sinds wanneer?'], ['ada', 'Sinds dinsdag.'], ['wim', 'En dat zeg je nu.']] },
  { met: 'bol', vanaf: 18, g: [['bol', 'Ik heb zo\'n steek in mijn rug. Hier, als ik buk.'], ['wim', 'Sinds wanneer?'], ['bol', 'Sinds ik net jouw krentenbol liet vallen.'], ['wim', 'Geef maar. Die eet ik gewoon op.']] },
  { met: 'sjaan', vanaf: 20, g: [['sjaan', 'Zit je nou te slapen, dokter, of denk je na?'], ['wim', 'Ik rust even uit tot de soep komt.'], ['sjaan', 'Heb je die niet net opgegeten?'], ['wim', 'O. Was hij lekker?']] }];
