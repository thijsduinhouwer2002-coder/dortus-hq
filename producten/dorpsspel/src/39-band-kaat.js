// Kaat. Boerin, telt alles, doet alles zelf, en klinkt boos zodra ze bezorgd is.
D.PRAATERBIJ.kaat = ['Er staan hier drie emmers. Ik weet zeker dat ik er vier had.', 'Mina eet twee happen en dan heeft ze haast. Altijd haast.', 'De haan kraaide om twee uur. Ik lag toch al wakker.', 'Mijn moeder zegt dat ik te veel doe. Daarna vraagt ze om thee.'];
D.PRAATERBIJWARM.kaat = ['Zondag ging ik even zitten. Toen was het ineens maandag.', 'Toen Mina klein was, telde ik haar tenen. Elke avond weer.', 'Sjaan vraagt altijd of ik blijf zitten. Ik heb kippen, zeg ik dan.', 'Mijn vader telde nooit iets. Dat heb ik later allemaal ingehaald.'];
D.PRAATNA.kaat = {
  n3: ['Eén zwarte, zegt Prul. Ik mocht het niet natellen. Dat zit me dwars.', 'Het pad is open, dus nu komt iedereen langs als ik net bezig ben.'],
  // Klopt bij elke uitslag van de kaartavond: ze weet niet dat Gloop haar hoed op had. De vier zijn Teun, Bol, Prul en Sjaan.
  n5: ['Vier mensen zagen mij kaarten. Ik heb de hele nacht geslapen.', 'Het hok is weer dicht. Ik slaap er nog wel. Gezellig is anders.'],
  n7: ['De pont vaart weer. Mina wil mee. Ik wil eerst weten hoe diep het is.', 'Het wiel van Teun loopt niet meer aan. Nu hoor ik hem niet aankomen.'],
  n9: ['Mijn moeder durfde \'s nachts niet naar buiten. Had dat dan gezegd.', 'Zes treden naar de dokter. Mijn knieën tellen er meer.'] };
Object.assign(D.TOON.kaat, { plank: 'Bewaar hem maar, er gaat hier altijd wel iets stuk.', verf: 'Mijn hek is bruin. Dat blijft het ook.', beslag: 'Daar zit een ei van mij in. Dat zie ik aan je gezicht.' });
D.BAND.kaat = {
  // De koolakker heeft vijf rijen, zo is hij getekend.
  2: { vanaf: 5, waar: 'bij de kolen op de akker', g: [
    ['kaat', 'Negen slakken. En ik ben pas bij de derde rij.'],
    ['gloop', 'Zal ik ze eraf halen?'],
    ['kaat', 'Graag. Maar waar laat je ze dan?', [
      ['In het gras.', 1, 'Dan zitten ze er vanavond weer op. Breng ze maar tot achter het hek.'],
      ['In mijn buik.', 1, 'Dat dacht ik al. Achter het hek gaan ze er weer uit, Gloop. Ik tel mee.'],
      ['Bij Prul.', 1, 'Verleidelijk. Nee. Achter het hek, en dan een flink eind.']]],
    ['gloop', 'Deze lijkt een beetje op mij.'],
    ['kaat', 'Die is bruin, en hij eet mijn kool op. Kom, nog twee rijen. Jij links, ik rechts.'],
    ['gloop', 'En daarna?'],
    ['kaat', 'Daarna eet ik iets. Als niemand me roept.']] },
  // Haar eigen lijstje, in haar eigen handschrift. Niet verwarren met het bestelbriefje: er staat expres geen letter g in.
  // Mina was in nacht 3 wel degelijk buiten. Gloop weet dat en kan niet liegen.
  3: { vanaf: 6, waar: 'bij haar voordeur', g: [
    ['gloop', 'Ik vond een papiertje tussen de kolen. Zeep, bonen, Mina.'],
    ['kaat', 'Geef hier. Heb je het gelezen?', [
      ['Ja.', 1, 'Dan weet je ook dat de zeep op is.'],
      ['Alleen het bovenste.', 1, 'Zeep. Nou, dat mag iedereen weten.'],
      ['Is Mina op?', 1, 'De zeep is op, Gloop. Mina is er nog.']]],
    ['gloop', 'Waarom staat Mina op je lijstje?'],
    ['kaat', 'Om af te strepen. Als ze in bed ligt, gaat er een streep door. Dan ben ik klaar.'],
    ['gloop', 'En als ze er weer uit gaat?'],
    ['kaat', 'Hoezo? Gaat ze er weer uit?'],
    ['gloop', 'Dat kun je beter aan haar vragen.'],
    ['kaat', 'Dat ga ik ook doen. Nu meteen.']] },
  4: { vanaf: 10, waar: 'bij het hek van de kippen', g: [
    ['kaat', 'Heb je het druk, vanmiddag?'],
    ['gloop', 'Nee. Ik wilde naar de eend gaan kijken.'],
    ['kaat', 'Kun je dan ook naar Mina kijken? Ik moet de aardappels eruit hebben voor het donker is.'],
    ['gloop', 'Ik mocht toch niet met haar praten?'],
    ['kaat', 'Dat heb ik gezegd, ja.', [
      ['Ik kan ook alleen kijken.', 1, 'Dat houdt zij geen minuut vol. Praat maar gewoon.'],
      ['Ben je niet meer bang?', 1, 'Een beetje. Ik ben ook bang voor de put, en die staat er ook nog.'],
      ['En als ze wegrent?', 1, 'Erachteraan. Bij de hoek kijkt ze om. Dan wil ze dat je komt.']]],
    ['kaat', 'Van de put af, niet in de bomen, en om zes uur binnen. Zeg eens na.'],
    ['gloop', 'Put. Bomen. Zes uur.'],
    ['kaat', 'Goed. En zeg maar dat ik het aan jou gevraagd heb. Anders gelooft ze je niet.']] },
  // Sorry zeggen lukt alleen met iets in haar handen. Ze laat voor het eerst iets ongeteld.
  // Wie het einde kent: ze zwijgt zelf ook over iets, en is met dat sorry dus nog niet klaar. Ze zegt het niet, en Gloop vraagt niets.
  5: { vanaf: 17, waar: 'op het bankje op de akker, met een schaal bonen op schoot', g: [
    ['kaat', 'Kom zitten. Nee, niet op de bonen.'],
    ['gloop', 'Hoeveel zijn het er?'],
    ['kaat', 'Geen idee. Bol begon te zingen, en toen was ik het kwijt.'],
    ['gloop', 'Zal ik opnieuw tellen?'],
    ['kaat', 'Hoeft niet. We eten ze toch op.'],
    ['kaat', 'Die ochtend met je deken. Toen deed ik lelijk tegen je.', [
      ['Je was moe.', 1, 'Ik ben altijd moe. Dan hoef ik nog niet zo te doen.'],
      ['Ja.', 1, 'Je had ook even nee kunnen zeggen. Maar goed. Ja.'],
      ['Dat ben ik vergeten.', 1, 'Ik niet. Dus luister nou even.']]],
    ['kaat', 'Sorry daarvoor. Geef die schaal eens aan.'],
    ['gloop', 'Er is er een onder de bank gerold.'],
    ['kaat', 'Laat maar liggen.']] } };
D.ONDERLING.kaat = [
  // Eén brood is genoeg voor een bakker om te snappen voor wie het is.
  { met: 'bol', vanaf: 5, g: [['kaat', 'Eén oud brood. Het is voor de kippen.'], ['bol', 'Zal ik het snijden?'], ['kaat', 'Ja. Niet te dik.'], ['bol', 'Dan doe ik er voor de kippen een krentenbol bij.']] },
  // Ze praten niet met elkaar, dus het gaat via een kip. Alleen vóór nacht 5: daarna kan het tussen die twee anders liggen.
  { met: 'teun', vanaf: 6, tot: 9, waar: 'bij het kippenhok, er moet een kip tussen hen in lopen', g: [['kaat', 'Kip, zeg tegen Teun dat er meel op mijn pad ligt.'], ['teun', 'Zeg maar dat ik het zo...'], ['kaat', 'Dat zei hij gisteren ook, kip.'], ['teun', 'Ze loopt weg, hoor.']] },
  { met: 'riek', vanaf: 6, g: [['riek', 'Heb jij al gegeten, meisje?'], ['kaat', 'Ja, ma.'], ['riek', 'Je maag knort, hoor ik.'], ['kaat', 'Een halve boterham dan. Ik moest de kippen nog.']] }
];
