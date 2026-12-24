// Sjaan. Waardin, dag en nacht op de been, vraagt terug tot het menens is, en dan geeft ze gewoon antwoord.
// Verdacht tot nacht 12. Ze klaagt dus niet over de volle herberg en ze zegt niet waar ze 's nachts is. Haar vier bandgesprekken schuiven mee met de deur.
D.PRAATERBIJ.sjaan = [
  'Ik ga zo even zitten. Dat zeg ik al sinds vanmorgen.', // pas in BAND 5 doet ze het
  'Er is altijd één glas zoek. Zit dat soms in je buik?',
  'Prul geeft altijd een fooi. Zou hij weten dat ik dat zie?',
  'Bol heeft zijn melk laten staan. Dan is er iets.'
];
D.PRAATERBIJWARM.sjaan = [
  'Mijn voeten zijn ouder dan ik. Kan dat?',
  'Soms zing ik met Bol mee. Vanaf hier, dan hoort hij het niet.',
  'Jij likte altijd de borden schoon. Weet je hoeveel ik nu afwas?',
  'Truus stuurt nooit iets terug. Ook niet als het verbrand is.'
];
D.PRAATNA.sjaan = {
  n3: ['Geen vergadering, zegt Prul. Wie heeft er dan mijn koekjes op?', 'Ze vergaderden in het geheim. Daar krijg je dorst van, wist je dat?'],
  n5: ['Kaat is geweest. Ik had haar stoel al die tijd gewoon laten staan.', 'Donderdag weer kaarten. Van wie zal Prul nu eens verliezen?'],
  n7: ['Eerste gast van de haven. Of ik ook iets zonder vis had.', 'Er is hier een sjaal blijven hangen, na die mist. Is die van jou?'],
  n9: ['Drie mensen duizelig, en wie krijgt de schuld? Mijn wijn.', 'Wim viel hier aan tafel in slaap. Ik heb een kussen gepakt.']
};
Object.assign(D.TOON.sjaan, {
  plank: 'Zal ik er kaas op leggen?',
  verf: 'Vind je het hier te bruin?',
  mand: 'Die is van Bol. Had ik die niet al teruggegeven?',
  beslag: 'Bakken we pannenkoeken of moet dit naar Bol?',
  ton: 'Een ton water? Wat denk je dat ik hier schenk?'
});
D.BAND.sjaan = {
  // DE DREMPEL (na nacht 3). Hij mag niet naar binnen, maar een deur moet wel openblijven. Op een droge dag met de deur open
  2: { vanaf: 6, waar: 'bij de deur van de herberg', g: [
    ['sjaan', 'Heb jij even? Die deur waait steeds dicht, en ik sta hier met een emmer sop.'],
    ['gloop', 'Ik kan ertegenaan gaan zitten.'],
    ['sjaan', 'Op de drempel dan. Verder niet, dat heb ik ze beloofd.'], // wie het einde kent: ze heeft nog iets beloofd
    ['gloop', 'Is mijn rug al binnen?'],
    ['sjaan', 'Een beetje. Ik zeg er niets van. Zit je goed?', [
      ['Mijn rug wordt koud.', 1, 'Schuif dan iets op. Nog iets. Zo, nu zit je bijna binnen.'],
      ['Ik zie mijn kruk staan.', 1, 'Die staat waar hij stond. Moet ik hem een stukje draaien, dat je hem beter ziet?'],
      ['Wat ruik ik?', 1, 'Uiensoep. En groene zeep. Van welke wil je een kommetje?']]],
    ['gloop', 'Straks wil er iemand naar binnen.'],
    ['sjaan', 'Dan stappen ze maar over je heen. Als de vloer droog is, mag je weg.']] },
  // DE VENSTERBANK (na nacht 6). Overdag brengt Gloop de beker van gisteravond terug. TEKENEN: beker op de vensterbank, buiten
  // Iets kleins: ze verdient goed aan die nacht en zegt er bijna iets over. Dat houdt haar reden overeind.
  // De schone beker: er komt nog iets van haar elke week schoon terug. Niet uitleggen.
  3: { vanaf: 13, waar: 'bij het raam van de herberg', g: [
    ['gloop', 'Hier is de beker van gisteravond.'],
    ['sjaan', 'En nog schoon ook. Wie heeft jou opgevoed?'],
    ['gloop', 'Jij, denk ik. Er zat een vel op de melk.'],
    ['sjaan', 'Daar hou je toch zo van?', [
      ['Ja. Dat bewaar ik voor het laatst.', 1, 'Mijn vader legde het op zijn brood. Met suiker. Jullie hadden het goed kunnen vinden.'],
      ['Nee. Dat dacht je altijd.', 1, 'Acht jaar lang? En dat hoor ik nu pas?'],
      ['Bobbel houdt ervan.', 1, 'Dus ik sta elke avond melk te warmen voor een hond?']]],
    ['gloop', 'Is het vanavond weer vol?'],
    ['sjaan', 'Het is elke avond vol, sinds die nacht. Nog een maand zo en ik kan het dak laten doen.'],
    ['gloop', 'Dan hoef je geen emmers meer neer te zetten.'],
    ['sjaan', 'Nee. Dat is ook zo. Geef die beker maar, vanavond staat hij er weer.']] },
  // DE STOEL BUITEN (na nacht 10). TEKENEN: gewone stoel buiten naast de deur (stond al op de lijst van nacht 10), kom met lepel mag weg
  // Ze vraagt iets wat ze nooit vraagt. In nacht 12 hoor je een vrouwenstem in het donker precies hetzelfde vragen. Daarom hier geen pan noemen.
  4: { vanaf: 20, waar: 'op de stoel buiten naast de deur', g: [
    ['sjaan', 'Blijf zitten. Ik heb iets voor je, en je moet eerlijk zijn.'],
    ['gloop', 'Dat ben ik meestal.'],
    ['sjaan', 'Daarom vraag ik het jou. Neem een hap. Is het te zout?', [
      ['Een beetje.', 1, 'Zie je wel. Ik dacht het al weken, en ze eten het allemaal gewoon op.'],
      ['Ik proef vooral plank.', 1, 'Wat heb jij dan ontbeten? Nee, zeg het niet. Neem nog een hap.'],
      ['Nee. Er mist iets.', 1, 'Laurier! Dat ligt nog op de plank. Dank je. Dat had niemand gezegd.']]],
    ['gloop', 'Waarom vraag je het niet aan Bol?'],
    ['sjaan', 'Die roept al "heerlijk" als ik de deksel optil.'],
    ['gloop', 'En de anderen?'],
    ['sjaan', 'Die zeggen niets. De kom is leeg, en dan mag ik raden of het lekker was.'],
    ['gloop', 'Ik kan morgen weer proeven.'],
    ['sjaan', 'Neem je dan een eigen lepel mee?']] },
  // DE KRUK, BINNEN. Pas na het oogstfeest. De dag is een gok: koppel dit aan het feest, niet aan het getal. Werkt bij beide eindes, noemt geen naam.
  // TEKENEN: Sjaan die zit. Voor het eerst in het hele spel, zonder doek. Niet op het lege krukje van de hoedenmaker, dat staat op een andere plek.
  5: { vanaf: 28, na: 'feest', waar: 'op je kruk, binnen in de herberg', g: [
    ['sjaan', 'Hij wiebelt niet meer. Truus is er met een vijl langs geweest.'],
    ['gloop', 'Je gaat zitten.'],
    ['sjaan', 'Ja. Ik moet je iets zeggen, en met een doek in mijn hand ga ik toch weer vegen.'],
    ['sjaan', 'Die eerste ochtend dacht ik al dat jij het niet was. En ik had ook een idee wie dan wel.'],
    ['sjaan', 'Toen kwam jij \'s avonds aan de deur, en ik zei: vraag het morgen nog eens.', [
      ['Je gaf me wel melk.', 1, 'Ja. Dan deed ik tenminste iets, dacht ik.'],
      ['Waarom zei je niets?', 1, 'Ik had hem beloofd mijn mond te houden. Dat heb ik te lang volgehouden.'],
      ['(Niets zeggen.)', 1, 'Nee. Ik wist er ook niets op, al die avonden.']]],
    ['gloop', 'Mag ik nog een melk?'],
    ['sjaan', 'Zo meteen. Ik zit net.']] }
};
D.ONDERLING.sjaan = [
  { met: 'bol', vanaf: 5, g: [['sjaan', 'Heb je die soep nou gegeten, of heb je hem alleen rondgeroerd?'], ['bol', 'Hij was heerlijk. Ik had eigenlijk alleen geen honger.'], ['sjaan', 'Dan krijg je hem mee. En morgen wil ik een leeg bakje zien.']] },
  { met: 'mina', vanaf: 6, g: [['mina', 'Voor een stuk kaas zeg ik wie er in je tafel heeft gekrast.'], ['sjaan', 'Is het iemand met een strik?'], ['mina', 'Dan wil ik twee stukken.']] },
  { met: 'riek', vanaf: 9, g: [['riek', 'Je sloffen zijn door, hoor ik. Allebei.'], ['sjaan', 'Hoor je dat? Ze zijn nog van mijn moeder.'], ['riek', 'Geef maar hier. Dan ga jij zolang even zitten.'], ['sjaan', 'Hoe ging dat ook alweer?']] }
];
