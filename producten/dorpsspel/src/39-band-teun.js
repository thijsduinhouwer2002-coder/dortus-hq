// Teun, de molenaar. Een man die overal in slaap valt en zo hoopt dat niemand hem vraagt naar die ene keer.
// Hij zakt weg in zijn zinnen, en is dan ineens klaarwakker. Zijn heldere zinnen hebben geen puntjes.
// D.PRAAT, D.PRAATWARM, D.WAT en vier dingen in D.TOON staan al in 36-verhaal-2.js. Dit komt erbij, dus altijd ná 36 laden.
D.PRAATERBIJ.teun = [
  'Als het niet waait, heb ik vrij. Als het wel waait, heb ik...',
  'Zeg maar niks. Ik luister wel. Met mijn ogen dicht, dan gaat het...',
  'Er zit meel in mijn oren. Al sinds ik klein was, volgens mij.',
  'Wat zei je? Nee, wacht. Ik zei iets. Wat zei ik?'];
D.PRAATERBIJWARM.teun = [
  'Mijn vader wekte me met een emmer. Die staat er nog. Ik zet er...',
  'Riek zegt dat ik zachter loop dan mijn vader. Ik loop ook minder.',
  'Mina vroeg of ik ook slaap als ik slaap. Daar lig ik nou wakker van.',
  'De kat vangt hier de muizen. Ik doe de rest. Dat is niet eerlijk...'];
D.PRAATNA.teun = {
  // hij sliep bij de deur en stemde niet
  n3: ['Eén zwarte boon, zei Prul. Ik kreeg er geen. Of ik lag erop...', 'Het licht ging uit, hè? Ik dacht dat ik het was...'],
  // Kaat zegt zelf dat ze sliep. Daarom vertelt hij alleen wat hij zag.
  n5: ['Kaat zat naast me. Drie jaar niet, en dan ineens. Met haar hoed op.', 'Mijn kar is weer vies. Zo schoon durfde ik er niet in te...'],
  n7: ['Zag jij iets, met die mist? Ik kon mijn eigen wieken niet...', 'Bij mist staat alles stil. Dan val ik tenminste niet op.'],
  // past bij een goede en bij een foute behandeling: hij hoort in beide gevallen buiten te zijn
  n9: ['Ik moet buiten zitten, van de dokter. Eindelijk iets wat ik kan.', 'De dokter vroeg of ik sliep. Dat vraagt anders niemand. Die weten...'] };
D.TOON.teun = Object.assign(D.TOON.teun || {}, {
  plank: 'Een wiek heeft er zestig. Deze is net te...', kip: 'Die is van Kaat. Zeg maar dat ik haar niet had.', eend: 'Dag. Nee, ga maar zitten. Ik zit ook.', honing: '+Die plakt je ogen open, zei mijn vader. Of juist...',
  jam: 'O. Je hebt wat van jezelf laten vallen.', verf: 'Ik heb eens een muur gedaan. De helft.', deken: 'Is het al... nee. Het is nog dag. Jammer.', ei: '+Dat kook ik zo. Als ik er maar bij blijf...',
  vis: '+De kat zegt dank je. Die is wel wakker.', laars: 'Ik heb er twee. Denk ik. Ja. Twee.', hoepel: 'Rond. Rolt dat weg als ik er even niet op...', mand: 'Had ik die niet al teruggegeven?', beslag: 'Mijn meel, en jij hebt het geroerd. Mooi werk.' });
D.BAND.teun = {
  // hij slaapt gewoon door als jij erbij bent
  2: { vanaf: 5, waar: 'bij de kar', g: [
    ['gloop', 'Je leunt tegen een zak die leegloopt.'],
    ['teun', 'O. Ik dacht al, wat wordt hij zacht.'],
    ['gloop', 'Zal ik op het gat gaan zitten?'],
    ['teun', 'Graag. Dan zoek ik even naald en draad. Die liggen in het blik, en het blik ligt...', [
      ['Waar?', 1, 'Als ik dat wist, zat er in die andere zak ook geen gat.'],
      ['Blijf maar even staan.', 1, 'Meen je dat? Meestal zeggen ze: Teun, loop eens door.'],
      ['Ik kan het ook dichtplakken.', 1, 'Dan bakt Bol er morgen een stukje van jou in. Hoewel. Hij merkt dat niet...']]],
    ['teun', 'Ik naai ze altijd dubbel, onderin. Alleen de laatste tijd...'],
    ['gloop', 'Teun?'],
    ['gloop', 'Slaap maar. Ik zit hier toch.'],
    ['teun', 'Huh? O. Er zit nog driekwart in. De rest zit aan jou vast.']] },
  // de pepermuntjes: één gegeten, om elf uur. Meer zegt hij niet. Wie de winter kent, weet waarom hij over de wieken begint.
  3: { vanaf: 8, waar: 'bij de molen', g: [
    ['gloop', 'Wat zit er in dat blikje?'],
    ['teun', 'Pepermunt. Die had mijn vader ook, als hij wacht had. Eén per uur, tot het licht werd.'],
    ['gloop', 'Helpt dat?'],
    ['teun', 'Hem wel. Op de avond van het feest had ik er zeven klaargelegd. Netjes op een rij.'],
    ['teun', 'Die van elf uur heb ik gegeten. Dat weet ik zeker. Hij was scherp. En toen...', [
      ['En toen?', 1, 'Toen ging het waaien. Zeg, draait die ene wiek nou langzamer, of komt dat door...'],
      ['(Wachten.)', 1, 'Jij kunt goed wachten. Ik niet. Ik zak dan altijd...'],
      ['Lust je de rest niet meer?', 1, 'Jawel. Maar die zijn voor als ik wacht heb. Niet voor...']]],
    ['teun', 'Neem er ook een. Ze zijn nog goed. Dit blik is pas een jaar of...'],
    ['gloop', 'Ik hou hem in mijn buik. Dan doe ik er langer mee.'],
    ['teun', 'Mijn vader deed dat in zijn wang. Kon je hem de hele nacht horen tikken.']] },
  // hij vraagt of jij hem wakker houdt
  4: { vanaf: 9, waar: 'bij de molen', g: [
    ['teun', 'Er komt wind, vanavond. Dan moet ik malen. Acht zakken, en ze moeten morgen weg.'],
    ['gloop', 'Is dat veel?'],
    ['teun', 'Voor iemand die wakker is niet. Zou jij misschien... nee, laat maar.'],
    ['gloop', 'Ik kan toch niet slapen als het waait.'],
    ['teun', 'Zou je dan af en toe iets tegen me willen zeggen? Niet hard. Gewoon iets.', [
      ['Wat moet ik zeggen?', 1, 'Vraag maar wat. Als iemand op antwoord wacht, kan ik moeilijk...'],
      ['Ik kan ook zingen.', 1, 'Doe maar niet. Bol zong hier een keer, en toen heb ik tot zondag...'],
      ['Ik geef je wel een duw.', 1, 'Dat doet Truus altijd. Ik schrik me elke keer rot. Liever praten.']]],
    ['gloop', 'Wat eet jij het liefst?'],
    ['teun', 'Pannenkoeken. Met...'],
    ['gloop', 'Met wat, Teun?'],
    ['teun', 'Stroop! Zie je, zo dus. Kun je dat acht zakken volhouden?']] },
  // hij zegt een zin helemaal af. Niet over de wacht: dat stuk houdt hij voor zich, en dat hoort zo tot na het feest.
  5: { vanaf: 13, waar: 'bij de molen', g: [
    ['teun', 'Dit was de kruk van mijn vader. Er zit geen leuning aan. Dat was expres.'],
    ['gloop', 'Waarom?'],
    ['teun', 'Dan val je eraf als je wegzakt. Hij viel nooit. Ik wel. Zie je die deuk, daar in de vloer...'],
    ['teun', 'Ik heb hier een plank. Voor een leuning. Hij ligt al twee jaar klaar.', [
      ['Zal ik hem vastplakken?', 1, 'Ja. Of zo dat hij er nog af kan, als het... nee. Doe maar vast.'],
      ['Zou je vader dat erg vinden?', 1, 'Heel erg. Die had er een week niet van... doe maar. Doe het maar.'],
      ['Hij is een beetje krom.', 1, 'Niet tegen Truus zeggen. Voor mijn rug is hij recht genoeg.']]],
    ['gloop', 'Hij zit. Je moet alleen even wachten, ik ben nog nat.'],
    ['teun', 'De nacht dat mijn vader doodging, heb ik geen oog dichtgedaan.'],
    ['gloop', 'Zat je hier?'],
    ['teun', 'Ja, op deze kruk. Er stond een goede wind, dus ik heb doorgemalen tot zes uur.'],
    ['gloop', 'Je kunt nu leunen, denk ik.']] } };
D.ONDERLING.teun = [
  { met: 'mina', vanaf: 5, tot: 9, g: [['mina', 'Mama zegt dat er een zak van je lekt.'], ['teun', 'Zeg maar dat hij leeg wil...'], ['mina', 'Dat is terugbrengen. Dat kost een knikker.'], ['teun', 'Vorige week was het nog een halve.']] },
  { met: 'bol', vanaf: 5, g: [['bol', 'Teun, is dat de zak voor mij? Waar je met je hoofd op ligt?'], ['teun', 'Ik hield hem voor je warm.'], ['bol', 'O. Dat is aardig. Er zit alleen een oor in.'], ['teun', 'Dat trekt wel weer...']] },
  { met: 'truus', vanaf: 8, g: [['truus', 'Je molen piept.'], ['teun', 'Dat is de as. Als hij ophoudt, word ik wakker. Dan weet ik dat de wind...'], ['truus', 'Dus ik moet eraf blijven.'], ['teun', 'Als je dat wilt doen. Graag.']] } ];
