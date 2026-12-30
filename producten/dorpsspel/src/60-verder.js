// Het titelscherm: verder spelen, opnieuw beginnen, en proefknoppen om een stuk over te slaan. Bewaren zelf staat in 62-bewaren.js.
(() => {
  const M = D.motor, { S, w, wie } = M, $ = id => document.getElementById(id);
  // het spel is begonnen en iedereen is uitgepraat, op de eerste ochtend
  D.vanaf0 = () => { const o = D.bewaar.instel, was = o?.aan; if (o) o.aan = false; try { nul(); } finally { if (o) o.aan = was; } }; // het doorspoelen zelf hoeft niet bewaard
  const nul = () => { D.film.start(() => {}); D.film.klaar(); if (S.fase !== 'spel') (D.beginoud || D.begin)(); S.nieuwbegin = 0; for (let n = 0; D.praatNu() && n < 90; n++) { D.praatNu().n = 999; D.doeE(); D.stap(1 / 30); } };
  // de oude dag 3: alleen nog voor oude bewaringen, tests, en als opstap voor een sprong. Zet alles klaar zoals het is als je die gewoon gespeeld hebt, en meteen met een doel
  D.verder = () => {
    D.vanaf0();
    w.kapot.slice(0, 3).forEach(k => { k.gemaakt = true; k.ding.weg = false; Object.assign(k.ding, { c: k.heel, x: k.hx, y: k.hy }); if (k.lamp) k.lamp.uit = false; });
    S.lamp = 2; S.slijm = 5; S.schoon = true; S.gezakt = 1; S.kraam = ['plakplank', 'plakplank']; S.dekenweg = 1; S.dag = 3; S.ballon = []; S.fx = []; S.gemaakt = { plakplank: 1 };
    S.los = S.los.filter(d => d.id !== 'lantaarn'); S.los.filter(d => d.id === 'kip').forEach((d, i) => Object.assign(d, { x: w.hok[0] + w.hok[2] / 2 - 14 + i * 8, y: w.hok[1] + w.hok[3] / 2 - 6 + i % 2 * 12, dak: 0, bij: null, soort: null }));
    ['brief', 'weet', 'deken', 'spijkers', 'tien', 'avond'].forEach(k => { S.boek[k] = 1; }); Object.assign(wie.truus, { hart: 2 }); Object.assign(wie.kaat, { hart: 2 }); Object.assign(wie.mina, { hart: 2 }); Object.assign(wie.sjaan, { hart: 1 });
    M.wakker([['truus', 810, 550], ['bol', 778, 556], ['sjaan', 848, 556]], 560, 500); M.naar('bol3'); S.tijd = 520;
  };

  // ---- wat vooraf ging: drie regels, dan het spel. Alleen feiten die je gezien of gehoord zou hebben
  D.VOORAF = {
    w1: ['Je heet Gloop. Je woont al acht jaar onder de herberg.', 'Op het feest dronk je drie glazen. Toen ging je even liggen, in de grot.'],
    w2: ['Iets vernielde het dorp, en het leek op jou. Over negenentwintig dagen stemmen ze of je mag blijven.', 'Gisteren hielp je Truus in de smidse. Er hangen weer twee lantaarns, en de kraam staat.', 'Je hebt opgeschreven dat je gaat uitzoeken wie het was.'],
    w3: ['Je hielp Truus in de smederij, en daarna Kaat op de akkers.', 'Kaat zei dat Mina weleens met kaarsjes speelt.', 'Bij Sjaan mocht je gisteravond niet naar binnen.'],
    n1: ['Je hielp Truus, Kaat en Bol. Overdag praten ze met je, maar niet over die nacht.', 'In de herberg praten ze er wel over. Daar mag jij niet in.', 'Truus slaapt om tien uur, en haar hoofddoek hangt aan de haak.'],
    w4: ['Na het feest stond er \'s nachts iemand op het plein. Iedereen denkt dat jij het was. Nu help je het dorp weer op orde.', '\'s Nachts leende je de hoofddoek van Truus. Als Truus mocht je de herberg wel in.', '"Hij zei geen goedenavond," zei Bol over die nacht. "Hij zegt het tegen iedereen."'],
    d4: ['Bol gaf je een koek mee voor Truus. Jij maakte haar goot.', 'Onder de goot lag gebogen ijzer. "Oud ijzer," zei ze. Het glimt nog.', '\'s Avonds hing ze het op, en ze keek er lang naar.'],
    d3: ['Het dorp werd vernield, en iedereen zag jou. Jij sliep in de grot.', 'Overdag maak je heel wat kapot is. Op het oogstfeest stemmen ze of je mag blijven.', '\'s Nachts leende je de hoofddoek van Truus. Als Truus mocht je de herberg wel in.'],
    d5: ['Bol sliep nooit door: om vier uur \'s nachts geeft hij brood door zijn luik.', 'Jij leende zijn muts en wanten, en deed het een nacht voor hem.', 'In zijn boek stond een klant met veertig potten. Bol praat er liever niet over.'],
    n3: ['Het karrenpad is vrij, en je bent op de akkers geweest.', 'In de herberg is vanavond "geen vergadering". Kinderen mogen er niet bij.', 'Mina wil weten wat haar moeder daar zegt. Jij past overal onderdoor.'],
    d6: ['Je leende de strik van Mina en zat onder de tafel bij een vergadering die er niet was.', 'Vijf bonen waren zwart, één was wit. Prul zei: vijf wit, één zwart.', 'Kaat bracht je aan de hand naar huis. Ze dacht dat je Mina was.'],
    d7: ['In de grot ligt nog de afdruk van jouw buik, met kaarsvet ertegenaan.', 'Je lag er dus echt, die nacht. Bijna niemand wil het geloven.', 'De molen van Teun staat stil. Hij mist een zeil.'],
    n4: ['Jij hing als vierde zeil aan de molen, en Teun kan weer malen.', 'Door de kijker leerde je zes mensen kennen aan hoe ze bewegen.', 'Teun moet vannacht waken. Hij heeft er zelf niet veel vertrouwen in.'],
    d8: ['Je waakte een nacht met de pet van Teun op, en keek door zes ramen.', 'Er brandde licht in het dichte pand. Bobbel sleepte je deken weg.', 'De molen wacht op een beugel. Die smeedt Truus.'],
    d9: ['Jij hield het hete ijzer vast, en Truus sloeg. De molen van Teun draait weer.', 'In de herberg zette Sjaan een bord voor je neer. Je mocht op een krat bij het raam.', 'Kaat en Teun praten al drie jaar niet met elkaar. En het dak van het hok lekt.'],
    d11: ['De kolen zijn van het land, en Kaat en Teun zeggen weer iets tegen elkaar.', 'Je kaartte mee door het raam van de herberg, vanaf je krat.', 'Bij oma Riek hangt vandaag de was buiten. Bobbel is er ook.'],
    n6: ['Bobbel liet het touw los en de was van Riek hangt weer.', 'Ze vertelde bij elke lap van haar deken een verhaal, tot ze in slaap viel.', 'Je hebt vijf geuren bij je. Vannacht slaapt Kaat naast haar moeder.'],
    d12: ['In de droom van Riek stond een tent. Haar deken is er een stuk van.', 'Je had de slaapmuts van Kaat op, en Riek dacht dat jij haar dochter was.', 'Vanochtend staat Riek voor haar huis. Ze is al vroeg op.'],
    d13: ['Je gleed met zakken meel bij de molen naar beneden. In het wiel van een kar zat een klein mandje klem.', 'Op je krat bij de herberg ligt nu een kussen.', 'Het touw is van de slagboom. De haven is open, en de steiger mist planken.'],
    n7: ['De steiger ligt er weer, en je hebt een eigen kaartje voor de pont.', 'Op het vel staat: mistwacht, vijf uur. Fenna en Joop.', 'Joop is ziek, zegt hij. Hij slaapt met zijn pet op zijn gezicht.'],
    d14: ['Je zat als Joop bij Fenna in de roeiboot en belde de boot door de mist naar binnen.', 'In de nacht van het feest voer er iemand naar de overkant. Zonder lamp.', 'Het is rustdag. De boot van kwart over zes ligt aan de steiger.'],
    d15: ['Het was rustdag. Je liet met Joop stenen over het water ketsen.', 'Prul schilderde twee bordjes voor het oogstfeest: "blijft" en "gaat".', 'Vanochtend hangt er iets nieuws bij het raadhuis.'],
    n8: ['Er is een zoekploeg. Ze zoeken iets nats dat \'s nachts binnenkomt en niets meeneemt.', 'Jij hing drie lantaarns op, dus de sporen zijn goed te zien.', 'Truus moet mee, maar haar hand trilt. Haar hoofddoek hangt te drogen.'],
    d16: ['Vannacht liep je als Truus mee met de zoekploeg, op zoek naar jezelf.', 'Kaat vond een briefje in je kist. Ze vouwde het dicht en zei er verder niets over.', 'Truus weet al sinds de eerste keer dat jij haar hoofddoek leent.'],
    d17: ['Samen met Truus legde je de trap naar de heuvel.', 'Kaat gaf je een haakje. \'s Avonds stond er melk voor je in het raam van de herberg.', 'Boven op de heuvel staat de school van juf Ada.'],
    n9: ['De klas had hoofdpijn, en buiten was het over. Jij was een middag de schoorsteen.', 'Wim moet vanavond nog langs bij Riek, Teun en Fenna. Alle drie zijn ze duizelig.', 'Over vijf minuten mocht je hem wakker maken, zei hij. Dat is allang geweest.'],
    d18: ['Vannacht deed je de ronde van Wim, met zijn hoed op.', 'In de feestnacht hoorde Fenna de dokter onder haar raam. "Niet op links gaan staan, man."', 'Wim slaapt nog. Het hele dorp laat hem liggen.'],
    d19: ['Je liet met de klas een vlieger op, en iedereen fluisterde. Wim sliep tot de middag.', '\'s Avonds stond de tafel van Truus ineens tegen het raam van de herberg.', 'Wim voelde in zijn slaap aan je buik. "Er zit iets dwars. Papier, of een graat."'] };
  const dicht = () => { if (!D.vooraf.aan) return; D.vooraf.aan = false; $('vooraf').hidden = true; M.klank.kies?.(); S.sinds = 0; S.wijs = 14; };
  D.vooraf = { aan: false, dicht, open: k => { const l = D.VOORAF[k]; if (!l || S.fase !== 'spel') return; $('voorafregels').replaceChildren(...l.map(t => { const p = document.createElement('p'); p.textContent = D.v(t); return p; })); $('vooraf').hidden = false; D.vooraf.aan = true; } };
  $('voorafdicht').onclick = e => { e.target.blur(); dicht(); };

  // ---- de knoppen
  // Vanaf de dag met de manden is de speler een dag verder dan de namen in de bestanden (D.toondag in 43-rustig.js): d5 heet op het scherm dag 6. De nachten tellen gewoon
  const NAAM = { w1: 'Dag 1', [D.sprong?.v2 ? 'v2' : 'w2']: 'Dag 2', [D.sprong?.v3 ? 'v3' : 'w3']: 'Dag 3', n1: 'Nacht 1', [D.sprong?.v4 ? 'v4' : 'w4']: 'Dag 4', [D.sprong?.v5 ? 'v5' : 'd4']: 'Dag 5', [D.sprong?.v6 ? 'v6' : 'd5']: 'Dag 6', n3: 'Nacht 3', [D.sprong?.v7 ? 'v7' : 'd6']: 'Dag 7', [D.sprong?.v8 ? 'v8' : 'd7']: 'Dag 8', n4: 'Nacht 4', d8: 'Dag 9', d9: 'Dag 10', n5: 'Nacht 5', d10: 'Dag 11', d11: 'Dag 12', n6: 'Nacht 6', d12: 'Dag 13', d13: 'Dag 14', n7: 'Nacht 7', d14: 'Dag 15', d15: 'Dag 16', n8: 'Nacht 8', d16: 'Dag 17', d17: 'Dag 18', n9: 'Nacht 9', d18: 'Dag 19', d19: 'Dag 20', n10: 'Nacht 10', d20: 'Dag 21' }, TUSSEN = ['w1rond', 'w1vrij', 'w1smidse', 'w1avond', D.sprong?.v2 ? 'w2' : 'v2', D.sprong?.v3 ? 'w3' : 'v3', D.sprong?.v4 ? 'w4' : 'v4'], nieuw = $('beginknop').onclick;
  const weg = () => { M.klank.start(); document.activeElement?.blur(); $('begin').hidden = true; };
  let ja = null; const klaar = () => { ja = null; $('zeker').hidden = true; $('beginblok').hidden = false; };
  // is er iets bewaard, dan eerst even vragen
  const vraag = (kop, f) => { if (!D.bewaar.er()) return f(); ja = f; $('zekerkop').textContent = D.v(kop); $('beginblok').hidden = true; $('zeker').hidden = false; $('zekernee').focus(); };
  $('zekernee').onclick = () => { klaar(); $('beginknop').focus(); }; $('zekerja').onclick = () => { const f = ja; klaar(); D.bewaar.wis(); f?.(); };
  const start = k => { weg(); if (k === 'w1') D.vanaf0(); else D.verder(); if (k !== 'd3') { S.nieuwbegin = S.hoofd = 1; D.sprong[k](); } D.vooraf.open(k); };
  // De oude dag 3 staat niet meer op het titelscherm. De knop bestaat nog voor de oude tests
  $('verderknop').onclick = () => vraag('Beginnen bij dag 3?', () => start('d3')); $('verderknop').hidden = true;
  // alleen in de proefversie (python3 build.py uit.html dag2 of dag3): meteen naar die dag, voor wie de vorige al speelde. Eerst de film helemaal uit, dan pas springen
  for (const [dag, aan] of [[2, D.PROEFDAG2], [3, D.PROEFDAG3], [4, D.PROEFDAG4], [5, D.PROEFDAG5], [6, D.PROEFDAG6], [7, D.PROEFDAG7], [8, D.PROEFDAG8], [9, D.PROEFDAG9], [10, D.PROEFDAG10], [11, D.PROEFDAG11], [12, D.PROEFDAG12], [13, D.PROEFDAG13], ...[14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31].map(d => [d, D['PROEFDAG' + d]])]) if (aan && D.sprong?.['v' + dag]) { const q = document.createElement('button'); q.id = `dag${dag}knop`; q.textContent = `Day ${dag}`; q.title = `Start at day ${dag}`; $('beginrij').append(q);
    const erheen = () => { const o = D.bewaar.instel; if (o) o.aan = false; /* anders blijft de ochtend van dag 1 als bewaring staan */ weg(); D.film.start(() => D.begin()); D.film.klaar(); const wacht = () => { if (S.fase !== 'spel' || S.zwart) return requestAnimationFrame(wacht); D.sprong['v' + dag](); if (!D.vraag23) Object.assign(S.vrij.weet.kippen, { kaat: 1, opgelost: 2, verteld: 3 }); if (o) o.aan = true; /* op dag 1 loste je de kippen op */ }; requestAnimationFrame(() => requestAnimationFrame(wacht)); };
    q.onclick = () => vraag(`Start at day ${dag}?`, erheen); }
  // nacht 1 en de dag met de manden: alles klaarzetten zoals het na het nieuwe begin is
  D.sprong = D.sprong || {}; D.sprong.d4 ||= () => { D.sprong.w4(); D.zetLos(); D.nadag4(); };
  D.sprong.n1 ||= () => { D.sprong.w4(); D.zetLos(); S.w4 = null; S.boek.avond = 0; delete S.boek.avond; delete S.zei.nacht; delete S.zei.weg; S.dag = 3; S.poging = 1; S.mensen.forEach(m => { if (!m.gebied) Object.assign(m, { binnen: true, route: null, hoed: m.eigen }); }); M.naar('nTruus'); S.vdag = 3; S.tijd = 1320; };
  // fout: er was iets bewaard, maar het wilde niet meer open
  D.titel = fout => { const r = D.bewaar.er(), b = $('beginknop'); $('opnieuwknop').hidden = !r; $('beginwaar').hidden = !r && fout !== 'niets'; $('beginwaar').textContent = r ? r.waar.map(D.v).join(', ') : D.v('Je bewaarde spel ging niet meer open. Sorry.'); b.textContent = D.v(r ? 'Verder spelen' : 'Spelen');
    b.onclick = r ? () => { weg(); if (!D.bewaar.laad()) { $('begin').hidden = false; D.titel('niets'); } } : nieuw; $('opnieuwknop').onclick = () => vraag('Opnieuw beginnen?', nieuw);
    const rij = Object.keys(NAAM), l = Object.keys(D.sprong || {}).filter(k => !TUSSEN.includes(k)).sort((a, c) => (rij.indexOf(a) + 99) % 99 - (rij.indexOf(c) + 99) % 99); $('proef').replaceChildren(...l.map(k => { const q = document.createElement('button'); q.textContent = NAAM[k] || k; q.onclick = () => vraag(`Beginnen bij ${(NAAM[k] || k).toLowerCase()}?`, () => start(k)); return q; })); $('proef').hidden = !l.length || D.TAAL !== 'nl'; /* de latere dagen zijn alleen in het Nederlands */ };

  // het slot telt mee met het nieuwe begin: na dag twintig in de bestanden komt dag tweeëntwintig
  { const einde = M.einde; M.einde = () => { if (S.nieuwbegin) $('slottekst').textContent = $('slottekst').textContent.replace('dag eenentwintig', 'dag tweeëntwintig'); einde(); }; }

  // een nacht begint nooit vanzelf: 's avonds blijft het avond tot de speler zelf wacht (in het hol, bij Teun of bij Riek) of op een bankje gaat zitten
  { const stap = D.stap; D.stap = dt => { if (S.nieuwbegin && !S.zit && ['avond4', 'd7avond', 'd11avond'].includes(S.stap)) S.rustT = Math.max(S.rustT || 0, .5); return stap(dt); }; }

  // deze vensters gaan voor alle andere toetsen
  addEventListener('keydown', e => { const k = e.key.toLowerCase(), ok = k === 'e' || k === ' ' || k === 'enter', stop = () => { e.preventDefault(); e.stopImmediatePropagation(); };
    if (D.vooraf.aan) { if (ok || k === 'escape') { stop(); if (!e.repeat) dicht(); } else if (k !== 'm' && k !== 'f') stop(); return; }
    if (!$('zeker').hidden && !$('begin').hidden) { if (k === 'tab') return; stop(); if (e.repeat) return; if (k === 'escape') $('zekernee').onclick(); if (/^arrow|^[ad]$/.test(k)) (document.activeElement === $('zekerja') ? $('zekernee') : $('zekerja')).focus(); if (ok) (document.activeElement === $('zekerja') ? $('zekerja') : $('zekernee')).onclick(); return; }
    if (!$('begin').hidden && S.fase === 'titel') { const l = [...$('beginblok').querySelectorAll('button')].filter(q => q.offsetParent), i = l.indexOf(document.activeElement); if (/^arrow/.test(k)) { stop(); l[(i + (k === 'arrowdown' || k === 'arrowright' ? 1 : -1) + l.length) % l.length].focus(); } else if (ok && i > 0) { stop(); if (!e.repeat) l[i].onclick(); } } }, true);

  // ---- net klaar met een klusje op het hele scherm: wie nog op de knop staat te drukken, slaat dan niet het gesprek erna over
  { let was = false, tot = -1; const stap = D.stap; D.stap = dt => { const uit = stap(dt), nu = M.SCHERMEN.some(n => D[n]?.aan); if (was && !nu) tot = S.t + .8; was = nu; if (tot > S.t + 1) tot = -1; return uit; };
    addEventListener('keydown', e => { const k = e.key.toLowerCase(); if (S.t < tot && S.fase === 'spel' && !was && (k === ' ' || k === 'e' || k === 'enter')) { e.preventDefault(); e.stopImmediatePropagation(); } }, true); }

  // ---- het boekje in bladzijden: past de lijst niet, dan blader je met de pijltjes of met de knoppen eronder
  { const boek = $('boek'), lijst = $('lijst'), rij = document.createElement('p'), knop = (t, d) => { const b = document.createElement('button'); b.textContent = t; b.onclick = e => { e.target.blur(); blader(d); }; return b; }, waar = document.createElement('span'); let blz = 0, vol = [];
    waar.style.cssText = 'margin:0 calc(var(--p)*6)'; rij.id = 'boekblad'; rij.hidden = true; rij.append(knop('Vorige', -1), waar, knop('Volgende', 1)); lijst.after(rij);
    const toon = () => { vol.forEach((l, i) => l.forEach(q => { q.style.display = i === blz ? '' : 'none'; })); waar.textContent = `${blz + 1} van ${vol.length}`; }, blader = d => { const n = Math.max(0, Math.min(vol.length - 1, blz + d)); if (n !== blz) { blz = n; M.klank.schrijf?.(); toon(); } };
    // meten hoeveel er op een bladzijde past: de hoogte die het boekje mag hebben, min alles wat er al staat
    const deel = () => { $('boekheel').style.marginBottom = '0'; const l = [...lijst.children]; l.forEach(q => { q.style.display = ''; }); blz = 0; vol = [l]; rij.hidden = true; boek.style.minWidth = ''; if (boek.scrollHeight <= boek.clientHeight + 1 || l.length < 2) return; rij.hidden = false; boek.style.boxSizing = 'border-box'; boek.style.minWidth = boek.offsetWidth + 'px'; const onder = boek.getBoundingClientRect().bottom, ruim = onder - lijst.getBoundingClientRect().top - rij.offsetHeight * 1.7; vol = [[]]; let h = 0;
      for (const q of l) { const s = getComputedStyle(q), a = q.offsetHeight * (boek.getBoundingClientRect().height / boek.offsetHeight) + parseFloat(s.marginTop); if (h + a > ruim && vol.at(-1).length) { vol.push([]); h = 0; } vol.at(-1).push(q); h += a; } if (vol.length < 2) { rij.hidden = true; return; } toon(); };
    new MutationObserver(() => { if (!boek.hidden) deel(); }).observe(boek, { attributes: true, attributeFilter: ['hidden'] });
    addEventListener('keydown', e => { if (boek.hidden || rij.hidden) return; const k = e.key.toLowerCase(), d = k === 'arrowright' || k === 'arrowdown' || k === 'd' || k === 's' ? 1 : k === 'arrowleft' || k === 'arrowup' || k === 'a' || k === 'w' ? -1 : 0; if (d) { e.preventDefault(); if (!e.repeat) blader(d); } }, true); }
})();
