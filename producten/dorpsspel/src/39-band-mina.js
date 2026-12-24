// Mina. Dochter van Kaat, een jaar of negen. Ruilt alles, let op alles, en houdt niet op als je dat vraagt.
D.PRAATERBIJ.mina = ['Ik kan de hele rand van de put rond. Niet tegen mama zeggen.', 'Jij hebt geen knieën. Dan kun je ze ook niet openhalen.', 'Waarom? Waarom niet? Waarom zeg je niks? Ik kan dit heel lang.', 'Raad eens wat ik in mijn zak heb. Nee. Nee. Ook niet.'];
D.PRAATERBIJWARM.mina = ['Truus zegt dat ik niet zeur. Dat zeg ik nu elke dag tegen mama.', 'Ik heb zes knikkers. Tegen Bol zeg ik twintig.', 'Oma voelt of mijn handen nat zijn. Dus ik maak ze alleen nat.', 'Bobbel eet mijn korstjes. Mama denkt dat ik ze lekker vind.'];
D.PRAATNA.mina = {
  // Klopt bij elk getal dat de speler noemde.
  n3: ['Dat cijfer op het raadhuis? Ik heb niet eens krijt. Nu niet meer.', 'Van Bol krijg ik gratis krenten. Je moet gewoon heel lang kijken.'],
  n5: ['Bol zegt dat mama heeft gekaart. Mama zegt van niet. Lekker dan.', 'Met Kraaien win ik altijd van Bol. Hij wil steeds nog één potje.'],
  n7: ['Joop kan ketsen met steentjes. Ik won, en toen was het de wind.', 'Ik mag op de pont als mama meegaat. Mama gaat nooit mee.'],
  n9: ['We hebben weer binnen les. Buiten kon je tenminste weglopen.', 'Ik was ook duizelig, zei ik. Moest ik toch naar school.'] };
Object.assign(D.TOON.mina, { plank: 'Voor een hut! Dan heb je er nog wel twintig nodig.', verf: 'Mag ik Bobbel verven? Eén poot maar.', mand: 'Daar zaten krenten in. Nu niet meer.', ton: 'Als ik erin ga zitten, rol jij dan?', beslag: 'Mag ik er een vinger in? Twee vingers?' });
D.BAND.mina = {
  2: { vanaf: 5, waar: 'op het hek bij het karrenpad', g: [
    ['mina', 'Wil je een knikker? Er is wel een stuk af.'],
    ['gloop', 'Wat wil je ervoor?'],
    ['mina', 'Wat zit er in je buik?', [
      ['Een steen.', 1, 'Stenen heb ik zelf ook. Wat nog meer?'],
      ['Mijn ontbijt.', 1, 'Bah. Laat zien. Nee, niet laten zien.'],
      ['Dat weet ik niet precies.', 1, 'Weet je dat niet? Ik zou elke dag kijken.']]],
    ['mina', 'Laat ook maar. Jij krijgt hem, en dan moet jij later iets voor mij doen.'],
    ['gloop', 'Wat dan?'],
    ['mina', 'Dat zeg ik nog niet.'],
    ['gloop', 'Dat vind ik een beetje eng.'],
    ['mina', 'Ja, hè?']] },
  // Dit is het moment uit schema-geheim.md, "Dag na nacht 5": ze zegt alleen dat het stampte. Speel het dus niet ook nog los.
  // Wat ze verder zag (het liep als een gewoon mens) blijft weg, ook in latere gesprekken. Na dit gesprek begint ze er nooit meer over.
  3: { vanaf: 10, waar: 'op de rand van de put, met haar rug naar Gloop', g: [
    ['mina', 'Loop eens achter me langs. Ik doe mijn ogen dicht.'],
    ['gloop', 'Ik ben al geweest.'],
    ['mina', 'Zie je? Ik hoorde niks. Die nacht stampte het. Jij maakt nauwelijks geluid.'],
    ['gloop', 'Heb je dat tegen iemand gezegd?'],
    ['mina', 'Tegen mama. Die zei dat ik het gedroomd had. Prul ging het opschrijven, maar hij had geen potlood.', [
      ['Ik geloof je.', 1, 'Ja, jij. Daar heb ik niks aan.'],
      ['Kun je het nadoen?', 1, 'Nee, want dan val ik in de put. En dan krijg jij de schuld.'],
      ['Had je het gedroomd?', 1, 'Nou doe jij het ook al. Ik was gewoon wakker.']]],
    ['mina', 'Ik ga het niet nog een keer zeggen, hoor.'],
    ['gloop', 'Goed. Moet ik nog iets doen?'],
    ['mina', 'Nog een keer lopen. Maar nu met een tak op je hoofd.']] },
  // Voor het eerst vraagt ze iets zonder te ruilen. De kip broedt in de oven van Kaat, zie dag 4. Oma ziet bijna niets en voelt aan de strik.
  4: { vanaf: 11, waar: 'voor het huis van Kaat, onder haar raam', g: [
    ['mina', 'Het ei in de oven beweegt! En ik moet op bed, want ik was brutaal.'],
    ['gloop', 'Was je dat ook?'],
    ['mina', 'Ja. Maar luister nou. Kun jij even in mijn bed liggen, met mijn strik op?'],
    ['gloop', 'Wat krijg ik ervoor?'],
    ['mina', 'Niks. Ik vraag het gewoon.', [
      ['Goed.', 1, 'Echt? Hou je hoofd stil dan. Je hebt helemaal geen haar, weet je dat?'],
      ['Wie komt er kijken?', 1, 'Oma. Die kijkt niet, die voelt. Dus de strik moet goed zitten.'],
      ['Wat moet ik daar doen?', 1, 'Zuchten. Heel hard, zodat ze het beneden horen.']]],
    ['gloop', 'En als je moeder komt?'],
    ['mina', 'Dan zeg je dat het je spijt. Dat gelooft ze toch niet, maar dan gaat ze wel weg.'],
    ['mina', 'Ik ben zo terug. Als het een lelijk kuiken is, noem ik het naar jou.']] },
  // Ze vergeet te antwoorden op "Wat wil je ervoor?". Niemand zegt daar iets van, ook Gloop niet.
  5: { vanaf: 14, waar: 'op het pad bij de molen, Bobbel is in de buurt', g: [
    ['mina', 'Kijk. Hij is eruit.'],
    ['gloop', 'Dat is een tand. Deed het pijn?'],
    ['mina', 'Nee. Nou, wel. Teun zou de deur dichtdoen, met een touwtje eraan. Toen viel hij in slaap.'],
    ['mina', 'Jij mag hem hebben. Bij mij raakt alles kwijt.', [
      ['Wil je moeder hem niet?', 1, 'Die heeft er al zeven. In een potje. Ze telt ze ook nog.'],
      ['Zal ik hem inslikken?', 1, 'Ja, maar niet opeten. Weet je het verschil?'],
      ['Heb je hem niet nodig?', 1, 'Er komt een nieuwe. Voel maar. Nee, niet voelen, je bent nat.']]],
    ['gloop', 'Dank je wel. Wat wil je ervoor?'],
    ['mina', 'Wacht. Bobbel heeft mijn schoen.'],
    ['mina', 'Bobbel! Los!']] } };
D.ONDERLING.mina = [
  { met: 'kaat', vanaf: 5, g: [['mina', 'Mag ik iets zeggen zonder dat je boos wordt?'], ['kaat', 'Wat heb je gedaan?'], ['mina', 'Zie je? Nu al.'], ['kaat', 'Mina. Wat heb je gedaan?']] },
  { met: 'prul', vanaf: 5, g: [['mina', 'Waarom zeg je wij? Je bent toch alleen?'], ['prul', 'Dat hoort bij het ambt.'], ['mina', 'Krijgen jullie dan ook twee koekjes?'], ['prul', 'Ik heb er nog nooit een gekregen.']] },
  // Oefent stiekem voor nacht 5: Bol zegt "echt" als hij bluft. Niet uitleggen.
  { met: 'bol', vanaf: 9, g: [['bol', 'Een vier. Echt een vier.'], ['mina', 'Niet waar. Omdraaien.'], ['bol', 'Hoe wist je dat nou?'], ['mina', 'Zeg ik niet. Dat kost een knikker.']] }
];
