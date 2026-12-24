import test from 'node:test';
import assert from 'node:assert/strict';
import * as E from '../engine.mjs';
import * as S from '../sim.mjs';
import { addDays } from '../ics.mjs';

const H = 3600000;
const T0 = Date.parse('2027-01-01T12:00:00Z');

/** Huis met drie kamers, elke advertentie op beide platforms. */
function setup() {
  const listings = [{ id: 'house', name: 'Whole house', spaces: ['1', '2', '3'] }, ...['1', '2', '3'].map((n) => ({ id: 'r' + n, name: 'Room ' + n, spaces: [n] }))];
  const channels = listings.flatMap((l) => ['airbnb', 'booking'].map((platform) => ({ id: `${l.id}-${platform}`, listingId: l.id, platform })));
  const state = E.createState({ spaces: ['1', '2', '3'].map((id) => ({ id, name: id })), listings, channels });
  const sims = Object.fromEntries(channels.map((c) => [c.id, S.createPlatform(c.platform)]));
  const w = { state, sims, now: T0 };
  w.read = (id) => E.applyImport(state, id, S.exportIcs(sims[id]), w.now);
  // De server leest een platform altijd vlak voor hij het antwoord geeft. `down` is een storing op dat moment.
  w.fetch = (id, down = false) => { if (!down) w.read(id); S.pull(sims[id], E.serveFeed(state, id, w.now)); };
  w.round = (hours = 1) => { w.now += hours * H; channels.forEach((c) => w.read(c.id)); channels.forEach((c) => w.fetch(c.id)); };
  w.free = (id, n) => !S.platformBusy(sims[id]).has(n);
  w.round();
  return w;
}

test('hele huis geboekt: elke kamer dicht op elk platform', () => {
  const w = setup();
  S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-03');
  w.round();
  for (const r of ['r1', 'r2', 'r3']) for (const p of ['airbnb', 'booking']) assert.equal(w.free(`${r}-${p}`, '2027-02-02'), false);
  assert.equal(w.free('house-booking', '2027-02-02'), false);
  assert.equal(w.free('r1-booking', '2027-02-03'), true, 'dag van vertrek blijft vrij');
});
test('een kamer geboekt: huis dicht, andere kamers open', () => {
  const w = setup();
  S.book(w.sims['r1-booking'], '2027-02-01', '2027-02-03');
  for (let i = 0; i < 5; i++) w.round();
  assert.equal(w.free('house-airbnb', '2027-02-01'), false);
  assert.equal(w.free('house-booking', '2027-02-01'), false);
  assert.equal(w.free('r1-airbnb', '2027-02-01'), false);
  for (const id of ['r2-airbnb', 'r2-booking', 'r3-airbnb', 'r3-booking']) assert.equal(w.free(id, '2027-02-01'), true, id);
  assert.equal(E.conflicts(w.state, w.now).length, 0, 'echo is geen dubbele boeking');
});
test('annuleren maakt alles weer vrij, er blijft geen spook hangen', () => {
  const w = setup();
  const b = S.book(w.sims['r1-booking'], '2027-02-01', '2027-02-03');
  for (let i = 0; i < 5; i++) w.round();
  S.cancel(w.sims['r1-booking'], b.id);
  for (let i = 0; i < 3; i++) w.round();
  for (const id of Object.keys(w.sims)) assert.equal(w.free(id, '2027-02-01'), true, id);
});
test('boeking die ons net voor was geeft een waarschuwing', () => {
  const w = setup();
  w.round();
  S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-03');
  S.book(w.sims['r2-booking'], '2027-02-02', '2027-02-04');
  w.round();
  const [c] = E.conflicts(w.state, w.now);
  assert.equal(c.start, '2027-02-02');
  assert.equal(c.end, '2027-02-03');
  assert.ok(E.alerts(w.state, w.now).some((a) => a.type === 'conflict' && a.level === 'red'));
});
test('ook als wij de blokkade al hadden klaargezet maar het platform hem nog niet had opgehaald', () => {
  const w = setup();
  w.round();
  S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-03');
  w.now += H; w.read('house-airbnb');
  S.book(w.sims['r2-booking'], '2027-02-01', '2027-02-03');
  w.read('r2-booking');
  assert.equal(E.conflicts(w.state, w.now).length, 1);
});
test('een mens die de link opent telt niet als ophalen door het platform', () => {
  const w = setup();
  S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-03');
  w.read('house-airbnb');
  E.serveFeed(w.state, 'r2-booking', w.now, false);
  S.book(w.sims['r2-booking'], '2027-02-01', '2027-02-03');
  w.read('r2-booking');
  assert.equal(E.conflicts(w.state, w.now).length, 1);
});
test('storing: oude boekingen blijven dicht en na twee uur komt er een waarschuwing', () => {
  const w = setup();
  S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-03');
  w.round();
  w.now += 3 * H;
  E.applyImport(w.state, 'house-airbnb', '<html>error</html>', w.now);
  assert.equal(E.blockedFor(w.state, 'r1-booking', w.now).length, 2);
  assert.ok(E.alerts(w.state, w.now).some((a) => a.type === 'import' && a.channelId === 'house-airbnb'));
});
test('ineens lege agenda wordt pas na een uur geloofd, ook bij een nacht', () => {
  const w = setup();
  const b = S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-02');
  w.round();
  S.cancel(w.sims['house-airbnb'], b.id);
  for (let i = 0; i < 5; i++) { w.now += 60000; w.read('house-airbnb'); }
  assert.equal(E.blockedFor(w.state, 'r1-booking', w.now).length, 1);
  assert.ok(E.alerts(w.state, w.now).some((a) => a.type === 'empty'));
  w.now += H; w.read('house-airbnb');
  assert.equal(E.blockedFor(w.state, 'r1-booking', w.now).length, 0);
});
test('platform dat onze agenda niet meer ophaalt geeft na een dag een waarschuwing', () => {
  const w = setup();
  w.round();
  w.now += 25 * H;
  assert.ok(E.alerts(w.state, w.now).some((a) => a.type === 'fetch'));
});
test('nieuwe gast op net vrijgekomen nachten wordt binnen de wachttijd herkend', () => {
  const w = setup();
  const b = S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-03');
  w.round(); w.round();
  S.cancel(w.sims['house-airbnb'], b.id);
  w.now += H; w.read('house-airbnb'); w.now += H; w.read('house-airbnb'); w.fetch('r1-booking'); // een uur wachten: lege agenda
  assert.ok(S.book(w.sims['r1-booking'], '2027-02-01', '2027-02-03'));
  for (let i = 0; i < 8; i++) w.round();
  assert.equal(w.free('house-airbnb', '2027-02-01'), false);
});
test('volgende gast op een weggeklikte nacht wordt wel gezien (K3)', () => {
  const w = setup();
  const h = S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-02');
  const k = S.book(w.sims['r1-booking'], '2027-02-01', '2027-02-02');
  w.round();
  S.cancel(w.sims['r1-booking'], k.id);
  E.mark(w.state, 'r1-booking', ['2027-02-01'], 'gone', w.now);
  assert.equal(E.open(w.state, 'gone').length, 1);
  w.round();
  assert.equal(E.conflicts(w.state, w.now).length, 0);
  S.cancel(w.sims['house-airbnb'], h.id);
  w.round(); w.now += H; w.read('house-airbnb'); w.fetch('r1-booking');
  assert.ok(S.book(w.sims['r1-booking'], '2027-02-01', '2027-02-02'));
  for (let i = 0; i < 8; i++) w.round();
  assert.equal(w.free('house-airbnb', '2027-02-01'), false);
});
test('verkeerd weggeklikt is terug te draaien', () => {
  const w = setup();
  S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-02');
  S.book(w.sims['r1-booking'], '2027-02-01', '2027-02-02');
  w.round();
  E.mark(w.state, 'r1-booking', ['2027-02-01'], 'gone', w.now);
  E.mark(w.state, 'r1-booking', ['2027-02-01'], 'guest', w.now);
  assert.equal(E.conflicts(w.state, w.now).length, 1);
});
test('nachten die al dicht waren bij het begin worden een vraag, geen berg meldingen (K6)', () => {
  const w = setup();
  for (const c of w.state.channels) Object.assign(c, { lastOk: null, nights: {}, served: {}, released: {} });
  const h = S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-02');
  const hand = Object.keys(w.sims).filter((id) => id !== 'house-airbnb');
  const closed = Object.fromEntries(hand.map((id) => [id, S.createPlatform('booking')]));
  for (const id of hand) { S.book(closed[id], '2027-02-01', '2027-02-02'); E.applyImport(w.state, id, S.exportIcs(closed[id]), w.now); }
  w.read('house-airbnb');
  assert.equal(E.conflicts(w.state, w.now).length, 0);
  assert.equal(E.open(w.state, 'ask').length, 7);
  assert.equal(E.blockedFor(w.state, 'r1-booking', w.now).length, 1, 'tot het antwoord blijft alles dicht');
  for (const id of hand) E.mark(w.state, id, ['2027-02-01'], 'closed', w.now);
  S.cancel(w.sims['house-airbnb'], h.id);
  w.read('house-airbnb'); w.now += 2 * H; w.read('house-airbnb');
  for (const id of hand) E.applyImport(w.state, id, S.exportIcs(closed[id]), w.now);
  for (const id of hand) assert.equal(E.blockedFor(w.state, id, w.now).length, 0, id);
});
test('gast die uitsteekt buiten onze blokkade wordt gezien, ook als het platform laat verwerkt (deel van K2)', () => {
  const w = setup();
  S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-03');
  w.now += H; w.read('house-airbnb'); w.read('r1-booking');
  const late = E.serveFeed(w.state, 'r1-booking', w.now);
  S.book(w.sims['r1-booking'], '2027-02-02', '2027-02-05');
  S.pull(w.sims['r1-booking'], late);
  w.read('r1-booking');
  assert.equal(E.conflicts(w.state, w.now).length, 1);
});
test('twee blokken op dezelfde nacht: er is een echte gast bij', () => {
  const w = setup();
  S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-02');
  w.now += H; w.read('house-airbnb'); w.fetch('r1-booking');
  const one = S.exportIcs(w.sims['r1-booking']);
  const ev = one.slice(one.indexOf('BEGIN:VEVENT'), one.indexOf('END:VCALENDAR'));
  E.applyImport(w.state, 'r1-booking', one.replace('END:VCALENDAR', ev + 'END:VCALENDAR'), w.now);
  assert.equal(E.conflicts(w.state, w.now).length, 1);
});
test('de lopende nacht gaat nooit te vroeg open (K7)', () => {
  const w = setup();
  w.state.tz = 'Australia/Sydney';
  S.book(w.sims['house-airbnb'], '2027-02-10', '2027-02-12');
  w.round();
  w.now = Date.parse('2027-02-10T13:30:00Z');
  w.read('house-airbnb');
  assert.ok(E.blockedFor(w.state, 'r1-booking', w.now).includes('2027-02-10'));
});
test('bekend gat: gast helemaal binnen een laat verwerkte blokkade blijft onzichtbaar (rest van K2)', { todo: 'eerst meten bij een echt platform' }, () => {
  const w = setup();
  S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-03');
  w.now += H; w.read('house-airbnb'); w.read('r1-booking');
  const late = E.serveFeed(w.state, 'r1-booking', w.now);
  S.book(w.sims['r1-booking'], '2027-02-01', '2027-02-02');
  S.pull(w.sims['r1-booking'], late);
  w.read('r1-booking');
  assert.equal(E.conflicts(w.state, w.now).length, 1);
});
test('zelf een periode dichtzetten blokkeert wat ermee botst', () => {
  const w = setup();
  w.state.manual.push({ id: 'm1', listingId: 'r3', start: '2027-02-01', end: '2027-02-02' });
  w.round();
  assert.equal(w.free('house-airbnb', '2027-02-01'), false);
  assert.equal(w.free('r2-airbnb', '2027-02-01'), true);
});
test('overlappende combinaties: bovenverdieping van kamer 2 en 3', () => {
  const w = setup();
  w.state.listings.push({ id: 'up', name: 'Upstairs', spaces: ['2', '3'] });
  assert.equal(E.overlaps(w.state, 'up', 'r1'), false);
  assert.equal(E.overlaps(w.state, 'up', 'r3'), true);
  assert.equal(E.overlaps(w.state, 'up', 'house'), true);
});

test('gast boekt vlak voor het platform onze blokkade ophaalt: toch gezien', () => {
  for (const down of [false, true]) {
    const w = setup();
    w.round();
    S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-03');
    w.now += H; w.read('house-airbnb');
    S.book(w.sims['r2-booking'], '2027-02-01', '2027-02-03');
    w.fetch('r2-booking', down);
    w.round();
    assert.equal(E.conflicts(w.state, w.now).length, 1, down ? 'tijdens storing' : 'normaal');
  }
});
test('dubbele boeking bij Airbnb geannuleerd: melding verdwijnt vanzelf', () => {
  const w = setup();
  const a = S.book(w.sims['house-airbnb'], '2027-02-01', '2027-02-03');
  S.book(w.sims['r2-booking'], '2027-02-01', '2027-02-03');
  w.round(); w.round();
  assert.equal(E.conflicts(w.state, w.now).length, 1);
  S.cancel(w.sims['house-airbnb'], a.id);
  w.round(); w.round();
  assert.equal(E.conflicts(w.state, w.now).length, 0);
  assert.equal(w.free('r1-airbnb', '2027-02-01'), true);
});

// Willekeurig: honderden boekingen en annuleringen door elkaar. Na rust moet alles precies kloppen.
function mulberry(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
test('300 willekeurige reeksen: niets blijft hangen en geen botsing blijft onopgemerkt', () => {
  let bookings = 0; let races = 0; let helped = 0; let nightsSeen = 0;
  for (let seed = 1; seed <= 300; seed++) {
    const rnd = mulberry(seed);
    const w = setup();
    const ids = Object.keys(w.sims);
    for (let step = 0; step < 60; step++) {
      const id = ids[Math.floor(rnd() * ids.length)];
      const x = rnd();
      w.now += rnd() * H;
      if (x < 0.3) { const s = addDays('2027-02-01', Math.floor(rnd() * 20)); if (S.book(w.sims[id], s, addDays(s, 1 + Math.floor(rnd() * 4)))) bookings++; }
      else if (x < 0.4) { const p = w.sims[id]; if (p.bookings.length) S.cancel(p, p.bookings[Math.floor(rnd() * p.bookings.length)].id); }
      else if (x < 0.7) w.read(id);
      else w.fetch(id, rnd() < 0.2);
    }
    for (let i = 0; i < 20; i++) w.round();
    // Waarheid: wie bezet welke ruimte?
    const truth = [];
    for (const id of ids) for (const b of w.sims[id].bookings) for (let n = b.start; n < b.end; n = addDays(n, 1)) truth.push({ n, id, l: id.split('-')[0] });
    // De verhuurder ruimt meldingen op die niet meer kloppen (gast is al geannuleerd). Hij weet dat zelf.
    for (let again = 0; again < 3; again++) {
      for (const c of E.conflicts(w.state, w.now)) for (let n = c.start; n < c.end; n = addDays(n, 1)) for (const x of [c.a, c.b]) {
        if (!truth.some((t) => t.id === x.channelId && t.n === n)) { E.mark(w.state, x.channelId, [n], 'gone', w.now); helped++; }
      }
      for (let i = 0; i < 4; i++) w.round();
    }
    const flagged = new Set(E.conflicts(w.state, w.now).flatMap((c) => { const o = []; for (let n = c.start; n < c.end; n = addDays(n, 1)) o.push(n); return o; }));
    for (let d = 0; d < 26; d++) {
      const n = addDays('2027-02-01', d);
      const here = truth.filter((t) => t.n === n);
      for (const id of ids) {
        const l = id.split('-')[0];
        const should = here.some((t) => t.id === id || E.overlaps(w.state, t.l, l));
        assert.equal(!w.free(id, n), should, `reeks ${seed}, ${id}, ${n}`);
      }
      const clash = here.some((a, i) => here.some((b, j) => j > i && E.overlaps(w.state, a.l, b.l)));
      assert.equal(flagged.has(n), clash, `botsing reeks ${seed}, ${n}`);
      if (clash) races++;
      nightsSeen += here.length;
    }
  }
  console.log({ bookings, nightsSeen, races, helped });
  assert.ok(bookings > 2000 && races > 100, `te makkelijke test: ${bookings} boekingen, ${races} botsingen`);
});
