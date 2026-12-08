# Kijkt de downloads van /tools/orient/ na met trimesh: waterdicht, zelfde volume als het voorbeeld, op z = 0.
import sys, trimesh
D = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/dortus"
bron = trimesh.load(D + "/tools/orient/example-t-bracket.stl")
fout = 0
def ja(c, wat):
    global fout
    if not c: fout += 1
    print("GOED" if c else "FOUT", wat)
print("voorbeeld: waterdicht", bron.is_watertight, "volume", round(bron.volume, 1), "maat", [round(x, 1) for x in bron.extents])
for f in ["pagina_beste.stl", "pagina_zoals-geladen.stl", "uit_t_beste.stl"]:
    m = trimesh.load(f)
    print(f, "waterdicht", m.is_watertight, "volume", round(m.volume, 1), "maat", [round(x, 1) for x in m.extents], "min z", round(m.bounds[0][2], 4))
    ja(m.is_watertight, f + " waterdicht")
    ja(abs(m.volume - bron.volume) < 0.001 * bron.volume, f + " zelfde volume")
    ja(abs(m.bounds[0][2]) < 1e-3, f + " staat op z = 0")
ja(abs(trimesh.load("pagina_beste.stl").extents[2] - 16) < 0.01, "beste kant is 16 mm hoog (plat op de zijkant)")
print("ALLES GOED" if not fout else f"{fout} FOUT")
