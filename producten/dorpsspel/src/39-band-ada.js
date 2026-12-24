// Ada, de juf. Maakt ieders zin af en heeft daar soms meteen spijt van.
// Gloop zegt u tegen haar, zij zegt je tegen hem. Handschrift en wie bij haar leerde schrijven komen hier expres nergens voor.
D.PRAAT.ada = ['Jij wilde vragen hoe laat het is. Niet? O. Zeg het dan zelf maar.', 'Op het pad, alsjeblieft. Daar ligt het voor.', 'Het is "groter dan", niet "groter als". Sorry. Dag, Gloop.', 'Er staat een fout op het prikbord. Ik loop er al weken omheen.', 'Een kind vroeg of jij huiswerk krijgt. Ik had geen antwoord.', 'Er zit krijt op mijn mouw. Laat maar. Het komt toch terug.'];
D.PRAATWARM.ada = ['Ik lees de laatste bladzijde eerst. Zeg het niet tegen de klas.', 'Wim heeft een boek van mij geleend. Er zit nu een koffiekring op.', 'Mina is altijd als eerste klaar. En dan komt ze mij helpen.', 'In de vakantie loop ik soms even de klas in. Zomaar. Niets te doen.'];
D.PRAATNA.ada = {
  n3: ['Ze zeggen dat er geen vergadering was. Ze zeggen het allemaal.', 'Er stond krijt op de deur van het raadhuis. Het was mijn krijt.'],
  n5: ['Kaat zei "Teun" tegen Teun. Ik dacht dat ik het verkeerd hoorde.', 'Dat kaartspel heeft meer regels dan mijn klas.'],
  n7: ['In die mist zag ik mijn voeten niet. Ik ben op het pad gebleven.', 'Ik hoor Fenna fluiten tot in de klas. Ze fluit wel zuiver.'],
  n9: ['De schoorsteen trekt weer. Alleen de schriften ruiken nog.', 'Nu wil de klas elke dag naar buiten. Ik ook, maar ik zeg nee.'] };
// beslag: "klontje" is een gewone opmerking over deeg. Wie het einde kent, denkt aan de buik van Gloop
D.TOON.ada = { steen: 'Een kei. Met een korte ei.', bloem: '+Voor op mijn tafel. Er staat nog een leeg inktpotje.', plank: 'Wij hebben er al een. Daar staan de atlassen op.', stok: 'Een aanwijsstok! Nee. Te kort. Maar aardig bedacht.', kip: 'Die zit niet in mijn klas. Breng haar maar naar Kaat.', eend: 'Dag, eend. Nee, jij hoeft niet te blijven.', honing: '+Die gaat in mijn la. Op slot, want Mina ruikt alles.', jam: 'Van jou. Toch?', verf: 'Dan zitten er straks handjes op de muur. Neem maar weer mee.', brood: 'Dat is oudbakken. Aan elkaar geschreven. Sorry.', deken: 'Die hoort op je bed. Of heb je het koud?', ei: 'Is het rauw? Leg maar in het gras. Zachtjes.', vis: 'Niet in de klas. We hebben vorig jaar al een vis gehad.', laars: 'Zet maar op de mat. Hij druppelt, en jij ook.', hoepel: 'Die rollen ze meteen de trap af. Liever niet.', mand: 'Van Bol. Waren die kruimels voor jou of voor hem?', beslag: 'Er zit nog een klontje in.' };
D.WAT.ada = 'Dat is een... nee. Ik weet echt niet hoe dat heet.';
D.BAND.ada = {
  2: { vanaf: 17, waar: 'voor de school, de kleine stoeltjes staan nog buiten van de buitenles', g: [
    ['gloop', 'Zal ik de stoeltjes weer...'],
    ['ada', '...naar binnen brengen? Graag. Vier op een rij.'],
    ['gloop', 'Ze zijn heel klein. Daar pas...'],
    ['ada', '...jij niet op. Nee. Prul ook niet, maar die wilde het eerst proberen.'],
    ['gloop', 'Hoe weet u steeds wat ik ga zeggen?'],
    ['ada', 'Ik hoor de hele dag halve zinnen. Op een gegeven moment weet je waar ze heen gaan.', [['Is dat niet saai?', 1, 'Soms zegt er een iets heel anders dan ik dacht. Dan onthoud ik het de hele week.'], ['Mag ik er zelf een afmaken?', 1, 'Natuurlijk. Ga je gang. Ik zeg niets. Ik zeg echt niets.']]],
    ['gloop', 'Waar moeten hun staan?'],
    ['ada', 'Zij. Ach, laat ook maar. Bij het raam. Ik verstond je prima.']] },
  3: { vanaf: 18, waar: 'op het trapje van de school, tussen de middag, met een boterham op schoot', g: [
    ['gloop', 'Eet u hier elke dag...'],
    ['ada', '...alleen? Ja. Dat is wel zo rustig.'],
    ['gloop', 'Ik wilde zeggen: kaas.'],
    ['ada', 'O. Ja. Elke dag kaas.'],
    // zij zegt het dus ongevraagd over zichzelf. Niet uitleggen
    ['ada', 'In de herberg gaan ze rechtop zitten als ik binnenkom. Dat eet zo ongezellig.', [['Bij mij wordt het stil.', 1, 'Bij mij zeggen ze ineens "hen". En dan op de verkeerde plek.'], ['Zal ik hier komen zitten?', 1, 'Graag. Daar, uit de wind. Pas op, daar ligt nog krijt.']]],
    ['gloop', 'Gaat Sjaan ook rechtop zitten?'],
    ['ada', 'Sjaan zit nooit. Die vroeg of ik haar menukaart even wilde nakijken.'],
    ['gloop', 'Zaten er fouten in?'],
    ['ada', 'Elf. Ik heb er drie gezegd.']] },
  // haar zus is nieuw en woont ergens anders. Pas na het dictee, zodat deze brief niet op een aanwijzing lijkt
  4: { vanaf: 21, waar: 'aan haar tafel in de klas, er ligt een vel papier voor haar', g: [
    ['ada', 'Heb je even? Je mag nee zeggen. Het is maar één kantje.'],
    ['gloop', 'Wat is het?'],
    ['ada', 'Een brief aan mijn zus. Ze is volgende week jarig. Lees de eerste regel eens.'],
    ['gloop', '"Geachte zus."'],
    ['ada', 'Ja. Dat bedoel ik.', [['Hoe heet ze?', 1, 'Jans. O. Ja, dat kan ik natuurlijk ook gewoon opschrijven.'], ['Is ze streng?', 1, 'Nee, dat ben ik. Zij klom vroeger uit het raam en ik hield het open.']]],
    ['gloop', 'En onderaan staat "hoogachtend".'],
    ['ada', 'Wat zou jij daar neerzetten?'],
    ['gloop', 'Dag.'],
    ['ada', 'Dag. Goed. Geef maar terug, dan begin ik nog een keer.']] },
  // de fout blijft het hele spel op het naambordje staan
  5: { vanaf: 23, waar: 'in de gang van de school, bij een rij lage kapstokhaken met naambordjes', g: [
    ['ada', 'De klas heeft iets gemaakt. De achterste haak. Kijk maar.'],
    ['gloop', '"Gloob." Met een b.'],
    ['ada', 'Ja.'],
    ['gloop', 'Ik heet Gloop.', [['Zal ik het verbeteren?', 1, 'Afblijven. Dat is al nagekeken.'], ['Zag u het niet?', 1, 'Meteen. Maar de kleinste is er een hele middag mee bezig geweest.']]],
    ['gloop', 'Ik heb geen jas.'],
    ['ada', 'Dat zei ik ook. Toen zeiden ze dat het dan zielig was, zo zonder haak.'],
    ['ada', 'Als de klas weg is, laat ik de deur open. Dan hoef je niet...'],
    ['gloop', '...te kloppen.'],
    ['ada', 'Precies.']] } };
D.ONDERLING.ada = [
  { met: 'kaat', vanaf: 17, g: [['ada', 'Mina heeft vandaag sommen verkocht aan de klas.'], ['kaat', 'Hoeveel?'], ['ada', 'Zes. De antwoorden kostten extra.'], ['kaat', 'En klopten die wel?']] },
  { met: 'prul', vanaf: 18, g: [['prul', 'Wij hebben een toespraak geschreven. Negen kantjes.'], ['ada', 'Het kan ook in twee.'], ['prul', 'Welke twee?'], ['ada', 'De eerste en de laatste.']] },
  { met: 'wim', vanaf: 20, g: [['ada', 'Ik heb drie kinderen thuis met buikpijn.'], ['wim', 'Is er een proefwerk?'], ['ada', 'Morgen. Rekenen.'], ['wim', 'Dan zijn ze overmorgen beter.']] }];
