// DAG 21, VRIJ: de dag na het dictee, 26 december. Niets moet. Geen raadsel, geen vraag in het boekje, geen melding. Inhoud: inhoud/bouwklaar/VRIJE-DAG-20.md, deel 6 tot 8, en N10.md dag 20. Laden NA engels/dag-20-en.js. Nog niet gezien door Thijs.
// Heel deze dag hangt aan "nacht 10 gespeeld". Is die nog open, gebruik dit bestand dan niet: het is dan gewoon weer een dag met een dictee om negen uur.
// Bun zegt één keer "really": hij heeft dus niet goed geslapen. Niet uitleggen. Piffle houdt bij "there is no light" zijn handschoen strak.
// Alleen beeld, nooit tekst: het lege vak in het boekje, Sal en haar gordijn aan de rivierkant, Riek met haar duim, blikken naar zakken en hoeden.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, riek: RI, joop: JO } = D.NAMEN_EN;

D.GESPREK.vrij21 = {
  // ---- IEDEREEN ZEGT GOEDEMORGEN, ballonnen
  morgen: { truus: 'Morning.', bol: 'Good morning, Gloop!', kaat: 'Good morning.', mina: 'Morning! I got here first.', prul: 'Good morning. We say that to everybody.', sjaan: 'Morning, hon. Did you sleep?', teun: 'Good morning. I think it\'s still...', riek: 'Good morning, dear.', joop: 'Morning.', fenna: 'Good morning. Nice, calm river.', wim: 'Good morning. Next.', ada: 'Good morning, Gloop.' },
  // wie je vannacht aanwees groet kort, in plaats van hierboven. Wim zegt niets als in nacht 9 zijn kast open ging
  groet: { prul: 'Good morning. We are in a hurry.', bol: 'Hi. I... hi.', wim: 'Hi. Next.', fenna: 'Hi. I have to get back.', sjaan: 'Morning. Didn\'t you have to be somewhere?', kaat: 'Hi. I\'m counting.', mina: 'Hi. I\'m not talking right now.', truus: 'Hi.', joop: 'Wind\'s turning.', teun: 'Hi. I was just...' },

  // ---- ADA, voor de school
  streng: [['bol', 'That was a lovely evening, Miss Ada. You were strict! But I slept really well, now that we know it was nobody.'], ['ada', 'Last night?'], ['bol', 'Yes. When you... well. You were there.']],
  strengdoor: [['bol', 'I have to go. My rolls are getting soft.']], // je houdt hem nog even aan, met zijn mand
  stomp: [['ada', 'I always sharpen it before I go to bed. And now it\'s blunt.'], ['gloop', 'Sorry.'], ['ada', 'What for?'], ['gloop', 'That it\'s blunt.']],
  leg: { voor: [['gloop', 'Ten sheets. One\'s a little wet.']], ja: [['gloop', 'In a neat pile. Goodbye, sheets.']], nee: [['gloop', 'They\'re pretty comfortable in there.']] },
  terug: [['ada', 'There were ten sheets of paper on my doorstep. I graded them. All ten.'], ['gloop', 'Were there a lot of mistakes?'], ['ada', `Nineteen. Not one in ${JO}'s. I never would have guessed.`]],
  gehouden: [['ada', 'Ten sheets of paper are missing. I don\'t need to know where they are.'], ['gloop', 'Do you miss them?'], ['ada', 'I would have liked to see them.']],
  // HET GESPREK VAN DE DAG. Eerst een stilte. Bij "You know that g" kijkt ze niet op
  hoop: [['ada', 'I\'d hoped it was one of them.', [['Why?', 1, 'Then I\'d have kept them after school. And that would have been that.'], ['You know that g.', 1, 'I know so many of them. That\'s my job.'], ['(Sit down next to her.)', 1, 'You\'re sitting on my coat. Never mind. Stay there.']]]],

  // ---- OP HET PLEIN
  nul: [['kaat', 'Ten people, and zero. That never comes out to zero.'], ['gloop', `Did you count ${RI}, too?`], ['kaat', 'Eleven, then. Eleven times nobody. I\'ve never had that much nobody in one room.']],
  zienstaan: [['gloop', 'Do you believe me now?'], ['kaat', 'I saw you standing there. I still say that.'], ['kaat', 'I just don\'t say it so loud anymore.']], // voor haar laatste zin zet ze de emmer neer
  geenlicht: [['prul', 'There is no light on the other side. In case anyone thinks so.'], ['gloop', 'I was looking at the duck.'], ['prul', 'Then we agree.']],
  luik: [['bol', 'The hatch is open again. There were four of them last night, right away.'], ['gloop', 'Were they mad?'], ['bol', 'No. They left one coin too many, actually.']], // alleen als Bun in nacht 8 de schuld kreeg
  gezeten: [['mina', 'Miss Ada sat down yesterday. Just like that. In the middle of the lesson.'], ['gloop', 'Maybe she was tired.'], ['mina', 'When we\'re tired, we have to stand up.']], // alleen als Ada in nacht 10 moest gaan zitten
  vraagteken: { bol: 'I\'ve got a question mark. I don\'t know what the question is, actually.', kaat: 'A question mark, next to me. I put it there myself.', sjaan: 'A question mark? For me? Does that surprise you?', fenna: 'A question mark. They don\'t bother you on the water.', wim: 'A question mark. That\'s what I write, too, when I don\'t know.', truus: 'A question mark. Crooked thing.', joop: 'Question mark. Like a fishhook.', teun: 'There\'s something after my name. I was going to ask what...', mina: 'I got a question mark! That sounds kind of dangerous, right?' },

  // ---- KLUSSEN. Kun je ook laten
  eieren: [['kaat', 'You do that side. Count out loud.'], ['gloop', 'One.'], ['kaat', 'One. Two.'], ['gloop', 'You skipped mine.'], ['kaat', 'No. I had that one. Keep going.']],
  eierenklaar: [['kaat', 'Seventeen. And you?'], ['gloop', 'Seventeen.'], ['kaat', 'Then it can come out right.']],
  klokspel: [['mina', 'I\'m the bell thing now. You pull.'], ['mina', 'Bong. What were you looking at, up there?'], ['gloop', 'Nothing.'], ['mina', 'For that long?']],
  vissen: [['joop', 'Calm water.'], ['gloop', 'Yeah.'], ['joop', 'Sit a while.']], // hij kijkt niet naar de overkant
  koppen: { weet: [['hank', 'Two cups. One\'s mine. Or both are. I\'m no good at counting.']], half: [['hank', 'Two cups. In case somebody comes by.']], niets: [['hank', 'One cup. I counted it twice.']] }, // je keuze van dag 5
  boom: [['gloop', 'The tree\'s still on the path.']], // bij de rivier. Er loopt niemand meer

  // ---- DE AVOND: een stoel. Tilda, dan Ada, dan wie je het meest hielp. Veel tijd ertussen
  stoel: [['gloop', 'My crate\'s gone.'], ['sjaan', 'Did you still have plans for it?'], ['gloop', 'No. Whose is that?'], ['sjaan', 'See anyone else?', [['Just the duck.', 1, 'Has the duck ever asked for a chair?'], ['Can I drip on it?', 1, 'Why do you think it\'s outside?'], ['(Sit down.)', 1, 'Comfortable, hon? Then I\'ll leave the door open.']]], ['gloop', 'I forgot to ask if I could come in.']],
  stoep: [['truus', 'It\'s crooked.'], ['gloop', 'The chair?'], ['truus', 'Yeah. Stay put. Then nobody notices.']],
  erbij: { bol: [['bol', 'I\'m only staying a minute.'], ['gloop', 'You brought a pillow.'], ['bol', 'Yeah. For the minute.']], kaat: [['kaat', `I'm not sitting down. I'm just waiting until ${MI}'s tired.`]], mina: [['mina', 'She said that before, too. Don\'t tell her, then I can stay up.']],
    ada: [['gloop', 'Should I get you...'], ['ada', '...a chair? No. Thank you. I\'m fine.'], ['gloop', 'You\'re sitting in the grass.'], ['ada', 'Half of me. Don\'t look.']] },
  nogvijf: [['kaat', 'Well. Just for a minute, then.']], // na een hele tijd staan. Ze blijft
  blijf: { bol: 'Just one more minute.', kaat: 'I\'m fine standing up.', ada: 'Don\'t look.' }
};
D.DOEL.vrij21_EN = {
  blaadjes: ['Bring back the ten sheets', 'They\'re still in your belly. Or keep them.'], ada: ['Talk to Ada', 'She\'s outside the school, holding her pencil.'], kaat: [`Talk to ${KA}`, 'She\'s by the well, counting on her fingers.'], prul: [`Talk to ${D.NAMEN_EN.prul}`, 'He\'s on the square, with his back to the river.'],
  stoel: ['Go to the inn', 'The door\'s open.'], zit: ['Stay where you are', 'As long as you like. Your place is right here.']
};
D.VOORAF_D21_EN = ['Last night, as Ada, you gave the dictation. Ten sheets, and nobody makes a g like that.', 'Ada doesn\'t know a thing. Her pencil is blunt.', 'The ten sheets are still in your belly.'];
}
// ---- toegevoegd bij het bouwen (30 december), nog niet nagelezen door de schrijver
D.GESPREK.vrij21.te_vroeg = D.GESPREK.vrij19.te_vroeg; D.GESPREK.vrij21.eerst = 'I\'ve still got ten sheets of paper in my belly.'; D.GESPREK.vrij21.slapenniet = [['gloop', 'Tomorrow, nine o\'clock.']];
D.KNOP21 = { blad: 'the ten sheets', stoel: 'the chair by the door', zit: 'sit down' };
D.BOEK.vrij21 = { vraag: {}, weet: {} };
D.SLOT21 = ['That was day 21.', 'My crate is gone. There\'s a chair now.']; D.SLOT21_BINNEN = ['That was day 21.', 'There\'s a chair by the door of the inn. It\'ll still be there tomorrow.']; D.SLOT21_NIET = ['That was day 21.', 'The dictation is tomorrow, nine o\'clock.'];
