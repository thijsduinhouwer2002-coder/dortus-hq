// iCal lezen en schrijven. Alles gaat in nachten: "2027-01-05" is de nacht van 5 op 6 januari.
const DAY = 86400000;
export const addDays = (d, n) => new Date(Date.parse(d + 'T00:00:00Z') + n * DAY).toISOString().slice(0, 10);

/** De datum in de tijdzone van het huis. */
export function localDate(ms, tz) {
  return new Intl.DateTimeFormat('en-CA', { timeZone: tz, year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date(ms));
}

export function nightsBetween(start, end) {
  const out = [];
  for (let d = start; d < end && out.length < 1100; d = addDays(d, 1)) out.push(d);
  return out;
}

function toDate(value, tz) {
  const m = /^(\d{4})(\d{2})(\d{2})(?:T(\d{2})(\d{2})(\d{2})?(Z)?)?$/.exec(value.trim());
  if (!m) return null;
  const day = `${m[1]}-${m[2]}-${m[3]}`;
  const ms = Date.parse(`${day}T${m[4] || '00'}:${m[5] || '00'}:${m[6] || '00'}Z`);
  if (Number.isNaN(ms) || new Date(ms).toISOString().slice(0, 10) !== day) return null;
  // Alleen tijden met een Z staan in wereldtijd. De rest is al plaatselijke tijd.
  return m[7] ? localDate(ms, tz) : day;
}

function addDuration(start, duration) {
  const m = /^\+?P(?:(\d+)W)?(?:(\d+)D)?(?:T.*)?$/.exec(duration.trim());
  return m ? addDays(start, Number(m[1] || 0) * 7 + Number(m[2] || 0)) : null;
}

/** Leest een agenda. Gooit een fout als het geen hele agenda is: dan houden we de oude stand vast. */
export function parseIcs(text, tz = 'UTC') {
  const lines = String(text).replace(/^\uFEFF/, '').replace(/\r\n?/g, '\n').replace(/\n[ \t]/g, '').split('\n');
  const first = lines.find((l) => l.trim());
  if (!first || first.trim().toUpperCase() !== 'BEGIN:VCALENDAR') throw new Error('This link does not return a calendar.');
  if (!lines.some((l) => l.trim().toUpperCase() === 'END:VCALENDAR')) throw new Error('The calendar was cut off halfway.');
  const events = [];
  const warnings = [];
  let ev = null;
  let nested = 0;
  for (const line of lines) {
    const up = line.trim().toUpperCase();
    if (up === 'BEGIN:VEVENT') { ev = {}; nested = 0; continue; }
    if (!ev) continue;
    if (up.startsWith('BEGIN:')) { nested++; continue; }
    if (up.startsWith('END:') && up !== 'END:VEVENT') { nested--; continue; }
    if (up === 'END:VEVENT') {
      const start = ev.DTSTART && toDate(ev.DTSTART, tz);
      let end = ev.DTEND ? toDate(ev.DTEND, tz) : null;
      if (start && !end && ev.DURATION) end = addDuration(start, ev.DURATION);
      if (start && (!end || end <= start)) end = addDays(start, 1);
      if (ev.RRULE) throw new Error('This calendar has repeating events, which we cannot read yet.');
      if (!start) throw new Error('An event in this calendar has no readable date.');
      if ((ev.STATUS || '').trim().toUpperCase() !== 'CANCELLED') {
        if (nightsBetween(start, end).length >= 1100) warnings.push('An event of more than three years was shortened.');
        events.push({ uid: ev.UID || '', start, end, summary: (ev.SUMMARY || '').trim() });
      }
      ev = null;
      continue;
    }
    const m = nested ? null : /^([A-Za-z-]+)((?:;(?:[^":;]|"[^"]*")*)*):(.*)$/.exec(line);
    if (m) ev[m[1].toUpperCase()] = m[3];
  }
  if (ev) throw new Error('The calendar was cut off halfway.');
  return { events, warnings };
}

const esc = (s) => String(s).replace(/([\\;,])/g, '\\$1').replace(/\r?\n/g, ' ');

/** Maakt een agenda van losse nachten. Opeenvolgende nachten worden een blok. */
export function buildIcs(nights, name, nowMs) {
  const sorted = [...new Set(nights)].sort();
  const stamp = new Date(nowMs).toISOString().replace(/[-:]|\.\d+/g, '');
  const out = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Dortus//House and Rooms//EN', 'CALSCALE:GREGORIAN', `X-WR-CALNAME:${esc(name)}`];
  for (let i = 0; i < sorted.length;) {
    let j = i;
    while (j + 1 < sorted.length && sorted[j + 1] === addDays(sorted[j], 1)) j++;
    const start = sorted[i].replaceAll('-', '');
    const end = addDays(sorted[j], 1).replaceAll('-', '');
    out.push('BEGIN:VEVENT', `UID:${start}-${end}@house-and-rooms`, `DTSTAMP:${stamp}`, `DTSTART;VALUE=DATE:${start}`, `DTEND;VALUE=DATE:${end}`, 'SUMMARY:Not available', 'END:VEVENT');
    i = j + 1;
  }
  out.push('END:VCALENDAR');
  return out.join('\r\n') + '\r\n';
}
