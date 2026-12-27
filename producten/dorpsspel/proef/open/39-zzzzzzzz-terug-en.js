// Versie 15: wat je doet komt terug. Een keuze van gisteren hoor je vandaag van een ander, en elke avond hoort Gloop door zijn plafond hoe het dorp over hem denkt.
// Het verhaal splitst nergens, alleen de reactie verschilt. Geen punten, geen stand
{
const { truus: TR, kaat: KA, mina: MI } = D.NAMEN_EN;
D.TERUG_EN = {
  // DAG 1. Tilda wil weten van wie je het hebt. Vervangt de eerste zin van KAARS1_EN.na.truus_laatst
  naam: { knop: `Did you come in after ${KA}?`, zeg: ['gloop', `I heard you came in after ${KA}.`], wie: ['truus', 'Who told you that?'], kaat: [`${KA} told me.`, 'Of course she did.'], stil: ['I can\'t say.', 'Hm. All right.'] },
  // DAG 2 (of 3). Kate
  naamkaat: [['kaat', `You gave ${TR} my name. She hasn't said a word to me since.`], ['gloop', 'She asked who told me.'], ['kaat', 'Then you say you can\'t say. People do that here.']],
  naamstil: [['kaat', `${TR} came by. She wanted to know who'd been talking about her.`], ['kaat', 'So you didn\'t give her my name. Thank you.']],
  // Kate, als je Mina aan het hek de schuld gaf en het nooit goedmaakte
  kaatmina: [['kaat', `${MI} wouldn't eat last night. Because of what you said at my gate.`], ['gloop', 'Is she outside?'], ['kaat', 'By the pond. Ask her something this time. Don\'t tell her something.']],
  // Mina, als je haar op dag 1 de schuld gaf. boos: het is nooit goedgemaakt
  minaboos: [['mina', 'Did you ask everybody this time? Or are you just picking someone again?', [['I\'m asking first now.', 1, 'Good. Then ask.'], ['I\'m sorry.', 1, 'Okay. But I\'m still a little mad.']]]],
  minagoed: [['mina', 'I\'m not mad anymore. I checked this morning.']],
  // DE AVONDEN, in zijn hol onder de herberg. Eerst een zin van Gloop, alleen op dag 1
  plafond: ['gloop', 'I can hear the inn through my ceiling.'],
  avond1: {
    mina: [['bol', `He said it was ${MI}. She's nine.`], ['sjaan', `And ${KA}?`], ['bol', 'She hadn\'t decided how to vote yet. Now she has.']],
    kippen: [['bol', `${KA} has all three chickens back.`], ['sjaan', 'I know, hon. She still says she saw him in the square.'], ['bol', 'So how is she going to vote?'], ['sjaan', 'She wants to count the chickens again first.']],
    anders: [['sjaan', 'Thirty days is a long time to make up your mind.'], ['bol', `${KA} made up hers this morning. She's still missing chickens.`], ['sjaan', 'Then he\'d better find them, hon.']]
  },
  avond2: {
    kool: [['sjaan', `${KA}'s cabbages are soaking wet, and she won't say how.`], ['bol', 'She says they used a bucket.'], ['sjaan', 'So is she voting for the bucket, hon?']],
    bak: [['sjaan', 'You let him into your bakery?'], ['bol', 'He was a big help. I stood by the window, in case somebody looked in.'], ['sjaan', 'So he can help you, but nobody can know. How are you going to vote, hon?'], ['bol', 'I have to check on my oven.']],
    anders: [['bol', 'What are people saying about the vote?'], ['sjaan', 'Today? That it\'s awfully quiet, hon. They don\'t trust quiet.']]
  },
  avond3: {
    stil: [['bol', 'His door still doesn\'t close.'], ['sjaan', 'I know, hon. I can see it from here.'], ['bol', 'Shouldn\'t somebody help him?'], ['sjaan', 'You go first, hon.']],
    gelogen: [['bol', `${KA} asked him where his blanket was. He said he didn't know.`], ['sjaan', 'And did he?'], ['bol', 'She thinks so. She was starting to come around. Now she\'s not so sure.']],
    deur: [['bol', 'His door is back on.'], ['sjaan', `Good. ${MI} asked me if slimes get cold.`], ['bol', `What did ${KA} say?`], ['sjaan', 'That it\'s no reason to let him stay. But she said it quietly, hon.']],
    eerlijk: [['sjaan', `${KA} says he told her the truth today. Even though it made him look bad.`], ['bol', 'What did she say about the vote?'], ['sjaan', 'Nothing. For her, that\'s a lot, hon.']],
    anders: [['bol', 'He asked half the village who took his hinge.'], ['sjaan', 'He asked me twice, hon.'], ['bol', 'Is that good or bad?'], ['sjaan', 'Depends who he blames.']]
  }
};
}
