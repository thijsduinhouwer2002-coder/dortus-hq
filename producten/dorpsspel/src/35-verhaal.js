// Alle tekst van het spel, behalve de intro (die staat in 45-film.js). Toon: droog en volwassen. Mensen zeggen minder dan ze weten, en niemand legt het spel uit.
// Het eerste uur stelt één vraag: was ik het zelf? Niemand zegt dat het een ander was.
// Een zin met een derde deel is een keuze: [antwoord, geloofwaardig of niet, wat de ander zegt].
// uitwijk voor als 45-film.js geen eigen teksten meebrengt
D.INTRO = { thuis: 'Acht jaar woont hij hier nu.', leuk: 'Ze zijn aan hem gewend geraakt.', brief: 'Later lag er een briefje bij zijn glas.', briefje: 'Kom naar de grot. Alleen.', weg: 'Hij ging.', wind: 'Hij wachtte.', nep: '', later: 'De volgende ochtend', terug: '', jij: 'Zes getuigen. Eén verdachte.', niet: '' };
D.GESPREK = {
  begin: [['gloop', 'Goedemorgen.'], ['prul', 'Je durft wel.'], ['bol', 'Je stond midden op het plein. We hebben je allemaal gezien.'], ['gloop', 'Ik was in de grot.'], ['prul', 'De hele nacht?'], ['gloop', 'Ik ben in slaap gevallen.'], ['prul', 'Dan weet je het dus niet.'], ['gloop', '...'], ['truus', 'Laat hem opruimen. Wegsturen kan altijd nog.'], ['prul', 'Tot het oogstfeest. Dan stemmen we.']],
  lantaarns: [['truus', 'Ze staan recht. Dat kan ik van de rest van het dorp niet zeggen.']],
  dicht: [['sjaan', 'Gesloten.'], ['gloop', 'Ik hoor mensen.'], ['sjaan', 'Gesloten voor jou.']],
  deken: [['kaat', 'Je bent buiten geweest.'], ['gloop', 'Ik sliep.'], ['kaat', 'Dat zei je toen ook.']],
  kaat: [['kaat', 'Vijf kippen kwijt sinds die nacht.'], ['gloop', 'Ik zal kijken.'], ['kaat', 'Vijf. Levend.']],
  kippen: [['kaat', 'Ik heb gezien hoe je dat deed. Daar gaan we het nooit over hebben.'], ['kaat', 'Vijf. Goed.']],
  kraam: [['truus', 'Het houdt.'], ['truus', 'Alles houdt, als jij eraan zit. Ik heb dit jaar elf spijkers verkocht.']],
  herberg: [['bol', 'Is dat Truus? Laat haar erin. Met haar valt te praten.'], ['sjaan', 'Het is Gloop.'], ['bol', 'O.']],
  sjaan: [['sjaan', 'Truus. Laat voor jou.', [['Hmpf.', 1, 'Bol is er al. Warme melk, zoals altijd?'], ['Ik kon niet slapen.', 0, 'Jij? Jij slaapt toch door een brand heen?'], ['Schenk maar in.', 1, 'Zie je mij stilstaan?']]]],
  bolWeer: ['bol', 'Je deed vreemd, laatst. Je liep ineens weg.', [['Hoofdpijn.', 1, 'Nou ja. Dat heb ik eigenlijk ook.'], ['Dat was ik niet.', 0, 'Wie dan?'], ['En nu zit ik hier.', 1, 'Dat is waar.']]],
  bolNacht: [['bol', 'Mooi, hè, de kraam. Hij staat weer.', [['Hij staat scheef.', 1, 'Dan zie ik dat eigenlijk nooit.'], ['Knap gedaan van Gloop.', 0, 'Dat heb ik je nog nooit horen zeggen. Knap.'], ['Hij staat.', 1, 'Nou ja. Dat zeg ik.']]],
    ['bol', 'Hoeveel krijg je nog van mij, voor die ovendeur?', [['Niets. Vergeet het.', 0, 'Vergeten? Jij?'], ['Je weet hoeveel.', 1, 'Vier. Ja. Morgen, eigenlijk.'], ['Drie munten.', 0, 'Het zijn er vier. Het staat op je lei.']]],
    ['bol', 'Hoe gaat het eigenlijk met de zaak?', [['Druk. Heel druk.', 0, 'Dat is nieuw. Nou ja. Fijn voor je.'], ['Elf spijkers.', 1, 'Dit hele jaar? Ik bak eigenlijk ook minder.'], ['Mag niet klagen.', 0, 'Dat houdt je anders nooit tegen.']]],
    ['bol', 'Zou jij hem wegsturen, na het feest?', [['Nee. Hij is aardig.', 0, 'Aardig. Uit jouw mond.'], ['Meteen.', 0, 'Zo zei je het niet, op het plein.'], ['Kan altijd nog.', 1, 'Dat zei je toen ook al.']]]],
  raar: [['bol', 'Weet je wat ik raar vond, die nacht?', [['Nee.', 1, ''], ['(Niets zeggen.)', 1, '']]], ['bol', 'Hij zei geen goedenavond.'], ['bol', 'Acht jaar. Hij zegt het tegen iedereen. Tegen de eenden.'], ['bol', '...'], ['bol', 'Mijn oom liep in zijn slaap. Die herkende ook niemand.']],
  // wie zich een paar keer verspreekt, krijgt minder te horen
  raarKort: [['bol', 'Je bent anders vanavond.'], ['bol', 'Hij zei geen goedenavond, die nacht. Dat vond ik eigenlijk raar.'], ['bol', 'Nou ja. Laat maar.']],
  ontdekt: [['bol', 'Je druipt op de vloer.'], ['bol', 'Truus druipt eigenlijk nooit.'], ['sjaan', 'Weet je waar de deur is?']],
  terug: [['gloop', 'Terug aan de haak. Een beetje vochtig.']],
  ochtend: [['bol', 'Voor je luisterend oor.'], ['truus', 'Vannacht sliep ik.'], ['sjaan', 'En wie heeft die vier glazen melk gehad? De rekening ligt er nog.'], ['truus', '...']],
  ochtendZorg: [['bol', 'Gaat het wel weer, Truus?'], ['truus', 'Hoezo.'], ['bol', 'Je was eigenlijk heel aardig, vannacht.'], ['truus', 'Vannacht sliep ik.'], ['sjaan', 'En wie heeft die vier glazen melk gehad?'], ['truus', '...']],
  ochtendLaat: [['bol', 'Goedemorgen, mevrouw.'], ['truus', 'Ik ben het.'], ['bol', 'Wie?'], ['truus', 'Truus. Mijn doek is weg.'], ['sjaan', 'Je had hem vannacht toch nog op?'], ['truus', '...']],
  ochtendMis: [['sjaan', 'Wie gaat die vloer dweilen?'], ['truus', 'Welke vloer.'], ['bol', 'Laat maar. Vanavond zit ik er weer.']],
  slot: [['gloop', 'Goedemorgen.']]
};
// het doel in een regel, en wat er in je boekje bij staat voor wie het kwijt is
D.DOEL = {
  rust: ['Even niets', 'Loop wat rond. Op het bankje kun je zitten.'], avond1: ['Het wordt donker', 'Je hol ligt onder de herberg. Slapen kan wanneer je wilt.'],
  lamp1: ['Zet de lantaarns terug', 'Eentje ligt op het pad. De andere ligt op de steiger, en daar zit iemand op.'], eend: ['Zet de lantaarns terug', 'De eend gaat niet uit zichzelf weg. Lokken kan, met brood. Verplaatsen kan ook.'], lamp2: ['Zet de lantaarns terug', 'De lege palen staan aan weerskanten van het plein.'], slijm: ['Ruim het slijm op', 'Vijf plassen op het plein.'],
  deken: ['Zoek je deken', 'Er loopt een spoor vanaf je deur.'], kaat: ['Ga langs bij Kaat', 'Links van het plein, bij het groene dak.'],
  kippen: ['Breng de kippen terug', 'Vijf stuks. Het hok staat onder het huis van Kaat.'], kip2: ['Breng de kippen terug', 'Deze rent zodra jij loopt. Sta eens stil.'], kip3: ['Breng de kippen terug', 'Er zit er een tussen de kolen. Je hoort haar eerder dan je haar ziet.'], kip4: ['Breng de kippen terug', 'Er zit er een op het dak van de bakker. Ze komt voor gezelschap, of als je iets omhoog gooit.'], kip5: ['Breng de kippen terug', 'Sjaan heeft er een op schoot. Zij doet niets voor niets. Een bloem helpt, of honing.'], hok: ['Breng de kippen terug', 'Het hok staat onder het huis van Kaat.'],
  plank: ['Herstel de blauwe kraam', 'Twee planken is genoeg. Overal in het dorp ligt hout.'], meng: ['Herstel de blauwe kraam', 'Losse planken zakken weer in. Je bent zelf iets dat plakt.'], kraam: ['Herstel de blauwe kraam', 'De kraam ligt rechts op het plein.'],
  herberg: ['Er brandt licht in de herberg', 'Onder het plein.'],
  nTruus: ['Naar het huis van Truus', 'Truus slaapt om tien uur. Haar hoofddoek hangt dan aan de haak. Prul loopt zijn ronde.'], nHoed: ['Leen de hoofddoek', 'Zolang ze snurkt, hoort ze niets.'], nHerberg: ['Naar de herberg', 'Met de hoofddoek op ben je Truus.'], nBol: ['Schuif aan bij Bol', 'Truus zegt weinig en vindt niets leuk. Ze onthoudt wel wat ze nog krijgt.'],
  nTerug: ['Breng de hoofddoek terug', 'Voor het licht wordt.'], nHang: ['Hang de hoofddoek terug', 'Zolang ze snurkt, hoort ze niets.'], nSlaap: ['Ga slapen', 'Je hol ligt onder de herberg.'], uit: ['Ga naar buiten', 'De deur zit onderaan.'], ochtend: ['', '']
};
// Het boekje: alleen wat iemand zei of wat je zag. Geen conclusies.
D.BOEK = { brief: '"Kom naar de grot. Alleen."  Een briefje', weet: '"Dan weet je het dus niet."  Prul', deken: 'Mijn deken lag buiten.', lei: '"Bol, ovendeur, 4."  De lei van Truus', spijkers: '"Ik heb dit jaar elf spijkers verkocht."  Truus', tien: 'Truus slaapt om tien uur.', vel: '"Gloop gezien, 23.10."  Een vel bij het raadhuis', avond: '"Hij zei geen goedenavond."  Bol' };
// los praten: per persoon steeds een andere zin
// Truus: zo min mogelijk woorden. Bol: "eigenlijk" en "nou ja". Kaat: telt en rekent. Mina: ruilt en let op. Prul: vergadertaal. Sjaan: vraagt terug.
D.PRAAT = {
  truus: ['Recht is recht. Krom is de rest.', 'Zoek je iets, zoek dan stil.', 'Je staat in mijn licht.', 'Ik heb werk. Nee. Dat is niet waar.'],
  bol: ['Vroeger kreeg je hier de kapotte broodjes. Dat was eigenlijk best gezellig.', 'Ik slaap prima. Nou ja. Waarom vraag je dat?', 'Niet over het deeg hangen, graag.', 'Je kunt eigenlijk beter met iemand anders praten.'],
  kaat: ['Eén akker, twee handen. Reken maar uit hoeveel tijd ik heb.', 'Elke kool hier is geteld.', 'Mina blijft voorlopig binnen het hek. Dat scheelt mij een zorg.', 'Op het pad blijven. Zaad kost geld.'],
  mina: ['Ik mag niet met je praten. Dit telt niet.', 'Als ze knikken, luisteren ze niet. Let maar op.', 'Bobbel heeft vandaag vier dingen begraven. Eén was van ons.'],
  prul: ['Mij is vandaag drie keer om advies gevraagd. Dat is een record.', 'Betreurenswaardig. Dat is het officiële woord.', 'De stemming is op het oogstfeest. Nette kleding wordt gewaardeerd.'],
  sjaan: ['Zie ik eruit alsof ik gratis verhalen heb?', 'Ze drinken meer sinds die nacht. Hoor je mij klagen?', 'Zie je die vloer? Net gedweild.'] };
D.LEEG = 'Half het plein staat leeg.';
D.SCHOOT = 'Ze zit net. Wat krijg ik ervoor?';
D.HERBERG = { bol: ['Nou ja. Dat was het eigenlijk.', 'Drink je melk op. Hij wordt koud.'], sjaan: ['Waarom is je kruk nat?', 'Nog een melk? Wie houdt je tegen?'] };
// wat iemand zegt als je iets voor zijn neus uitspuugt. Een + geeft vertrouwen, en dan is het ding weg.
D.TOON = {
  truus: { steen: 'Goede steen.', bloem: '+...Waar moet ik die laten. Geef maar.', plank: 'Krom gezaagd.', stok: 'Hout.', kip: 'Niet van mij.', eend: 'Zet terug.', honing: 'Nee.', jam: 'Van jou.', verf: 'Voor de kraam. Niet voor mij.', brood: 'Van Bol. Oud.', deken: 'Te kort.' },
  bol: { jam: 'Van jou.', honing: '+Dat is eigenlijk precies de goede.', bloem: 'Mooi. Nou ja. Niet bij het deeg.', kip: 'Niet in de bakkerij.', eend: 'Geen dieren. Eigenlijk ook jij niet.', steen: 'Zo begon ik ook.', stok: 'Daar kan ik eigenlijk niks mee.', brood: 'Die is eigenlijk van gisteren.', deken: 'Die ligt normaal in je hol.' },
  kaat: { bloem: 'Uit mijn tuin. Ik miste er al een.', kip: 'Niet hier. In het hok.', stok: '+Voor de bonen. Scheelt me er weer een.', honing: 'Die komt van mijn bijen.', jam: 'Van jou.', steen: 'Daar heb ik een akker vol van.', eend: 'Die telt niet mee.', brood: '+Voor de kippen. Scheelt voer.', deken: 'Die heb ik gezien, ja.' },
  mina: { steen: '+Hij is nog warm. Smerig. Mag ik hem houden?', stok: 'Die is voor Bobbel.', bloem: '+Voor mij? Dit telt ook niet.', kip: 'Ze kijkt als Prul.', eend: '+Doe dat nog eens.', jam: 'Van jou.', honing: '+Zeg niks tegen mijn moeder.', brood: 'De eend wil dat wel.', deken: 'Hij ruikt naar hond.' },
  prul: { jam: 'Van jou.', bloem: 'Is dit omkoping?', kip: 'Ik ben in gesprek.', steen: 'Is dat een dreigement?', stok: 'Dien het schriftelijk in.', eend: 'Ik heb een functie, Gloop.', honing: 'Namens het dorp: nee.', brood: 'Geschenken moet ik melden. Dit niet.', deken: 'Persoonlijke eigendommen horen binnen.' },
  sjaan: { honing: '+Voor mij? Goed. Je mag tot de drempel.', bloem: '+Op de bar dan. Dacht je dat dit iets verandert?', eend: 'Heeft die geld bij zich?', kip: 'Op het menu of als gast?', jam: 'Van jou.', steen: 'Voor mijn deur of voor mijn ruit?', stok: 'Moet dat het vuur in?', brood: 'Denk je dat ik geen brood heb?', deken: 'Blijf je slapen?' } };
D.WAT = { prul: 'Daar is een loket voor.', truus: 'En?', bol: 'Nee. Nou ja. Nee.', kaat: 'Neem maar weer mee.', mina: 'Wat wil je ervoor?', sjaan: 'Zie je hier een vuilnisbak?' };
// wat Gloop denkt als hij ergens naar kijkt
D.DENK = { los: ['Die plank lag er net ook al in.', 'Los houdt het een paar tellen.'], put: ['Er liggen munten in. Niemand heeft er nog een wens bij.', 'Diep. Beneden is het rustig.'], prikbord: ['"Oogstfeest, met stemming. Neem zelf een stoel mee."', '"Verloren: één wandelstok." Van Prul. Al sinds maart.'], affiche: ['Ze hebben mijn goede kant genomen.', 'Geen beloning. Daar kun je twee kanten mee op.', 'Iemand heeft hier echt zijn best op gedaan.'], hol: ['Mijn hol. Het is nog te licht om te slapen.', 'Droog, donker, laag plafond. Meer hoeft niet.'], holLaat: ['Ik ben nog niet moe.'], brug: ['Kapot. Aan de overkant is alleen bos.', 'Zonder brug komt hier niemand meer langs.'], hengel: ['Een hengel zonder haak. Iemand wilde vooral zitten.'], weg: ['Niemand doet open. Prul loopt zijn ronde.'], grot: ['Hier ben ik in slaap gevallen. Meer weet ik niet.'], dak: ['Ze kijkt terug.', 'Zij kan naar beneden. Ik niet omhoog.'], bezet: ['Bezet.'], vel: ['"Gloop gezien, 23.10." In keurige letters.'], lei: ['"Bol, ovendeur, 4." In krijt.'], dicht: { altijd: '"Voor altijd gesloten."', omstandig: '"Wegens omstandigheden gesloten."', maandag: '"Gesloten tot maandag." Het papier is verbleekt.' } };
D.KLONT = ['Dat zit vast. Al jaren.', 'Nee.', 'Het beweegt niet.'];
D.DEUR = ['Ga weg, Gloop.', 'Wij slapen.', 'Morgen.', 'Ik doe niet open.'];
D.DEURHOED = ['Truus? Morgen.', 'Het is laat, Truus.', 'Ga slapen.'];
// korte meldingen onderin
D.MELD = { vol: 'Je buik zit vol.', boek: 'Opgeschreven (B)', stuk: 'Kapot. Een plank die plakt, zou hier houden.', ontdekt: 'Buitengezet.', prul: 'Prul zet je bij de rand van het plein. Er hangt een vel papier bij het raadhuis.', prulWeer: 'Weer bij de rand van het plein.', truus: 'Ze werd wakker.', hoog: 'De doek hangt hoger dan de vorige keer.', laat: 'Het is licht. Truus is al op.' };
