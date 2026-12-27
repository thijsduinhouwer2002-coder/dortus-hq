// Versie 14: elke dag komt uit de vorige. Op dag 1 krijgt Gloop werk in de smidse, en iemand anders niet. Dat werkt door tot dag 3. Niets hiervan is een aanwijzing op het bord
D.OORZAAK_EN = {
  // dag 1, zodra Gloop bij Tilda werkt. Eerst roept hij het als je langsloopt, daarna kun je hem erop aanspreken
  roept: 'She gave you a job? Just like that?',
  ivo: [['ivo', 'She gave you a job? Just like that?'], ['gloop', 'Until the vote.'], ['ivo', 'Great. I mean, good for you.']],
  ivona: [['gloop', 'Until the vote.'], ['ivo', 'Great. I mean, good for you.']], // je hoorde hem al roepen
  // dag 3, bij de deur. Alleen als je op dag 2 hoorde waar je deken lag
  deur: [['gloop', 'First my blanket ends up in the square. Now my door won\'t close.'], ['gloop', 'If something happens tonight, how do I prove I was in bed?']],
  // dag 3, als hij toegeeft. Komt na "she says there's no work"
  bekent: [['ivo', 'I\'ve been asking her for a year. You got in on your first day.'], ['ivo', 'So when I needed a hinge, I took yours.']]
};
