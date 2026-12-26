// Het spel onthoudt vanzelf waar je was, in localStorage. Bewaren gebeurt bij elke nieuwe stap van het verhaal en elke halve minuut rondlopen,
// alleen op een rustig moment: geen gesprek, geen groot scherm, geen zwart beeld, geen film.
// Drie bewaringen: nu, begin (de start van dit stuk) en oud (een stap terug). Gaat laden mis, dan komt de volgende aan de beurt.
//
// Voor wie een stuk toevoegt:
// * Alles wat gewoon in S staat (getallen, teksten, lijstjes) gaat vanzelf mee. Net als mensen, losse spullen, en in het dorp: wat weg of verzet is.
// * Heb je iets buiten S (een let in je eigen bestand), meld het dan: D.bewaar.erbij('naam', geef, zet).
//   geef() geeft gewone gegevens terug, of false als het nu even niet kan. zet(o) krijgt ze na het laden terug, als al het andere al staat.
// * Stappen van het nieuwe begin (w1 tot en met w4) worden bewaard waar je bent, maar nooit terwijl er een handeling, rust of wandeling loopt (midden()).
//   Mag een stap helemaal niet los geladen worden: D.bewaar.terug('w1vuur'). Dan begint dat stuk na het laden bij zijn sprong.
// * Stappen die met een n beginnen en in een stuk met D.sprong horen (n3kleed bij D.sprong.n3) gaan na het laden terug naar het begin van dat stuk.
//   Kan jouw stap wel los geladen worden: D.bewaar.mag('n3kleed', ...). Kan een dagstap dat juist niet: D.bewaar.terug('d6grot', ...).
(() => {
  // bewaring2: de grotere kaart van 25 december. Oude bewaringen hebben plekken van de kleine kaart, die tellen niet meer mee
  const M = D.motor, { S, ik, hond, wie, w } = M, V = 1, SLEUTEL = 'gloop-bewaring2', HERLAAD = 'gloop-herlaad';
  // dit hoort bij het beeld van dit moment, niet bij het verhaal
  const NIET = new Set('fase pauze rook ballon fx spetter ik mensen hond zwart zwartF wachtOp straks cam camy nep mr hand zit vis drempel stilT zuinig stil snurk wakker kamer oord'.split(' '));
  const NIETMENS = new Set('id beeld beeld0 route bron hop op f her geleend gebied loopt staat'.split(' '));
  const VAST = new Set([...M.STAPPEN.filter(q => !/^[dnw]\d/.test(q) || q.startsWith('n2')), 'rust6']), { mag: MAG, terug: TERUG, erbij: ERBIJ } = D.bewaar.lijst;

  // wat er al in S stond voor er gespeeld werd. Al het andere dat niet in een bewaring staat, hoort na het laden weg te zijn
  const BASIS = new Set(Object.keys(S));
  // De stukken van het nieuwe begin (w1 tot en met w4). Elk stuk heeft een sprong naar zijn eerste rustige punt
  const wstuk = st => { const n = /^w[1-4]/.exec(st)?.[0]; if (!n) return null; const q = /^w1(vuur|haak|paal|eend|naarkraam|kraam)/.test(st) ? 'w1smidse' : /^w1(avond|hol)/.test(st) ? 'w1avond' : n; return D.sprong?.[q] ? q : D.sprong?.[n] ? n : null; };
  // iets dat na het laden niet vanzelf verder kan: een handeling, een rust of een wandeling met een functie erachter, of mensen die onder elkaar praten
  const midden = () => !!(D.rustloopt?.() || D.meeloopt?.() || D.hoortNu?.() || D.werk?.nu?.() || S.film);

  // ---- opslag: elke plek kan ontbreken of vol zijn
  const lees = k => { try { const r = JSON.parse(localStorage.getItem(`${SLEUTEL}-${k}`)); return geldig(r) ? r : null; } catch (e) { return null; } };
  const schrijf = (k, t) => { try { localStorage.setItem(`${SLEUTEL}-${k}`, t); return true; } catch (e) { return false; } };
  const wis = () => ['nu', 'begin', 'oud'].forEach(k => { try { localStorage.removeItem(`${SLEUTEL}-${k}`); } catch (e) { /* dan niet */ } });
  const kent = st => M.STAPPEN.includes(st) || st in M.UUR || st in M.RUST || !!D.dagen[st];
  const geldig = r => !!r && r.v === V && typeof r.stap === 'string' && (r.sprong ? !!D.sprong?.[r.sprong] : kent(r.stap)) && [r.s, r.ik, r.mensen, r.w].every(q => q && typeof q === 'object') && Number.isFinite(r.ik.x) && Number.isFinite(r.ik.y) && Array.isArray(r.s.buik) && Array.isArray(r.s.los) && r.s.buik.every(b => D.SPUL[b?.id]) && r.s.los.every(d => D.SPUL[d?.id] && Number.isFinite(d.x) && Number.isFinite(d.y));

  // ---- een gewone kopie. Wat geen getal, tekst of lijstje is, wordt WEG
  const WEG = {}, gewoon = (v, diep = 0) => { if (v === undefined || v === null) return null; const t = typeof v; if (t === 'number') return Number.isFinite(v) ? v : null; if (t === 'string' || t === 'boolean') return v; if (t !== 'object' || diep > 9) return WEG;
    if (Array.isArray(v)) { const l = v.map(q => gewoon(q, diep + 1)); return l.includes(WEG) ? WEG : l; } const p = Object.getPrototypeOf(v); if (p !== Object.prototype && p !== null) return WEG; const o = {}; for (const k in v) { const q = gewoon(v[k], diep + 1); if (q === WEG) return WEG; o[k] = q; } return o; };
  // hetzelfde, maar dan alleen de velden die niet mee kunnen eruit laten
  const velden = (v, niet) => { const o = {}; for (const k in v) { if (niet?.has(k)) continue; const q = gewoon(v[k]); if (q !== WEG) o[k] = q; } return o; };

  // ---- de wereld: elk ding heeft een vast nummer, en we bewaren alleen wat anders is dan bij het laden van de pagina
  // spullen met een eigen, berekend 'weg' (het opknappen, de klusjes) volgen vanzelf uit de rest en hoeven niet mee
  const nummers = l => l.filter(d => !Object.getOwnPropertyDescriptor(d, 'weg')?.get).map(d => ({ d, weg: !!d.weg, x: d.x, y: d.y, voet: d.voet })), DORP = nummers(w.dingen), LAMP = w.lampen.slice(), KAMER = Object.fromEntries(['truus', 'herberg', 'grot', 'bakkerij'].map(k => [k, nummers(D.kamers[k].dingen)]));
  const anders = l => { const o = {}; l.forEach((b, i) => { const d = b.d; if (!!d.weg !== b.weg || d.x !== b.x || d.y !== b.y || d.voet !== b.voet) o[i] = [d.weg ? 1 : 0, d.x, d.y, d.voet]; }); return o; };
  const zetweer = (l, o) => { l.forEach((b, i) => { const q = o?.[i] || [b.weg ? 1 : 0, b.x, b.y, b.voet]; b.d.weg = !!q[0]; if (q.slice(1).every(Number.isFinite)) [b.d.x, b.d.y, b.d.voet] = q.slice(1); }); };
  const wereld = () => ({ ding: anders(DORP), kamer: Object.fromEntries(Object.entries(KAMER).map(([k, l]) => [k, anders(l)])), uit: LAMP.flatMap((l, i) => l.uit ? [i] : []), gemaakt: w.kapot.map(k => k.gemaakt ? 1 : 0), plas: D.voorbewaar.PLAS.map(p => p.weg ? 1 : 0),
    goot: w.goot.stand, ton: w.ton.weg ? 1 : 0, kar: w.kar.weg ? 1 : 0, zak: w.zak.c === w.zak.half ? 'half' : w.zak.c === w.zak.over ? 'over' : '', brug: w.brug.c === w.brug.heel ? 1 : 0 });
  const zetwereld = o => { if (S.verf !== null && S.verf !== undefined) w.kapot[0].heel = D.T.kraam(['#e0509c', '#f0b23c', '#4f9a50', '#4c8fb0'][S.verf] || '#e0509c');
    w.kapot.forEach((k, i) => { if (o.gemaakt?.[i]) { k.gemaakt = true; k.ding.c = k.heel; } }); D.voorbewaar.PLAS.forEach((p, i) => { p.weg = !!o.plas?.[i]; }); if (['los', 'links', 'vast', 'heel'].includes(o.goot)) w.zetGoot(o.goot);
    if (!!w.ton.weg !== !!o.ton) w.zetTon(!o.ton); if (!!w.kar.weg !== !!o.kar) w.zetKar(!o.kar); if (o.zak && w.zak[o.zak]) w.zak.c = w.zak[o.zak]; if (o.brug && w.brug.c !== w.brug.heel) w.maakBrug();
    zetweer(DORP, o.ding); for (const k in KAMER) zetweer(KAMER[k], o.kamer?.[k]); LAMP.forEach((l, i) => { l.uit = !!o.uit?.includes(i); }); w.dingen.sort((a, b) => a.voet - b.voet); };

  // ---- mensen. Wie geleend is door de haven of de akkers, staat in de bewaring gewoon thuis
  let wacht = {}; // hartjes van mensen die er pas zijn als je hun gebied weer binnenloopt
  const mensen = () => { const o = {}; for (const m of S.mensen) { const q = o[m.id] = velden(m, NIETMENS); if (m.geleend) Object.assign(q, { thuis: m.geleend.slice(0, 2), kamer: null, leen: [m.gebied, m.bron?.x ?? m.x, m.bron?.y ?? m.y] }); else if (m.gebied) q.gebied = m.gebied; } for (const id in wacht) o[id] ||= wacht[id]; return o; };
  const maakmens = (id, q) => { const uit = id === 'teun' ? { ...D.TEUN } : D.UIT?.[id]?.(), kl = { huid: '#e2a07c', haar: '#54414e', shirt: '#4c8fb0', broek: '#54414e' }; if (!uit && q.gebied) return null; if (!Array.isArray(q.plekken) || !q.plekken.length) return null; const m = M.mens(id, q.naam || id, uit || kl, q.huis || q.plekken[0], q.plekken, 0); if (id === 'teun') m.beeld.wie = m; if (q.gebied) Object.assign(m, { gebied: q.gebied, kamer: q.gebied }); wie[id] = m; S.mensen.push(m); return m; };
  // het verhaal kan iemand zelf naar een gebied halen (Kaat op dag 5). Die staat niet in de lijst van het gebied, en moet na het laden toch weer daar staan
  const leenweer = (m, q) => { const [n, x, y] = q.leen; Object.assign(m, { geleend: q.thuis.slice(), gebied: n, kamer: n, binnen: false, route: null, bron: { id: m.id, x, y, plekken: [[x, y]], nacht: true } }); };
  const zetmensen = (o, keer) => { for (const id in o) { const q = o[id]; let m = wie[id]; if (!m && !keer) m = maakmens(id, q); if (!m) { if (q.gebied) wacht[id] = q; continue; } if (keer && q.leen && !m.gebied && S.oord === q.leen[0]) leenweer(m, q);
    if (keer && m.gebied) { if (q.thuis) Object.assign(m, { x: q.x, y: q.y, r: q.r, links: q.links }); continue; }
    const { thuis, gebied, leen, ...rest } = q; Object.assign(m, rest, { route: null, loopt: false }); if (thuis && !m.gebied) [m.x, m.y] = thuis; } };

  // ---- waar je bent, voor op het titelscherm
  const PLEK = [[810, 530, 'op het plein'], [504, 366, 'bij de bakkerij'], [1120, 482, 'bij de smederij'], [220, 580, 'bij Kaat'], [150, 670, 'bij het kippenhok'], [810, 910, 'bij de herberg'], [1120, 650, 'bij de vijver'], [1490, 300, 'bij de grot'], [1530, 580, 'bij de brug'], [1485, 920, 'aan de rand van het dorp'], [70, 840, 'bij het karrenpad'], [1285, 550, 'bij het dichte pand'], [520, 650, 'bij de moestuin']], BINNEN = { truus: 'bij Truus thuis', herberg: 'in de herberg', bakkerij: 'in de bakkerij', grot: 'in de grot', hol: 'in je hol', smidse: 'in de smederij', haven: 'in de haven', akkers: 'op de akkers', bos: 'in het bos' };
  const dag = st => M.DAGVAN[st] || M.vdag(), waar = () => { const st = S.stap, n = st[0] === 'n' ? +(/^n(\d+)/.exec(st)?.[1] || (st === 'nSlaap' && S.nacht) || 1) : 0, a = BINNEN[S.oord || S.kamer] || PLEK.slice().sort((p, q) => Math.hypot(p[0] - ik.x, p[1] - ik.y) - Math.hypot(q[0] - ik.x, q[1] - ik.y))[0][2]; return [n ? `Nacht ${n}` : `Dag ${D.toondag ? D.toondag() : dag(st)}`, a]; };

  // ---- bewaren
  // het stuk waar een stap bij hoort: d5kar bij d5, en in de oude stukken gewoon per dag en nacht
  const sprongvan = st => { if (st[0] === 'w') return wstuk(st); const n = /^([dn]\d+)/.exec(st)?.[1]; return n && !VAST.has(st) && D.sprong?.[n] ? n : null; }, stukvan = st => sprongvan(st) || (st[0] === 'n' ? 'nacht' : 'dag') + dag(st);
  const los = st => VAST.has(st) || MAG.has(st) || !TERUG.has(st) && st[0] !== 'n';
  const groot = () => M.SCHERMEN.some(n => D[n]?.aan), veilig = () => S.fase === 'spel' && !S.zwart && !S.wachtOp && !S.straks && !D.praatNu() && !D.mengNu() && !groot() && !S.vis && !S.hand && !S.zakt && !(S.gootlos > 0) && !S.wachtslot && !midden() && !S.mensen.some(m => m.boos) && ik.hoed !== 'mandgloop';
  const maak = sprong => { const extra = {}; for (const k in ERBIJ) { let q = null; try { q = ERBIJ[k].geef(); } catch (e) { console.warn('bewaren: ' + k, e); } if (q === false && !sprong) return null; q = gewoon(q); if (q !== WEG && q !== false) extra[k] = q; }
    const s = velden(S, NIET); s.los = S.los.map(d => Object.assign(velden(d), { vl: 0 })); if (hond.bek) s.los.push({ id: 'stok', x: hond.x, y: hond.y + 4, kamer: S.kamer, f: 0, wacht: 1, doelX: hond.x, doelY: hond.y + 4 });
    return { v: V, op: Date.now(), stap: S.stap, stuk: stukvan(S.stap), sprong, waar: waar(), kamer: S.kamer, oord: S.oord, s, ik: velden(ik, new Set(['route', 'oog', 'loopt', 'hop', 'weg', 'bol', 'aanloop'])), hond: { x: hond.x, y: hond.y, weg: !!hond.weg }, mensen: mensen(), w: wereld(), extra }; };
  let stap = null, stuk = null, moet = false, tel = 0, wasX = 0, wasY = 0, laatste = null; const uit = { aan: true };
  const bewaar = sprong => { const r = maak(sprong); if (!r) return false; const t = JSON.stringify(r); let vorig = null; try { vorig = localStorage.getItem(`${SLEUTEL}-nu`); } catch (e) { /* geen opslag */ } if (vorig && laatste !== r.stap) schrijf('oud', vorig); laatste = r.stap; if (sprong || stuk !== r.stuk) schrijf('begin', t); stuk = r.stuk; return schrijf('nu', t); };
  const kijk = dt => { if (!uit.aan || S.fase !== 'spel') return; if (S.stap !== stap) { stap = S.stap; moet = true; const q = sprongvan(stap); if (q && q !== stuk) { try { bewaar(q); } catch (e) { console.warn('bewaren', e); } } }
    tel += dt; if (!moet && tel < 30 || !los(S.stap) || !veilig()) return; if (!moet && Math.hypot(ik.x - wasX, ik.y - wasY) < 8) { tel = 20; return; } try { if (bewaar(null)) { moet = false; tel = 0; [wasX, wasY] = [ik.x, ik.y]; } else tel = 29; } catch (e) { console.warn('bewaren', e); moet = false; tel = 0; } };
  // sluit je het spel, dan nog snel de laatste stand
  const snel = () => { if (uit.aan && S.fase === 'spel' && los(S.stap) && veilig()) try { bewaar(null); } catch (e) { /* de vorige staat er nog */ } };
  addEventListener('pagehide', snel); document.addEventListener('visibilitychange', () => { if (document.hidden) snel(); });

  // ---- laden
  const kopie = o => JSON.parse(JSON.stringify(o));
  const herstel = r => { D.vanaf0(); D.zetLos?.(); for (const k of Object.keys(S)) if (!(k in r.s) && !BASIS.has(k) && !NIET.has(k)) delete S[k]; wacht = {}; S.straks = S.zwartF = S.wachtOp = null; S.zwart = 0; Object.assign(S, kopie(r.s)); S.stap = '_'; S.kamer = S.oord = null; for (const n in w.uitgang) if (!!w.uitgang[n].open !== !!S.open?.[n]) w.zetUit(n, !!S.open?.[n]); zetmensen(kopie(r.mensen), 0); zetwereld(r.w);
    if (r.oord && D.gebied[r.oord]) { D.reis.aan(r.oord, null); if (r.kamer && r.kamer !== r.oord) { const d = D.gebied[r.oord].deuren.find(q => q.naar === r.kamer) || D.kamers[r.kamer]?.voordeur; if (d) Object.assign(ik, { x: d.x, y: d.y + 10 }); } else Object.assign(ik, { x: r.ik.x, y: r.ik.y }); }
    else if (r.kamer && D.kamers[r.kamer]) { M.kamerIn(r.kamer); Object.assign(ik, { x: r.ik.x, y: r.ik.y }); } else { M.naarBuiten(r.ik.x, r.ik.y); }
    { const { x, y, ...rest } = r.ik; Object.assign(ik, rest, { loopt: false, route: null, weg: false }); if (!D.vrijNu(ik.x, ik.y)) [ik.x, ik.y] = M.zoekVrij(ik.x, ik.y); }
    zetmensen(kopie(r.mensen), 1); Object.assign(S, kopie(r.s)); S.stap = r.stap; Object.assign(hond, { x: r.hond?.x ?? ik.x, y: r.hond?.y ?? ik.y, weg: !!r.hond?.weg, route: null, haal: null, bek: 0, wacht: .5 }); if (r.kamer !== r.oord) Object.assign(hond, { x: ik.x + 14, y: ik.y + 4 });
    S.ballon = []; S.fx = []; S.rook = []; S.mr = S.hand = S.vis = null; S.zit = 0; S.kies = Math.max(0, Math.min(S.kies || 0, S.buik.length - 1)); for (const k in ERBIJ) if (r.extra && r.extra[k] !== undefined) ERBIJ[k].zet(kopie(r.extra[k])); D.voorbewaar.buikbalk(); 
    // een sprong is ook de testknop en begint dan met een lege buik. Wie gewoon verder speelt, houdt wat hij had
    if (r.sprong) { D.sprong[r.sprong](); if (!S.buik.length && r.s.buik.length) { S.buik = kopie(r.s.buik); S.kies = 0; D.voorbewaar.buikbalk(); } } };
  const VOLGENDE = { nu: 'begin', begin: 'oud', oud: null };
  // ging het mis, dan met een schone pagina de volgende bewaring proberen. Is er niets meer, dan het titelscherm
  let toezicht = 0, bron = null; const mis = e => { console.warn('laden van ' + bron + ' ging mis', e); toezicht = 0; uit.aan = false; let k = VOLGENDE[bron]; while (k && !lees(k)) k = VOLGENDE[k]; if (bron === 'nu' || !k) try { localStorage.removeItem(`${SLEUTEL}-${bron}`); } catch (q) { /* dan niet */ } try { sessionStorage.setItem(HERLAAD, k || 'niets'); } catch (q) { return; } location.reload(); };
  const laad = (k = 'nu') => { const r = lees(k); if (!r) { const n = VOLGENDE[k]; return n ? laad(n) : false; } bron = k; const was = uit.aan; uit.aan = false; try { document.getElementById('begin').hidden = true; herstel(r); for (let i = 0; i < 3; i++) { D.doel(); stapje(1 / 60); tekenen(); } } catch (e) { mis(e); return false; }
    uit.aan = was; stap = S.stap; stuk = r.stuk; laatste = r.stap; moet = false; tel = 0; toezicht = 300; return true; };

  // ---- aan het spel hangen
  const stapje = D.stap, tekenen = D.teken; let bezig = 0;
  D.stap = dt => { if (D.vooraf?.aan) return; if (!toezicht) stapje(dt); else { toezicht--; try { stapje(dt); } catch (e) { return mis(e); } }
    for (const id in wacht) if (wie[id]) { const { hart, beurt, dg, gdag, gn, leeg } = wacht[id]; Object.assign(wie[id], { hart: hart || 0, beurt: beurt || 0, dg, gdag, gn, leeg }); delete wacht[id]; } if (!bezig) { bezig = 1; try { kijk(dt); } finally { bezig = 0; } } };
  D.teken = () => { if (!toezicht) return tekenen(); try { tekenen(); } catch (e) { mis(e); } };
  Object.assign(D.bewaar, { maak, /* ook midden in het zwart: alleen gebruiken op een plek waar de stand klopt en er nog niets loopt */ vast: () => { const z = [S.zwart, S.zwartF]; S.zwart = 0; S.zwartF = null; try { return uit.aan && los(S.stap) && bewaar(null); } catch (e) { return false; } finally { [S.zwart, S.zwartF] = z; } }, nu: () => los(S.stap) && veilig() && bewaar(null), laad, lees, wis, veilig, instel: uit, er: () => lees('nu') || lees('begin') || lees('oud') });
  if (D.manden.terug) D.bewaar.erbij('manden', D.manden.bewaar, D.manden.terug);
  { let k = null; try { k = sessionStorage.getItem(HERLAAD); sessionStorage.removeItem(HERLAAD); } catch (e) { /* dan niet */ } D.titel?.(k); if (k && k !== 'niets') { addEventListener('keydown', () => M.klank.start(), { once: true }); addEventListener('pointerdown', () => M.klank.start(), { once: true }); if (!laad(k)) D.titel?.('niets'); } }

  // vrije tijd: het bord zegt het even en is daarna leeg, zodat rust geen treuzelen lijkt. Na 61-avond.js, want een raam waar iets te horen is gaat voor
  // binnen in het hol wijst 'ga slapen' naar het bed, niet naar de deur boven
  { const doel = D.doel; D.doel = () => { const d = doel(), q = M.RUST[S.stap], h = M.P.hol; if (S.kamer === 'hol' && D.hol?.BED && d?.[2] && !d[2][2] && Math.hypot(d[2][0] - h.x, d[2][1] - h.y) < 60) return [d[0], d[1], [D.hol.BED.x, D.hol.BED.y - 46], d[3], d[4]]; return S.nieuwbegin && q && d?.[4] === 'rust' && d[1] === D.DOEL.rust[1] && q[1] - S.rustT > 12 ? D.LEEG : d; }; }
})();
