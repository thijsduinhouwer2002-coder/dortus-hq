// Tekst van dag 3 tot en met nacht 2. VOORLOPIG: de gesprekken worden nog herschreven. De sleutels en de volgorde kloppen al wel.
Object.assign(D.GESPREK, {
  bol3: [['bol', 'Ik loop achter. Er moet eigenlijk nog beslag komen. Ei, honing.'], ['bol', 'Ik vraag het niet aan jou. Ik zeg het alleen hardop.']],
  beslag: [['bol', 'Waar heb je dat gemengd?'], ['gloop', 'Wil je dat weten?'], ['bol', 'Eigenlijk niet.'], ['bol', 'Het is goed. Nou ja. Het is beter dan dat van mij.']],
  goot: [['truus', 'Dat tikt al drie dagen.'], ['gloop', 'Zal ik?'], ['truus', 'Je hebt geen handen.'], ['truus', 'Links zit hij nog vast.']],
  gootklaar: [['truus', 'Hij zit recht.']],
  hoepel: [['truus', 'Oud ijzer.'], ['gloop', 'Het is nieuw.']], hoepelvraag: 'Geef hier.', hoepelgeef: 'Geven.', hoepelhou: 'Houden.', hoepelja: 'Ik hang hem op. Dan ligt hij niet in de weg.', hoepelnee: 'Dan niet.',
  bol4: [['bol', 'Zes manden uitgeleend. Nul terug.'], ['bol', 'Mensen vergeten veel. Een mand eigenlijk nooit.'], ['gloop', 'Ik haal ze wel.'], ['bol', 'Nou ja. Als je toch rondloopt.']],
  mand: {
    truus: [['gloop', 'Er staat een rondje om vandaag, op je lei.'], ['truus', 'Dinsdag.']],
    prul: [['prul', 'Vers brood, elke dag. Een burgemeester eet niets van gisteren.'], ['gloop', 'Deze kruimels zijn hard.'], ['prul', 'Dan zijn ze van een ander.']],
    kaat: [['kaat', 'Eén mand. Ik bak zelf, hoor. Boerenbrood, eigen oven.'], ['gloop', 'Hier zit een stempel van Bol op.'], ['kaat', 'Goed gezien.']],
    sjaan: [['gloop', 'Je hebt natte handen.'], ['sjaan', 'Grote pan. Soep. Wat dacht jij dan?']],
    teun: [['teun', 'Wakker. De mand. Ja.'], ['teun', 'Het pad ligt dicht. Dus ik sta hier. Ik sta alleen even...']],
    mina: [['mina', 'De krenten waren voor oma.'], ['gloop', 'Lust ze die?'], ['mina', 'Ze betaalt ze. Dat is ook iets.']] },
  manden: [['bol', 'Zes. Dat is eigenlijk nog nooit gebeurd.'], ['gloop', 'Wat staat er op dat luik van je?'], ['bol', 'Vier uur. Geen namen.'], ['bol', 'Brood. Voor mensen die niet gezien willen worden. Al twintig jaar.'], ['bol', 'Ik zie alleen handen. Dat is de afspraak.'], ['gloop', 'Je staat te slapen.'], ['bol', 'Dat gaat best. Nou ja.']],
  wekker: [['bol', 'Vier uur.']], achterom: [['bol', 'Achterom graag.']],
  dag5: [['bol', 'Eigenlijk heb ik geslapen.'], ['bol', 'Het geld ligt er. Alles klopt. Ik was er niet bij.'], ['truus', 'Dan was het goed geregeld.']],
  fout: { truus: 'Volgend jaar de goede.', prul: 'Iemand gunt mij iets. Dat onderzoek ik.', kaat: 'Boerenrecept. Eigen oven.', sjaan: 'Heb jij dit weleens in soep gedaan?', teun: 'Dit houdt niemand wakker. Ik was wakker, hoor.', mina: 'Niet besteld. Wel op.' },
  kaars: [['truus', 'Bol is nooit attent.']],
  kringen: [['gloop', 'Er staan kringen op je plank.'], ['bol', 'Potten.'], ['gloop', 'Waarmee?'], ['bol', 'Dicht. Nou ja. Met een deksel.']]
});
Object.assign(D.DOEL, {
  bol3: ['Ga langs bij Bol', 'Hij staat voor de bakkerij, en hij loopt achter.'], ei: ['Beslag voor Bol', 'Ei en honing, samen. Bij het hok van Kaat ligt er weleens een buiten.'], honing: ['Beslag voor Bol', 'Ei en honing, samen. De bijen staan achter het huis van Kaat.'], beslagmeng: ['Beslag voor Bol', 'Ei en honing, samen. Mengen gaat met R.'], beslag: ['Beslag voor Bol', 'Bol staat voor de bakkerij.'],
  gootvraag: ['Er tikt iets bij de smederij', 'Truus staat ervoor.'], ton: ['Zet de goot vast', 'De regenton staat precies in de weg.'], gootplank: ['Zet de goot vast', 'Een plank die plakt. Hout ligt overal, plakken doe je zelf.'], goot: ['Zet de goot vast', 'Hij hangt rechts los.'], gootkrom: ['Zet de goot vast', 'Dit is de verkeerde kant.'],
  bol4: ['Ga langs bij Bol', 'Hij staat voor de bakkerij te tellen.'], manden: ['Haal de manden op', 'Truus, Prul, Kaat, Sjaan, Mina en Teun. Teun staat bij de kapotte brug.'], mandterug: ['Breng de manden naar Bol', 'Drie manden tegelijk, meer past er niet in.'],
  n2In: ['Bol wordt om vier uur niet wakker', 'De bakkerij. Onder de deur is een kier.'], n2Wekker: ['De wekker staat op vier uur', 'Een wekker die je niet hoort, gaat niet af.'], n2Muts: ['Leen de muts en de wanten', 'Ze hangen aan de haak naast het luik.'], n2Luik: ['Doe het luik open', 'Ze zien alleen handen.'], n2Terug: ['Hang de muts en de wanten terug', 'En zet hem terug.'], n2Klok: ['Zet de wekker terug', 'Vlak nadat hij is gegaan, is hij even stil.']
});
Object.assign(D.BOEK, { hoepel: '"Oud ijzer."  Truus   "Het is nieuw."  Ik', luik: '"Vier uur. Geen namen."  Het luik van Bol', gisteren: '"Een burgemeester eet niets van gisteren."  Prul', potten: '"Veertig potten. Vier keer gelopen. Telde niets na."  Het boek van Bol' });
Object.assign(D.MELD, { gemist: 'Hij is weg.', bobbel: 'Bobbel heeft er wel een. Hij geeft hem niet af.', halfvier: 'Half vier. Opnieuw.', zak: 'Truus gooit een zak over het ijzer.' });
Object.assign(D.DENK, { geenhanden: ['Met een muts alleen kom ik er niet. Ze kijken naar handen.'], ton: ['De ton staat in de weg.'], krom: ['Krom.'], wekker: ['Niet hier. Dan hoort Bol hem.'], luik: ['"Vier uur. Geen namen."'] });
D.LOS = { ei: 'Eigenlijk heb ik daar twee dingen van nodig. Nou ja. Samen.', behang: 'Dat is behang, Gloop.', geteld: 'Dat is er één. Ik schrijf hem op.', harder: 'Nu tikt hij harder.', tik: 'tik', tril: 'trrr', beet: '!', snurk: 'Zzz', teun: 'Ik slaap niet.' };
{ const erbijToon = { truus: { hoepel: 'Oud ijzer.', ton: '...', mand: 'Van Bol.', vis: 'Rauw?', laars: 'Een linker.', ei: 'Niet laten vallen.', beslag: 'Voor Bol.', behang: 'Nee.' }, bol: { hoepel: 'Dat is eigenlijk meer iets voor Truus.', vis: 'Niet naast het deeg.', laars: 'Nou ja. Waar is de andere?', ton: 'Water heb ik eigenlijk genoeg.' },
  kaat: { hoepel: 'Niet van mijn ploeg. Te licht.', vis: '+Dat is soep voor twee dagen. Dank je.', laars: 'Eén. Daar loop je een rondje mee.', ei: 'Dat is er één. Terugleggen.', mand: 'Die is van Bol.', ton: 'Daar kan ik de kolen mee doen.' }, mina: { hoepel: '+Mooi rond. Die ruil ik voor een geheim. Later.', vis: 'Hij kijkt net als jij.', laars: 'Bobbel had de andere.', ei: 'Uitbroeden of opeten?' },
  prul: { hoepel: 'Daar weten wij niets van. Schrijf dat op.', laars: '+Die waren wij kwijt.', vis: 'Wij eten geen vis op werkdagen.', ton: 'Wateroverlast. Dat wordt een notitie.' }, sjaan: { hoepel: 'Zie jij hier een vat zonder hoepel?', vis: '+Vers? Goed. Tot de drempel, niet verder.', laars: 'Trekt daar iemand soep van?', ei: 'En waar is het spek?' }, teun: { stok: 'Leuk. Om op te...', brood: '+Van mijn meel. Dat ruik ik nog.', bloem: '+Voor op de kar. Dank...', steen: 'Zwaar. Even neerleggen.' } };
for (const m in erbijToon) D.TOON[m] = Object.assign(D.TOON[m] || {}, erbijToon[m]); }
D.WAT.teun = 'Leg maar neer. Daar ergens...'; D.PRAAT.teun = ['Ik sta alleen even...', 'Zonder brug geen meel. Zonder meel... wat zei ik.', 'Wie slaapt er nou staand.'];
