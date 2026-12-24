// Haalt een agendalink van een gebruiker op, zonder dat die onze eigen server of het netwerk erachter kan bereiken.
import https from 'node:https';
import http from 'node:http';
import dns from 'node:dns';
import net from 'node:net';

const MAX_BYTES = 2_000_000;
const blocked = new net.BlockList();
for (const [a, p] of [['0.0.0.0', 8], ['10.0.0.0', 8], ['100.64.0.0', 10], ['127.0.0.0', 8], ['169.254.0.0', 16], ['172.16.0.0', 12], ['192.0.0.0', 24], ['192.0.2.0', 24], ['192.88.99.0', 24], ['192.168.0.0', 16], ['198.18.0.0', 15], ['198.51.100.0', 24], ['203.0.113.0', 24], ['224.0.0.0', 3]]) blocked.addSubnet(a, p, 'ipv4');
// IPv6: alleen gewone internetadressen (2000::/3) mogen, min de tunnels waar een IPv4-adres in verstopt kan zitten.
const v6ok = new net.BlockList();
v6ok.addSubnet('2000::', 3, 'ipv6');
const v6bad = new net.BlockList();
for (const [a, p] of [['2001::', 23], ['2001:db8::', 32], ['2002::', 16]]) v6bad.addSubnet(a, p, 'ipv6');

export function isPublic(ip) {
  if (net.isIPv4(ip)) return !blocked.check(ip, 'ipv4');
  return net.isIPv6(ip) && v6ok.check(ip, 'ipv6') && !v6bad.check(ip, 'ipv6');
}

export function checkUrl(raw, allowLocal = false) {
  let u;
  try { u = new URL(raw); } catch { throw new Error('This is not a valid link.'); }
  if (allowLocal && u.protocol === 'http:' && u.hostname === '127.0.0.1') return u;
  if (u.protocol !== 'https:') throw new Error('The link must start with https://');
  if (u.username || u.password || (u.port && u.port !== '443')) throw new Error('This link is not allowed.');
  const host = u.hostname.replace(/^\[|\]$/g, '');
  if (net.isIP(host) && !isPublic(host)) throw new Error('This link is not allowed.');
  return u;
}

// Het adres wordt gecontroleerd op het moment van verbinden, dus wisselen van adres tussendoor helpt niet.
const lookup = (host, opts, cb) => dns.lookup(host, { ...opts, all: true }, (err, list) => {
  if (err) return cb(err);
  const ok = list.filter((a) => isPublic(a.address));
  if (!ok.length || ok.length !== list.length) return cb(new Error('This link is not allowed.'));
  return opts.all ? cb(null, ok) : cb(null, ok[0].address, ok[0].family);
});

export async function fetchCalendar(raw, { timeout = 10000, allowLocal = false, hops = 3 } = {}) {
  const u = checkUrl(raw, allowLocal);
  const local = u.protocol === 'http:';
  const res = await new Promise((resolve, reject) => {
    let timer;
    const fail = (e) => { clearTimeout(timer); req.destroy(); reject(e); };
    const req = (local ? http : https).get(u, { headers: { 'user-agent': 'house-and-rooms/0.1', accept: 'text/calendar, */*;q=0.1' }, ...(local ? {} : { lookup }) }, (r) => {
      if (r.statusCode >= 300 && r.statusCode < 400 && r.headers.location) { clearTimeout(timer); r.resume(); return resolve({ to: r.headers.location }); }
      if (r.statusCode !== 200) return fail(new Error(`The platform answered with error ${r.statusCode}.`));
      const parts = [];
      let size = 0;
      r.on('data', (d) => { size += d.length; if (size > MAX_BYTES) fail(new Error('This calendar is too large.')); else parts.push(d); });
      r.on('end', () => { clearTimeout(timer); resolve({ text: Buffer.concat(parts).toString('utf8') }); });
      r.on('error', fail);
    });
    timer = setTimeout(() => fail(new Error('The platform did not answer in time.')), timeout);
    req.on('error', (e) => fail(/not allowed|in time|too large|answered/.test(e.message) ? e : new Error('The platform could not be reached.')));
  });
  if (res.text !== undefined) return res.text;
  if (!hops) throw new Error('This link redirects too often.');
  return fetchCalendar(new URL(res.to, u).href, { timeout, allowLocal: allowLocal && local, hops: hops - 1 });
}
