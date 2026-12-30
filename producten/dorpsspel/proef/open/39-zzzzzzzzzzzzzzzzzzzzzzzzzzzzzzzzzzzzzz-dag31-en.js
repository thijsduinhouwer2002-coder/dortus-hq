// Versie D, dag 31: hints en losse zinnen in de vorm van dag 2 tot en met 30. De verhaallijn zelf staat in src/39-werkdagen9ze-en.js (vrij31, feest_EN)
// Nieuwe zinnen van 30 december, de schrijver heeft ze nog niet nagelezen. Een hint zegt nooit bij wie het laatste steentje hoort.
if (D.GESPREK.vrij31 && D.DAG30_EN) {
const Y = D.DAG23_EN, V = D.GESPREK.vrij31;
D.DAG31_EN = {
  ding: { d31stoel: 'I\'ve got a chair of my own. It\'s got a cushion.' },
  // eerst wat iedereen zegt, daarna iets van jullie samen, als je ooit hielp
  los: Object.defineProperties({}, Object.fromEntries(Object.keys(V.hoi).map(id => [id, { enumerable: true, get: () => [V.hoi[id], ...D.vrij31?.geholpen?.(id) ? [V.hielp[id]] : []] }]))),
  hint: { rond: 'I can walk around as long as I like. When I\'m ready, there\'s a chair with a pink cushion.', buiten: 'The door\'s open.',
    buik: 'I walk along the table with A and D, and put it down with E. Who made this? Who sewed it? Who sold it?', wissel: 'With W and S I can take something else out of my belly.', klaar: 'If I don\'t know, I can go back to my own chair and say that\'s all.',
    wie: 'It\'s my last stone. I can put it down in front of somebody, on the crate, or by my own chair. I can also look past the table.', zeg: 'I can still take it back, if I walk away.', loop: 'Some of them are still sitting. I can go and ask one of them.', moss: 'I could just go and stand there, too.' }
};
Object.defineProperty(Y.vraag, 31, { enumerable: true, get: () => D.vrij31?.staat?.() ? D.BOEK.vrij31.vraag.stem : '' });
}
