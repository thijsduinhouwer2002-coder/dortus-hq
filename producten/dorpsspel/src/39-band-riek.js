// Riek, moeder van Kaat. Naaister die bijna niets meer ziet, alles hoort, en liever gebruikt wordt dan gespaard.
// Warm, en ze springt van het een op het ander: stof, eten, Gerrit, het weer. "Hoor ik" hooguit één keer per gesprek.
// Gerrit is negen jaar dood. Ze praat alsof hij even weg is, maar ze weet het heus.
D.PRAAT.riek = [
  'Dat ben jij, hoor ik. Je klinkt als een dweil. Kom er gerust bij.',
  'Kaat is moe, dat hoor ik aan de emmers. Lust jij een appel?',
  'Gerrit hoefde maar te kijken. Dan zette ik het eten al op.',
  'Ze zetten me steeds uit de tocht. Ik zit graag in de tocht.',
  'Bots maar tegen me aan, hoor. Dan weet ik meteen waar je bent.',
  'Gaat het regenen, of schudt Bobbel zich uit? Heb je al gegeten?'];
D.PRAATWARM.riek = [
  'Ik zie jou als een roze vlek. Lekker rustig. Kaat is een snelle vlek.',
  'Kaat zegt dat ze zelf bakt. Ik ruik Bol. Ik zeg niks. Koekje?',
  'Ik deed vroeger trouwjurken. Nu knopen. Die rollen ook overal heen.',
  'Mina telt de trap voor me. Er komt af en toe een tree bij.'];
D.PRAATNA.riek = {
  // ze was er zelf niet bij, ze zat thuis te naaien
  n3: ['Eén zwarte boon, zegt Prul. Hij zegt het wel erg vaak, hoor ik.', 'Zelfs Bol houdt zijn mond over die bonen. Is hij ziek?'],
  n5: ['Kaat heeft gekaart, zeggen ze. Zij zegt van niet. Koud, hè?', 'De haan begon om vier uur al. Geeft niet. Ik lag toch wakker.'],
  // voor wie de winter kent: een bel op het water hoorde ze dus wel
  n7: ['Dat belletje op het water, de hele nacht. Heb jij wel geslapen?', 'Floot Fenna daarnet, of was dat de ketel? Wil je thee?'],
  // de dokter was Gloop met een hoed
  n9: ['De dokter was er, vannacht. Natte handen! Maar hij had wel tijd.', 'Wim loopt de hele nacht rond voor ons. Wie kookt er voor hem?'] };
D.TOON.riek = {
  steen: 'Lekker warm nog. Die leg ik vanavond in bed. Of wil je hem terug?', bloem: '+Zeg niet welke. Even ruiken. O, die stond bij ons aan het hek.', plank: 'Pas op voor splinters. Kaat had er een, en dan is het huis te klein.', stok: '+Precies op maat. Nu kan ik zelf naar achteren. Dank je, jongen.',
  kip: 'Dat is Gerda. Die zucht zo. Zet haar maar bij mijn voeten.', eend: 'Dag, eend. Ben jij dat steeds? Ik dacht dat het de deur was.', honing: '+Voor in de thee. Voor mijn keel. En gewoon, omdat het lekker is.', jam: 'Dat plakt. Is dat er een stuk van jou af? Doet dat pijn?',
  verf: 'Welke kleur? Nee, niet zeggen. Rood. Rood ruikt zo.', brood: '+Van Bol. Doe er een doek om, dan heb ik het zelf gebakken.', deken: 'Je deken, jongen. Is hij wel droog? Leg hem maar even in de zon.', ei: 'Nog warm. Ga dat maar gauw aan Kaat zeggen, die telt ze.',
  vis: '+Die is vers. Gerrit ving nooit wat. Kom, dan zetten we hem weg.', laars: 'Eentje maar? Gerrit was ook altijd de linker kwijt.', hoepel: 'Koud ding. Kan Mina daar niet mee spelen?', mand: 'Van Bol. Hij ruikt naar krenten. Zitten er nog in?', beslag: 'Voor Bol zeker? Dan mag ik niet proeven. Een likje. Weg is het.' };
D.WAT.riek = 'Leg eens in mijn hand. Nee, dat ken ik niet. Is het duur?';
D.BAND.riek = {
  // Anderhalf hoofd is de maat van "Mina" uit nacht 3. Dat was Gloop met de strik op. Ze zegt er verder niets van.
  2: { vanaf: 6, waar: 'voor het huis van Kaat', g: [
    ['riek', 'Kom eens hier, dan meet ik je hoofd. Mijn handen hebben vandaag nog niks gedaan.'],
    ['gloop', 'Ik weet niet waar mijn hoofd ophoudt.'],
    ['riek', 'Dat zoek ik wel even uit. Stilstaan. Kaat kan dat niet, die is weg voor je bij het oor bent.'],
    ['riek', 'Anderhalf hoofd. Dan heb je dezelfde maat als Mina. Wie had dat gedacht.', [
      ['Is dat groot?', 1, 'Voor een meisje van negen wel. Voor een druppel, dat weet ik niet. Jij bent mijn eerste.'],
      ['Morgen ben ik misschien breder.', 1, 'Dan kom je morgen weer. Ik zit hier toch.'],
      ['(Stil blijven staan.)', 1, 'Kijk, zo hoort het. Dat lukt hier verder niemand.']]],
    ['gloop', 'Waar is het voor?'],
    ['riek', 'Nergens voor. Ik wou het gewoon even weten. Voor Gerrit was elke pet te klein.'],
    ['riek', 'Heb jij trek? Er staat nog soep. Kaat zegt dat hij op is, maar ik hoorde het deksel.']] },
  // Lap twee, de groene. In nacht 6 ligt haar hand op de witte, drie, want zo werkt het raadsel. Deze is gewoon het dunst. Dit zegt waarom, en geen woord over nummer negen.
  3: { vanaf: 7, waar: 'voor het huis van Kaat', g: [
    ['riek', 'Leg je kin eens op mijn deken. Hier, op die groene lap. Wat voel je?'],
    ['gloop', 'Hij is dun.'],
    ['riek', 'Dat was een jasje van Gerrit, uit de tijd dat hij nog in bomen klom. Daar was hij niet goed in.'],
    ['riek', 'Kaat wil er een stuk onder zetten. Ze heeft het al twee keer voor me klaargelegd.', [
      ['Waarom doe je dat niet?', 1, 'Dan voelt hij net als de rest. Nu weet ik tenminste welke van Gerrit is.'],
      ['Straks scheurt hij.', 1, 'Ja. Dat zei ik ook tegen hem, van die broek. Hij klom gewoon door.'],
      ['Zal ik hem vastplakken?', 1, 'Lief van je. Dan zitten jij en ik de hele winter aan elkaar.']]],
    ['riek', 'Ze doen hier alles al voor ik opsta. De was, de kippen. Mijn thee stond er ook al.'],
    ['gloop', 'Was hij lekker?'],
    ['riek', 'Koud. Maar dat zeg ik niet, dan staat ze morgen nog vroeger op. Hoor ik de eend nou?']] },
  // Ze vraagt iets. Waarom ze zo veel draden wil, komt pas in de winter: ze naait 's nachts voor geld, en Kaat mag het niet weten.
  4: { vanaf: 9, waar: 'voor het huis van Kaat', g: [
    ['riek', 'Gloop, heb jij goede ogen?'],
    ['gloop', 'Ze doen het allebei.'],
    ['riek', 'Er moet een draad door deze naald. Ik ben al bezig sinds de koffie. Zeg dat maar niet binnen.'],
    ['riek', 'Mina kan het ook, maar die vraagt een knikker. En Kaat gaat er zo bij zuchten.', [
      ['Ik heb geen handen.', 1, 'En ik zie de naald niet eens. Kom op, we proberen het gewoon.'],
      ['Hou jij hem stil?', 1, 'Ik hou hem al een uur stil, jongen. Die draad, die wil niet.'],
      ['Mag er spuug op?', 1, 'Dat moet juist! Heeft niemand je dat geleerd? Kaat ook niet, die pakt een schaar.']]],
    ['gloop', 'Hij is erdoor. Er zit wel iets van mij aan.'],
    ['riek', 'Dan rafelt hij niet. Doe er nog maar vijf, wil je? Voor vanavond.'],
    ['gloop', 'Naai je dan nog?'],
    ['riek', 'Een beetje. Voor de gezelligheid.']] },
  // Ze maakt zijn deken langer. Truus zei al dat hij te kort was. In nacht 6 vraagt ze of ze iets verkeerd genaaid heeft: hier wil ze ook al dat iemand het gewoon zegt.
  5: { vanaf: 13, waar: 'voor het huis van Kaat', g: [
    ['riek', 'Daar ben je. Je deken is klaar. Mina heeft hem voor me uit je hol gehaald.'],
    ['gloop', 'Ik zocht hem al.'],
    ['riek', 'Hij was te kort. Je voeten staken eruit, zegt Truus. Heb jij voeten?'],
    ['gloop', 'Nee. Wel een onderkant.'],
    ['riek', 'Die wordt ook koud. Dit is van een hemd van Gerrit. Geruit. Voel maar, die gaat nog jaren mee.', [
      ['Heeft hij dat niet nodig?', 1, 'Hij heeft er nog vijf, en hij droeg toch altijd hetzelfde.'],
      ['Het ruikt naar stal.', 1, 'Dat is Gerrit. Ik heb het twee keer gewassen en negen jaar gelucht.'],
      ['Dank je wel, Riek.', 1, 'Ja, ja. Til maar op. Hij is zwaarder dan je denkt, dus niet slepen.']]],
    ['riek', 'De naad loopt scheef, geloof ik. Kaat zei van niet, maar ze zei het zo vlug.'],
    ['gloop', 'Hij loopt een beetje scheef.'],
    ['riek', 'Zie je wel! Ik voelde het al. Geef maar hier, dan haal ik hem uit. Heb jij even?'],
    ['gloop', 'Ja. Ik hou de draad wel vast.']] } };
D.ONDERLING.riek = [
  { met: 'kaat', vanaf: 5, g: [['riek', 'Geef mij die bonen maar, meisje. Doppen kan ik met mijn ogen dicht.'], ['kaat', 'Je hebt vanochtend al aardappels gedaan, ma. Acht.'], ['riek', 'Ja, acht. En toen moest ik weer gaan zitten.'], ['kaat', 'Goed. Hier. Eén emmer.']] },
  { met: 'teun', vanaf: 5, g: [['riek', 'Teun, jongen! Je vader hoorde ik altijd van ver, met die klompen. Hoe is het met je rug?'], ['teun', 'Goed. Ik lig er veel op...'], ['riek', 'En eet je wel? Of was dat de kat, die zo mager was?'], ['teun', 'De kat is dik. Dus dan was ik het.']] },
  { met: 'mina', vanaf: 6, g: [['mina', 'Oma, hoeveel vingers steek ik op?'], ['riek', 'Drie. En je hebt aan de honing gezeten.'], ['mina', 'Dat kun je helemaal niet zien.'], ['riek', 'Nee, maar je blijft plakken aan de tafel, hoor ik.']] } ];
