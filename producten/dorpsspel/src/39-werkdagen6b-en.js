// Bron: gesprekken/engels/speurspel-en.js, het laatste stuk. Gebruikt door 46-w1-zoek.js
if (D.RAAR) {
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE } = D.NAMEN_EN;
// HET STEENTJE: wie het gisteravond kreeg, kun je vandaag één extra vraag stellen. Drie per verdachte, op volgorde.
// Gewone dingen over diegene, nooit een aanwijzing. Ze passen op elke dag vanaf dag 3. Bij jezelf: een gedachte, geen gesprek.
D.STEEN_KNOP = 'Ask one more question';
D.STEEN = {
  truus: [
    [['gloop', 'What do you do after work?'], ['truus', 'Sit.'], ['gloop', 'And then?'], ['truus', 'Sleep. It\'s a good system.']],
    [['gloop', 'Did you always want to be a blacksmith?'], ['truus', 'No. I wanted to be taller.'], ['truus', 'My father needed help, so I helped. Then I was good at it.']],
    [['gloop', 'Is there anyone here you don\'t trust?'], ['truus', 'Anyone who says "trust me."'], ['gloop', 'Who says that?'], ['truus', `${PR}. On four posters.`]]],
  bol: [
    [['gloop', 'What are you most afraid of?'], ['bol', 'Moths. And geese. And saying the wrong thing, like now.']],
    [['gloop', 'Why did you become a baker?'], ['bol', 'Bread doesn\'t talk back. And if it goes wrong, you can eat the evidence.'], ['bol', 'Not that I have evidence. That sounded bad.']],
    [['gloop', 'Did you ever tell a lie?'], ['bol', `Once. ${KA} asked me if I liked her pumpkin soup. That was six years ago, and I still get it every fall.`]]],
  kaat: [
    [['gloop', 'Do you ever take a day off?'], ['kaat', 'Who would feed the chickens? You? You\'d swallow them.'], ['gloop', 'I\'d spit them out again.'], ['kaat', 'That\'s what worries me.']],
    [['gloop', `What was ${MI} like when she was little?`], ['kaat', 'Louder. She bit the doctor. Twice, because he came back.']],
    [['gloop', 'When was the last time you laughed?'], ['kaat', `Last week. ${BO} said hello to a scarecrow, and then he waited for an answer.`]]],
  prul: [
    [['gloop', 'Why do you always say "we"?'], ['prul', 'It makes us feel less alone in the town hall.'], ['prul', 'Please do not write that down.']],
    [['gloop', 'What\'s the hardest part of being mayor?'], ['prul', 'The chain. It pulls our head forward, so we always look sorry.']],
    [['gloop', 'What would you do if you weren\'t the mayor?'], ['prul', 'Sing, perhaps. We were in a choir once. They asked us to hum.']]],
  sjaan: [
    [['gloop', 'What\'s the strangest thing anyone ever ordered?'], ['sjaan', 'Hot water with nothing in it. And do you know who, hon? The mayor. He called it "the usual."']],
    [['gloop', 'Do you ever get tired of people?'], ['sjaan', 'Every night at ten. And every morning I open the door again. Isn\'t that stupid?']],
    [['gloop', 'Who still has to pay you?'], ['sjaan', `Do you have an hour? ${BO}, Lou, and a man who said he\'d be right back. That was in spring.`]]],
  gloop: [
    [['gloop', 'What if it was me? I\'d want to know.']],
    [['gloop', 'I don\'t snore. How would I know that, though?']],
    [['gloop', 'I looked at my own tracks today. They\'re just tracks.']]]
};
}
