"""Geeft het product overal een andere naam en pakt de zip opnieuw in.
Gebruik: python3 hernoem.py "Nieuwe Naam"
Daarna nog met de hand: demo/monteer.py draaien (eindbeeld van de film) en een nieuwe foto van het paneel maken.
"""
import pathlib
import re
import subprocess
import sys

hier = pathlib.Path(__file__).parent
nieuw = sys.argv[1].strip()
kort = lambda s: re.sub(r'[^a-z0-9]+', '_', s.lower()).strip('_')
oud = re.search(r'^NAME = "(.*)"', (hier / 'mimic_maker/naam.py').read_text(), re.M).group(1)
for p in [hier / 'mimic_maker/naam.py', hier / 'mimic_maker/blender_manifest.toml', hier / 'LEESMIJ.md',
          hier / 'demo/demo.css.html', *(hier / 'winkel').glob('*.md')]:
    s = p.read_text()
    p.write_text(s.replace(oud, nieuw).replace(kort(oud), kort(nieuw)))
subprocess.run(['bash', str(hier / 'maak_zip.sh')], check=True)
