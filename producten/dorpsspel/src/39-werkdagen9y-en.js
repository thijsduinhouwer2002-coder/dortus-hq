// DAG 25, VRIJ: "High water doesn't saw straight", en NACHT 12, DE BRUG BEN JIJ, 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-24.md, deel 5 tot 7, en N12.md. Laden NA engels/dag-24-en.js. Nog niet gezien door Thijs.
//
// NACHT 12: SPREKERS HETEN "..." (spreker 'stem') EN NOOIT EEN NAAM, ook niet in het boekje. De speler herkent ze aan hun stap.
// Bij de vierde, van de andere kant: GEEN TEKST. Geen zin van Gloop, ook niet erna en ook morgen niet. Alleen het boekje: "A hand."
// De man met de zaag zegt nog "we". Zijn eerste "I" is op dag 30. Niemand zegt vandaag "he" over iemand aan de overkant.
{
const { truus: TR, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE } = D.NAMEN_EN;

D.GESPREK.vrij25 = {
  // ---- DE OCHTEND: ze houdt je een plank voor en zegt niets
  snee: [['truus', 'Look.'], ['gloop', 'It\'s very neat.'], ['truus', 'Yeah.'], ['prul', 'High water. We warned people.'], ['truus', 'High water doesn\'t saw straight.'], ['truus', 'Come to the bridge.']],
  rondvraag: { kaat: [['kaat', 'I was asleep. For once.']], sjaan: [['sjaan', 'Who goes out to a bridge at night, hon?']], teun: [['teun', 'I had the watch. So, no. I didn\'t see...']] }, // iedereen sliep

  // ---- JIJ DRAAGT
  rek: [['truus', 'I have to drive in posts, and there\'s nothing to stand on.'], ['gloop', 'I can stretch.'], ['truus', 'That far?'], ['gloop', 'I don\'t know.']],
  plons: [['truus', 'One piece short. Hang on. I\'ll put number four back.']],
  past: [['truus', 'Five pieces missing. And you\'re five pieces long. Hold still.']],
  draag: {
    truus: { nat: 'Higher.', hoog: 'That one\'s in.', goed: 'Good back.' }, // hoog: de paal schiet recht de modder in
    teun: { nat: 'Zzz...', hoog: 'Zzz... are we flying...', goed: 'Is this the other side already? I only just...' },
    kaat: { nat: 'My hem\'s wet.', hoog: 'Eight.', goed: 'Fourteen over, fourteen back. You sagged at nine.' },
    mina: { nat: 'No! Up!', hoog: 'Higher! Mom\'s not counting!', goed: 'Again!' } },
  teunloop: [['kaat', `Tell ${TE} to keep walking.`], ['gloop', `${KA} says you may keep walking.`], ['teun', 'Did she say "may"?']],
  elf: [['kaat', 'Eleven.']], // zonder te kijken, bij Mina
  // deze twee lopen over de vier vaste stukken, waar jij onder hangt. Ze weten niet dat jij er zo in past
  half: { sjaan: [['sjaan', 'Coffee! Who takes sugar? Nobody? Then why did I bring it?']], prul: [['prul', 'This is not a bridge. We are not standing on it.']] },
  palen: [['truus', 'The posts are in. Tomorrow, the planks.'], ['gloop', 'Doesn\'t anybody want to go and look over there?'], ['truus', 'I want to have dinner.']],

  // ---- DE AVOND
  avond: [['truus', 'Tonight, number four\'s coming off again. And I can\'t keep watch. I\'ve got a thing I do, nights.'], ['gloop', 'I could go in the gap. Then it\'s finished. Then nobody has to saw.'], ['truus', '...That\'s not how people work.'], ['truus', 'Try it, though.']],
  slapenniet: [['gloop', 'Somebody\'s sawing. Very neatly.']],
  spijker: [['truus', 'Bigger nail.']] // nacht 12 overgeslagen: elke ochtend, en elke dag is hij groter
};

// ---- NACHT 12. Geen hoed. Je ziet niemand
D.GESPREK.n12_EN = {
  // iemand met iets warms
  pan1: [['stem', 'Huh? Is it finished?']],
  pan2: [['stem', 'Is it too salty? You never say, do you.']], // tien tellen, de pan staat op je. Blauwe streep, roze stipje, vlak voor je. Niet op wijzen
  panuit: [['stem', 'Where are my matches?']], // je hield te strak, de kaars waaide uit
  panweg: [['stem', 'Later, then.']], // drie oogjes
  // zwaar rechts, licht links. Eerst één haal van een zaag
  zaag1: [['stem', '...'], ['stem', 'It is finished.']],
  zaag2: [['stem', 'We had counted on another week.']],
  zaag3: [['stem', 'Soon somebody will walk over there. And then everyone will ask why we never did.']], // lang niets ervoor
  zeg: [['gloop', 'You\'re sitting on me.'], ['stem', 'We had noticed.'], ['stem', 'Are we heavy?']], // knop E. Voor de laatste zin een tijdje niets
  nogniet: [['gloop', 'It isn\'t dark yet.']]
  // van de andere kant: geen tekst
};
D.DOEL.vrij25_EN = { snee: [`Talk to ${TR}`, 'She\'s holding a plank in front of your face.'], rek: ['Be the bridge', 'Shift: stretch to the other side.'], draag: ['Carry them across', 'Hold Space: up. Let go: down. Stay on the dotted line.'], avond: [`Talk to ${TR}`, 'She\'s looking at number four.'] };
D.DOEL.n12_EN = { lig: ['Five pieces are missing', 'You\'re five pieces long.'], draag: ['', ''] };
D.BOEK.vrij25 = { vraag: { zaag: 'Who\'s sawing up the bridge?' }, weet: { zaag: { snee: `${TR}: "High water doesn't saw straight."`, prul: `${PR}: "High water. We warned people."` } },
  stap: { truus: `${TR}: heavy and slow.`, teun: `${TE}: slower and slower.`, sjaan: `${SJ}: quick, on slippers. Never still.`, prul: `${PR}: heavy on the right, light on the left.`, kaat: `${KA}: fourteen. All the same.`, mina: `${MI}: up.` } }; // wat je zelf voelde, alleen wie je droeg of boven je had
D.BOEK.n12_EN = { zout: '"Is it too salty? You never say, do you." In the dark.', af: '"It is finished." Somebody with a saw.', hand: 'A hand.' };
D.OPVANG25 = [
  { id: 'brug', wie: ['nell', 'lou'], g: [['nell', 'Would you go over there, if it was finished?'], ['lou', 'Sure. I\'m leaving tomorrow anyway.'], ['nell', 'You always say that.'], ['lou', 'And it\'s always true.']] }
];
}
// ---- toegevoegd bij het bouwen (30 december), nog niet nagelezen door de schrijver
Object.assign(D.GESPREK.vrij25, { lig: 'I\'ll lie still. And listen.', te_vroeg: D.GESPREK.vrij19.te_vroeg, eerst: 'Tilda wants to show me something. She\'s holding it in front of my face.', eerstbrug: 'Tilda\'s waiting at the bridge. She needs something to stand on.', nogmaals: [['truus', 'One more time. From the start.']], wie: [['gloop', 'Is anybody else coming?', [['(Stay put.)', 1, null], ['(Get up.)', 0, null]]]], pan: 'It\'s still dark. I could stay where I am.',
  over: { truus: [['truus', 'If I had, I wouldn\'t be asking you.']], prul: [['prul', 'We saw high water. We looked at it for a long time.']], bol: [['bol', 'I slept. The whole night, actually. First time in weeks.']], mina: [['mina', 'I wanted to stay up. Mom counted my eyes. Two closed.']], riek: [['riek', 'I don\'t see much at night, dear. Or at noon.']], wim: [['wim', 'I slept. I\'m as surprised as you are.']], hank: [['hank', 'A ridge? No, it\'s all flat here.']], dot: [['dot', 'If somebody\'s selling planks, I want to know.']], cora: [['cora', 'No. And I had money on the bridge.']], nell: [['nell', 'My plants close at night. So do I.']], lou: [['lou', 'I was singing. Quietly. To myself. So, no.']], ivo: [['ivo', 'I would\'ve heard it. I mean, not if I was asleep.']], otis: [['otis', 'I went to bed on a good move.']], vera: [['vera', 'It wasn\'t high water. It hasn\'t rained since Tuesday.']], ada: [['ada', 'A line that straight. Somebody paid attention in...'], ['gloop', '...school?'], ['ada', 'Yes. That\'s what bothers me.']], fenna: [['fenna', 'I heard sawing. I thought it was Joe snoring.']], joop: [['joop', 'I snore. I know.']] } });
D.KNOP25 = { rek: 'stretch across', vast: 'hold tight', los: 'let go', zeg: 'say something', op: 'get up', lig: 'lie down in the gap', overslaan: 'get up' };
Object.assign(D.DOEL.vrij25_EN, { brug: [`Go with ${D.NAMEN_EN.truus} to the bridge`, 'On the east side.'], mina: ['Throw her up', 'Hold tight when she lands.'], stil: ['Hold still', 'There\'s somebody right above you.'], brugavond: ['Lie down in the gap', 'Five pieces are missing. You\'re five pieces long.'] });
D.SLOT25 = ['That was day 25.', 'The bridge was finished, for one night.']; D.SLOT25_NIET = ['That was day 25.', 'Somebody sawed off number four again.'];
