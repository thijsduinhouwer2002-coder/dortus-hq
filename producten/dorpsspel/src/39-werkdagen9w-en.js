// DAG 23, VRIJ: "Draft", en NACHT 11, EEN BOOT ZONDER LAMP, 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-22.md, deel 6 tot 14, en N11.md. Laden NA engels/dag-22-en.js. Nog niet gezien door Thijs.
// De man heet in beeld "The man" (spreker 'man') en nooit anders. Zijn naam, hoeden, vijf jaar: niemand zegt het. "They laughed" zegt hij in werkelijkheid tegen Gloop. Niet op wijzen.
// Bun zegt "We knead louder" en verbetert dat. Dat is geen fout.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, joop: JO, fenna: FE, teun: TE, hank: HA, ivo: IV } = D.NAMEN_EN;

D.GESPREK.vrij23 = {
  // ---- DE OCHTEND: je bent nog glas, en de zon schijnt
  zon: [['prul', 'Is something burning? We smell burning.'], ['gloop', 'Your shoe.'], ['prul', 'Our shoe is not... ow.']],
  morgen: { ja: [['fenna', 'MORNING!'], ['rots', 'MORNING!'], ['fenna', 'Morning, you.']], nee: [['fenna', 'I\'m not saying anything to that side. He knows why.']] }, // nee: raadsel van gisteren nog open

  // ---- OVERDAG. Eén ding zit scheef: een zak meel voor het raam achter
  meel: [['gloop', 'There\'s a sack of flour in front of your window.'], ['bol', 'Draft.'], ['gloop', 'There\'s no wind today.']], // geen antwoord
  meelnog: [['gloop', 'Is it still drafty?'], ['bol', 'Very.']], // hij kneedt harder
  meeltwee: [['gloop', 'Now there are two sacks.'], ['bol', 'It got worse, actually.']], // nacht overgeslagen
  teunwerk: [['hank', 'Pull it tight, and don\'t let go. Then I\'ll tie the knot.'], ['teun', 'I thought Gloop was the knot...']],
  teunklaar: [['hank', 'Now that\'s a stack. How do we get the knot out?'], ['gloop', 'I can hear you.']],
  minawerk: [['mina', 'You\'re the thing we jump over. Get bigger when I say so.'], ['ivo', 'I can do bigger. I mean, much bigger.']],
  minaklaar: [['ivo', 'I landed exactly how I wanted to.'], ['mina', 'On your face.'], ['ivo', 'I mean, yes.']],

  // ---- SCHIMMEN. Riek ziet niets, Mina zegt wat het is, en ze zit er steeds op een goede manier naast
  schimbegin: [['mina', 'Stand in front of the light! Then you can see what you ate.'], ['riek', 'I\'ll sit here. You tell me, dear.']],
  schim: {
    leeg: [['mina', 'A hill. With eyes.'], ['riek', 'That\'s Gloop.']],
    kip: [['mina', `${PR}. But nicer.`], ['riek', 'Is he wearing his hat?']],
    laars: [['mina', 'A swan!'], ['riek', 'With a heel?'], ['mina', 'It\'s an old swan.']],
    kipenlaars: [['riek', 'What is it now, dear?'], ['mina', 'A chicken in a boot.'], ['riek', 'Oh, I know him.']],
    vis: [['mina', 'A bird that fell in the water.'], ['riek', 'Then it\'s doing well.']],
    pompoen: [['mina', 'The moon, but fat.'], ['riek', 'It was a good harvest.']],
    brood: [['mina', 'A cloud. With a stamp on it.'], ['riek', `That's one of ${BO}'s.`]],
    touw: [['mina', 'A road. It goes everywhere.'], ['riek', 'That sounds like a lot of walking.']],
    anders: [['mina', 'I don\'t know. But it\'s looking at us.'], ['riek', 'Say hello, then.']] },
  schimteun: [['mina', 'And now it\'s a man! A big one! He doesn\'t have a face!'], ['teun', 'It\'s just me...'], ['bol', 'I\'m going home, actually.']], // iedereen lacht, Bun niet

  // ---- HET DEEG MOET RIJZEN
  deeg: [['bol', 'Can you stay for a bit? The dough has to rise.'], ['gloop', 'How long does that take?'], ['bol', 'It\'s already risen, actually.'], ['bol', 'Somebody knocks. At night, on the back window. For weeks now.'], ['gloop', 'Do you open it?'], ['bol', 'No. We knead louder.'], ['gloop', 'We?'],
    ['bol', 'I. I knead louder.', [['What do you think he wants?', 1, 'For bread, they use the hatch. At four. This is the window. At two.'], ['Are you scared?', 1, 'Yes. Well. I\'m a baker. Bakers are allowed to be scared.'], ['(Hold a piece of dough.)', 1, 'Don\'t squeeze. Like that. You\'re cold. That\'s good for dough.']]]],
  deegnacht8: [['bol', 'Or it\'s me, knocking. I sleepwalk, you know.']], // alleen als hij in nacht 8 de schuld kreeg
  deeghulp: [['gloop', 'Do you want me to open it?'], ['bol', 'I was hoping you wouldn\'t say that. And then I was hoping you would.'], ['bol', `Here. My hat, and my mitts. I'm going over to ${TR}'s. She has two glasses.`]],
  stoel: [['sjaan', 'I moved your chair, hon. Isn\'t this a nicer spot?'], ['gloop', 'I can\'t see the river from here.'], ['sjaan', 'Is there anything to see, then?']],
  slapenniet: [['gloop', 'Somebody\'s knocking. Over at the bakery.']]
};

// ---- NACHT 11: je bent Bun, en het werkt niet
D.GESPREK.n11_EN = {
  tik: 'knock knock knock',
  raam: [['man', 'You opened. That\'s new.', [['I was kneading anyway.', 1, 'I heard. For weeks.'], ['What would you like?', 0, 'You never ask me that.']]],
    ['man', 'Twenty more. Same as before. For the harvest festival.', [['Why again?', 1, 'Once is an accident.'], ['What if it wasn\'t Gloop?', 1, 'It doesn\'t matter.'], ['(Say nothing.)', 1, 'You don\'t ask questions. That\'s why I come to you.']]],
    ['man', 'One more time, and they\'ll send that slime away.']], // dan kijkt hij naar de natte vensterbank. Drie tellen niets
  lachten: [['man', `You know what it was, ${BO}? They laughed.`]], // legt twintig munten op een rij
  druipt: [['man', 'You\'re dripping.']],
  // Fout kost geen nacht. Aan het hek vallen de riemen stil: hij luistert. Terug naar de splitsing en opnieuw kiezen
  hek: [['gloop', 'He stopped rowing.']],
  joop: { riet: [['joop', 'Loud one\'s the dog.']], zandbank: [['joop', 'Rock always talks back.']] }, // na twee keer mis zit hij er te vissen
  joopwakker: [['gloop', 'Aren\'t you sleeping?'], ['joop', 'Slept last time.']],
  licht: [['gloop', 'So somebody does live there.']]
};
D.LOS.n11_EN = { piep: 'squeak', plons: 'splash', eendop: '?', lamp: 'The lantern is out. Its little door is neatly closed.' };
D.DOEL.vrij23_EN = { schim: ['Go to the warehouse', `${MI}'s waving from the lantern.`], deeg: [`Go see ${BO}`, 'He went home early.'], meel: [`Stop by ${BO}'s bakery`, 'He put something in front of the back window.'] };
D.DOEL.n11_EN = { kneed: ['Knead', 'E. Somebody\'s knocking.'], volg: ['Follow him to the water', 'All the boats are at the dock.'], riet: ['Which way did he go?', 'Light up one channel at a time. Watch the light until it\'s still.'], zandbank: ['Which way did he go?', 'Light the lantern first. Then look at the duckweed.'], plank: ['Walk along the channel', 'Watch the duck.'], licht: ['', ''] };
D.BOEK.vrij23 = { vraag: { klopt: 'Who knocks on the window?' }, weet: { klopt: { bol: `${BO}: "Somebody knocks. At night, on the back window."`, hier: `${BO}: "This is the window. At two."` } }, hulp: { teun: `${TE} and ${HA} are tying up sacks. At the mill.`, mina: `${MI} and ${IV} need something to jump over. On the square.` } };
D.BOEK.n11_EN = { man: 'The man: "Twenty more. Same as before."', weg: 'The man: "One more time, and they\'ll send that slime away."', lachten: 'The man: "They laughed."', piep: 'No boat here squeaks. That one did.' };
D.OPVANG23 = [
  { id: 'klok', wie: ['otis', 'ada'], g: [['otis', 'I dreamed I won.'], ['ada', 'And then you...'], ['otis', 'Yes. Then I woke up.']] }
];
}
// ---- toegevoegd bij het bouwen (30 december), nog niet nagelezen door de schrijver
Object.assign(D.GESPREK.vrij23, { te_vroeg: D.GESPREK.vrij19.te_vroeg, eerst: 'Something\'s burning. I should look at that first.', weg: 'He\'s going down to the water.', hij: 'I should listen. Which way is he rowing?', terug: 'I could still see which way the water moves.', aan: 'There. It\'s burning again.', kijkeerst: 'Three streams. I should look at the water first. There\'s a lamp back there.', eend: 'This duck\'s awake.', klopt: 'That\'s the back window.', kijken: 'I can stay here for a bit. Then home.', stil: 'This one\'s gone still.', deint: 'This one won\'t settle.' });
D.KNOP23 = { bak: 'go into the bakery', kneed: 'knead', raam: 'open the window', stoel: 'sit in the chair', lamp: 'be the glass', aan: 'light it again', af: 'climb down', naar: 'go home', slik: { kip: 'swallow the chicken', laars: 'swallow the boot', vis: 'swallow the fish', pompoen: 'swallow the pumpkin', brood: 'swallow the bread', touw: 'swallow the rope' }, bok: 'get bigger', schaduw: 'stand in front of the light' };
D.DOEL.vrij23_EN.schaduw = ['What will Mina see this time?', 'A and D: choose. E: swallow. W: tall. S: wide.']; D.DOEL.vrij23_EN.bok = ['Stay put', 'E: get bigger, when Mina says so.'];
D.DOEL.n11_EN.riet[1] = 'A and D: turn the light. Hold it still: which stream won\'t calm down?'; D.DOEL.n11_EN.zandbank2 = ['Which way did he go?', 'A and D: turn the light. Look at the duckweed.']; D.DOEL.n11_EN.vrij = ['Look as long as you like', 'E: go home.'];
D.SLOT23 = ['That was day 23.', 'So somebody does live there.']; D.SLOT23_NIET = ['That was day 23.', 'Somebody knocked on the back window of the bakery. Nobody opened it.'];
