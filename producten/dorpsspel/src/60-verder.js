// Het titelscherm: verder spelen, opnieuw beginnen, en proefknoppen om een stuk over te slaan. Bewaren zelf staat in 62-bewaren.js.
(() => {
  const M = D.motor, { S, w, wie } = M, $ = id => document.getElementById(id);
  // het spel is begonnen en iedereen is uitgepraat, op de eerste ochtend
  D.vanaf0 = () => { const o = D.bewaar.instel, was = o?.aan; if (o) o.aan = false; try { nul(); } finally { if (o) o.aan = was; } }; // het doorspoelen zelf hoeft niet bewaard
  const nul = () => { D.film.start(() => {}); D.film.klaar(); if (S.fase !== 'spel') D.begin(); for (let n = 0; D.praatNu() && n < 90; n++) { D.praatNu().n = 999; D.doeE(); D.stap(1 / 30); } };
  // sla dag 1 en 2 over. Zet alles klaar zoals het is als je die gewoon gespeeld hebt, en meteen met een doel
  D.verder = () => {
    D.vanaf0();
    w.kapot.slice(0, 3).forEach(k => { k.gemaakt = true; k.ding.weg = false; Object.assign(k.ding, { c: k.heel, x: k.hx, y: k.hy }); if (k.lamp) k.lamp.uit = false; });
    S.lamp = 2; S.slijm = 5; S.schoon = true; S.gezakt = 1; S.kraam = ['plakplank', 'plakplank']; S.dekenweg = 1; S.dag = 3; S.ballon = []; S.fx = []; S.gemaakt = { plakplank: 1 };
    S.los = S.los.filter(d => d.id !== 'lantaarn'); S.los.filter(d => d.id === 'kip').forEach((d, i) => Object.assign(d, { x: w.hok[0] + w.hok[2] / 2 - 14 + i * 8, y: w.hok[1] + w.hok[3] / 2 - 6 + i % 2 * 12, dak: 0, bij: null, soort: null }));
    ['brief', 'weet', 'deken', 'spijkers', 'tien', 'avond'].forEach(k => { S.boek[k] = 1; }); Object.assign(wie.truus, { hart: 2 }); Object.assign(wie.kaat, { hart: 2 }); Object.assign(wie.mina, { hart: 2 }); Object.assign(wie.sjaan, { hart: 1 });
    M.wakker([['truus', 560, 440], ['bol', 528, 446], ['sjaan', 598, 446]], 560, 500); M.naar('bol3'); S.tijd = 520;
  };

  // ---- wat vooraf ging: drie regels, dan het spel. Alleen feiten die je gezien of gehoord zou hebben
  D.VOORAF = {
    d3: ['Het dorp werd vernield, en iedereen zag jou. Jij sliep in de grot.', 'Overdag maak je heel wat kapot is. Op het oogstfeest stemmen ze of je mag blijven.', '\'s Nachts leende je de hoofddoek van Truus. Als Truus mocht je de herberg wel in.'],
    d5: ['Bol sliep nooit door: om vier uur \'s nachts geeft hij brood door zijn luik.', 'Jij leende zijn muts en wanten, en deed het een nacht voor hem.', 'In zijn boek stond een klant met veertig potten. Bol praat er liever niet over.'],
    n3: ['Het karrenpad is vrij, en je bent op de akkers geweest.', 'In de herberg wordt vanavond gestemd. Kinderen mogen er niet bij.', 'Mina wil weten wat haar moeder daar zegt. Jij past overal onderdoor.'],
    d6: ['Je leende de strik van Mina en zat bij de stemming onder de tafel.', 'Vijf bonen waren zwart, één was wit. Prul zei het andersom.', 'Kaat bracht je aan de hand naar huis. Ze dacht dat je Mina was.'],
    d7: ['In de grot ligt nog de afdruk van jouw buik, met kaarsvet ertegenaan.', 'Je lag er dus echt, die nacht. Bijna niemand wil het geloven.', 'De molen van Teun staat stil. Hij mist een zeil.'],
    n4: ['Jij hing als vierde zeil aan de molen, en Teun kan weer malen.', 'Door de kijker leerde je zes mensen kennen aan hoe ze bewegen.', 'Teun moet vannacht waken. Hij heeft er zelf niet veel vertrouwen in.'],
    d8: ['Je waakte een nacht met de pet van Teun op, en keek door zes ramen.', 'Er brandde licht in het dichte pand. Bobbel sleepte je deken weg.', 'De brug wacht op een beugel. Die smeedt Truus, en ze komt een hand tekort.'] };
  const dicht = () => { if (!D.vooraf.aan) return; D.vooraf.aan = false; $('vooraf').hidden = true; M.klank.kies?.(); S.sinds = 0; S.wijs = 14; };
  D.vooraf = { aan: false, dicht, open: k => { const l = D.VOORAF[k]; if (!l || S.fase !== 'spel') return; $('voorafregels').replaceChildren(...l.map(t => { const p = document.createElement('p'); p.textContent = t; return p; })); $('vooraf').hidden = false; D.vooraf.aan = true; } };
  $('voorafdicht').onclick = e => { e.target.blur(); dicht(); };

  // ---- de knoppen
  const NAAM = { d5: 'Dag 5', n3: 'Nacht 3', d6: 'Dag 6', d7: 'Dag 7', n4: 'Nacht 4', d8: 'Dag 8', d9: 'Dag 9', n5: 'Nacht 5', d10: 'Dag 10', n6: 'Nacht 6' }, nieuw = $('beginknop').onclick;
  const weg = () => { M.klank.start(); document.activeElement?.blur(); $('begin').hidden = true; };
  let ja = null; const klaar = () => { ja = null; $('zeker').hidden = true; $('beginblok').hidden = false; };
  // is er iets bewaard, dan eerst even vragen
  const vraag = (kop, f) => { if (!D.bewaar.er()) return f(); ja = f; $('zekerkop').textContent = kop; $('beginblok').hidden = true; $('zeker').hidden = false; $('zekernee').focus(); };
  $('zekernee').onclick = () => { klaar(); $('beginknop').focus(); }; $('zekerja').onclick = () => { const f = ja; klaar(); D.bewaar.wis(); f?.(); };
  const start = k => { weg(); D.verder(); if (k !== 'd3') D.sprong[k](); D.vooraf.open(k); };
  $('verderknop').onclick = () => vraag('Beginnen bij dag 3?', () => start('d3'));
  // fout: er was iets bewaard, maar het wilde niet meer open
  D.titel = fout => { const r = D.bewaar.er(), b = $('beginknop'); $('opnieuwknop').hidden = !r; $('beginwaar').hidden = !r && fout !== 'niets'; $('beginwaar').textContent = r ? r.waar.join(', ') : 'Je bewaarde spel ging niet meer open. Sorry.'; b.textContent = r ? 'Verder spelen' : 'Spelen';
    b.onclick = r ? () => { weg(); if (!D.bewaar.laad()) { $('begin').hidden = false; D.titel('niets'); } } : nieuw; $('opnieuwknop').onclick = () => vraag('Opnieuw beginnen?', nieuw);
    const l = Object.keys(D.sprong || {}); l.sort((a, c) => (Object.keys(NAAM).indexOf(a) + 99) % 99 - (Object.keys(NAAM).indexOf(c) + 99) % 99); $('proef').replaceChildren(...l.map(k => { const q = document.createElement('button'); q.textContent = NAAM[k] || k; q.onclick = () => vraag(`Beginnen bij ${(NAAM[k] || k).toLowerCase()}?`, () => start(k)); return q; })); $('proef').hidden = !l.length; };

  // deze vensters gaan voor alle andere toetsen
  addEventListener('keydown', e => { const k = e.key.toLowerCase(), ok = k === 'e' || k === ' ' || k === 'enter', stop = () => { e.preventDefault(); e.stopImmediatePropagation(); };
    if (D.vooraf.aan) { if (ok || k === 'escape') { stop(); if (!e.repeat) dicht(); } else if (k !== 'm' && k !== 'f') stop(); return; }
    if (!$('zeker').hidden && !$('begin').hidden) { if (k === 'tab') return; stop(); if (e.repeat) return; if (k === 'escape') $('zekernee').onclick(); if (/^arrow|^[ad]$/.test(k)) (document.activeElement === $('zekerja') ? $('zekernee') : $('zekerja')).focus(); if (ok) (document.activeElement === $('zekerja') ? $('zekerja') : $('zekernee')).onclick(); return; }
    if (!$('begin').hidden && S.fase === 'titel') { const l = [...$('beginblok').querySelectorAll('button')].filter(q => q.offsetParent), i = l.indexOf(document.activeElement); if (/^arrow/.test(k)) { stop(); l[(i + (k === 'arrowdown' || k === 'arrowright' ? 1 : -1) + l.length) % l.length].focus(); } else if (ok && i > 0) { stop(); if (!e.repeat) l[i].onclick(); } } }, true);
})();
