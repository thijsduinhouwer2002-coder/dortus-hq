// Joop. Visser, kort en ontwijkend: wordt het moeilijk, dan begint hij over het weer. Hij hoopt dat een ander het zegt.
// Hooguit vier woorden per zin, ook hier. Eén uitzondering: BAND 5, 'Je mag wel vaker komen.'
// Nergens staat iets over het hek, het kaartje of het net. Alles klopt bij uitkomst A, B en C van nacht 7, en ook als Joop in nacht 8 de schuld kreeg (daarom vaart hij hier nergens uit).
D.PRAAT.joop = ['De wind draait. Kan ook niet.', 'Loop zachter. De vis schrikt.', 'Drie scheppen. Nooit minder.', 'Pijp is uit. Hoort zo.', 'Praat maar door. Ik knik.', 'Dag. Droog, hè. Of niet.'];
D.PRAATWARM.joop = ['Ik snurk. De eend klaagt.', 'Mijn vader viste ook. Ving meer.', 'Mina vroeg: slapen vissen? Geen idee.', 'Dat anker maakte Truus. Dat houdt.'];
D.PRAATNA.joop = {
  n3: ['Vergadering? Nee. Regende het?', 'Karrenpad is open. Meel komt weer.'],
  n5: ['Kaat kaart weer. Zachte avond ook.', 'Vier stoelen bezet. Sjaan telde na.'],
  // 'Je kon alles zien' zei Fenna in de boot over een andere ochtend. Joop weet niet dat ze dat zei.
  n7: ['Steiger ligt recht. Goed werk.', 'Mist is weg. Je ziet alles.'],
  n9: ['Hoofd staat weer stil. Wim deed dat.', 'Nieuwe trap. Zes treden. Mooi uitzicht.'] };
D.TOON.joop = { steen: '+Een platte. Die ketst goed.', bloem: 'Mooi. Geef maar aan iemand.', plank: 'Drijft. Dat is goed hout.', stok: 'Halve hengel. Zoek de rest.', kip: 'Die zwemt niet. Breng terug.', eend: 'Die woont hier. Dag, eend.', honing: '+Voor in de koffie. Scheelt suiker.', jam: 'Van jou.', verf: 'Eerst drogen. Dan regent het.', brood: 'Half voor mij. Half voor de eend.', deken: 'Houd droog. Natte wol weegt.', ei: 'Ei. Ik had vis verwacht.', vis: 'Kleintje. Gooi maar terug.', laars: 'Ving ik ook eens. Zelfde maat.', hoepel: 'Daar zwemt alles doorheen.', mand: 'Van Bol. Vis mag niet.', beslag: 'Plakt. Goed aas, denk ik.' };
D.WAT.joop = 'Nee. De wind draait, hè.';
D.BAND.joop = {
  // te zien: emmer, Joop wijst naar het riet
  2: { vanaf: 13, waar: 'op de steiger, bij de emmer', g: [
    ['gloop', 'Je wijst al een tijdje naar het water.'], ['joop', 'Daar zit een snoek.'], ['gloop', 'Ik zie alleen riet.'], ['joop', 'Ja. Daarachter. Groot beest.'], ['gloop', 'Hoe weet je dat?'],
    ['joop', 'Drie haken kwijt.', [['Zal ik hem voor je halen?', 1, 'Nee. Wat doe ik dan?'], ['Zal ik je haken zoeken?', 1, 'Graag. Voorzichtig. Ze prikken.'], ['Ik zeg hem wel gedag.', 1, 'Doe dat. Hij bijt.']]],
    ['joop', 'Hou jij de emmer.'], ['gloop', 'Er zit niets in.'], ['joop', 'Nee. Nog niet.']] },
  // te zien: Joop schuift een plek op. Hij doet bij Bol in het klein wat hij altijd doet: er komt een vraag, en hij zegt iets over het weer.
  3: { vanaf: 14, waar: 'op de rand van de steiger', g: [
    ['joop', 'Kom maar. Ik schuif op.'], ['gloop', 'Dank je. Is er iets?'], ['joop', 'Bol vroeg wat. Vrijdag eten.'], ['gloop', 'Wat aardig. En wat zei je?'], ['joop', 'Zuidenwind.'], ['gloop', 'Is dat ja of nee?'],
    ['joop', 'Dat vroeg Bol ook.', [['Heb je er wel zin in?', 1, 'Hij maakt jus. Dus ja.'], ['Zeg het hem dan alsnog.', 1, 'Kan. Morgen. Als het opklaart.'], ['Ik kan met je meelopen.', 1, 'Tot de deur, dan.']]],
    ['joop', 'Het was oostenwind, trouwens.']] },
  // hoort bij BAND 4 van Fenna, kan ervoor en erna. 'Dan was het wind': de speler hoorde Fenna in de boot over de wind en het hek, Joop was daar niet bij.
  4: { vanaf: 14, waar: 'in de haven, met de pont in zicht', g: [
    ['joop', 'Jij praat met Fenna.'], ['gloop', 'Ja. Zij praat het meest.'], ['joop', 'Zei ze iets? Over touw?'], ['gloop', 'Het touw van de pont?'], ['joop', 'Dat ja. Het was versleten.'], ['gloop', 'Heb jij het gemaakt?'],
    ['joop', 'Iemand moest het doen.', [['Dat mag ze best weten.', 1, 'Dan gaat ze bedanken.'], ['Zal ik het haar vragen?', 1, 'Nee. Of wel. Zonder naam.'], ['Je hebt het netjes gedaan.', 1, 'Andere kant ook. Kijk maar.']]],
    ['gloop', 'En als ze vraagt wie het was?'], ['joop', 'Zeg maar: de wind.']] },
  // de hengel zonder haak die al vanaf dag 1 bij de rivier staat (D.DENK.hengel). Bij de zin van vijf woorden: pijp uit de mond, hij kijkt naar het water.
  5: { vanaf: 15, waar: 'aan het eind van de steiger, met de hengel', g: [
    ['joop', 'Hou eens vast.'], ['gloop', 'Er zit geen haak aan.'], ['joop', 'Weet ik. Al jaren.'], ['gloop', 'Dan vang je toch niets?'], ['joop', 'Nee. Maar niemand vraagt wat.'],
    ['joop', 'Ik haal koffie. Blijf zitten.', [['En als er iemand komt?', 1, 'Zeg: ze bijten niet.'], ['Zal ik er een haak aan doen?', 1, 'Nee. Dan komt er vis.'], ['(Niets zeggen.)', 1, 'Precies. Je kan het.']]],
    ['joop', 'Je mag wel vaker komen.'], ['gloop', 'Dat wil ik graag.'], ['joop', 'Het wordt nat, vandaag.']] } };
D.ONDERLING.joop = [
  { met: 'sjaan', vanaf: 13, g: [['sjaan', 'Wil je soep, of sta je alleen te ruiken?'], ['joop', 'Is het vis?'], ['sjaan', 'Van wie heb ik die vis gekocht, denk je?'], ['joop', 'Dan niet. Die ken ik.']] },
  { met: 'truus', vanaf: 13, g: [['truus', 'Die haak is krom.'], ['joop', 'Hangt al jaren zo.'], ['truus', 'Dan is hij al jaren krom.'], ['joop', 'Droog weer, hè.']] },
  // pas vanaf dag 14: tot nacht 7 ontlopen ze elkaar. Gewoon genoeg voor alle drie de uitkomsten.
  { met: 'fenna', vanaf: 15, g: [['fenna', 'Er stond een emmer van jou op mijn pont.'], ['joop', 'Zat een kreeft in.'], ['fenna', 'Die is eruit geklommen. Aan de overkant.'], ['joop', 'Heeft hij betaald?']] } ];
