// Fenna. Veervrouw, vlot en droog, altijd over heen, terug en de overkant. Raakt iets haar, dan maakt ze er gauw een grapje van.
// Nergens staat iets over het hek, die ochtend, het net of de boot zonder lamp. Alles klopt bij uitkomst A, B en C van nacht 7.
D.PRAAT.fenna = ['Heen betaal je. Terug ook, want dan wil je naar huis.', 'Aan de overkant vragen ze meteen hoe laat ik weer terugga.', 'Loop je mee? Ik ga altijd te hard. Roep maar als ik weg ben.', 'Ik fluit steeds hetzelfde stukje. Weet jij hoe het verdergaat?', 'Niet op die plank, die is glad. Nee, die ook.', 'Heb je kleingeld? Van Prul krijg ik altijd een handtekening.'];
// de eerste is voor wie nacht 7 kent anders: ze had ooit een kaartje
D.PRAATWARM.fenna = ['Ik ben nooit op vakantie geweest. Ik breng alleen mensen weg.', 'Mijn vader telde elke dag de eenden. Miste er een, dan zocht hij.', 'Kaat zwaait nooit terug. Ze heeft altijd iets in haar handen.', 'Op het water slaap ik zo in. In bed lig ik te luisteren.'];
D.PRAATNA.fenna = {
  n3: ['Nee hoor, geen vergadering. We waren er allemaal niet.', 'Het karrenpad is weer open. Nu willen ze ook nog ergens heen.'],
  n5: ['Kaat aan de kaarttafel. Ik dacht eerst dat Bol het verzon.', 'Als Kaat weer kaart, kan alles. Straks betaalt Prul de pont nog.'],
  n7: ['De steiger ligt er weer. Nu klagen ze dat ik niet op tijd ben.', 'Zulke mist zie je niet vaak. Nou, zien. Je begrijpt me wel.'],
  n9: ['Duizelig was ik alleen in bed. Op het water had ik nergens last van.', 'Nu kunnen ze ook omhoog. Ik hou het bij heen en terug.'] };
D.TOON.fenna = { steen: 'Leg maar links op de pont. Daar is hij wat licht.', bloem: '+Voor mij? Nu moet ik een vaas hebben. Geef hier, voor ik iets zeg.', plank: 'Te kort voor de pont. Wel lief dat je aan me dacht.', stok: 'Als dat een roeispaan is, vaar ik liever niet met jou mee.', kip: 'Kippen varen voor de helft. Weet Kaat hiervan?', eend: 'Die hoeft niet mee. Die kan het zelf.', honing: '+Lekker. Heb je er ook een lepel bij? Laat maar, ik heb vingers.', jam: 'Die is van jou, toch?', verf: 'Nee, de pont blijft zo. Anders herkent niemand hem.', brood: 'Van Bol? Breek maar doormidden. Jij de korst.', deken: 'Nee, hou maar. Jij hebt er maar één.', ei: 'Een ei, op een pont die wiebelt. Jij durft.', vis: 'Die kwam ik net nog tegen. Toen zwom hij.', laars: 'Die staat morgen bij gevonden voorwerpen. Dat is een kist.', hoepel: 'Rollen kan hij wel. Drijven niet, denk ik.', mand: 'Van Bol. Zet maar op de pont, dan vaart hij een keer mee.', beslag: 'Daar bak je mooie pannenkoeken van. Heb jij een pan?' };
D.WAT.fenna = 'Moet dat mee naar de overkant? O. Het is voor mij.';
D.BAND.fenna = {
  // op de varende pont: roer en een paal aan de overkant
  2: { vanaf: 14, waar: 'op de pont, halverwege', g: [
    ['fenna', 'Hou jij het roer even? Het is hier toch kalm.'], ['gloop', 'Ik heb nog nooit gestuurd.'], ['fenna', 'Mooi, dan doe je ook nog niks verkeerd. Dat komt pas over een minuutje.'], ['gloop', 'Waar moet ik naar kijken?'],
    ['fenna', 'Naar die paal aan de overkant. Niet naar het water, anders ga je daarheen.', [['Er zit een vogel op die paal.', 1, 'Dan hoop ik dat hij blijft zitten. Anders varen we achter hem aan.'], ['Ik kijk. Ik kijk heel hard.', 1, 'Je knijpt ook heel hard. Laat maar iets losser, hij loopt niet weg.'], ['En als ik moet niezen?', 1, 'Dan komen we ergens anders uit. Daar wonen vast ook mensen.']]],
    ['fenna', 'Kijk, dat gaat recht. Prul mocht ook een keer. We hebben een uur in het riet gelegen.'], ['gloop', 'Wat zei hij toen?'], ['fenna', 'Dat wij daar al langer eens wilden kijken.']] },
  // nieuw te tekenen: oude meerpaal met twee rijen krasjes. Die paal overleefde de storm. Haar vader stond er en zij kwam niet: voor wie nacht 7 kent, klinkt dat dubbel. Niemand zegt het.
  3: { vanaf: 14, waar: 'bij de oude meerpaal', g: [
    ['gloop', 'Er staan krasjes in deze paal.'], ['fenna', 'Links is hoe hoog het water kwam. Rechts is hoe groot ik was. Mijn vader deed dat elk voorjaar.'], ['gloop', 'Het water was groter.'], ['fenna', 'Tot mijn zevende. Toen won ik, en kreeg ik een krentenbol.'], ['gloop', 'Rechts houdt het ineens op.'],
    ['fenna', 'Ik was veertien en vond het kinderachtig. Hij stond al klaar met zijn mes. Ik ben niet gegaan.', [['Zal ik je nu even meten?', 1, 'Straks ben ik gekrompen. Vooruit, doe maar. Maar niet hardop zeggen.'], ['Wat zei hij daarvan?', 1, 'Dat het water ook niet zo hoog stond dat jaar. En toen gingen we varen.'], ['Mag ik ook een krasje?', 1, 'Jij bent na het eten groter dan ervoor. Wanneer moet ik dan meten?']]],
    ['fenna', 'Zo. Genoeg paal. Moest jij niet naar de overkant?'], ['gloop', 'Nee. Ik hoef nergens heen.']] },
  // hoort bij BAND 4 van Joop, kan ervoor en erna. Het gaat alleen over touw, dus het klopt ook als ze haar antwoord al heeft of er klaar mee is.
  4: { vanaf: 14, waar: 'bij het touw van de pont', g: [
    ['fenna', 'Jij komt overal. Wil je iets voor me uitzoeken? Het gaat over Joop.'], ['gloop', 'Is er iets met hem?'], ['fenna', 'Er is iets met mijn touw. Het was half versleten, en nu zit er een nieuw stuk in.'], ['gloop', 'Dat is toch fijn?'],
    ['fenna', 'Heel fijn. Maar dat is een vissersknoop, en ik heb niemand iets gevraagd.', [['Je kunt het hem zelf vragen.', 1, 'Dan krijg ik het weer van de hele week te horen.'], ['Waar kan ik het aan zien?', 1, 'Aan zijn handen. Van nieuw touw krijg je splinters.'], ['En als hij het was?', 1, 'Dan weet ik dat. Meer hoeft er ook niet mee.']]],
    ['gloop', 'Moet ik nog iets tegen hem zeggen?'], ['fenna', 'Zeg maar dat hij goed vastzit. De knoop, bedoel ik.']] },
  // te zien: Gloop voorin, een kleine bel aan de pont. Bij uitkomst B mocht hij al voorin; nieuw is dat hij niet meer betaalt en mag bellen.
  5: { vanaf: 16, waar: 'op de pont, voor vertrek', g: [
    ['gloop', 'Wacht even. Mijn kaartje zit nog in mijn buik.'], ['fenna', 'Laat maar zitten. Jij betaalt niet meer. Ga maar voorin.'], ['gloop', 'Worden mensen daar niet nat?'],
    ['fenna', 'Ja. Daarom zit er verder nooit iemand. Jij was al nat.', [['Is dat niet zonde van je geld?', 1, 'Er zitten zo veel gaatjes in jouw kaartje, daar valt niets meer te knippen.'], ['Mag Bobbel ook gratis?', 1, 'Bobbel betaalt dubbel. Die heeft mijn boterham opgegeten.'], ['Kan ik iets terugdoen?', 1, 'Roep maar als je de overkant ziet. Dan doe ik mijn ogen even dicht.']]],
    ['fenna', 'En zie je die bel? Is er iets en ben ik er niet, dan mag jij hem luiden.'], ['gloop', 'Hoe lang?'], ['fenna', 'Tot ik eraan kom. En niet voor de grap, dat heeft Mina al gedaan.']] } };
D.ONDERLING.fenna = [
  { met: 'bol', vanaf: 14, g: [['bol', 'Is het eigenlijk diep, in het midden?'], ['fenna', 'Twee meter. Kun je zwemmen?'], ['bol', 'Ik kan drijven. Denk ik. Ik heb het nooit geprobeerd.'], ['fenna', 'Kom maar bij mij staan. Dan praten we over brood tot we er zijn.']] },
  { met: 'mina', vanaf: 14, g: [['mina', 'Wat kost het als ik alleen heen ga?'], ['fenna', 'De helft. Maar dan sta je daar.'], ['mina', 'En als ik jou een geheim geef?'], ['fenna', 'Dan mag je terug ook mee. Weet je moeder dat je hier bent?']] },
  { met: 'ada', vanaf: 17, g: [['ada', 'Op je bord staat "vaar tijden". Dat is één woord.'], ['fenna', 'Er zat een knoest in het hout. Ik moest eromheen.'], ['ada', 'O. Dan zeg ik niets.'], ['ada', 'Een streepje had gekund.']] } ];
