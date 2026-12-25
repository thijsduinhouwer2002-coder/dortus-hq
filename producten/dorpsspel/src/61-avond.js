// Rustige stukken en avonden. Per avond een klein ding dat alleen dan bestaat, het volgende kondigt zich aan, en teksten bij de punten van de testers.
(() => {
  const M = D.motor, { S, ik, hond, wie, w, P, afst, klank, roep, denk, meld, RUST } = M, T = D.dagen;
  // ---- teksten
  D.VONDST = ['hoepel']; // laten zien mag, neerleggen niet. Zet er gerust meer bij
  Object.assign(D.DENK, { vondst: ['Die hou ik bij me.', 'Nee. Dit laat ik niet slingeren.'], wekkerbuiten: ['Niet hier. Ik moet hem straks weer terugzetten.', 'Als hij hier afgaat, is het hele dorp wakker.'] });
  Object.assign(D.MELD, { schrok: 'Ze draait zich om. Dit gaat één keer goed.' });
  Object.assign(D.DOEL, { rust: ['Kijk gerust rond', 'Praat met iemand, of ga op het bankje zitten. Er komt zo weer iets.'], rustlaat: ['Het is avond', 'Klaar voor vandaag? Wacht dan in je hol, onder de herberg.'], kringen: ['Vraag Bol naar zijn plank', 'Er stonden kringen in het stof. Heel veel.'], mandenweg: ['Er ligt nog een mand', 'Alle zes gehaald. Nu nog bij Bol krijgen.'] });
  D.PRULWEER = ['Weer bij de rand van het plein.', 'Prul zegt niets meer. Hij wijst alleen.', 'Weer de rand van het plein. Er zit al een kuiltje waar je altijd staat.', 'Prul schrijft de tijd op. Zijn potlood is bijna op.', '"Wij worden hier ook moe van." Hij loopt een stukje met je mee.'];
  D.DEURPERHOED = { doek: D.DEURHOED, bakker: ['Bol? Is het al vier uur?', 'Nu geen brood, Bol. Morgen graag.', 'Kun je weer niet slapen, Bol?'], strik: ['Mina? Naar bed. Nu.', 'Mina, weet je moeder dat je buiten bent?'], pet: ['Teun? Als jij hier bent, wie waakt er dan?', 'Ga zitten, Teun. Niet liggen. Zitten.'], hoog: ['Burgemeester? Kan dit niet op een briefje?', 'Wij zijn dicht, burgemeester.'], stro: ['Kaat? Is er weer een kip weg?', 'Morgen tel je maar verder, Kaat.'] };
  for (const [k, b] of [['strik', 'mina'], ['pet', 'teun'], ['hoog', 'prul'], ['stro', 'kaat'], ['bakker', 'bol'], ['doek', 'truus']]) if (wie[b]?.eigen && wie[b].eigen !== k) D.DEURPERHOED[wie[b].eigen] = D.DEURPERHOED[k];
  const SLAAPZIN = ['Elf spijkers. Nee. Twaalf...', 'Scheef, Bol. Alles scheef...', 'Laat maar staan. Het houdt...'];

  // ---- per avond een ding. als: wanneer, plek: waar je staat, tip: wat er in het boekje staat zolang je het niet gedaan hebt
  const laat = () => S.tijd > 1140 && S.stap[0] !== 'n' && !S.kamer, dag = () => /^(w(?!4slaap)|v\d)/.test(S.stap) ? 0 : M.vdag(), gedaan = () => S.avond ||= {};
  const RAAM = (dag0, als, raam, plek, wieken, regels, tip) => ({ id: 'raam' + dag0 + wieken, als: () => laat() && dag() === dag0 && als(), raam, plek: { x: plek[0], y: plek[1], hoog: plek[1] - raam[1] + 14 }, wieken, regels, tip });
  const RAMEN = [
    RAAM(1, () => S.stap === 'avond1', [226, 524], [226, 562], 'mina', ['Slaapt hij nu onder de vloer van Sjaan?', 'Daar slaapt hij altijd, Mina.', 'Maar nu mag hij niet naar boven.', 'Ogen dicht.'], 'Bij Kaat staat een raam op een kier.'),
    RAAM(3, () => true, [770, 278], [772, 324], 'prul', ['Geachte dorpsgenoten. Nee. Beste mensen.', 'Wij begrijpen dat u bang bent. Nee. Ik ook.', 'Streep dat maar weer door.'], 'In het raadhuis praat iemand hardop, en er is niemand anders.'),
    RAAM(4, () => true, [536, 316], [540, 362], 'bol', ['Ei, honing, meel. Ei, honing...', 'Nog vijf uur. Als ik nu slaap. Nou ja. Vier.', 'Welterusten, oven.'], 'Bij de bakkerij zingt iemand zachtjes.')];
  const nu = () => RAMEN.find(r => r.als() && !gedaan()[r.id]);
  let luister = null, mompel = 0;
  const luisteren = r => { gedaan()[r.id] = 1; luister = { r, i: 0, t: 0 }; ik.r = 'boven'; ik.links = false; };
  // Bobbel begraaft iets, op avond 3. Je mag kijken wat
  const KUIL = (([x, y]) => ({ x, y }))([727, 610]), bobbel = () => laat() && dag() === 3 && !gedaan().kuil && !hond.weg;
  let zand = 0;
  const graven = dt => { if (!bobbel()) { hond.graaft = hond.kuil = 0; return; } if (!hond.kuil) { hond.kuil = 1; hond.route = null; } hond.wacht = .5; hond.haal = null; if (Math.hypot(hond.x - KUIL.x, hond.y - KUIL.y) > 5) { hond.graaft = 0; if (D.loop(hond, KUIL.x, KUIL.y, 90, dt)) hond.route = null; return; } hond.graaft = 1; hond.loopt = true; hond.f += dt * 12; if ((zand -= dt) <= 0) { zand = .55; S.fx.push({ stof: 1, x: KUIL.x - 6, y: KUIL.y + 4, t: .3 }); if (afst(KUIL, ik) < 200) klank.stap?.('gras'); } };
  const kuil = () => { gedaan().kuil = 1; hond.graaft = 0; hond.loopt = false; hond.wacht = 2; klank.woef(); denk(['Een laars. Een linker. Hij doet alsof hij mij niet ziet.']); M.krijg('laars'); };

  // ---- het volgende kondigt zich aan: te horen, en in een regel te lezen. Zeven tellen voor het begint
  D.KOMT = Object.assign({
    slijm: [() => klank.plons(), 'Op het plein glijdt iemand uit.'], avond1: [() => klank.bel(), 'Sjaan steekt de lamp boven haar deur aan.'], kaat: [() => { klank.tok(); setTimeout(() => klank.tok(), 500); }, 'Bij Kaat staat het hek van de kippen open.'],
    kraam: [() => { klank.klop(); setTimeout(() => klank.klop(), 350); }, 'Truus sleept iets over het plein.'], herberg: [() => klank.bel(), 'Onder het plein gaat het licht aan.'], nTruus: [() => klank.bel(), 'Tien uur. Bij Truus gaat het licht uit.'],
    bol3: [() => klank.klop(), 'Bij de bakkerij valt een pan.'], goot: [() => klank.klop(), 'Iets tikt. Het komt van de smederij.'], bol4: [() => klank.praat('bol'), 'Bol telt zijn manden. Hij is snel klaar.'], avond4: [() => klank.bel(), 'De ramen gaan een voor een aan.'], n2In: [() => klank.bel(), 'Bij de bakkerij gaat het licht uit.'] }, D.KOMT);
  const komt = () => { const q = RUST[S.stap]; if (!q || S.kamer || S.gemeld === S.stap || S.rustT > Math.min(7, q[1] / 2)) return; S.gemeld = S.stap; const k = D.KOMT[q[0]]; if (!k) return; k[0]?.(); meld(k[1], 4); };

  // ---- aan het spel
  const alt = T.altijd, { kansen, tik, teken } = alt; let wasin = null, stil = 0;
  alt.kansen = k => { kansen(k); const r = nu(); if (r && !luister) k(r.plek, 30, 'luisteren', () => luisteren(r), 16); if (bobbel() && hond.graaft) k(hond, 34, 'kijken', kuil, 24); };
  alt.tik = dt => { tik(dt); komt(); graven(dt);
    // het raam: hoorbaar gemompel als je in de buurt bent, en regel voor regel als je blijft staan
    const r = nu(); if (r && !luister && (mompel -= dt) <= 0) { mompel = 2.8; if (afst(r.plek, ik) < 170) { klank.praat(r.wieken); roep({ x: r.raam[0], y: r.raam[1] + 12 }, '...', 1.2); } }
    if (luister) { const { r } = luister; if (afst(r.plek, ik) > 46 || S.kamer) luister = null; else if ((luister.t -= dt) <= 0) { const z = r.regels[luister.i++]; if (!z) luister = null; else { luister.t = 1.6 + z.length * .045; klank.praat(luister.i % 2 === 0 && r.wieken === 'mina' ? 'kaat' : r.wieken); S.ballon = S.ballon.filter(b => !b.raam); S.ballon.push({ o: { x: r.raam[0], y: r.raam[1] + 12 }, raam: 1, tekst: z, tijd: luister.t }); } } }
    // bij Truus binnen: een gedachte bij het begin, en de tweede keer praat ze in haar slaap
    if (S.kamer !== wasin) { wasin = S.kamer; S.schrok = 0; S.slaapzin = null; if (S.kamer === 'truus' && S.stap[0] === 'n') { if (S.stap === 'nTerug') stil = 1.2; else if (S.stap === 'nHoed') M.roep(ik, 'Zolang ze snurkt, hoort ze niets.', 4); } }
    if (S.kamer === 'truus' && S.stap === 'nTerug') { stil -= dt; if (stil <= 0 && !S.stil) { if (S.slaapzin) { S.slaapzin = null; stil = 3.5; } else { S.slaapzin = SLAAPZIN[S.praatn = ((S.praatn ?? -1) + 1) % SLAAPZIN.length]; stil = 2.6; klank.praat('truus'); } } else if (S.stil) S.slaapzin = null; } };
  alt.teken = (g, cx, cy) => { teken(g, cx, cy); if (S.kamer || S.fase !== 'spel') return; if (dag() === 3 && laat() && (hond.graaft || gedaan().kuil)) { const x = KUIL.x - cx | 0, y = KUIL.y - cy | 0; g.fillStyle = '#4a2c38'; g.fillRect(x + 6, y - 2, 11, 5); g.fillStyle = '#7d4c40'; g.fillRect(x + 7, y - 3, 9, 4); g.fillStyle = '#a86f4a'; g.fillRect(x + 8, y - 4, 5, 2); }
    // een raam op een kier: een streep licht op de grond en een nootje erboven
    const r = nu(); if (r && !luister) { const x = r.raam[0] - cx | 0, y = r.raam[1] - cy - 14 - (Math.sin(S.t * 3) > 0 ? 1 : 0) | 0; g.fillStyle = '#1c0d22'; g.fillRect(x - 5, y - 1, 11, 7); g.fillStyle = '#ffe9b0'; for (const i of [0, 1, 2]) if ((S.t * 2.5 | 0) % 4 > i - 1) g.fillRect(x - 3 + i * 3, y + 1 + (i & 1), 2, 2); } };

  // ander zinnetje bij de grot op avond 2 en 3
  { let l = D.DENK.grot; Object.defineProperty(D.DENK, 'grot', { configurable: true, enumerable: true, set: v => { l = v; }, get: () => laat() && dag() === 2 ? ['De stenen zijn nog warm. Ik zou hier zo weer in slaap vallen.', 'Binnen druipt iets. Dat ben ik nu eens niet.'] : laat() && dag() === 3 ? ['Ik zeg goedenavond. Het duurt even voor het terugkomt.'] : l }); }
  // is er vanavond iets te doen, dan staat dat in het boekje
  const doel = D.doel; D.doel = () => { const d = doel(); if (!d || d[2] || !['rust', 'avond1'].includes(d[4])) return d; const r = nu(); return r ? [d[0], r.tip, null, d[3], d[4]] : bobbel() ? [d[0], 'Bobbel graaft bij de moestuin. Hij kijkt steeds om.', null, d[3], d[4]] : d; };
  // wat hier in S staat (avond, gemeld, praatn) gaat vanzelf mee in de bewaring
  void w; void P;
})();
