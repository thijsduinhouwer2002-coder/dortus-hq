// DOORSTUREN (dialoog/ronde3-zinnen.js en ronde4-zinnen.js, 27 december). Thijs: een middenweg, "gewoon op de handige momenten". Een roddel of iets wat iemand zag, nooit een opdracht
// Wanneer een zin nog klopt staat in 88-doorsturen.js. Niemand noemt een dader
{
const { truus: TR, bol: BO, kaat: KA, prul: PR, sjaan: SJ, dot: DO } = D.NAMEN_EN;
D.DOORSTUUR_EN = {
  // Kate, de kolen op dag 2: eerst helpen, dan hoor je het. vraag vervangt haar eerste zin, klaar komt helemaal achteraan
  kool: { vraag: [['kaat', 'I did hear somebody on the path this morning. But my cabbages are drying out.'], ['kaat', 'Help me water them, and I\'ll tell you.']],
    klaar: [['kaat', 'All right. This morning. First I heard a cart.'], ['kaat', 'And then somebody yawning, all the way up the path.']] },
  // dag 1, na het bedankje
  bol: [['bol', `There are feathers all over the ground here. ${KA}'s the only one with chickens.`]],
  kaat: [['kaat', `You say it wasn't you? Then ask ${PR} who was where. He had the stage. He could see everybody.`]],
  mina: [['mina', `Now it needs a new candle. ${DO} sells all kinds.`], ['mina', 'She knows exactly who buys what. But you have to ask nicely, or she gets nervous.']],
  sjaan: [['sjaan', `${TR} hasn't said a word about the party, hon. She never says much. But this is a different kind of quiet.`]],
  prul: [['prul', 'Otis watched us fall. He enjoyed it. From behind that checkerboard, he sees everything.']],
  // dag 2, na een vraag
  bolmeel: [['bol', `Ask ${KA}. She's up before six, and nothing gets past her gate.`]],
  riekknoop: [['riek', `${SJ} gets sacks like that at the inn, dear. You should hear her curse at the knots.`]],
  minakat: [['mina', 'It sleeps all day, somewhere by the fields. If you find it, don\'t wake it up. It holds a grudge.']],
  truusknoop: [['truus', 'I carry iron. Ask somebody who carries sacks.']],
  prulvroeg: [['prul', `${BO} is up long before nine. We have never asked him why.`]],
  // dag 3, na het bedankje
  dot: [['dot', 'Nell came in this morning. She wanted a new latch for the graveyard gate.'], ['dot', 'I didn\'t dare ask what happened to the old one.']],
  dothok: [['dot', `${KA} bought rope this morning. For her henhouse, she said. She already has a padlock, doesn't she?`]],
  truus: [['truus', 'Somebody was hammering this morning, up the road to the cave.'], ['truus', 'Badly. It hurt to listen to.']],
  // roddels zonder doel, op dag 2. Een keer
  roddel: { sjaanvroeg: [['sjaan', `${PR} stayed until closing last night, hon. Everybody wanted to hear that speech again. He loved it.`]], prulnacht: [['prul', `${SJ} says it is terrible, what happened. She has never sold so much cider.`]] }
};
}
