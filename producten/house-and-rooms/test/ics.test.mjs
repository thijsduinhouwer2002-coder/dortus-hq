import test from 'node:test';
import assert from 'node:assert/strict';
import { parseIcs, buildIcs, nightsBetween, addDays } from '../ics.mjs';

const cal = (...body) => ['BEGIN:VCALENDAR', 'VERSION:2.0', ...body, 'END:VCALENDAR'].join('\r\n');
const ev = (...body) => ['BEGIN:VEVENT', ...body, 'END:VEVENT'];

test('dag van vertrek telt niet als nacht', () => {
  const { events } = parseIcs(cal(...ev('DTSTART;VALUE=DATE:20270105', 'DTEND;VALUE=DATE:20270107')));
  assert.deepEqual(nightsBetween(events[0].start, events[0].end), ['2027-01-05', '2027-01-06']);
});
test('gevouwen regels, alarmblok en aanhalingstekens', () => {
  const { events } = parseIcs(cal(...ev('SUMMARY:Reser', ' ved', 'DTSTART;TZID="Europe/Amsterdam":20270105T150000', 'DTEND:20270107', 'BEGIN:VALARM', 'SUMMARY:nee', 'DTSTART:20200101', 'END:VALARM')));
  assert.deepEqual(events[0], { uid: '', start: '2027-01-05', end: '2027-01-07', summary: 'Reserved' });
});
test('wereldtijd wordt de datum bij het huis', () => {
  const { events } = parseIcs(cal(...ev('DTSTART:20270104T233000Z', 'DTEND:20270106T100000Z')), 'Europe/Amsterdam');
  assert.equal(events[0].start, '2027-01-05');
});
test('geen einddatum is een nacht, een duur wordt gelezen', () => {
  const { events } = parseIcs(cal(...ev('DTSTART;VALUE=DATE:20270228'), ...ev('DTSTART;VALUE=DATE:20270105', 'DURATION:P1W')));
  assert.equal(events[0].end, '2027-03-01');
  assert.equal(events[1].end, '2027-01-12');
});
test('geannuleerd telt niet mee', () => {
  assert.equal(parseIcs(cal(...ev('STATUS:CANCELLED', 'DTSTART;VALUE=DATE:20270105'))).events.length, 0);
});
test('kapotte agenda geeft een fout en geen lege lijst', () => {
  for (const bad of ['', '<html>login</html>', 'BEGIN:VCALENDAR\nBEGIN:VEVENT\nDTSTART:20270105', cal(...ev('DTSTART:zomaar')), cal(...ev('DTSTART:20270231')), cal(...ev('DTSTART:20270105', 'RRULE:FREQ=DAILY'))]) {
    assert.throws(() => parseIcs(bad), undefined, JSON.stringify(bad));
  }
});
test('schrijven en teruglezen geeft dezelfde nachten, ook rond zomertijd en schrikkeldag', () => {
  const nights = ['2027-03-27', '2027-03-28', '2027-03-29', '2028-02-28', '2028-02-29', '2028-03-01', '2027-12-31'];
  const { events } = parseIcs(buildIcs(nights, 'Huis; kamer, 1', 0));
  assert.equal(events.length, 3);
  assert.deepEqual(events.flatMap((e) => nightsBetween(e.start, e.end)).sort(), [...nights].sort());
  assert.equal(addDays('2028-02-28', 2), '2028-03-01');
});
