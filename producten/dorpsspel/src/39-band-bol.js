// Bol. Bakker, praat het meest van allemaal, slaapt bijna niet en geeft je eten in plaats van antwoord.
// "Eigenlijk" en "nou ja" zijn hier met opzet schaars. Hij praat zich ook zonder die woorden vast.
D.PRAATERBIJ.bol = ['Ruik je dat? Kaneel. Niemand vroeg erom, ik had gewoon zin.', 'Blijf je even? Of moest je weg? Je moest vast weg.', 'Prul vindt mijn broodjes te rond. Te rond! Hoe kan dat nou?', 'De eend stond vanmorgen vooraan. Ik heb hem maar gewoon geholpen.'];
D.PRAATERBIJWARM.bol = ['De bakkerij is te groot voor mij alleen. De bedden boven ook.', 'Boven is het zo stil. Ik zeg goedemorgen tegen de trap.', 'Als Prul binnenkomt, ga ik meteen rechtop staan. Zo stom van me.', 'Ik zong ooit op een bruiloft. Ze begonnen over de taart.'];
D.PRAATNA.bol = {
  n3: ['Prul zegt dat er geen vergadering was. Ik had nog koekjes mee ook.', 'Het pad is open! Teun bracht meel, en toen viel hij erop in slaap.'],
  n5: ['Ik heb alweer verloren met kaarten, en ik vond het zo gezellig.', 'Mina wil steeds Kraaien spelen. Ik ben al twaalf knikkers kwijt.'],
  n7: ['Iedereen wil ineens visbroodjes, met die haven. Ruik je het aan me?', 'Wat een mist was dat. Ik ben twee keer langs mijn eigen deur gelopen.'],
  n9: ['Riek duizelig, Fenna duizelig, Teun duizelig. En nu voel ik ook wat.', 'Die trap op met een volle mand. Boven is hij altijd wat leger.'] };
D.BAND.bol = {
  2: { vanaf: 5, waar: 'bij het raam van de bakkerij, een schoteltje met drie broodjes op de vensterbank', g: [
    ['bol', 'Kijk nou. Weer drie kapot. Zomaar vanzelf, ik begrijp er niets van.'],
    ['gloop', 'Ze liggen op een schoteltje.'],
    ['bol', 'Ja, anders krijg je kruimels op de vensterbank.'],
    ['gloop', 'Deze is nog heel.'],
    ['bol', 'Welke? Geef eens. Zo. Nu niet meer.', [['Dank je wel, Bol.', 1, 'Waarvoor? Ik ruim alleen op. Eet nou maar, ze zijn nog lauw.'], ['Wil jij er ook een?', 1, 'Ik? Nee, die zijn voor... goed, die linker dan. Schuif eens op.'], ['Zal ik er een voor Teun bewaren?', 1, 'Voor Teun? Wat aardig. Wacht, dan maak ik er nog een kapot.']]],
    ['bol', 'Morgen is het vast weer raak. Dat komt door die oven.'],
    ['gloop', 'De ovendeur is van Truus.'],
    ['bol', 'O. Nee, dan ligt het aan mij. Prachtige deur, hoor. Is ze in de buurt?']] },
  // Hij zwijgt over iets waar Prul hem om vroeg. Hij zegt alleen dat hij zweeg, niet waarover.
  3: { vanaf: 6, waar: 'voor de bakkerij, een stapel glimmende bakblikken naast hem', g: [
    ['gloop', 'Wat glimmen je bakblikken.'],
    ['bol', 'Vannacht gedaan. Alle veertien. En de trap, en de onderkant van de tafel.'],
    ['gloop', 'Kijkt er weleens iemand onder die tafel?'],
    ['bol', 'Nee, maar het was pas half drie. Dan heb je nog zo\'n stuk nacht over.'],
    ['gloop', 'Waar denk je dan aan?'],
    ['bol', 'Aan brood. Nou ja. En aan iets wat ik had moeten zeggen, en toen zei ik het niet.', [['Tegen wie?', 1, 'Tegen... Heb jij al gegeten? Je ziet er leeg uit. Kan dat, bij jou?'], ['Ik lig ook weleens wakker.', 1, 'Jij ook? Wat naar. En ook wel gezellig. Mag ik dat zeggen?'], ['Dat kan morgen toch ook?', 1, 'Dat denk ik dus elke nacht. Om half drie klinkt dat heel redelijk.']]],
    ['bol', 'Wil je een bakblik mee? Ze zijn schoon.'],
    ['gloop', 'Wat moet ik erin doen?'],
    ['bol', 'Slapen, misschien? Je past er precies in.']] },
  4: { vanaf: 9, waar: 'in de bakkerij, een grote schaal onder een doek op tafel', g: [
    ['bol', 'Zachtjes. Het staat te rijzen.'],
    ['gloop', 'Kan het ons horen?'],
    ['bol', 'Nee, maar het kan niet tegen tocht. En ik praat met veel lucht, zegt Truus.'],
    ['bol', 'Het duurt nog een uurtje. Zou jij willen blijven tot het klaar is? Als je toch niks hebt.', [['Ik blijf.', 1, 'O, fijn! Dan pak ik een stoel voor je. Nee, jij zit al. Dan pak ik er een voor mij.'], ['Rijst het niet zonder mij?', 1, 'Jawel. Het deeg kan het prima alleen.'], ['Wat moet ik dan doen?', 1, 'Niks. Of ga voor die kier zitten, dan tocht het niet. Zit je zo lekker?']]],
    ['gloop', 'De doek beweegt.'],
    ['bol', 'Zie je dat? Daar zit ik elke dag naar te kijken. Ik heb het nog nooit aan iemand laten zien.'],
    ['gloop', 'Zo lig ik ook als ik slaap.'],
    ['bol', 'Ja. Dat dacht ik al jaren. Ik durfde het alleen niet te zeggen.']] },
  // Truus zegt los op straat: "Bol zingt bij het kneden. Dat heb je niet van mij." Gloop houdt zich daaraan, bijna.
  5: { vanaf: 11, waar: 'in de bakkerij, Bol kneedt en zingt', g: [
    ['bol', 'Doe jij het raam even dicht? Ik wil iets proberen, en Truus is thuis.'],
    ['gloop', 'Wat ga je proberen?'],
    ['bol', 'Een liedje. Van mezelf. Kijk maar even naar de muur, als je wilt.'],
    ['bol', 'Er voer een bakker over zee, en hij nam zijn oven mee...'],
    ['gloop', 'En toen?'],
    ['bol', 'Verder kom ik eigenlijk nooit. Dan staat er weer iemand voor een half bruin.', [['Zing het nog eens.', 1, 'Nog eens? Goed. Maar dan harder, hoor. Zachtjes zing ik vals.'], ['Zonk die boot niet?', 1, 'Van zo\'n oven? O jee. Daar heb ik nooit aan gedacht. Dan is het een droevig lied.'], ['Ik heb toch even gekeken.', 1, 'Dat zag ik. En ik zong gewoon door! Zag je dat ook?']]],
    ['gloop', 'Truus weet dat je zingt. Meer mag ik niet zeggen.'],
    ['bol', 'Truus? Wat zei ze dan? Hoe keek ze erbij? Gloop!'],
    ['gloop', 'Haar raam staat altijd open als jij kneedt.']] } };
D.ONDERLING.bol = [
  { met: 'truus', vanaf: 5, g: [['bol', 'Hoe gaat het, Truus?'], ['truus', 'Goed.'], ['bol', 'Gewoon goed, of goed omdat ik het vraag?'], ['truus', 'Eén van de twee.']] },
  { met: 'teun', vanaf: 5, g: [['bol', 'Ik had vijf zakken meel besteld, Teun. Hier staan er vier.'], ['teun', 'De vijfde ligt onder mijn hoofd...'], ['bol', 'O. Lig je goed? Dan haal ik hem straks wel.']] },
  { met: 'prul', vanaf: 6, g: [['prul', 'Wij willen graag weten hoeveel brood er op het oogstfeest komt.'], ['bol', 'Dat ligt eraan. Is het een vrolijk feest, of gaan we eerst stemmen?'], ['prul', 'Eerst stemmen.'], ['bol', 'Dan bak ik minder.']] } ];
// Aanvulling: deze dingen had hij nog niet.
D.TOON.bol = Object.assign(D.TOON.bol || {}, { plank: 'Voor de broodplank? Die is al vol. Mooi hout, hoor.', verf: 'Blauw brood koopt niemand. Ik heb het ooit geprobeerd.', ei: '+Die kan zo het deeg in. Hoe heb je hem heel gehouden?', mand: 'Hé, die is van mij! Zet hem maar bij de deur.', beslag: 'Weer dat van jou? Ik vraag niet waar het vandaan komt.' });
