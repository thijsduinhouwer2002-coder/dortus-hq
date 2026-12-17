# Roept controle() uit Codex' stlcontrole.py aan (het script zelf stopt op NameError 'args' in __main__).
import sys, importlib.util
from pathlib import Path
s = importlib.util.spec_from_file_location("stlc", "C:/Users/thijs/Projects/dortus-hq/organisatie/codex/samenwerking/stlcontrole.py")
m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
print("kit bestand driehoeken open raak herhaald_punt dubbel open_na raak_na tegengesteld open_zonder_paar raak_zonder_paar sha")
for d in sys.argv[1:]:
    t = [0] * 10
    for p in sorted(Path(d).rglob("*.stl")):
        r = m.controle(p); print(d, *r)
        t = [a + b for a, b in zip(t, r[1:11])]
    print(d, "TOTAAL", *t)
