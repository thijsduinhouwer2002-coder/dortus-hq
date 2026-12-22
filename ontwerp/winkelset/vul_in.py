"""Zet beeldlinks in landing.html en schrijft landing-klaar.html. Beelden zonder link verdwijnen, dus er staat nooit een leeg vak.
Gebruik: python ontwerp/winkelset/vul_in.py [beelden.json] [uitvoer.html] [--zonder-actie] [--voorbeeld]
--zonder-actie haalt de kerstregel weg (na 26 dec). --voorbeeld mag lokale bestanden inbakken en vult prijzen in; dat bestand nooit plaatsen."""
import base64, io, json, os, re, sys
HIER = os.path.dirname(os.path.abspath(__file__))
los = [a for a in sys.argv[1:] if not a.startswith('--')]; vlag = set(sys.argv[1:]) - set(los)
invoer = los[0] if los else os.path.join(HIER, 'beelden.json'); uit = los[1] if len(los) > 1 else os.path.join(HIER, 'landing-klaar.html')
beeld = {k: v for k, v in json.load(open(invoer, encoding='utf8')).items() if v}; s = open(os.path.join(HIER, 'landing.html'), encoding='utf8').read()
def bron(v):
    if v.startswith('https://public-files.gumroad.com/'): return v
    if '--voorbeeld' not in vlag: sys.exit('FOUT: alleen links van https://public-files.gumroad.com/ mogen op de pagina: ' + v)
    from PIL import Image
    im = Image.open(v).convert('RGB'); im.thumbnail((1600, 900)); b = io.BytesIO(); im.save(b, 'JPEG', quality=88); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
gebruikt = []
def figuur(m):
    nr = re.search(r'BEELD (\w+)', m.group(0)).group(1)
    if nr not in beeld: return ''
    gebruikt.append(nr); return re.sub(r'<!-- BEELD.*?-->\n', '', re.sub(r'src="[^"]*"', lambda _: 'src="%s"' % bron(beeld[nr]), m.group(0)))
s = re.sub(r'(?s)<figure.*?</figure>', figuur, s)
s = re.sub(r'<div[^>]*>\s*</div>\n?', '', s)
if '--zonder-actie' in vlag: s = re.sub(r'(?s)<!-- ACTIE START.*?ACTIE EINDE -->\n*', '', s)
if '--voorbeeld' in vlag:
    P = {'Personal': ('$13.30', '$19'), 'Studio (commercial licence, up to 5 people)': ('$34.30', '$49')}
    def prijs(m):
        nu, oud = P[re.search(r'data-gumroad-option="([^"]+)"', m.group(1)).group(1)]; actie = '--zonder-actie' not in vlag; was = 'original-price' in m.group(1)
        return m.group(1) + ((oud if actie else '') if was else (nu if actie else oud)) + '</span>'
    s = re.sub(r'(<span class="cj-(?:was|now)"[^>]*>)[^<]*</span>', prijs, s).replace(' loading="lazy"', '')
if set(beeld) - set(gebruikt): sys.exit('FOUT: onbekend beeldnummer ' + ', '.join(sorted(set(beeld) - set(gebruikt))))
if 'data:image/svg' in s or 'BEELD' in s: sys.exit('FOUT: er staat nog een grijs vak in')
if len(s) > 500000 and '--voorbeeld' not in vlag: sys.exit('FOUT: te lang')
if s.count('data-gumroad-action="buy"') < 3: sys.exit('FOUT: koopknop ontbreekt')
open(uit, 'w', encoding='utf8', newline='\n').write(s); print('klaar:', uit, len(s), 'tekens, beelden', ', '.join(gebruikt))
