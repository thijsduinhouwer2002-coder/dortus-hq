#!/usr/bin/env python3
"""Haalt de kerstkorting (XMAS30, 30%) van dortus.com en controleert daarna zelf.

  python m61-kerst-weg-2312.py MAP              proefdraai: toont wat er verandert, schrijft niets
  python m61-kerst-weg-2312.py MAP --schrijf    past MAP aan (weigert voor 27 dec 06:59 NL)
  python m61-kerst-weg-2312.py MAP --controle   alleen controleren
  python m61-kerst-weg-2312.py MAP --live       na het pushen: dezelfde controle op https://dortus.com, met curl

Extra: --te-vroeg schrijft ook voor het einde van de actie (alleen voor een proefkopie).
Einde 0 = schoon. Einde 1 = er staat nog iets, met bestand en regel. Einde 2 = verkeerd gebruikt.
Raakt alleen kerstregels, het kerstscript en kerstprijzen aan. Regeleindes blijven gelijk.
"""
import html
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone

EINDE = datetime(2026, 12, 27, 5, 59, tzinfo=timezone.utc)
TEKST = ('.html', '.htm', '.js', '.mjs', '.css', '.txt', '.xml', '.json', '.md', '.svg', '.webmanifest')
PERSONAL, STUDIO = '1mHrvgaPRTHFGYM4QWZSCA', 'Lzd8uGgbNKd3Wcu8rV1RBQ'
LEEG = {'br', 'img', 'hr', 'input', 'meta', 'link', 'source', 'wbr', 'area', 'col', 'embed', 'track'}

# Kerst in de talen van de site en de talen die er nog bij kunnen komen.
KERST = (r'christmas|x-?mas|festive|holiday sale|weihnacht|navid(?:ad|eñ)|no[eë]l\b|\bnatal(?:e|ina|izi\w*)?\b|\bkerst'
         r'|크리스마스|성탄|圣诞|聖誕|耶诞|耶誕|クリスマス|рождеств|різдв|święt|świąt|bożego narodzenia|vánoc|vianoc'
         r'|karácsony|crăciun|yılbaşı|\bjul(?:e|rea|tilbud|erbjud|kampan)|joulu|giáng sinh|คริสต์มาส|عيد الميلاد|क्रिसमस|χριστούγ')
KORTING = (r'(?<!\d)30\s?(?:%|％|٪|percent|prozent|procent|por ciento|por cento|pour cent|persen|per cento|процент|퍼센트|프로)'
           r'|(?<![\w%])%\s?30(?!\d)|(?<![\d.])7(?:\.0)?\s?折|七折|(?<!\d)3\s?割|三割|30\s?パーセント|\d\d\s?% off')
PRIJS = r'(?<![\d.,])(?:13|34)[.,]30(?!\d)'
MAAND = (r'dec(?:ember|\.)?|dez(?:ember|embro|\.)?|d[ée]c(?:embre|\.)?|dic(?:iembre|embre|\.)?|des(?:ember|\.)?'
         r'|декабря|грудня|grudnia|prosince|aralık|decembrie|joulukuuta|tháng 12')
DATUM = (rf'\b(?:{MAAND})\s?(?:22\s?(?:[–—-]|to)\s?)?(?:{MAAND})?\s?2[67]\b|\b2[67]\.?\s(?:de\s|di\s)?(?:{MAAND})(?!\w)'
         r'|12\s?[月월]\s?2[67]')
DATUM = rf'(?:{DATUM})(?!,?\s(?:19|20(?!26))\d\d)'      # "27 December 2019" gaat niet over deze actie
SCRIPT = r'sale-xmas|data-sale|sale-[\w-]+\.js|2026-12-2[67]T0[56]:59|priceValidUntil"\s*:\s*"2026-12'

ZIN = re.compile('|'.join((KERST, KORTING, PRIJS, DATUM)), re.I)
HARD = re.compile('|'.join((KERST, PRIJS, SCRIPT, r'\d\d\s?% off')), re.I)       # voor js, css en scriptblokken
SCRIPTNAAM = re.compile(r'(?:sale|xmas|kerst|christmas)[\w-]*\.m?js$', re.I)
TAG = re.compile(r'<!--.*?-->|<(/?)([a-zA-Z][\w-]*)((?:"[^"]*"|\'[^\']*\'|[^>"\'])*)>', re.S)


def lees(pad):
    with open(pad, encoding='utf-8', newline='') as f:
        return f.read()


def bestanden(map_):
    for wortel, mappen, namen in os.walk(map_):
        mappen[:] = sorted(m for m in mappen if m not in ('.git', 'node_modules'))
        for naam in sorted(namen):
            if naam.lower().endswith(TEKST):
                pad = os.path.join(wortel, naam)
                yield os.path.relpath(pad, map_).replace('\\', '/'), pad


def kaal(t):
    """Zichtbare tekst: zonder tags, entiteiten uitgeschreven, harde spaties gewoon."""
    t = html.unescape(TAG.sub(' ', t))
    return re.sub(r'[\s\u00a0\u202f\u2009]+', ' ', t).strip()


def element_eind(t, m):
    """Waar het element dat bij begintag m hoort ophoudt (None als het niet sluit)."""
    naam = m.group(2).lower()
    if naam in LEEG or m.group(3).rstrip().endswith('/'):
        return m.end()
    diepte = 1
    for n in TAG.finditer(t, m.end()):
        if n.group(2) and n.group(2).lower() == naam:
            if n.group(1):
                diepte -= 1
                if not diepte:
                    return n.end()
            elif not n.group(3).rstrip().endswith('/'):
                diepte += 1
    return None


def knip(t, a, b):
    """Haalt t[a:b] weg; stond het alleen op zijn regels, dan gaan die regels helemaal weg."""
    regel = t.rfind('\n', 0, a) + 1
    na = re.compile(r'[ \t]*(\r?\n|$)').match(t, b)
    if not t[regel:a].strip() and na:
        return t[:regel] + t[na.end():]
    if re.match(r'\s*</', t[b:]):            # laatste in zijn blok: ook de spatie ervoor
        while a and t[a - 1] in ' \t':
            a -= 1
    return t[:a] + t[b:]


def weg_met(t, klopt, log, soort):
    """Verwijdert elk element waarvan de begintag aan klopt(naam, attributen, inhoud) voldoet."""
    plek = 0
    while True:
        for m in TAG.finditer(t, plek):
            if not m.group(2) or m.group(1):
                continue
            if not klopt(m.group(2).lower(), m.group(3), None):
                continue
            eind = element_eind(t, m)
            if eind is None or not klopt(m.group(2).lower(), m.group(3), t[m.start():eind]):
                continue
            log.append((soort, kaal(t[m.start():eind])[:140] or t[m.start():eind][:140]))
            t = knip(t, m.start(), eind)
            plek = max(0, m.start() - 200)
            break
        else:
            return t


def klasse(attr):
    m = re.search(r'\bclass\s*=\s*(["\'])(.*?)\1', attr, re.S)
    return m.group(2).split() if m else []


def alleen_kerst(stuk):
    """Waar als het stuk een korte kerstmelding is en verder niets."""
    tekst = kaal(stuk)
    if not tekst or len(tekst) > 260 or not re.search(KERST + '|' + KORTING, tekst, re.I) or not re.search(DATUM + '|' + KERST, tekst, re.I):
        return False
    zinnen = [z for z in re.split(r'(?<=[a-z\d%)]{2}[.!?])\s+(?=[A-Z])|(?<=[。！？])', tekst) if z.strip()]
    kort = re.compile(r'^(?:see it|get it|buy|shop|already applied|automatically|no code)\b', re.I)
    return all(ZIN.search(z) or kort.search(z) for z in zinnen)


def stijl_weg(t, log):
    """Stijlregels die alleen voor de kerstregel bestaan, ook midden op een regel."""
    t, n = re.subn(r'(^|[}>])([ \t]*)[\w.-]*(?:\[data-sale(?:-only)?\]|\.sale-xmas)[^{},\n]*\{[^{}]*\}', r'\1', t, flags=re.M)
    log += [('stijl', 'regel voor de kerstprijs')] * n
    return t


def maak_schoon(t, scripts, log):
    t = stijl_weg(t, log)
    # 1. alles met klasse sale-xmas (of een nieuwe klasse met xmas) en alles met data-sale-only
    t = weg_met(t, lambda n, a, s: any('xmas' in k.lower() for k in klasse(a)), log, 'kerstregel')
    t = weg_met(t, lambda n, a, s: bool(re.search(r'\sdata-sale-only\b', a)), log, 'kerstregel')
    # 2. scriptregels die een kerstscript laden
    def laadt(n, a, s):
        m = re.search(r'\bsrc\s*=\s*["\']?([^"\'\s>]+)', a) if n == 'script' else None
        return bool(m and os.path.basename(m.group(1).split('?')[0]) in scripts)
    t = weg_met(t, laadt, log, 'script')
    # 3. data-sale="$13.30" op een gewone prijs
    t, n = re.subn(r'\sdata-sale=(["\']).*?\1', '', t)
    log += [('prijs', 'data-sale weg, gewone prijs blijft')] * n
    # 4. koopknoppen en links: "30% off" of een kerstprijs wordt de gewone prijs van die licentie
    def knop(m):
        oud = m.group(0)
        prijs = '$49' if STUDIO in oud else '$19' if PERSONAL in oud else None
        if not prijs:
            return oud
        kop, rest = oud[:oud.index('>') + 1], oud[oud.index('>') + 1:]
        rest = re.sub(r',?\s*(?:·\s*|\()?30\s?% off\)?', ', ' + prijs, rest)
        if rest != oud[len(kop):]:
            log.append(('knop', kaal(oud) + '  ->  ' + kaal(rest)))
        return kop + rest
    t = re.sub(r'<a\b[^>]*click-joints-pro[^>]*>.*?</a>', knop, t, flags=re.S)
    # 5. losse kerstprijzen: eerst "doorgestreept $19 plus $13.30", dan elke kerstprijs die nog over is
    for kerst, gewoon in (('13', '19'), ('34', '49')):
        k = rf'(?<![\d.,]){kerst}[.,]30(?!\d)'
        t, a = re.subn(rf'<(s|del|strike)\b[^>]*>[^<]*{gewoon}[^<]*</\1>\s*(?=(?:<[^>]+>\s*)*[^<\d]{{0,6}}{k})', '', t)
        t, b = re.subn(k, gewoon, t)
        log += [('prijs', f'{kerst}.30 -> {gewoon}')] * (a + b)
    # 6. kerstmelding zonder kenmerk, alleen als het hele blokje daarover gaat
    t = weg_met(t, lambda n, a, s: n in ('p', 'li', 'small', 'aside', 'span', 'strong') and (s is None or alleen_kerst(s)),
                log, 'ZONDER KENMERK, kijk na')
    return t


def tagtelling(t):
    tel = {}
    for m in TAG.finditer(t):
        if m.group(2) and m.group(2).lower() not in LEEG:
            n = m.group(2).lower()
            tel[n] = tel.get(n, 0) + (-1 if m.group(1) else 1)
    return {k: v for k, v in tel.items() if v}


def keur(naam, t):
    """Lijst van (regel, wat) die er na 27 dec niet meer hoort te staan."""
    fout = []
    ontcijferd = re.sub(r'\\u([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), t)
    def meld(bron, regex, uitleg):
        for m in regex.finditer(bron):
            fout.append((bron.count('\n', 0, m.start()) + 1, f'{uitleg}: "{" ".join(bron[max(0, m.start() - 40):m.end() + 40].split())}"'))
    if not naam.endswith(('.html', '.htm')):
        meld(ontcijferd, HARD if naam.endswith(('.js', '.mjs', '.css', '.svg')) else ZIN, 'kersttekst')
        return fout
    # scriptblokken en stijlen apart, met de strenge maar kortere lijst; gegevens voor zoekmachines tellen als tekst
    gelijk = lambda m: re.sub(r'[^\n]', ' ', m.group(0))
    code = re.compile(r'<(script|style)\b(?![^>]*ld\+json)[^>]*>.*?</\1>', re.S | re.I)
    for m in code.finditer(ontcijferd):
        for r, w in keur('x.js', m.group(0)):
            fout.append((ontcijferd.count('\n', 0, m.start()) + r, w))
    rest = code.sub(gelijk, ontcijferd)
    meld(rest, re.compile(SCRIPT, re.I), 'kerstcode')
    # zichtbare tekst per regel, plus alt, title, content en aria-label; ook als er tags middenin staan
    for m in re.finditer(r'\b(?:alt|title|content|aria-label|placeholder)\s*=\s*"([^"]*)"', rest):
        if ZIN.search(html.unescape(m.group(1))):
            fout.append((rest.count('\n', 0, m.start()) + 1, 'kersttekst in kenmerk: "' + html.unescape(m.group(1))[:110] + '"'))
    plat = TAG.sub(lambda m: '\n' * m.group(0).count('\n'), rest)
    plat = re.sub(r'[\u00a0\u202f\u2009]', ' ', html.unescape(plat))
    meld(plat, ZIN, 'kersttekst')
    # elke koopknop voor Pro met een prijs moet de gewone prijs noemen
    for m in re.finditer(r'<a\b[^>]*click-joints-pro[^>]*>(.*?)</a>', rest, re.S):
        moet = '49' if STUDIO in m.group(0) else '19' if PERSONAL in m.group(0) else None
        for p in re.findall(r'\$\s?(\d+(?:[.,]\d\d)?)', kaal(m.group(1))):
            if moet and p != moet:
                fout.append((rest.count('\n', 0, m.start()) + 1, f'koopknop toont ${p}, moet ${moet} zijn'))
    return fout


def toon_fouten(fouten):
    for naam, regel, wat in fouten:
        print(f'  FOUT {naam}:{regel}  {wat}')
    print('UITSLAG: ' + (f'NIET SCHOON, {len(fouten)} plek(ken) met de hand nakijken' if fouten else
                         'SCHOON: nergens meer 13.30, 34.30, XMAS, 30% korting of een kerstzin; koopknoppen $19 en $49'))
    return 1 if fouten else 0


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    opties = {a for a in sys.argv[1:] if a.startswith('--')}
    paden = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(paden) != 1 or opties - {'--schrijf', '--controle', '--live', '--te-vroeg'} \
            or not os.path.isfile(os.path.join(paden[0], 'sitemap.xml')):
        print(__doc__)
        return 2
    map_ = paden[0]
    alle = {n: (p, lees(p)) for n, p in bestanden(map_)}

    if '--live' in opties:
        fouten, n = [], 0
        for naam, (_, t) in alle.items():
            if not (naam.endswith('.html') and 'click-joints' in t):
                continue
            url = 'https://dortus.com/' + re.sub(r'(^|/)index\.html$', r'\1', naam)
            r = subprocess.run(['curl', '-sL', '--retry', '2', '-w', '\n%{http_code}', url], capture_output=True)
            tekst, _, code = r.stdout.decode('utf-8', 'replace').rpartition('\n')
            n += 1
            if code != '200' and naam != '404.html':
                fouten.append((url, 0, f'niet gelezen, code {code or "geen"}'))
            fouten += [(url, a, b) for a, b in keur('index.html', tekst)]
            time.sleep(0.3)
        print(f'{n} pagina\'s live gelezen.')
        return toon_fouten(fouten)

    if '--controle' in opties:
        return toon_fouten([(n, a, b) for n, (_, t) in alle.items() for a, b in keur(n, t)])

    schrijf = '--schrijf' in opties
    if schrijf and datetime.now(timezone.utc) < EINDE and '--te-vroeg' not in opties:
        print('GESTOPT: de korting loopt nog tot zo 27 dec 06:59 NL. Er is niets gewijzigd.')
        return 2

    # kerstscripts: naam zegt sale, xmas of kerst en de inhoud gaat over deze actie
    weg = {n for n, (_, t) in alle.items() if SCRIPTNAAM.search(os.path.basename(n)) and HARD.search(t)}
    scripts = {os.path.basename(n) for n in weg}
    nieuw, fouten, veranderd = {}, [], 0
    for naam, (pad, t) in alle.items():
        if naam in weg:
            print(f'BESTAND WEG  {naam}')
            continue
        log = []
        n = (maak_schoon(t, scripts, log) if naam.endswith(('.html', '.htm'))
             else stijl_weg(t, log) if naam.endswith('.css') else t)
        nieuw[naam] = n
        if n != t:
            veranderd += 1
            print(f'{naam}')
            for soort, wat in log:
                print(f'    {soort}: {wat}')
            if tagtelling(n) != tagtelling(t):
                fouten.append((naam, 0, 'HTML sluit niet meer hetzelfde als eerst'))
        fouten += [(naam, a, b) for a, b in keur(naam, n)]
    print(f'\n{veranderd} pagina\'s veranderd, {len(weg)} script(s) weg, {len(nieuw)} bestanden gecontroleerd.')
    if schrijf:
        for naam, n in nieuw.items():
            if n != alle[naam][1]:
                with open(alle[naam][0], 'w', encoding='utf-8', newline='') as f:
                    f.write(n)
        for naam in weg:
            os.remove(alle[naam][0])
        print('Geschreven in ' + map_)
    else:
        print('Proefdraai: niets geschreven.')
    return toon_fouten(fouten)


if __name__ == '__main__':
    sys.exit(main())
