// De taal van het spel. In de code staat overal de Nederlandse zin, en D.v(zin) geeft hem in de gekozen taal terug.
// Een taal erbij: maak 03-taal-xx.js met D.TALEN.xx = { naam, zinnen: { 'Nederlandse zin': 'vertaling' } }, en 39-werkdagen-xx.js voor de gesprekken.
// In een zin mag {iets} staan voor een getal of een naam: 'praten met {wie}': 'talk to {wie}'. Wat er op die plek stond, wordt zelf ook vertaald.
// Kiezen: ?taal=nl achter het adres, of de knop op het beginscherm. Een zin die ontbreekt, blijft Nederlands en komt in D.GEMIST (test/vrij.js kijkt dat na).
(() => {
  D.TALEN = { nl: { naam: 'Nederlands', zinnen: {} } }; D.GEMIST = new Set();
  let bewaard = null; try { bewaard = localStorage.getItem('gloop-taal'); } catch (e) { /* dan niet */ }
  D.TAAL = new URLSearchParams(location.search).get('taal') || bewaard || 'en';
  D.zettaal = t => { try { localStorage.setItem('gloop-taal', t); } catch (e) { /* dan niet */ } const u = new URL(location.href); u.searchParams.set('taal', t); location.href = u.href; };
  let vormen = null; const uit = new Map();
  const zoek = t => { const Z = D.TALEN[D.TAAL].zinnen; if (t in Z) return Z[t];
    vormen ||= Object.keys(Z).filter(k => /\{\w+\}/.test(k)).sort((a, b) => b.length - a.length).map(k => { const namen = []; return { re: new RegExp('^' + k.split(/(\{\w+\})/).map(q => /^\{\w+\}$/.test(q) ? (namen.push(q.slice(1, -1)), '(.+?)') : q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('') + '$', 's'), namen, naar: Z[k] }; });
    for (const v of vormen) { const m = v.re.exec(t); if (m) return v.naar.replace(/\{(\w+)\}/g, (q, n) => { const i = v.namen.indexOf(n); return i < 0 ? q : m[i + 1] in Z ? Z[m[i + 1]] : m[i + 1]; }); }
    if (/[a-z]{2}/i.test(t)) D.GEMIST.add(t); return t; };
  D.v = t => { if (D.TAAL === 'nl' || typeof t !== 'string' || !t) return t; let r = uit.get(t); if (r === undefined) { r = zoek(t); if (uit.size > 2000) uit.clear(); uit.set(t, r); } return r; };
  // de vaste tekst uit index.html, een keer bij het begin
  D.vertaalblad = () => { if (D.TAAL === 'nl') return; document.documentElement.lang = D.TAAL; const w = document.createTreeWalker(document.getElementById('v').parentNode, NodeFilter.SHOW_TEXT, n => /^(SCRIPT|STYLE)$/.test(n.parentNode.nodeName) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT); while (w.nextNode()) { const n = w.currentNode, t = n.nodeValue.trim(); if (/[a-z]{2}/i.test(t)) n.nodeValue = n.nodeValue.replace(t, () => D.v(t.replace(/\s+/g, ' '))); } };
})();
