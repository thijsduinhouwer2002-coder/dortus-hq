"""De renders: het figuur dat Pro maakte staat stijf op een bureau, valt uiteen in zijn delen en staat daarna in een andere houding. Cycles, op de processor.
  blender -b <figuur.blend> --factory-startup --python-exit-code 1 --python beelden.py -- <uitmap> <deel> <delen> <assets> [maat 1600] [samples 48]
<figuur.blend> komt uit ontwerp/winkelset/bouw_vroid.py (echte Figure from rig). Figuur, kleur en gewrichten: ontwerp/winkelset/atelier.py; bureau en licht:
x31-film/renders.py. Beide worden ingelezen, niet gekopieerd. De hoeken blijven binnen wat Pro voor dit figuur gaf (atelier.lokaal kapt ze af).
Uit: beeld-000.jpg tot beeld-074.jpg, vierkant; clip.py snijdt er de drie maten uit. TIJDLIJN: 75 beelden, 30 per seconde. KIJKJE=1: snel, zonder Cycles."""
import bpy, json, math, os, sys, time
import numpy as np
from mathutils import Matrix, Vector
A = sys.argv[sys.argv.index("--") + 1:]; UIT, DEEL, DELEN, ASSETS = os.path.abspath(A[0]), int(A[1]), int(A[2]), os.path.abspath(A[3]); MAAT = int(A[4]) if len(A) > 4 else 1600; SMP = int(A[5]) if len(A) > 5 else 48
HIER = os.path.dirname(os.path.abspath(__file__)); WORTEL_ = os.path.join(HIER, *[".."] * 5); N = 75; os.makedirs(UIT, exist_ok=True); T0 = time.time()


def zeg(*a): print("[beelden] %5.0f s" % (time.time() - T0), *a, flush=True)


def lees(pad, vervang=()):
    s = open(pad, encoding="utf-8").read()
    for a, b in vervang:
        if s.count(a) != 1: sys.exit(f"FOUT: {pad} is veranderd, {a!r} niet precies een keer gevonden")
        s = s.replace(a, b)
    return s


# ---------- figuur, kleur en gewrichten
at = os.path.join(WORTEL_, "ontwerp", "winkelset", "atelier.py"); sys.argv[sys.argv.index("--") + 1:] = [UIT, "100"]
for k in ("LUS", "EXTRA_SHOTS", "BEWAAR", "KLEUR"): os.environ.pop(k, None)
os.environ.update(SHOTS="", VOOR="+y"); F = {"__name__": "atelier", "__file__": at}
exec(compile(lees(at, [('sc.cycles.denoiser = "OPTIX"', 'sc.cycles.denoiser = "OPENIMAGEDENOISE"'), ('sc.cycles.device = "GPU"', 'sc.cycles.device = "CPU"')]), at, "exec"), F)
P, J, sc = F["P"], F["J"], F["sc"]
if len(J) < 8 or len(P) < 9: sys.exit(f"FOUT: {len(J)} gewrichten en {len(P)} delen, 8 en 9 verwacht")
zeg("gewrichten", len(J), "delen", len(P), "nek", "ja" if "head" in J else "nee (hoofd vast aan de romp)"); F["kleur"]("eigen")
for o in list(sc.objects):
    if o not in P.values(): bpy.data.objects.remove(o)

# ---------- bureau
rp = os.path.join(HIER, "..", "x31-film", "renders.py"); s = lees(rp, [('blok("blad", (2.2, .9, .03), (.1, .22, -.015), m)', 'blok("blad", (2.2, 1.8, .03), (.1, -.23, -.015), m)')])   # blad dieper: de staande maat kijkt lager
D = {"bpy": bpy, "math": math, "os": os, "Vector": Vector, "Matrix": Matrix, "ASSETS": ASSETS, "sc": sc}
for a, b in (("def stof(", "\n\nm = een.matrix_world"), ("def blok(", "\n\nif WAT in (")):
    if s.count(a) != 1 or s.count(b) != 1: sys.exit("FOUT: x31-film/renders.py is veranderd")
    exec(compile(s[s.index(a):s.index(b)], rp, "exec"), D)
D["bureau"](); D["kijk"]((.0, -1.30, .245), (0, 0, .165), 56, 5.6, (0, -.03, .17)); D["cam"].sensor_fit = "HORIZONTAL"; D["cam"].sensor_width = 36


# ---------- beweging
def zacht(t): t = min(1, max(0, t)); return t * t * (3 - 2 * t)


tw = F["twist"]; NEER, OP, VOORR = F["NEER"], F["OP"], F["VOORR"]; achter = tw("left", (NEER - VOORR).normalized())   # zelfde zwaai als het goedgekeurde winkelbeeld (short_a_plank.py)
STIJF = {d: (0., 0., 0.) if j["t"] == "k" else 0. for d, j in J.items()}
ZWAAI = {**F["houding"](("neer", 0, 0, 0), ("op", 18, 0, 58), (0, 0), (10, 38), (0, 9, 5)), "left upper arm": (achter, -13, 13), "left forearm": 50}


def meng(a, b, t):
    if isinstance(a, tuple) or isinstance(b, tuple):
        a, b = (x if isinstance(x, tuple) else (0., 0., float(x or 0)) for x in (a, b)); d = (b[0] - a[0] + 180) % 360 - 180
        return (a[0] + d * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t)
    return a + (b - a) * t


def stand(n):
    """Beeld n: 0-15 uit elkaar, 16-31 stil uit elkaar, 28-52 naar de nieuwe houding, 40-60 weer in elkaar, daarna een keer zwaaien en stilstaan op 74."""
    uit = .62 * (1 - (1 - min(1, n / 15)) ** 3) * (1 - zacht((n - 40) / 20)); h = {d: meng(STIJF[d], ZWAAI.get(d, 0), zacht((n - 28) / 24)) for d in J}
    if "right forearm" in h: h["right forearm"] += 14 * math.sin(math.pi * min(1, max(0, (n - 56) / 18))) ** 2
    return h, uit, 180 - 24 * zacht((n - 6) / 62)


def punten(d): c = np.empty(len(P[d].data.vertices) * 3, np.float32); P[d].data.vertices.foreach_get("co", c); return c.reshape(-1, 3)[::3]


VOET = {d: punten(d) for d in ("left shin", "right shin")}


def zet(n):
    """atelier zet het hoekpunt van de doos op de tafel; een gebogen been laat het figuur dan zweven. Hier telt het echte laagste punt van de voeten."""
    h, uit, draai = stand(n); F["zet"](h, uit, draai); laag = 9.
    for d, c in VOET.items(): m = np.array(P[d].matrix_world); laag = min(laag, float((c @ m[2, :3] + m[2, 3]).min()))
    for o in P.values(): o.matrix_world = Matrix.Translation((0, 0, -laag)) @ o.matrix_world
    bpy.context.view_layer.update()


# ---------- vooraf: past alles in de smalste maat (staand en vierkant: het midden, 9/16 van het vierkant)?
from bpy_extras.object_utils import world_to_camera_view as naar_beeld
sc.render.resolution_x = sc.render.resolution_y = MAAT; sc.render.resolution_percentage = 100; rand, G = [9., -9., 9., -9.], []
for n in range(N):
    zet(n); q = [naar_beeld(sc, sc.camera, o.matrix_world @ Vector(c)) for o in P.values() for c in o.bound_box]; k = [min(p.x for p in q), max(p.x for p in q), min(p.y for p in q), max(p.y for p in q)]; G.append([round(v, 4) for v in k])
    rand = [min(rand[0], k[0]), max(rand[1], k[1]), min(rand[2], k[2]), max(rand[3], k[3])]
zeg("figuur in beeld (0 tot 1, x en y van onder)", [round(v, 3) for v in rand])
if DEEL == 1: json.dump(dict(gewrichten=len(J), delen=len(P), nek="head" in J, kader=G, maat=MAAT, samples=SMP), open(f"{UIT}/beelden.json", "w"))
if rand[0] < .5 - 9 / 32 or rand[1] > .5 + 9 / 32: zeg("LET OP: armen vallen buiten de smalle maten; clip.py zoomt dan uit")
if rand[0] < 0 or rand[1] > 1 or rand[2] < 0 or rand[3] > 1: sys.exit("FOUT: figuur valt buiten het vierkant")

r = sc.render; c = sc.cycles; r.engine = "CYCLES"; c.device = "CPU"; c.samples = SMP; c.use_adaptive_sampling = True; c.use_denoising = True; c.max_bounces = 6; r.film_transparent = False; r.use_persistent_data = True
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = 0.
if os.environ.get("KIJKJE"): r.engine = "BLENDER_WORKBENCH"; r.resolution_percentage = 25; sc.display.shading.color_type = "TEXTURE"; sc.display.shading.light = "STUDIO"
r.image_settings.file_format = "JPEG"; r.image_settings.quality = 95
for n in range(DEEL - 1, N, DELEN):
    zet(n); r.filepath = f"{UIT}/beeld-{n:03d}.jpg"; bpy.ops.render.render(write_still=True); zeg("beeld", n)
zeg("KLAAR deel", DEEL)
