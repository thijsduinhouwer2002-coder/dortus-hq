// Dag 5, nacht 3 en dag 6. Kaat. Ze telt alles, behalve wat ze niet durft te zeggen.
// Bron: inhoud/bouwklaar/N3.md. Raadsels, tijden en citaten zijn gelijk gebleven, de zinnen zijn nieuw.
// Vierde deel van een keuze = wat het spel onthoudt. kaat_boon: wit, twijfelde, vraag.  kaatvet: eenuur, kwart, weetniet.
// Bol zegt hier bewust één keer "eigenlijk": aan die ene klomp met deeg en dat ene woord herken je hem onder de tafel.
D.GESPREK.n3 = {
  // DAG 5. Bovenaan het karrenpad. Teun ligt op zijn kar, er liggen twee stammen dwars.
  teunpad: [['gloop', 'Teun, er liggen bomen op het pad.'], ['teun', 'Ja. Ik wacht tot ze ergens anders...'], ['gloop', 'Wacht je al lang?'], ['teun', 'Sinds gisteren. Of eergisteren. Het ligt hier best goed, hoor.']],
  // Kaat staat bij het koolveld onderaan. Speelt voordat je de eerste stam duwt.
  kolen: [['kaat', 'Wat ben jij met die bomen van plan?'], ['gloop', 'Ik duw ze in de berm.'], ['kaat', 'Goed. Zie je wat hier achter me staat? Achtenveertig kolen. Ik zeg het maar vast.']],
  // Beneden bij de molen. Teun komt overeind op zijn kar.
  karbeneden: [['teun', 'O. We zijn er al. Heb ik dat gedaan?'], ['gloop', 'Je lag er wel bij.'], ['teun', 'Mooi. Dan ga ik nu even uitrusten van de...']],
  // Riek zit voor het huis te naaien, met haar neus op de stof. Hij kent haar al acht jaar, maar het pad was dicht.
  riek: [['riek', 'Stil eens. Dat klinkt nat. Dat is Gloop.'], ['gloop', 'Ja. Dag, Riek. Wat naai je?'], ['riek', 'Een zoom. Kaat zei dat hij scheef liep. Nu heb ik hem overgedaan, en nu loopt hij schever.'], ['riek', 'Jij doet altijd het hekje dicht. Bij de rest hoor ik het de hele dag klapperen.', [['Dat piept ook zo.', 1, 'Dat mag het van mij. Dan weet ik dat er iemand komt.'], ['Moest dat dan niet?', 1, 'Jawel, jongen. Je bent alleen de enige die het doet.']]], ['riek', 'Kom je nu weer vaker langs?'], ['gloop', 'Ja. Als het mag van Kaat.'], ['riek', 'Het is ook mijn hekje.']],
  // VERPLICHT. Kaat loopt zelf naar je toe als de kar beneden is, bij het hek. Na haar laatste zin een stilte, dan pas verder.
  kaathek: [['kaat', 'Dank je wel. Nu hoef ik niet meer om te lopen als Mina bij mijn moeder slaapt.'], ['gloop', 'Slaapt ze daar goed?'], ['kaat', 'Sinds die nacht slaapt ze nergens goed. En dat is ook mijn schuld.'], ['kaat', 'Ze had allang in bed moeten liggen. Ik stond maar te kletsen.'], ['kaat', 'Kwart over elf. Ik keek nog op mijn horloge, want ik wilde naar huis.'], ['kaat', 'En toen ging het licht uit.'], ['gloop', 'En toen stond ik daar.'], ['kaat', 'Ja. Toen stond jij daar.']],
  // VERPLICHT. Avond, start bij het aankloppen. Bord soep op de drempel, nieuwe lange kaars voor het raam. Na 'Drie glazen cider' draait ze de kaars vast: onderaan zit een blauwe streep. Alleen laten zien.
  drempel: [['sjaan', 'Tot de drempel, goed? Pas op, hij is heet.'], ['gloop', 'Steek je elke avond een nieuwe kaars aan?'], ['sjaan', 'Om negen uur aan, om één uur op. Hoe krijg ik ze anders naar huis?'], ['gloop', 'Op het feest ook?'], ['sjaan', 'Toen ook. Jij liep al weg toen ik hem aanstak. Moet hij nou al naar bed, dacht ik nog.'], ['gloop', 'Het was druk. Ik ging even liggen. Er stond een kaars, en die was nog lang.'], ['sjaan', 'Drie glazen cider, en dan in een grot gaan liggen. Wie doet dat nou?'], ['gloop', 'Waarom zit er een streep op?'], ['sjaan', 'Dan weet ik dat het de mijne is. Ik verkoop ze niet. Weet je wat was kost?']],
  // Ze kijkt over je heen, er komen mensen aan.
  wegwezen: [['sjaan', 'Eet je bord leeg, en dan gauw weg. Er is hier vanavond niets.'], ['gloop', 'Wat is er dan niet?'], ['sjaan', 'Een vergadering. Snap je?']],

  // NACHT 3. Achter de herberg, Mina op een ton naast het kattenluik. Bij de voorlaatste zin strikt ze de strik op zijn hoofd en trekt hem de handschoen aan.
  strik: [['mina', 'Mama zei dat ze even ging wandelen. Met haar nette laarzen aan.'], ['gloop', 'Misschien is het een nette wandeling.'], ['mina', 'Ze zit daarbinnen. En ze weet iets, want ze gaat ineens tellen als ik binnenkom.'], ['mina', 'Als ze onder tafel een strik zien, denken ze dat ik het ben. Dan moet je alleen naar bed.'], ['gloop', 'Wat kost dat?'], ['mina', 'Ik wil weten wie er iets weet. Allemaal.', [['Ook als het je moeder is?', 1, 'Dan juist.'], ['En als ik het niet goed zie?', 1, 'Dan kijk je nog een keer. Ze zitten daar de hele avond.']]], ['mina', 'Hier, de handschoen van oma. En niks zeggen! Jij zegt altijd sorry.'], ['gloop', 'Sorry.']],
  // Onder de haardtafel. Je ziet alleen schoenen. Naam in beeld: Bol = "Klompen", Truus = "IJzeren neuzen", Joop = "Waterlaarzen", ook bij de uitslag. De klok slaat negen, de kaars gaat aan.
  opening: [['prul', 'Goed. Deze vergadering vindt niet plaats.'], ['bol', 'Kan ik dan weer naar huis?'], ['prul', 'Nee. Zitten. Iedereen heeft een witte boon en een zwarte.'], ['prul', 'Wit is: ik weet niets. Zwart is: ik weet iets van die nacht.'], ['bol', 'En moet ik dan eigenlijk ook zeggen wat?'], ['prul', 'Nee. De hoed gaat onder de tafel door. Zo ziet niemand het.'], ['truus', 'Schiet op, dan.']],
  // Prul op zijn rug gezien, hoed tegen zijn borst. Hij kijkt erin, en het duurt te lang. Tussen zijn twee zinnen een stilte. Daarna trekken de schoenen onder de stoelen.
  uitslag: [['prul', 'Vijf wit.'], ['prul', 'Eén zwart.'], ['bol', 'Eentje maar. Die zal zich nu wel alleen voelen.'], ['joop', 'Sneu.']],
  luchten: [['prul', 'Wij gaan de hoed even luchten.'], ['sjaan', 'Stinkt hij dan?']],
  // Bij het kattenluik pakt een hand de handschoen.
  hand: [['kaat', 'Kom maar. Ik had je allang gevoeld.']],
  // Lopen naar oma, zonder lantaarn. Ze kijkt recht vooruit. Ruim tijd tussen de zinnen. Wie dag 5 en de hoed nog weet, snapt de laatste zin. Niets uitleggen.
  wandeling: [['kaat', 'Wat heb je koude handen.'], ['kaat', 'Het zijn honderdtwaalf stappen naar oma. Die tel ik als ik nergens aan wil denken.'], ['kaat', 'Ben je boos op me?', [['(Knijpen.)', 1, 'Ik ook. Maar niet op jou.'], ['(Niets doen.)', 1, 'Dat mag, hoor.']]], ['kaat', 'Soms weet je iets, en dan zeg je het verkeerde.'], ['kaat', 'Liegen is het niet. Maar netjes ook niet.']],
  // Kus op de strik. Ze blijft staan, haar hand is nat, ze veegt hem af aan haar jas en zegt daar niets over.
  deur: [['kaat', 'Honderdtwaalf. Slaap lekker, Mina.']],
  // Vensterbank met zes getekende schoenen. Daarna legt de speler de bonen.
  betalen: [['mina', 'En? Leg maar neer. Bij elke schoen een boon.']],
  // Hangt af van hoeveel zwarte er liggen. nul, een, meer.
  bonen: { nul: [['mina', 'Niemand? Heb je wel gekeken?']], een: [['mina', 'Eén maar. Dus Prul had gewoon gelijk. Wat saai.']], meer: [['mina', 'Zoveel? En Prul zei dat het er één was!']] },
  mama: [['mina', 'En mama?', [['Wit.', 1, 'O. Dan weet ze dus niks. Nou. Goed.', 'wit'], ['Ze twijfelde.', 1, 'Dat doet ze nooit. Ze telt altijd meteen goed.', 'twijfelde'], ['Vraag het haar zelf.', 1, 'Dat zeggen grote mensen ook als het erg is.', 'vraag']]]],
  // Ze neemt de strik en de handschoen terug.
  ruil: [['mina', 'Jij krijgt ook wat. Toen het licht uitging, keek ik naar Truus. Haar stoel was leeg.'], ['mina', 'En haar glas was nog vol.'], ['gloop', 'Je moeder gaf me een kus.'], ['mina', 'Die was van mij.'], ['mina', 'Hou maar. Ik krijg er morgen wel weer een.']],

  // DAG 6. De deur van het raadhuis, met het getal dat jij 's nachts neerlegde in krijt. Prul heeft een spons.
  krijt: {
    vijf: [['prul', 'Dat is gewoon een huisnummer.'], ['kaat', 'Je hebt al een huisnummer.'], ['prul', 'Dan hebben wij er nu twee.']],
    een: [['prul', 'Eén. Precies wat wij zeiden. Dat laten we mooi staan. Iemand let hier op.']],
    anders: [['prul', 'Weet iemand wat dit moet voorstellen?'], ['kaat', 'Mina. Pak jij even een emmer?'], ['mina', 'Ik was het niet! Het is trouwens wel mooi geworden.']] },
  // Wat Mina met jouw antwoord doet. Bij 'twijfelde' alleen een lange blik van Mina naar Kaat, en Kaat die het ziet. Geen tekst.
  minakaat: {
    wit: [['mina', 'Mama, zal ik de emmers dragen? Allebei?'], ['kaat', 'Wat heb je gedaan?'], ['mina', 'Niks! Ik ben gewoon lief.']],
    vraag: [['mina', 'Mama, welke boon had jij in de hoed gedaan?'], ['kaat', 'Later, Mina.'], ['mina', 'Later vandaag, of later als ik groot ben?'], ['kaat', 'Later. Echt later.']] },
  // Dag 8, onder het raam van Prul.
  bonenplanten: [['kaat', 'Vijf op een rij. Wie plant er nou bonen bij een raadhuis?'], ['prul', 'Die zijn daar uit zichzelf gaan staan.']],
  // Op de akkers.
  spelen: [['mina', 'We gaan verstoppertje doen. Drie keer. Wie verliest, is Prul.'], ['gloop', 'En als Prul meedoet?'], ['mina', 'Dan is hij het al.']],
  // Ronde 2, ze vindt je niet. Ze zit op het hek en roept naar niemand.
  stil: [['mina', 'Kom maar tevoorschijn. Het is niet leuk als het zo stil is.'], ['gloop', 'Hier ben ik.'], ['mina', 'Je had gewonnen. Maar zo lang hoeft het niet, hoor.']],
  // In de grot, Mina op een steen, ver van de plek af. Daarna gaat ze naar buiten.
  grot: [['mina', 'Ik wilde weten of ik het hier eng vond.'], ['gloop', 'En?'], ['mina', 'Het is gewoon een grot. Jij lag daar. Je kunt het nog zien.'], ['mina', 'Ik ga vast. Dan heb ik gewonnen.']],
  // Kaarsvet laten zien aan Kaat. Bij "Sta eens stil" houdt ze het tegen zijn zij. Het past, en ze zegt dat niet.
  kaatvet: [['kaat', 'Wat heb je daar?'], ['gloop', 'Kaarsvet, uit de grot. Het is hard geworden tegen mij aan.'], ['kaat', 'En wat bewijst dat dan?', [['Negen uur aan, één uur op.', 1, 'Zo lang brandt die van Sjaan. Hoe kom jij aan een kaars van Sjaan?', 'eenuur'], ['Kwart over elf ging het licht uit.', 1, 'Dat heb ik gezegd, ja. Ik keek op mijn horloge.', 'kwart'], ['Weet ik niet. Ik wilde het je laten zien.', 1, 'Dan zijn we met zijn tweeën.', 'weetniet']]], ['kaat', 'Sta eens stil.'], ['kaat', 'Aan een kaars heb ik niks, Gloop. En ik heb je zien staan.']],
  // Daarna nog eens tegen Kaat praten. Ze telt tot honderd en slaat niets over. Mina valt in slaap in haar verstopplek, Kaat draagt haar naar huis. Daar geen tekst bij.
  kaatspeelt: [['gloop', 'Mina zoekt nog iemand om mee te spelen.'], ['kaat', 'Ik dacht dat jullie niet praatten.'], ['gloop', 'Zij praat. Ik verstop me.'], ['kaat', 'Ik moet de emmers nog.'], ['kaat', 'Hoe ver moet ik tellen?'], ['gloop', 'Mina doet twintig. Ongeveer.'], ['kaat', 'Ik doe honderd. En niet ongeveer.']],
  // Avond, weer de drempel. De soep staat er al voor je klopt, de deur blijft op een kier. Het raam komt pas op dag 8.
  kier: [['sjaan', 'Zit je zo goed, half buiten? Tocht het niet?'], ['gloop', 'Ik kan jullie horen.'], ['bol', 'Dag, Gloop. Fijn dat je... Nou ja. Dag.']],
  // Direct erna, als je het vet aan iemand liet zien, of als je Sjaan nog eens aanspreekt. Na zijn eerste zin houdt ze op met vegen. Dat doet ze nooit. Haar laatste zin is geen vraag, en dat hoor je.
  sjaankaars: [['gloop', 'Er stond een kaars van jou in de grot. Met een streep.'], ['sjaan', 'Van mij? Weet je dat zeker?'], ['gloop', 'De streep was blauw. Wie heeft hem daar neergezet?'], ['sjaan', 'Eet je soep, Gloop.']]
};
D.DOEL.n3 = {
  stammen: ['Maak het karrenpad vrij', 'Duw de stammen in de berm. Op de helling rollen ze door, tenzij er iets onder ligt.'],
  kar: ['Breng de kar naar beneden', 'Teun wordt niet wakker. Dan gaat hij maar mee.'],
  drempel: ['Klop aan bij de herberg', 'Het is avond, en Sjaan heeft soep.'],
  n3Strik: ['Ga naar Mina', 'Ze zit achter de herberg, op een ton.'],
  n3Hoed: ['Kijk wat er in de hoed valt', 'Duw hem onder de hand die zoekt.'],
  n3Wagen: ['Ga met de hoed mee', 'Je kunt onder het wagentje kruipen. Het rolt net als de kar van Teun.'],
  n3Loop: ['Loop met Kaat mee', 'Niet te snel en niet te langzaam.'],
  n3Bonen: ['Vertel Mina wat je zag', 'Bij elke schoen een boon.'],
  verstop: ['Verstop je voor Mina', 'Roze valt op. Een nat spoor ook.'],
  zoekmina: ['Zoek Mina', 'Ze is niet op de akkers. Er staan streepjes krijt.'],
  grotzoek: ['Zoek in de grot', 'Zoek iets waaruit blijkt dat je hier lag.'],
  vet: ['Laat het iemand zien', 'Of niet. Het blijft waar het is.']
};
D.BOEK.n3 = { kwart: '"Kwart over elf. En toen ging het licht uit."  Kaat', kaars: '"Om negen uur aan, om één uur op."  Sjaan, over haar kaarsen', weg: '"Jij liep al weg toen ik hem aanstak."  Sjaan', bonen: '"Vijf wit. Eén zwart."  Prul', stoel: '"Haar stoel was leeg. En haar glas was nog vol."  Mina, over Truus', vet: 'Er lag geen kaarsvet waar ik lag.' };
D.LOS.n3 = {
  kool1: 'Tweeënveertig, Gloop!', karhard: 'Links aanhouden...', karzacht: 'Zijn we er al?',
  bord: 'Vanavond is er GEEN vergadering.', bord2: 'Volwassenen om negen uur aanwezig. Prul, burgemeester.',
  been: 'Bobbel, af.', betrapt: 'Mina. Bed.', joop: 'Joop, til je voeten eens op?', schenk: 'Wie had er nog melk?', wagen: 'Rolt dat ding nou ineens vanzelf?',
  handlos: 'Kom. Geef me een hand.', vooruit: 'Mina?', gevonden1: 'Dat telt niet. Ik moest niezen.', tel: 'Achttien, twintig! Ik kom!', gevonden2: 'Je druipt. Nog een keer?', kom: 'Daar was ik.',
  vetTruus: 'Mooie ronde. Wie heeft dat gemaakt?', vetBol: 'Ik wil je zo graag geloven. Maar ik heb je zien staan.', vetPrul: 'Wij nemen geen kaarsen aan.', vetPrul2: 'Lag je daar zonder deken? Het was die nacht vier graden.', vetMina: 'Dat is jouw buik! Pas eens of hij nog past.', vetSjaan: 'Heb je dat de hele dag al bij je?', vetTeun: 'Is dat een kussen? O. Nee, daar is het te hard voor...', vetRiek: 'Kaarsvet. Dat krijg je er met een warm mes zo uit.'
};
