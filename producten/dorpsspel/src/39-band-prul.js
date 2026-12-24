// Prul. Zeven jaar burgemeester, woont in het raadhuis, zegt "wij" zolang er een loket tussen kan.
// Hij blijft verdacht tot nacht 15. Hier staat dus nergens dat hij het niet was, en nergens iets over zijn enkel, zijn jas of het dichte pand.
// Zijn "ik" komt er elke keer anders uit: door een vraag van Gloop (3), doordat hij het vergeet (4), doordat de hoed af is (5).
D.PRAATERBIJ.prul = [
  'Goedemorgen. Dat was het officiële gedeelte.',
  'Kaat wil ons spreken. Weet jij of ze iets in haar handen had?',
  'Wij hebben de stoep geveegd. Zelf. Dat mag je best rondvertellen.',
  'Wij zijn er van negen tot vijf. Daarna meestal ook wel.'
];
D.PRAATERBIJWARM.prul = [
  'Mijn moeder stuurt sokken. Met een briefje erbij dat ze kriebelen.',
  'Wij zwaaien bij elk feest. Ik oefen dat thuis, voor de spiegel.',
  'Truus maakte ons hek. Ze zei dat ik scheef stond, niet het hek.',
  'Ik kaart elke week. Ik verlies ook elke week. Heel gezellig, hoor.'
];
D.PRAATNA.prul = {
  // de vergadering en het krijt op de deur kent iedereen. Hij noemt geen getal, want dat kiest de speler
  n3: ['Krijt op de deur van het raadhuis. Vroeger belden ze gewoon aan.', 'De vergadering was geheim. Nu vraagt iedereen mij hoe het was.'],
  n5: ['Wij hebben verloren met kaarten. Eervol, vonden wij zelf.', 'Die haan kraait midden in de nacht. Wij hebben hem erop aangesproken.'],
  n7: ['De haven is weer open. Er kwamen vier mensen kijken, met mij erbij.', 'In de mist zag je het raadhuis niet. Niemand zei er iets van.'],
  n9: ['Er zitten er zeven bij Wim te wachten. Bij ons is plek genoeg.', 'De school rookt weer recht omhoog. Wij hebben ervoor geklapt.']
};
Object.assign(D.TOON.prul, {
  plank: 'Wij nemen hem in ontvangst. Hier. Neem hem maar weer mee.',
  verf: 'Het raadhuis heeft al een kleur. Vraag niet welke.',
  ei: 'Rauw? Wij hebben straks nog een afspraak.',
  mand: 'Die is leeg. Dat kunnen wij bevestigen.',
  beslag: 'Is dat van Bol? Dan hebben wij het niet gezien. Ruikt goed.'
});
D.BAND.prul = {
  // gewoon doen: hij vraagt je mening en luistert niet. Hij houdt een vel papier vast (hoeft niet getekend)
  2: { vanaf: 5, waar: 'bij het prikbord', g: [
    ['prul', 'Blijf even staan, Gloop. Wij zoeken iemand met een mening.'],
    ['gloop', 'Waarover?'],
    ['prul', 'Over een briefje. "Het is de eend niet toegestaan op de stoep van het raadhuis te zitten."', [
      ['Hij kan niet lezen.', 1, 'Daar hebben wij aan gedacht. Er komt een tekening bij.'],
      ['Misschien zit hij daar graag.', 1, 'Precies. En daarom moet het op papier.'],
      ['Ik zou het niet ophangen.', 1, 'Dank je. Dan hangen wij het iets hoger.']]],
    ['gloop', 'Heb je hem al gevraagd of hij opzij wil?'],
    ['prul', 'Een eend? Nee. Hij kijkt je zo aan. Kaat doet dat ook.'],
    ['gloop', 'Krijgt Kaat ook een briefje?'],
    ['prul', 'Nee. En zeg maar niet tegen haar dat je het vroeg.']] },
  // iets kleins delen, snel weer ingeslikt. Wie het einde kent: hij schrijft trouw brieven, maar er ligt er ook een die hij zelf nooit openmaakte. Hier niets over laten merken
  3: { vanaf: 10, waar: 'op het bankje', g: [
    ['prul', 'Je stoort niet. Wij schrijven een brief aan onze moeder.'],
    ['gloop', 'Hebben jullie dezelfde moeder?'],
    ['prul', 'Wie? O. Nee. Ik schrijf aan mijn moeder.'],
    ['prul', 'Er staat: het gaat goed, de lantaarns branden weer. En nu weet ik niets meer.'],
    ['gloop', 'Wat wil ze graag weten?'],
    ['prul', 'Of ik warm eet, en of er weleens iemand langskomt. Dat vraagt ze elke keer.', [
      ['En eet je warm?', 1, 'Op kaartavond. Dan zet Sjaan een bord voor me neer. Dat kan ik wel opschrijven.'],
      ['Ik ben nu toch langsgekomen?', 1, 'Dat is waar. "Een kennis kwam langs." Ik laat even weg dat je drupte.'],
      ['Schrijf iets over de eend.', 1, 'Hij zat gisteren op mijn schoen. Ja. Daar heeft ze meer aan.']]],
    ['gloop', 'Komt ze naar het oogstfeest?'],
    ['prul', 'Dat hebben wij haar afgeraden. Het is een heel eind. En er zijn geen stoelen.']] },
  // iets vragen: of je even blijft zitten. Dat het raadhuis vol zat door die nacht, blijft gewoon tegen hem pleiten
  4: { vanaf: 16, waar: 'in het raadhuis', g: [
    ['prul', 'O, kom verder. Het is spreekuur. Ik zit hier al sinds twee uur.'],
    ['gloop', 'Is er nog niemand geweest?'],
    ['prul', 'Die eerste week stonden ze tot op de stoep. Toen ging het over jou.'],
    ['gloop', 'En nu?'],
    ['prul', 'Nu heeft Teun gevraagd hoe laat het was. Zeg, zou jij tot vijf uur kunnen blijven?'],
    ['prul', 'Ik moet alleen wel iets invullen. Reden van bezoek?', [
      ['Ik kom zitten.', 1, '"Zitten." Dat past precies op het lijntje.'],
      ['Je vroeg het zelf.', 1, '"Op verzoek." Nu wil het papier weten van wie. Dat laat ik even open.'],
      ['Ik wil iets vragen.', 1, 'Doe dat maar om kwart voor vijf. Dan hebben we straks ook nog iets.']]],
    ['gloop', 'Ik maak je stoel nat.'],
    ['prul', 'Geeft niet. Ik leg er een krant onder. Die van vandaag heb ik al twee keer gelezen.']] },
  // iets toevertrouwen. TEKENEN: Prul zonder hoed (staand en portret, met een streep op zijn voorhoofd), en zijn hoed los op de stoep.
  // Alleen tot het oogstfeest, en niet als zijn hoed na nacht 15 op de put lag. Bij de laatste zin zet hij de hoed weer op en is het weer "wij".
  5: { vanaf: 20, waar: 'op de stoep van het raadhuis, als het plein leeg is', g: [
    ['prul', 'Is er nog iemand op het plein?'],
    ['gloop', 'Alleen de eend.'],
    ['prul', 'Dan doe ik hem even af. Hij is zo warm. Hou jij hem vast? Met beide handen. Bij wijze van spreken.'],
    ['gloop', 'Je hebt een streep op je voorhoofd.'],
    ['prul', 'Die gaat er niet meer uit. Zeven jaar geleden gaf ik me op als penningmeester, wist je dat?', [
      ['Wat ging er mis?', 1, 'Verder gaf niemand zich op, nergens voor. Toen was ik ineens de enige op het papier.'],
      ['Kun je goed rekenen?', 1, 'Heel goed. Maar dat vraagt nooit iemand aan een burgemeester.'],
      ['Je bent best een burgemeester.', 1, '"Best een burgemeester." Mag ik dat aan mijn moeder schrijven?']]],
    ['gloop', 'Stem jij ook, op het feest?'],
    ['prul', 'Daar komt iemand aan. Mijn hoed, Gloop.'],
    ['prul', 'Wij tellen alleen de stemmen. Goedemiddag.']] }
};
D.ONDERLING.prul = [
  { met: 'kaat', vanaf: 5, g: [['prul', 'Dag Kaat. Wij vroegen ons af hoe het met de kolen gaat.'], ['kaat', 'Die staan er nog. Wat kom je echt doen?'], ['prul', 'Stoelen lenen. Voor het oogstfeest. Een stuk of dertig.'], ['kaat', 'Ik heb er vier, Prul. Daar zitten wij op.']] },
  { met: 'truus', vanaf: 8, g: [['prul', 'De deur van het raadhuis piept. Zou jij eens willen komen kijken?'], ['truus', 'Olie.'], ['prul', 'Er is ook koffie.'], ['truus', 'Morgen. Geen suiker.']] },
  { met: 'sjaan', vanaf: 12, g: [['prul', 'Zet het maar op de rekening van het dorp.'], ['sjaan', 'Zal ik even aan Kaat vragen of dat mag?'], ['prul', 'Hoeveel krijg je van me?']] }
];
