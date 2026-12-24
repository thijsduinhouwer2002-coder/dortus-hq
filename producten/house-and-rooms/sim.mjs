// Nagebootste platforms, voor de test en voor de proef op de pagina. Dit is NIET het echte gedrag van
// Airbnb of Booking.com, maar het lastige deel zit erin: ze sturen onze eigen blokkades aan ons terug.
import { nightsBetween, parseIcs } from './ics.mjs';
import { ranges } from './engine.mjs';

const compact = (d) => d.replaceAll('-', '');

export function createPlatform(kind) {
  return { kind, bookings: [], blocks: [], nextId: 1 };
}

export function platformBusy(p) {
  return new Set([...p.blocks, ...p.bookings.flatMap((b) => nightsBetween(b.start, b.end))]);
}

/** Een gast probeert te boeken. Geeft null als het platform de nachten al dicht heeft. */
export function book(p, start, end) {
  const busy = platformBusy(p);
  if (nightsBetween(start, end).some((n) => busy.has(n))) return null;
  const b = { id: p.nextId++, start, end };
  p.bookings.push(b);
  return b;
}

export function cancel(p, id) {
  p.bookings = p.bookings.filter((b) => b.id !== id);
}

/** Het platform haalt onze agenda op. */
export function pull(p, ics) {
  p.blocks = parseIcs(ics).events.flatMap((e) => nightsBetween(e.start, e.end));
}

/** De agenda die het platform zelf uitgeeft, met onze blokkades er weer in. */
export function exportIcs(p) {
  const own = new Set(p.bookings.flatMap((b) => nightsBetween(b.start, b.end)));
  const ev = (uid, r, summary) => ['BEGIN:VEVENT', `UID:${uid}@sim`, `DTSTART;VALUE=DATE:${compact(r.start)}`, `DTEND;VALUE=DATE:${compact(r.end)}`, `SUMMARY:${summary}`, 'END:VEVENT'];
  const lines = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//sim//EN'];
  if (p.kind === 'airbnb') {
    for (const b of p.bookings) lines.push(...ev('r' + b.id, b, 'Reserved'));
    for (const r of ranges(p.blocks.filter((n) => !own.has(n)))) lines.push(...ev('b' + r.start, r, 'Airbnb (Not available)'));
  } else {
    for (const r of ranges([...own, ...p.blocks])) lines.push(...ev(r.start + r.end, r, 'CLOSED - Not available'));
  }
  lines.push('END:VCALENDAR');
  return lines.join('\r\n') + '\r\n';
}
