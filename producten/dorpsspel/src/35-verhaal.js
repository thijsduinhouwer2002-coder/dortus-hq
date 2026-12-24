// Alle tekst: wie wat zegt, afhankelijk van de hoed die jij draagt.
// keuze: [wat jij zegt, goed voor jou (telt aan het eind), gevoel over degene die ze denken te zien, antwoord]
D.HOED = { bakker: 'de bakkersmuts', hoog: 'de hoge hoed', doek: 'de hoofddoek van Truus', stro: 'de strohoed', strik: 'de strik van Mina', eigen: 'je eigen hoedje' };
D.ROL = { bakker: 'de bakker', hoog: 'de burgemeester', doek: 'de smid', stro: 'de boerin', strik: 'Mina', eigen: 'Gloop', geen: 'het monster' };
D.FEIT = {
  kaat: { vraag: 'Kaat koopt elke ochtend brood. Wat vertelt ze de bakker?', weet: 'In de rampnacht brandde er licht in het raadhuis. Iemand was wakker.' },
  bol: { vraag: 'Bol is bang voor de burgemeester. Waarom?', weet: 'Bol bakte die nacht een reuzentaart vol honing. In opdracht van de burgemeester.' },
  truus: { vraag: 'Truus heeft spijt van iets, en het gaat over de boerin.', weet: 'Truus moest van de burgemeester het hek bij het bos openzetten.' },
  mina: { vraag: 'Mina is niet bang voor monsters. Praat eens met haar zonder hoed.', weet: 'Jij had zelf een hoedje, met een propeller. De burgemeester nam het mee.' },
  prul: { vraag: 'De burgemeester heeft de smid nodig. Waarvoor?', weet: 'Je hoedje ligt in het raadhuis, in een kist met een slot van Truus.' }
};
D.PRAAT = {
  bol: { hoed: 'bakker', ik: 'Mijn muts! Geef terug, dat is MIJN muts!',
    hoog: { z: 'Burgemeester! Ik heb niks gezegd over de honingtaart, echt niet. Die reuzentaart die u die nacht op het plein wilde hebben.', feit: 'bol', eerst: 'Burgemeester! Niet hier, niet overdag. Kom na vijven terug, dan praten we over... u weet wel.', tip: 'Bol wil pas na 17:00 praten met de burgemeester.', k: [['Goed zo, Bol. Je bent een brave bakker.', 1, 1, 'O gelukkig. Ik slaap al dagen niet.'], ['Zwijg, of je oven gaat dicht!', -1, -2, 'J-ja burgemeester. Sorry burgemeester.'], ['Waarom wilde ik die taart ook alweer?', 0, 0, 'Dat zei u niet. U zei alleen: monsters zijn dol op honing.']] },
    doek: { z: 'Truus! Mijn oven piept weer. Kun jij er eens tegenaan slaan?', k: [['Natuurlijk, ik kom straks.', 1, 1, 'Je bent een schat. Een sterke schat.'], ['Sla er zelf tegenaan.', -1, -1, 'Heb ik gedaan. Nu piep ik ook.']] },
    stro: { z: 'Kaat! Je bent vandaag wel erg... roze. Heb je weer bieten gegeten?', k: [['Alleen maar bieten.', 0, 1, 'Hier wonen vrouwen met karakter.'], ['Jouw brood smaakt naar schoenen.', -1, -2, 'Kaat! Na twintig jaar! Dat vergeet ik niet.'], ['Zal ik je helpen met opruimen?', 1, 1, 'Dat zou fijn zijn. Dat monster heeft alles gesloopt.']] },
    strik: { z: 'Mina, niet aan de broodjes zitten. Nou vooruit, een kruimel dan.', k: [['Dank je, Bol!', 1, 1, 'Altijd als niemand kijkt, hoor.'], ['Ik wil er tien.', 0, -1, 'Tien! Waar laat zo\'n klein ding dat?']] },
    geen: { z: 'Je... je eet me niet op? Dat is een goed begin.', k: [['Ik vind brood lekkerder.', 2, 0, 'Dan... dan praten we dezelfde taal.'], ['Boe!', -2, 0, 'AAAH! Ik wist het!']] } },
  prul: { hoed: 'hoog', ik: 'Dat is MIJN hoed! Ik ben hier de burgemeester!',
    bakker: { z: 'Bol. Denk eraan: er is nooit een taart geweest. Nooit.', k: [['Welke taart?', 0, 1, 'Precies. Uitstekend. Welke taart.'], ['Ik ga het iedereen vertellen.', 0, -2, 'Dan vertel ik iedereen wat er in je worstenbroodjes zit.']] },
    doek: { z: 'Truus. Dat slot op de kist in het raadhuis klemt. Niemand mag zien dat daar een hoedje met een propeller in ligt.', feit: 'prul', eerst: 'Truus. Vandaag even niet. Dat slot houdt het nog wel een nacht. Kom morgen terug.', tip: 'De burgemeester wil de smid pas vanaf dag 2 spreken, over een slot.', k: [['Ik kijk er meteen naar.', 0, 1, 'De deur is open voor je. Voor niemand anders.'], ['Wat moet jij met zo\'n hoedje?', 0, -1, 'Een monster zonder hoedje wordt boos. Een boos monster is... handig. Meer zeg ik niet.']] },
    stro: { z: 'Kaat. Je kool staat scheef. Dat is geen gezicht voor een net dorp.', k: [['Ik zet hem recht.', 1, 1, 'Orde. Heerlijk.'], ['Jij staat zelf scheef.', -1, -1, 'Dat is mijn houding!']] },
    strik: { z: 'Kinderen horen niet bij het raadhuis. Wegwezen, Mina.', k: [['Wat ligt er in die kist?', 0, -1, 'Kist? Welke kist? Er is geen kist! Vraag het Truus maar niet!'], ['Mooie hoed, meneer.', 1, 1, 'O. Nou. Dat vind ik zelf ook.']] },
    geen: { z: 'J-jij! Jij hoort in het bos! Zo hadden we het niet bedacht!', k: [['Hoe had je het dan bedacht?', 0, 0, 'Niks! Ik zei niks!'], ['Ik wil mijn hoedje.', 0, 0, 'Hoedje? Wie heeft je dat verteld?']] } },
  truus: { hoed: 'doek', ik: 'He! Dat is mijn hoofddoek. Kom hier, slijmbal!',
    bakker: { z: 'Bol, je bent dikker dan gisteren. En rozer.', k: [['Dat is het glazuur.', 0, 1, 'Ha! Eindelijk een bakker met humor.'], ['Pas op je woorden.', -1, -1, 'Of wat? Sla je me met een stokbrood?']] },
    hoog: { z: 'Ik heb gedaan wat u vroeg. Maar ik doe het nooit meer. Ga maar iemand anders zoeken.', k: [['Het spijt me, Truus.', 1, 2, 'Wat? U zegt sorry? Bent u ziek?'], ['Je doet wat ik zeg.', -1, -2, 'Nee. Dat doe ik niet meer.']] },
    stro: { z: 'Kaat, ik moet je iets zeggen. Het hek bij het bos, die nacht. Dat zette ik open. Het moest van de burgemeester. Sorry meid.', feit: 'truus', eerst: 'Kaat. Ik wil je iets vertellen, maar ik durf je niet aan te kijken zolang die rommel er nog ligt. Eerst moeten er twee dingen heel zijn.', tip: 'Truus praat pas met de boerin als er twee kapotte dingen gerepareerd zijn.', k: [['Het is goed, Truus.', 2, 2, 'Pfoe. Dat was zwaarder dan mijn aambeeld.'], ['Dat vergeef ik je nooit!', -1, -3, 'Dat begrijp ik. Ik ook niet.']] },
    strik: { z: 'Mina! Niet aan de hete dingen komen. Wat zijn hete dingen?', k: [['Alles hier.', 1, 1, 'Goed zo. Later word jij smid.'], ['Jij!', 0, 1, 'Ha! Brutaal. Mag ik wel.']] },
    geen: { z: 'Rustig. Ik heb een hamer, jij hebt tanden. Laten we allebei niks doen.', k: [['Zal ik helpen met herstellen?', 2, 0, 'Jij? Hm. Je hebt wel stevige... armen? Goed dan.'], ['Ik was hier eerst.', 0, 0, 'Dat is waar. Dat bos was er eerder dan wij.']] } },
  kaat: { hoed: 'stro', ik: 'Dief! Mijn strohoed! Daar komt geen kool goed van!',
    bakker: { z: 'Heerlijk, Bol. Zeg, niet doorvertellen: in die rampnacht brandde er licht in het raadhuis. Wie is er dan nog wakker?', feit: 'kaat', eerst: 'Bol! Waar blijft mijn brood? Met een lege maag vertel ik helemaal niks.', tip: 'Kaat vertelt de bakker pas iets als ze brood krijgt.', k: [['Dat blijft tussen ons.', 1, 1, 'Daarom kom ik zo graag bij jou.'], ['Jij roddelt te veel, Kaat.', -1, -2, 'Nou zeg! Dan bak ik mijn eigen brood wel.']] },
    hoog: { z: 'U wilt vast weer meer belasting. Op kool, zeker?', k: [['Nee, kool is voortaan gratis.', 1, 2, 'Gratis! Wacht, dan verdien ik niks.'], ['Dubbele belasting!', -1, -3, 'Schurk! Wacht maar tot de verkiezingen.']] },
    doek: { z: 'Truus, je kijkt me nooit aan de laatste tijd. Heb ik iets gedaan?', k: [['Nee, jij niet. Ik.', 1, 1, 'Dan praten we er later over. Met taart.'], ['Laat me met rust.', -1, -2, 'Goed. Dan niet.']] },
    strik: { z: 'Mina, lust je een wortel? Daar ga je van in het donker zien.', k: [['Lekker!', 1, 1, 'Zie je wel. Kinderen lusten best groente.'], ['Bah.', 0, -1, 'Ook goed. Meer voor mij.']] },
    geen: { z: 'Jij hebt op mijn kool gezeten. Allemaal plat.', k: [['Sorry van je kool.', 2, 0, 'Hm. Een monster met manieren.'], ['Ze waren zacht.', 0, 0, 'Dat... dat is eigenlijk een compliment.']] } },
  mina: { hoed: 'strik', ik: 'Dat is mijn strik! Hihi, hij staat je wel goed. Maar geef terug!',
    bakker: { z: 'Bol, waarom heb jij ineens zulke grote ogen?', k: [['Om jou beter te zien.', 0, 0, 'Jij bent Bol helemaal niet! Ik zeg niks. Hihi.'], ['Van het vroege opstaan.', 0, 1, 'Dan ga ik nooit werken.']] },
    hoog: { z: 'Meneer, u hebt mijn vlieger afgepakt. Dat was niet aardig.', k: [['Je krijgt hem terug.', 1, 2, 'Echt? U bent vandaag veel liever!'], ['Vliegers zijn verboden.', -1, -2, 'U bent zelf verboden!']] },
    doek: { z: 'Truus, mag ik op het aambeeld slaan? Een keer?', k: [['Een keer dan.', 1, 1, 'BOING! Alles trilt!'], ['Te gevaarlijk.', 0, 0, 'Dat zeg je altijd.']] },
    stro: { z: 'Kaat, er zit iets groots in de vijver. Met een strik om kun je er het beste vissen.', k: [['Ik geloof je.', 1, 1, 'Eindelijk iemand!'], ['Dat is een schoen.', 0, -1, 'Een GROTE schoen dan.']] },
    geen: { z: 'Een echte vis! Goed, luister. Jij had eerst zelf een hoedje, met zo\'n draaiding. De burgemeester nam het mee toen jij sliep. Toen werd je boos.', feit: 'mina', eerst: 'Hoi monster. Ik weet iets over jou. Maar eerst wil ik zien wat er in de vijver zwemt. Bewijs graag.', tip: 'Mina wil een vis zien. Met haar strik op kun je vissen op de steiger. Praat daarna zonder hoed.', k: [['Dank je. Je bent niet bang?', 2, 0, 'Nee hoor. Jij bent gewoon een soort pudding.'], ['Vertel het aan niemand.', 1, 0, 'Beloofd. Pudding-erewoord.']] } }
};
D.PRAAT.bol.hart = 'Voor jou bewaar ik het lekkerste broodje.'; D.PRAAT.bol.boos = 'Ik heb even geen zin in jou.';
D.PRAAT.prul.hart = 'U bent een voorbeeld voor dit dorp.'; D.PRAAT.prul.boos = 'Ik houd u in de gaten.';
D.PRAAT.truus.hart = 'Jij bent goed volk. Zeg het niet verder.'; D.PRAAT.truus.boos = 'Loop door. Ik heb een hamer vast.';
D.PRAAT.kaat.hart = 'Kom gerust langs, er staat soep.'; D.PRAAT.kaat.boos = 'Hmpf. Ik ben niet vergeten wat je zei.';
D.PRAAT.mina.hart = 'Zullen we iets stouts doen?'; D.PRAAT.mina.boos = 'Ik praat niet met jou. Dit telt niet.';
// wat iemand zegt met de hoed van een ander op
D.VERWARD = { bakker: 'Ik schijn nu te bakken. Ruikt het hier naar brand?', hoog: 'Ik ben de burgemeester. Iedereen moet doen wat ik zeg. Eh, wat zeg ik?', doek: 'Ik ben de smid. Geloof ik. Mijn armen doen zeer.', stro: 'Ik ben de boerin. Hoe gaat een kool eigenlijk aan?', strik: 'Ik ben Mina! Ik mag laat opblijven!', eigen: 'Ik draai. Waarom draait mijn hoofd?' };
D.KAAL = 'Ken ik jou? Ken ik mij? Zonder hoed herkent niemand me.';
D.WET = [
  ['Monsters zijn welkom', 'Tot morgen rent niemand meer weg als je geen hoed op hebt.', 'welkom'],
  ['Iedereen ruilt van hoed', 'Alle hoeden in het dorp wisselen van hoofd.', 'ruil'],
  ['Gratis brood op het plein', 'Iedereen loopt naar het plein. Handig als je achter iemand wilt komen.', 'plein']];
D.VIS = ['Een schoen. Een grote schoen.', 'Een vis! Hij kijkt teleurgesteld.', 'Een brief, helemaal nat: "Bestel honing. Veel honing. P."'];
D.OPENING = [
  'Vannacht heeft een monster het dorp gesloopt.',
  'Kraam plat. Lantaarns om. Overal roze slijm.',
  'Dat monster ben jij. Alleen weet je er niks meer van.',
  'Een ding klopt niet. Je hoofd voelt zo leeg. Alsof er iets weg is.',
  'In dit dorp kijkt niemand naar je gezicht. Ze kijken alleen naar je hoed.'];
// losse praatjes per dag, als er niks bijzonders is
D.DAG = {
  bol: ['Alles kapot, behalve mijn oven. Oven is familie.', 'Marktdag! Iedereen op het plein, en ik heb te weinig brood.', 'Regen is slecht voor de korst.'],
  prul: ['Er komt een vergadering. Er komt altijd een vergadering.', 'Marktdag. Ik heb mezelf een prijs gegeven.', 'Vanavond stemmen we over dat monster. Ik weet de uitslag al.'],
  truus: ['Kraam, bankje, twee lantaarns. En ik heb maar twee handen.', 'Op marktdag wil iedereen ineens een nieuwe pan.', 'Regen op heet ijzer. Mooiste geluid dat er is.'],
  kaat: ['Mijn kool ligt plat, maar kool geeft niet op.', 'Ik zei toch dat het druk zou worden.', 'Zie je wel, regen. Mijn knie heeft altijd gelijk.'],
  mina: ['Ik was niet bang die nacht. Nou ja, een beetje.', 'Op marktdag let niemand op kinderen. Handig.', 'In de regen kun je beter sluipen. Dan ziet iedereen minder.'] };
