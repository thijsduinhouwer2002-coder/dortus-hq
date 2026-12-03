"""Vierkante bundel-thumbnail: de twee GESLAAGDE 2:1-hoofdbeelden onder elkaar, zonder nieuwe tekst (issue #828).
Gebruik: python3 maak_vierkant.py <uitmap>"""
import sys, os
from PIL import Image
root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
pro = Image.open(os.path.join(root, "ontwerp/pro-hoofdbeeld-held/beelden/held-knie-r4-2400x1200.jpg")).convert("RGB")
cuts = Image.open(os.path.join(root, "ontwerp/cuts-hoofdbeeld/beelden/paard-2400x1200.jpg")).convert("RGB")
uit = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(__file__)
naad = 8
doek = Image.new("RGB", (1200, 1200), (12, 12, 16))
h = (1200 - naad) // 2
doek.paste(pro.resize((1200, 600), Image.LANCZOS).crop((0, 0, 1200, h)), (0, 0))
doek.paste(cuts.resize((1200, 600), Image.LANCZOS).crop((0, 600 - h, 1200, 600)), (0, h + naad))
doek.save(os.path.join(uit, "bundel-vierkant-r1-1200x1200.jpg"), quality=90)
doek.resize((600, 600), Image.LANCZOS).save(os.path.join(uit, "bundel-vierkant-r1-600x600.jpg"), quality=90)
doek.resize((256, 256), Image.LANCZOS).save(os.path.join(uit, "bundel-vierkant-r1-256x256.jpg"), quality=90)
print("klaar")
