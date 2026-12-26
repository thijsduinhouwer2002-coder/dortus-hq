#!/usr/bin/env python3
"""X96: staat er nog ergens kerstkorting? Leest alleen, wijzigt niets, opent nooit een kassa.
  python controle.py map MAP     een kopie van de site (alle bestanden)
  python controle.py live        dortus.com met curl: sitemap, vaste pagina's daarbuiten, llms.txt en de kerstscripts
  python controle.py gumroad     onze Gumroad-pagina's en het profiel
  python controle.py alles       live en gumroad
Einde 0 = 0 resten. Einde 1 = er staat nog iets. Gebruikt de toetsen van m61, behalve de datum "12月26日に確認"
(bronvermelding op /ja/click-joints/creators/, geen korting)."""
import html, importlib.util, json, os, re, subprocess, sys, time

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HIER = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('m61', os.path.join(HIER, '..', 'm61-kerst-weg-2312.py'))
m61 = importlib.util.module_from_spec(spec); sys.dont_write_bytecode = True; spec.loader.exec_module(m61)
# een datum waarop wij iets nakeken is geen einddatum van de korting
NAGEKEKEN = re.compile(r'(?:2026年)?12月2[67]日に確認|(?:checked|measured|tested) on (?:\d\d? December|December \d\d?),? 2026', re.I)
EXTRA = re.compile(r'セール|割引セール|30\s?[%％]\s?(?:オフ|割引|OFF)|sale-xmas|data-sale|sale-2212|sale-ko|xmas-?30|utm_campaign=xmas', re.I)
BUITEN = '404.html tt/ yt/ ja/ support.html partners.html click-joints/feedback/ terms.html privacy.html'.split()
GUM = ['', 'l/click-joints-pro', 'l/click-joints-free', 'l/click-cuts', 'l/click-together', 'l/clickbind',
       'l/free-vroid-figure', 'l/pose-and-print-bundle', 'l/split-pro']


def keur(naam, t):
    t = NAGEKEKEN.sub(lambda m: re.sub(r'\S', '.', m.group(0)), t)
    fout = m61.keur(naam, t)
    al = {r for r, _ in fout}
    for m in EXTRA.finditer(t):
        r = t.count('\n', 0, m.start()) + 1
        if r not in al:
            fout.append((r, 'extra: ' + ' '.join(t[max(0, m.start() - 40):m.end() + 40].split())))
    return fout


def haal(url):
    r = subprocess.run(['curl', '-sL', '--retry', '2', '--max-time', '30', '-w', '\n%{http_code}', url], capture_output=True)
    t, _, code = r.stdout.decode('utf-8', 'replace').rpartition('\n')
    return t, code


def doe_map(map_):
    return [(n, r, w) for n, p in m61.bestanden(map_) for r, w in keur(n, m61.lees(p))]


def doe_live():
    s, code = haal('https://dortus.com/sitemap.xml')
    urls = re.findall(r'<loc>([^<]+)</loc>', s)
    if code != '200' or len(urls) < 90:
        return [('sitemap.xml', 0, f'niet gelezen (code {code}, {len(urls)} adressen)')]
    urls += ['https://dortus.com/' + b for b in BUITEN if 'https://dortus.com/' + b not in urls] + ['https://dortus.com/llms.txt']
    fout = []
    for u in urls:
        t, code = haal(u)
        if code != '200' and not u.endswith('404.html'):
            fout.append((u, 0, f'niet gelezen, code {code}'))
        fout += [(u, a, b) for a, b in keur('llms.txt' if u.endswith('.txt') else 'index.html', t)]
        time.sleep(0.2)
    for js in ('sale-2212.js', 'ko/click-joints/sale-ko.js'):
        if haal('https://dortus.com/' + js)[1] != '404':
            fout.append((js, 0, 'kerstscript staat er nog'))
    print(f"{len(urls)} adressen op dortus.com gelezen.")
    return fout


def doe_gumroad():
    fout = []
    for p in GUM:
        t, code = haal('https://duinhouwer8.gumroad.com/' + p)
        naam, m = 'gumroad/' + p, re.search(r'data-page="([^"]+)', t)
        if code != '200' or not m:
            fout.append((naam, 0, f'niet gelezen, code {code}')); continue
        props = json.loads(html.unescape(m[1]))['props']
        plat = html.unescape(re.sub(r'<[^>]+>', ' ', json.dumps(props, ensure_ascii=False)))
        for x in re.finditer(r'XMAS30|30% off|December 26|Dec 26|Christmas|(?<!\d)(?:13|34)\.30|"price_cents": 1330|"original_price_cents": \d+', plat):
            fout.append((naam, 0, ' '.join(plat[max(0, x.start() - 50):x.end() + 50].split())))
        if p.endswith('joints-pro'):
            a = props['product']; stand = {o['name'][:8]: a['price_cents'] + o['price_difference_cents'] for o in a['options']}
            print('Gumroad Pro:', stand, '| kortingscode vanzelf aan:', bool(props.get('discount_code')))
            if stand.get('Personal') != 1900 or stand.get('Studio (') != 4900:
                fout.append((naam, 0, f'gewone prijs klopt niet: {stand}'))
            if props.get('discount_code'):
                fout.append((naam, 0, 'automatische kortingscode staat nog aan'))
        time.sleep(1)
    return fout


wat = sys.argv[1] if len(sys.argv) > 1 else ''
if wat == 'map' and len(sys.argv) == 3 and os.path.isfile(os.path.join(sys.argv[2], 'sitemap.xml')):
    f = doe_map(sys.argv[2])
elif wat in ('live', 'gumroad', 'alles'):
    f = (doe_live() if wat != 'gumroad' else []) + (doe_gumroad() if wat != 'live' else [])
else:
    sys.exit(__doc__)
for n, r, w in f:
    print(f'  REST {n}:{r}  {w[:230]}')
print(f'UITSLAG: {len(f)} resten' + ('' if f else ' (SCHOON)'))
sys.exit(1 if f else 0)
