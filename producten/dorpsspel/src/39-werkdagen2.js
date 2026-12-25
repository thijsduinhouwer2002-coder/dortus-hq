// De nieuwe schrijfstijl en de vrije proefdag (25 december): Thijs beoordeelt hem door te spelen. Komt na 39-werkdagen.js en vervangt alleen wat hieronder staat.
// Bron: de map gesprekken/stijlproef (plein.js, los.js, vrij.js).
// Vorm is gelijk aan 39: [wie, zin, keuzes], keuze = [antwoord, geloofwaardig, reactie of rij zinnen, 'wie.wat'].
// Tussen commentaar staat wat er in beeld gebeurt. Truus werkt de hele scène door aan de blauwe kraam, en zegt pas iets in de kring.

// Tekst in de film. Elke zin volgt uit de vorige. Mag elke zin iets langer blijven staan, dan graag: hooguit 15 tekens per seconde.
D.INTRO_NIEUW = {
  thuis: 'Acht jaar geleden kwam Gloop, een monster, in het dorp wonen.',
  leuk: 'Eerst ging elke deur op slot. Na een jaar niet meer.',
  taart: 'Op het dorpsfeest kreeg hij het eerste stuk taart.',
  cider: 'En drie glazen cider. Dat was er minstens één te veel.',
  licht: 'Op weg naar huis zag hij licht branden bij de grot.',
  verdwaald: 'Hij ging kijken of daar iemand verdwaald was.',
  wacht: 'Er stond alleen een kaars. Hij ging even zitten, en viel in slaap.'
};

Object.assign(D.RUZIE, {
  // Ze vegen. Ze zien je nog niet. Bij de laatste zin draait iedereen zich om en houdt op met vegen
  iemand: [['prul', 'Iemand moet Gloop vertellen wat hij heeft gedaan.'], ['prul', 'Wij vinden dat Bol dat moet doen.'], ['sjaan', 'Wie is wij? Je staat hier alleen, burgemeester.'], ['bol', 'Ik bak brood. Voor slecht nieuws hebben we een burgemeester.'], ['kaat', 'Laat maar, ik doe het wel. Zoals altijd.'], ['mina', 'Mama, hij staat achter je.']],
  // terwijl jij bij Mina staat. Kaat roept van de overkant
  lampion: [['kaat', 'Mina! Ik zei toch dat je niet met hem mocht praten?'], ['mina', 'Ik praat niet met hem! Ik praat met mijn lampion!']],
  // als er drie van de vijf klaar zijn, terwijl je loopt
  halverwege: [['bol', 'Gloop heeft mijn tafel weer overeind gezet.'], ['kaat', 'Was hij maar een eikel. Dat zou een stuk makkelijker zijn.']],
  // Truus loopt weg. Jij bent vrij om te gaan waar je wilt
  nietbesproken: [['prul', 'Dit hadden wij niet afgesproken met Truus.'], ['sjaan', 'Zeg het haar dan, burgemeester.'], ['prul', 'Wij zijn niet gek.']]
});

Object.assign(D.GESPREK.w1, {
  plein: [
    ['gloop', 'Goedemorgen allemaal! Wat is hier gebeurd?'], // niemand groet terug. Bol kijkt naar zijn schoenen. Kaat trekt Mina achter zich
    ['kaat', 'Dat weet je zelf het beste. Je hebt vannacht het hele plein gesloopt.'],
    ['gloop', 'Ik? Ik lag te slapen, bij de grot.'],
    ['bol', 'Iets groots en rozes, midden op het plein. We hebben het allemaal gezien. Wie is dat anders?'],
    ['gloop', 'Dan snap ik er niks van. Zal ik helpen opruimen?'], // ze kijken elkaar aan
    ['prul', 'Graag. Daarna moeten wij het over jou hebben.']], // daarna ben je vrij om langs te gaan. Geen teller in beeld

  rond: {
    // Bij de omgevallen taarttafel. Bol doet een stap naar achteren als je eraan komt
    bol: [
      ['bol', 'Blijf daar maar even staan. Na vannacht heb ik je liever niet te dichtbij.'],
      ['gloop', 'Is dat de taart van gisteravond?'],
      ['bol', 'Ja. Ik ben er twee dagen mee bezig geweest, en toen ging Kaat erin staan.'],
      ['bol', 'Waarom ging je eigenlijk weg van het feest? Het begon net leuk te worden.', [
        ['Ik zag licht bij de grot.', 1, 'Ik was gewoon blijven zitten. Maar jij gaat dan kijken, hè?', 'bol.licht'],
        ['Ik was moe van de cider.', 1, 'Ja, die is sterk. Ik had misschien moeten zeggen dat er drank in zat.', 'bol.cider'],
        ['Ben je bang voor me?', 1, 'Ja. Gisteravond stond ik nog met je te proosten, en een uur later rende ik voor je weg.', 'bol.bang1']]]],
    // jij zet de tafel overeind (één keer E). Bol komt de stap weer naar voren
    bolklaar: [['bol', 'Dank je. Dat had ik in mijn eentje niet gekund.']],

    // Bij haar kar. Ze telt met haar vinger. Mina staat aan de andere kant van het plein
    kaat: [['kaat', 'Er lagen veertien pompoenen op deze kar. Ik tel er elf.'], ['gloop', 'Zal ik de andere drie zoeken? Ze passen wel in mijn buik.'], ['kaat', 'Graag. De storm heeft ze door het hele dorp geblazen. Als je ze maar niet verteert.']],
    // drie pompoenen inslikken en in de kar leggen, ze liggen vlakbij en je ziet ze alle drie
    kaatklaar: [
      ['kaat', 'Ja, dat zijn ze alle veertien. Wel een beetje nat.'], // ze loopt niet weg
      ['kaat', 'Jij hebt mijn dak gemaakt en er nooit iets voor gevraagd. Dus dit is lastig voor me.', [
        ['Is Mina erg geschrokken?', 1, 'Ze zegt van niet. Maar vannacht lag ze in mijn bed, met haar koude voeten in mijn rug.', 'kaat.mina'],
        ['Ik heb het niet gedaan.', 1, 'Ik zou je graag geloven, maar ik heb je zelf gezien.', 'kaat.niet'],
        ['Wat kan ik doen?', 1, 'Blijf even uit de buurt van Mina, tot ik weet wat ik van je moet denken.', 'kaat.doen']]]],

    // Onder de boom, met haar rug naar je toe. Haar lampion hangt te hoog
    mina: [['mina', 'Ik mag niet met jou praten. Dus ik praat met mijn lampion.'], ['gloop', 'Waar is hij dan?'], ['mina', 'Over de vijver gewaaid, het riet in. Hij zegt dat hij niet kan zwemmen, en dat jij hem moet halen.']],
    // tegen de boom duwen, de lampion valt in haar handen
    minaklaar: [
      ['mina', 'Hebbes.'], // ze kijkt of Kaat kijkt, en praat zachter
      ['mina', 'Heb jij vannacht het plein gesloopt? Eerlijk zeggen.', [
        ['Nee. Ik lag te slapen.', 1, 'Dat zei ik ook al. Maar ik ben een kind, dus dat telt niet.', 'mina.nee'],
        ['Wat denk jij?', 1, 'Ik denk van niet. Maar als ik dat zeg, moet ik ineens naar bed.', 'mina.denk'],
        ['Vraag je dat aan je lampion?', 1, 'Nee, nu even aan jou. Maar niet doorvertellen.', 'mina.lampion']]]], // daarna ballonnen: lampion

    // Bij de stoelen van de herberg. Ze houdt een losse poot vast
    sjaan: [['sjaan', 'Herken je deze kruk nog?'], ['gloop', 'Daar zit ik altijd op, bij jou in de herberg.'], ['sjaan', 'Nu even niet. De storm heeft een poot weggeblazen, naar het plein. Kun jij hem zoeken en er weer aan plakken?']],
    // plakken. De kruk staat scheef. Dat blijft hij, het hele spel (nacht 1: "Hij is krom.")
    sjaanklaar: [
      ['sjaan', 'Hij staat wel scheef. Maar wie zit er bij mij na tien uur nog recht?'],
      ['sjaan', 'En jij? Gaat het een beetje?', [
        ['Niemand zei goedemorgen terug.', 1, 'Ja, dat was niet aardig van ons. Ook niet van mij, hè?', 'sjaan.groet'],
        ['Mag ik vanavond bij je zitten?', 1, 'Als jij binnenkomt, loopt de rest naar buiten. Weet je wat me dat kost?', 'sjaan.zitten'],
        ['Niet echt, nee.', 1, 'Nee. Dat zou ik ook niet zeggen, als het hele dorp me zo aankeek.', 'sjaan.droef']]]], // ze neemt de kruk mee en zet hem binnen bij de deur

    // Bij het houten podium. Prul staat met één been in een gat en doet of dat zo hoort
    prul: [['prul', 'Wij controleren of het podium nog stevig is.'], ['gloop', 'Je bent erdoorheen gezakt.'], ['prul', 'Ja, dat hadden wij ook al gemerkt. Trek eens aan mijn arm.']],
    // trekken. Hij schiet los, zijn hoed valt af, jij geeft hem terug
    prulklaar: [
      ['prul', 'Dank je. Mijn been sliep al.'],
      ['prul', 'Straks moet ik een toespraak over jou houden. Het is geen leuke.', [
        ['Wat ga je dan zeggen?', 1, 'Dat hoor je zo. Ik heb hem vier keer herschreven, en hij is nog steeds niet leuk.', 'prul.wat'],
        ['Dan hou je hem toch niet?', 1, 'Dan kiezen ze een burgemeester die het wel doet. En die is minder aardig dan ik.', 'prul.niet'],
        ['Je hoed zit scheef.', 1, 'O, dank je. Anders onthouden ze straks alleen die hoed.', 'prul.hoed']]]]
  },

  // Kan vanaf drie van de vijf: Prul roept, maar je mag eerst de anderen nog doen. Heb je Prul niet geholpen, dan houdt hij zijn toespraak met één been in het gat.
  // Iedereen komt in een kring staan. Prul op het podium, met een papier dat trilt. Truus staat er niet bij, je hoort haar hameren
  kring: [
    ['prul', 'Beste mensen. Gloop heeft vannacht het plein gesloopt. Wij waren er allemaal bij.'],
    ['prul', 'Over dertig dagen is het oogstfeest. Dan stemmen wij of hij hier mag blijven wonen.'], // het hameren stopt
    ['gloop', 'En als jullie nee zeggen?'],
    ['prul', 'Dan moet je weg.'], // stil
    ['bol', 'Hij woont hier al acht jaar, Prul. Hij heeft al onze daken gemaakt.'],
    ['kaat', 'En vannacht het hele plein gesloopt. Mijn kippenhok stond open, en ik mis er drie.'], ['kaat', 'Ik heb een kind, Bol. Wat als hij het weer doet?'],
    { als: 'kaat.mina', dan: [['kaat', 'Hij vroeg net nog hoe het met haar ging. Dat hoeft hij niet te doen als het hem niks kan schelen.']] },
    ['sjaan', 'Mag Gloop zelf ook iets zeggen, of is dat een raar idee?', [ // iedereen kijkt naar jou
      ['Ik heb het niet gedaan.', 1, [['prul', 'Dat zeg jij. En wij hebben je met z\'n allen gezien.']], 'kring.niet'],
      ['Ik snap dat jullie bang zijn.', 1, [['kaat', 'Daar heb ik niks aan. Wie betaalt al die spullen?']], 'kring.snap'],
      ['Rot van jullie spullen.', 1, [['bol', 'Hoor je dat, Kaat? Zo praat toch niemand die net een plein heeft gesloopt?']], 'kring.erg']]],
    ['gloop', 'Dan heb ik dertig dagen om uit te zoeken wie het wel was.'], // de grote opdracht komt in beeld
    ['truus', 'Ik ben de smid, en ik kom handen tekort. Tot die tijd kan hij bij mij werken.'], // ze loopt dwars door de kring
    ['kaat', 'Jij hebt makkelijk praten, Truus. Jij hebt geen kind thuis.'], // stil. Bol kijkt naar Kaat. Truus kijkt naar haar handen (dag 2: Kaat zegt sorry, die zin moet dan mee veranderen)
    ['truus', 'Kom straks maar naar de smederij, Gloop. Er is werk genoeg.']] // Mina zwaait, achter de rug van Kaat
});
Object.assign(D.DOEL.w1, { plein: ['Vraag wat er gebeurd is', 'Iedereen staat op het plein.'], rond: ['Kijk wie je kunt helpen', 'Bij iedereen is iets kapot. Je kiest zelf naar wie je gaat.'], kring: ['Ga in de kring staan', 'Prul wil iets zeggen.'] });
// Regel: elke ballon is los te begrijpen, ook als je de vorige miste. Hooguit 70 tekens. Nooit twee gesprekken tegelijk in beeld.
Object.assign(D.PRAAT, {
  truus: ['Als je hier toch staat, kun je net zo goed iets vasthouden.', 'Niemand koopt nog spijkers. Iedereen gebruikt jouw slijm.', 'Bol zingt als hij deeg kneedt. Ik doe dan het raam dicht.', 'Prul wil een standbeeld. Ik heb gezegd dat het ijzer op is.'],
  bol: ['Ik ben niet bang, hoor. Ik sta gewoon graag bij een deur.', 'Ik slaap slecht sinds het feest. Het brood lijdt er ook onder.', 'Ik bewaarde altijd kapotte broodjes voor jou. Nu eet ik ze zelf.', 'Kaat lachte vandaag om mijn grap. Of om mijn muts.'],
  kaat: ['Ik kijk niet boos, ik ben moe. Dit is gewoon mijn gezicht.', 'De slakken eten mijn kolen op. Die betalen ook al niet.', 'Koop een boerderij, zeiden ze. Dan ben je lekker veel buiten.', 'Mina blijft bij het hek. Ik slaap al slecht genoeg.'],
  mina: ['Ik mag niet met je praten. Dit is dus geen praten.', 'Onze hond heeft vier botten begraven. Voor een koek zeg ik waar.', 'Mama kijkt elke nacht of ik slaap. Ik kan heel goed nep slapen.', 'Grote mensen fluisteren zo hard dat ik alles hoor.'],
  prul: ['Iemand wil geld voor een deuk in zijn kar. Van vorig jaar.', 'Iedereen wil stemmen. Niemand wil de stoelen neerzetten.', 'Wij hebben alles onder controle. Weet jij waar mijn bril is?', 'Zeven jaar burgemeester. Ik dacht dat er meer lintjes bij hoorden.'],
  sjaan: ['Heb je al iets gegeten, of leef je van andermans pompoenen?', 'Niemand durft in het donker naar huis. Goed voor de omzet, hè?', 'Weet je wie het hardst over die nacht praat? Wie niks zag.', 'Bol heeft nog een rekening openstaan. Al sinds de zomer.']
});
for (const [id, g] of Object.entries({
  nek: [['bol', 'Sorry dat ik na het feest achter jou kroop, Kaat.'], ['kaat', 'Je bent twee koppen groter dan ik, Bol. Hij zag je gewoon.'], ['bol', 'Jij was boos. Ik was alleen maar bang.']],
  achter: [['mina', 'Bol, als Gloop weer alles sloopt, mag ik dan achter jou staan?'], ['bol', 'Als Gloop weer alles sloopt, sta ik zelf al achter je moeder.'], ['mina', 'Dan sta ik achter Truus. Die heeft tenminste een hamer.']],
  stem: [['prul', 'Truus, stem jij voor of tegen Gloop?'], ['truus', 'Dat is geheim, Prul. Dat heb je zelf bedacht.'], ['prul', 'Ja. Daar hebben wij nu spijt van.']]
})) { const o = D.OPVANG.find(o => o.id === id); if (o) o.g = g; }
// DE VRIJE PROEFDAG, 25 december. Teksten bij inhoud/bouwklaar/VRIJE-DAG.md, paragraaf 7. Laden na 39-werkdagen.js, plein.js en los.js. Thijs over de stijl, 25 december: "ja is beter denk ik". Hij beoordeelt het tijdens het spelen.
// Vorm als in 39. Elk gesprek is te volgen zonder een ander gesprek. smidse.js is vervallen, alles van Truus staat hier.
// Achter een naam 'weet' = de korte versie, voor als je die aanwijzing (vroeg of zelf) al van een ander hebt. Zet de vlag pas NA het gesprek.
D.GESPREK.vrij = {
  // SMIDSE. Haar deur staat open, je hoort haar hameren
  truus: [['truus', 'Alle lantaarns zijn gevallen. Ik maak nieuwe haken. Kun jij ze vasthouden terwijl ik sla?'], ['gloop', 'Ik heb geen handen.'], ['truus', 'Je plakt. Dat is beter.']],
  truusvuur: [['truus', 'Mijn blaasbalg is kapot. Kun jij even in het vuur blazen?']],
  truusvuurklaar: [['gloop', 'Iedereen doet een stap naar achteren als ik eraan kom. Jij niet.'], ['truus', 'Laten we eerst die haak doen. Dan vertel ik het zo.']],
  truushaak1: [['truus', 'Die is recht. Nog één.']],
  // drie slagen, dan legt ze de hamer neer
  truusvader: [['truus', 'Je zei net dat ik niet voor je naar achteren stap. Dat heeft een reden.'], ['truus', 'Deze smederij was van mijn vader. Toen hij doodging, ben ik drie weken de deur niet uitgekomen.'], ['truus', 'Iedereen kwam één keer langs. Maar jij stond elke ochtend voor de deur om goedemorgen te zeggen.']],
  truuswaarom: [['gloop', 'Ik wist niet of je me hoorde.'], ['truus', 'Elke keer. De eerste week vond ik het bloedirritant.'], ['gloop', 'En daarna?'], ['truus', 'Daarna ging ik erop zitten wachten.']], // ze pakt de tang weer op
  truuswaarom2: [['truus', 'Dus nee, ik ben niet bang voor je. Daarom mag je hier werken.']],
  // de laatste haak is klaar en gaat sissend het water in. DE AANWIJZING
  truusklaar: [['gloop', 'Wat heb jij vannacht gezien, op het plein?'], ['truus', 'De lantaarns gingen uit, en toen bliksemde het. Ik zag alleen een grote rug.'], ['gloop', 'Verder niks?'], ['truus', 'Nee. Daarna was het weer donker, en ben ik gaan rennen.'],
    ['truus', 'Ze gaan over je stemmen. Wat ga je daaraan doen?', [
      ['Uitzoeken wie het was.', 1, 'Vraag het dan aan iedereen apart. Als ze bij elkaar staan, praten ze elkaar na.', 'smidse.wie'],
      ['Goedemorgen blijven zeggen.', 1, 'Doe dat. Verwacht alleen niet dat ik iets terugzeg.', 'smidse.groet'],
      ['Zorgen dat ik mag blijven.', 1, 'Repareer dan wat. Mensen vergeven je veel als hun dak niet lekt.', 'smidse.blijf']]],
    ['truus', 'En klop niet aan na tien uur. Dan slaap ik, en ik word nergens wakker van.']],
  // geeft ZELF
  truuskipweet: [['gloop', 'Kaat was laat op het feest, hè?'], ['truus', 'Ja. Ze had de grendel van haar kippenhok nog in haar hand.']],
  truuskip: [['gloop', 'Was jij gisteren op tijd op het feest?'], ['truus', 'Ja. Kaat was de laatste. Ze had de grendel van haar kippenhok nog in haar hand.'], ['gloop', 'Hoort die niet op de deur?'], ['truus', 'Ja. Daar heb ik hem voor gemaakt.']],

  // BIJ HET HUIS VAN KAAT, links van het plein. Ze staat bij het open hok en roept haar kippen
  kaat: [
    ['kaat', 'Ik heb mijn kippen nog een keer geteld, en ik mis er nog steeds drie. Waar heb je ze gelaten?', [
      ['Ik heb ze niet.', 1, 'Dat zeg je over het plein ook.', 'hok.niks'],
      ['Waarom denk je dat ik het was?', 1, 'Het plein kapot en mijn hok open, in dezelfde nacht. Dat lijkt me duidelijk.', 'hok.waarom'],
      ['Zal ik ze zoeken?', 1, 'Ja, dat lijkt me wel het minste.', 'hok.zoek']]],
    ['kaat', 'Slik ze in en spuug ze uit in het hok. Voorzichtig, want Gerda pikt.']],
  // in plaats van kaat, als kaathok al geweest is
  kaatna: [['kaat', 'Ik mis nog drie kippen. En nu weet ik ook door wie.'], ['kaat', 'Wil jij ze voor me zoeken? Slik ze voorzichtig in, want Gerda pikt.']],
  kaatklaar: [['kaat', 'Drie kippen, en alle veren zitten er nog aan. Dank je.'], ['kaat', 'Ik heb soep. Ga maar zitten, als je tijd hebt.'], // op het bankje. Mina is ver weg en hoort het niet. DE AANWIJZING OVER DE KAARS
    ['gloop', 'Ik zag vannacht een kaars bij de grot. Weet jij van wie die is?'], ['kaat', 'Van Mina, denk ik. Ze speelt daar weleens, met kaarsjes. Dat mag ze niet.'], ['gloop', 'Ook \'s nachts?'], ['kaat', 'Dat hoop ik niet. Begin er maar niet over, anders gaat ze juist.'], // ze eet even door
    ['kaat', 'Op twaalf kippen passen is makkelijker dan op één dochter.']],
  // DE OPLOSSING. Kan pas met vroeg.ja en zelf.ja, bij haar huis
  kaathok: [
    ['gloop', 'Je kippen liepen al los tijdens het feest, Kaat. Toen was het plein nog heel.'],
    ['kaat', 'Dan heeft iemand dat hok eerder opengezet.'],
    ['gloop', 'Was jij er niet als laatste, vlak voor het feest?'], // lange stilte. Ze zoekt in haar zak en haalt de grendel eruit
    ['kaat', 'Ik was te laat, en ik ben weggerend. Ik heb die deur zelf open laten staan.'],
    ['kaat', 'Jou de schuld geven was makkelijker.', [
      ['Dat kan iedereen gebeuren.', 1, 'Mij gebeurt dat nooit. Ik doe altijd alles op slot.', 'hok.iedereen'],
      ['Dat was niet eerlijk.', 1, 'Nee, dat was het ook niet. Sorry.', 'hok.eerlijk'],
      ['Dank je dat je het zegt.', 1, 'Vertel het maar aan niemand. Dat doe ik zelf wel.', 'hok.dank']]],
    ['kaat', 'Over de kippen had ik het mis. Maar op het plein heb ik je echt gezien, Gloop.']],

  // BAKKERIJ. Bol staat tussen de zakken meel
  bol: [['bol', 'Ik moet veertig koeken bakken, en ik val bijna om van de slaap. Kun jij het beslag maken?'], ['gloop', 'Hoe doe ik dat?'], ['bol', 'Eieren, honing en meel inslikken, en dan schudden. De klanten hoeven dat niet te weten.']],
  bolbeslagklaar: [['bol', 'Dat is gladder dan dat van mij. En ik doe dit al twintig jaar.']],
  bolplaat1: [['bol', 'Haal ze eruit als ze goudbruin zijn. Zwart verkoopt niet.']],
  // plaat twee staat erin. Bol zit op een meelzak. DE AANWIJZING
  bolwachten: [['gloop', 'Wat heb jij vannacht gezien, op het plein?'], ['bol', 'Dat heb ik vanochtend gezegd. Er was nog iets, maar dat vertel ik liever niet aan jou. Sorry.'], ['gloop', 'Aan wie dan wel?'], ['bol', 'Aan Truus. Die luistert gewoon, en ze vertelt nooit iets door.'], ['bol', 'Misschien zie ik haar vanavond in de herberg.']],
  bolklaar: [['bol', 'Dat was de laatste plaat. Neem er een mee, je hebt hem verdiend.'],
    ['bol', 'Vind je het vervelend dat ik er niet over wil praten?', [
      ['Ja.', 1, 'Dat snap ik. Ik vind het zelf ook niet zo netjes van me.', 'bol.ja'],
      ['Nee, dat hoeft niet.', 1, 'Dank je. Dan houden we het vandaag bij koeken.', 'bol.nee'],
      ['Ik vraag het later nog eens.', 1, 'Dat dacht ik al. Dan heb ik tijd om iets te verzinnen.', 'bol.later']]]],
  // geeft VROEG
  bolkipweet: [['gloop', 'Liep er bij jou op het feest ook een kip rond?'], ['bol', 'Ja, onder de taarttafel. Het plein was toen nog heel, en mijn taart ook.']],
  bolkip: [['gloop', 'Vertel eens iets over het feest. Het stuk voordat het misging.'], ['bol', 'Er liep een kip onder de taarttafel. Het plein was toen nog heel, en mijn taart ook.'], ['gloop', 'Een kip van Kaat?'], ['bol', 'Zij is de enige met kippen. Ik gaf haar wat kruimels. De kip, niet Kaat.']],

  // MINA. Bij het huis van Kaat, of 's avonds uit haar raam. Geeft VROEG
  minaweet: [['gloop', 'Zag jij ook een kip op het feest?'], ['mina', 'Dat was Gerda. Ze zat bij mij op schoot, toen iedereen nog danste.']],
  mina: [['mina', 'Mama kijkt even niet. Vraag maar snel iets.'], ['gloop', 'Heb jij nog gedanst gisteren?'], ['mina', 'Nee, onze kip Gerda zat bij mij op schoot. Ze wilde mijn taart.'], ['gloop', 'Was het plein toen al kapot?'], ['mina', 'Nee, iedereen danste nog. Heel slecht, trouwens.'],
      ['mina', 'Wat krijg ik voor deze informatie?', [
        ['Een appel.', 1, 'Twee. Eén voor mij en één voor Gerda.', 'mina.appel'],
        ['Niks.', 1, 'Dan heb ik iets van je tegoed. Dat onthoud ik.', 'mina.niks'],
        ['Dat ligt eraan. Is het waar?', 1, 'Natuurlijk is het waar. Vraag het maar aan Gerda.', 'mina.waar']]]],

  // PRUL. Bij het raadhuis of het podium. Geeft VROEG
  prulweet: [['gloop', 'Had jij op het feest ook last van een kip?'], ['prul', 'Ja, midden in mijn toespraak. Daarna is er nog een uur gedanst.']],
  prul: [['gloop', 'Hoe ging je toespraak op het feest?'], ['prul', 'Slecht. Jij stond bij de cider, dus je hebt het gemist. Er liep een kip over het podium.'], ['gloop', 'Was het plein toen al kapot?'], ['prul', 'Nee, daarna is er nog een uur gedanst. De kip kreeg meer applaus dan ik.'], ['prul', 'Ik had dat in de kring moeten zeggen. Maar Kaat was al zo boos.']],

  // SJAAN. Bij de stoelen, of 's avonds bij haar deur. Geeft ZELF
  sjaanweet: [['gloop', 'Was Kaat laat op het feest?'], ['sjaan', 'De laatste van allemaal. Ze had het stro van het kippenhok nog op haar jurk.']],
  sjaan: [['gloop', 'Was iedereen op tijd op het feest?'], ['sjaan', 'Iedereen behalve Kaat. Die kwam aanrennen met stro op haar jurk.'], ['gloop', 'Waar kwam ze vandaan?'], ['sjaan', 'Van haar kippen, zei ze. Wie gaat er nou in een jurk nog even naar de kippen?']],

  // HET HOK. Gloop alleen. Het mandje eieren staat binnen, achter de open deur. Geeft ZELF
  hok: [['gloop', 'Achter de deur staat het mandje van Kaat, vol eieren.'], ['gloop', 'Waarom heeft ze dat hier laten staan?']]
};

// HET BOEKJE. Vragen boven, met eronder wat je hoorde. Wie kan hulp gebruiken staat onder
D.BOEK.vrij = {
  vraag: { plein: 'Wie stond er op het plein?', kippen: 'Wie liet de kippen van Kaat los?', kaars: 'Van wie was de kaars bij de grot?' },
  weet: {
    plein: { bol: 'Bol: iets groots en rozes.', truus: 'Truus: een grote rug. Meer zag ze niet.', bolzwijgt: 'Bol zag nog iets. Dat vertelt hij alleen aan Truus.' },
    kippen: { kaat: 'Kaat denkt dat ik het was.', bol: 'Bol: er liep een kip onder de taarttafel.', mina: 'Mina: kip Gerda zat bij haar op schoot, op het feest.', prul: 'Prul: er liep een kip over het podium.', truus: 'Truus: Kaat had de grendel van het hok bij zich.', sjaan: 'Sjaan: Kaat kwam te laat, met stro op haar jurk.', hok: 'Het mandje van Kaat staat nog vol eieren in het hok.',
    opgelost: 'Volgens mij kan ik Kaat nu uitleggen hoe het zat.', verteld: 'Kaat liet het hok zelf open. Ze gaf het toe.' },
    kaars: { kaat: 'Kaat: misschien van Mina. Ik mag er niet over beginnen.' }
  },
  hulp: { truus: 'Truus maakt haken. In de smederij.', kaat: 'Kaat mist drie kippen. Bij haar huis, links van het plein.', bol: 'Bol bakt koeken. In de bakkerij.' }
};
D.DOEL.vrij = { groot: ['Zoek uit wie er op het plein stond.', 'Nog {n} dagen.'] };
// DE ONTKNOPING VAN HET KIPPENRAADSEL, 25 december. Vervangt D.GESPREK.vrij.kaathok. Laden na vrij.js. Ook het voorbeeld voor latere raadsels.
// Thijs speelde v16: het werd voorgezegd, en je hoorde niet waar Gloop het op baseerde. Nu zegt de speler het zelf, met wat hij gehoord heeft.
//
// ZO WERKT HET
// 1. Kaat stelt een vraag. In beeld komen de aanwijzingen die je al hebt, als knoppen: `knop`. Hooguit vier, en minstens één die klopt. Laat ze steeds op een andere plek staan.
// 2. Kies je er een, dan zegt Gloop `zeg`. Dus altijd eerst wie het zag en wat.
// 3. Klopt hij bij deze vraag (`past`), dan antwoordt Kaat met `goed`. Daarna komt `dus`, de conclusie in één gewone zin, en de volgende vraag.
// 4. Klopt hij niet, dan antwoordt Kaat met `fout`. Die knop verdwijnt en de vraag blijft staan. Geen straf, geen teller.
// 5. `later` staat er altijd bij. Dan stopt het gesprek en kun je terugkomen, je houdt wat je al bewezen hebt.
// Start als je minstens één aanwijzing 'wanneer' en één 'wie' hebt. Elke combinatie klopt, en je hoeft er maar één van elk te kennen.
D.ONTKNOPING = {
  kippen: {
    begin: [['kaat', 'Heb je mijn hok nou opengezet of niet?'], ['gloop', 'Nee. En ik denk dat ik dat kan bewijzen.']],
    vragen: [
      { id: 'wanneer', vraag: ['kaat', 'Vannacht ging het plein kapot, en vanochtend stond mijn hok open. Dan was jij het toch?'],
        dus: [['gloop', 'Dus je kippen liepen al los toen het plein nog heel was.'], ['kaat', 'Dan had het niets met het plein te maken.']] },
      { id: 'wie', vraag: ['kaat', 'Maar iemand heeft dat hok open laten staan. Wie dan?'],
        dus: [['gloop', 'Jij was als laatste bij het hok. Je had haast, en toen ben je vergeten het dicht te doen.']] } // lang stil. Ze kijkt naar het hok, en dan naar jou
    ],
    aanwijzing: {
      // wanneer
      bol: { past: 'wanneer', knop: 'Bol zag een kip bij de taart', zeg: 'Bol zag op het feest een kip onder de taarttafel. Het plein was toen nog heel.', goed: 'Op het feest? Toen al?' },
      mina: { past: 'wanneer', knop: 'Mina had Gerda op schoot', zeg: 'Gerda zat op het feest bij Mina op schoot. Iedereen danste nog.', goed: 'Je hebt dus met Mina gepraat. Daar hebben we het nog over.' },
      prul: { past: 'wanneer', knop: 'Prul had een kip op het podium', zeg: 'Er liep een kip over het podium, toen Prul zijn toespraak hield.', goed: 'O, daarom moest iedereen zo lachen. Ik dacht dat ze om Prul lachten.' },
      // wie
      sjaan: { past: 'wie', knop: 'Sjaan zag stro op je jurk', zeg: 'Sjaan zag dat je te laat op het feest kwam, met stro op je jurk.', goed: 'Dat was van het kippenhok. Ik had vlak voor het feest nog snel de eieren gehaald.' },
      truus: { past: 'wie', knop: 'Truus zag de grendel in je hand', zeg: 'Truus zag dat je op het feest de grendel van het hok in je hand had.', goed: 'De grendel? Die had ik nog vast toen ik wegrende. Ik was al te laat.' },
      hok: { past: 'wie', knop: 'Je mandje staat nog in het hok', zeg: 'Je mandje staat nog in het hok. Er zitten eieren in.', goed: 'Dat zocht ik al. Dat heb ik daar vlak voor het feest neergezet. Ik had haast.', fout: 'Dat mandje zocht ik al. Maar dan weet ik nog niet wanneer dat hok openging.' },
      // hoort bij het andere raadsel. Mag ertussen staan als je hem al hebt
      rug: { knop: 'Truus zag een grote rug', zeg: 'Truus zag vannacht een grote rug op het plein.', fout: 'Ik heb het over mijn kippen, Gloop. Die hebben kleine ruggen.' },
      kaars: { knop: 'Er stond een kaars bij de grot', zeg: 'Er stond een kaars bij de grot.', fout: 'En dan? Mijn kippen steken geen kaarsen aan.' }
    },
    // een goede aanwijzing bij de verkeerde vraag. Heeft de aanwijzing zelf een `fout`, dan gaat die voor
    fout: { wanneer: 'Dat kan wel. Maar dan weet ik nog niet wanneer dat hok openging.', wie: 'Dat geloof ik nu wel. Maar een kip doet zelf geen deur open.' },
    later: ['Ik kom nog terug.', 'gloop', 'Ik kom straks nog terug.', 'Doe dat. Ik ga nergens heen, ik mis nog kippen.', 'Doe dat. Ik ga nergens heen.'], // knop, wie, zin, Kaat als de kippen nog weg zijn, Kaat als ze terug zijn
    slot: [
      ['kaat', 'Ja. Ik heb het zelf open laten staan.'],
      ['kaat', 'En toen gaf ik jou de schuld, want dat was makkelijker.', [
        ['Dat kan iedereen gebeuren.', 1, 'Mij gebeurt dat nooit. Ik doe altijd alles op slot.', 'hok.iedereen'],
        ['Dat was niet eerlijk.', 1, 'Nee, dat was het ook niet. Sorry.', 'hok.eerlijk'],
        ['Dank je dat je het zegt.', 1, 'Vertel het maar aan niemand. Dat doe ik zelf wel.', 'hok.dank']]],
      ['kaat', 'Over de kippen had ik het mis. Maar op het plein heb ik je echt gezien, Gloop.']]
  }
};
