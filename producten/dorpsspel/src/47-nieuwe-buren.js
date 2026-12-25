// Vijf bewoners erbij: Dot, Ivo, Otis, Lou en Nell. Ze staan er vanaf dag 1 en groeten alleen terug, net als de rest in 46-w3-wandel.js.
// Hun figuren komen uit 31-mensen-dotivo.js en 31-mensen-oln.js. zegt: [ochtend, na de kring, dag 2]. De zinnen zijn een voorstel.
(() => {
  const P = D.land.PLEK;
  D.damtafel.zet(928, 430);
  Object.assign(D.BUREN, {
    dot: { x: P.dot[0] - 20, y: P.dot[1] + 16, r: 'onder', zegt: ['Morgen, Gloop. Alles te koop, behalve wat je nodig hebt.', 'Drie bezems verkocht. Betaald heeft nog niemand. Niet dat ik tel.', 'Morgen. Zo staat het recht. Nee, zo.'] },
    ivo: { x: P.schroot[0] - 46, y: P.schroot[1] + 12, r: 'rechts', zegt: ['Hoi. Ik kan dit allemaal maken. Denk ik.', 'Dat dak doe ik zo. Als ik de goede hamer had.', 'Hoi. Dit moest krom. Echt.'] },
    otis: { x: 908, y: 430, r: 'rechts', damt: 1, zegt: ['Morgen. Ik sta voor. Ik sta ook achter.', 'Slechte zet. Van mij, dit keer.', 'Morgen. Weer van mezelf verloren.'] },
    lou: { x: 762, y: 898, r: 'onder', zegt: ['Morgen, Gloop. Ik vertrek morgen.', 'In het vorige dorp beet de burgemeester. Hier valt het mee.', 'Morgen. Nee, vandaag niet. Morgen vertrek ik.'] },
    nell: { x: 786, y: 162, r: 'rechts', links: 1, zegt: ['Morgen, Gloop! Let niet op de rozenstruik, die heeft een bui.', 'De viooltjes zijn geschrokken. Ik praat ze er wel doorheen.', 'Morgen! Kijk, ze staan alweer rechtop.'] }
  });
  Object.assign(D.TALEN.en.zinnen, {
    'Morgen, Gloop. Alles te koop, behalve wat je nodig hebt.': 'Morning, Gloop. Everything for sale, except what you need.', 'Drie bezems verkocht. Betaald heeft nog niemand. Niet dat ik tel.': "Sold three brooms. Nobody's paid yet. Not that I'm counting.", 'Morgen. Zo staat het recht. Nee, zo.': 'Morning. There, straight. No, there.',
    'Hoi. Ik kan dit allemaal maken. Denk ik.': 'Hey. I could fix all this. Probably.', 'Dat dak doe ik zo. Als ik de goede hamer had.': "I could do that roof. If I had the right hammer.", 'Hoi. Dit moest krom. Echt.': "Hey. It's meant to be bent. Really.",
    'Morgen. Ik sta voor. Ik sta ook achter.': "Morning. I'm winning. I'm also losing.", 'Slechte zet. Van mij, dit keer.': 'Bad move. Mine, this time.', 'Morgen. Weer van mezelf verloren.': 'Morning. Lost to myself again.',
    'Morgen, Gloop. Ik vertrek morgen.': "Morning, Gloop. I'm leaving tomorrow.", 'In het vorige dorp beet de burgemeester. Hier valt het mee.': 'In the last village, the mayor bit people. This is fine.', 'Morgen. Nee, vandaag niet. Morgen vertrek ik.': "Morning. No, not today. I'm leaving tomorrow.",
    'Morgen, Gloop! Let niet op de rozenstruik, die heeft een bui.': "Morning, Gloop! Don't mind the rosebush, she's in a mood.", 'De viooltjes zijn geschrokken. Ik praat ze er wel doorheen.': "The violets had a fright. I'll talk them through it.", 'Morgen! Kijk, ze staan alweer rechtop.': 'Morning! Look, standing up again already.'
  });
})();
