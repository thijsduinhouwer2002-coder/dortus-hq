"""Short A, het eindbeeld: VRoid G op de plank, 10 seconden, 1080 x 1920, 30 beelden per seconde, Eevee. Decor, kleuren en gewrichten komen uit atelier.py.
W=C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212; B=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe; cd ontwerp/winkelset
  1. "$B" -b $W/figuren/vroid-g.blend --factory-startup --python-exit-code 1 --python short_a_plank.py -- $W/short-a/plank-proef proef      3 beelden, halve maat, 2 min (GOK)
  2. zelfde regel met  $W/short-a/plank-beweging beweging      100 beelden op een derde maat, om de beweging te beoordelen, 5 min (GOK)
  3. zelfde regel met  $W/short-a/plank vol      300 beelden, 15 tot 25 min (GOK). Afgebroken? Zelfde regel nog eens: beelden die er al zijn slaat hij over.
Elke start kost eerst een minuut of twee voor de kleuren van de avatar. Er mag geen andere Blender draaien (dortus-lokaal/blender-slot).
Een vaste camera. Het figuur gaat zonder stilstand van hand in de zij naar zwaaien naar een opgetild been; elk gewricht begint op een ander moment.
Hoeken blijven binnen wat Pro voor dit figuur gaf (atelier.lokaal kapt ze af). Het hoofd kantelt niet: bij G sloeg Pro de nek over. Goud = gewricht.
Vooraf telt het script alle 300 standen door: breedte (camera vanzelf ver genoeg) en de voet van het opgetilde been (nooit door de plaat).
Omgeving: SAMPLES=32  AFST=1.30 (kleinste afstand)  RT=1 (Eevee met weerspiegeling, trager)  BEELDEN=0,120 (alleen deze)"""
import math, os, sys, time
_I = sys.argv.index("--"); MAP, WIJS = sys.argv[_I + 1], (sys.argv[_I + 2] if len(sys.argv) > _I + 2 else "proef")
if WIJS not in ("proef", "beweging", "vol"): sys.exit("[plank] kies proef, beweging of vol")
os.makedirs(MAP, exist_ok=True)
sys.argv[_I + 1:] = [MAP, "100"]
for _k in ("LUS", "EXTRA_SHOTS", "BEWAAR", "KLEUR", "REEKS"): os.environ.pop(_k, None)
os.environ.update(SHOTS="", RX="1080", RY="1920", VOOR="+y")
_A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "atelier.py")
exec(compile(open(_A, encoding="utf-8").read(), _A, "exec"), globals())      # bouwt decor en figuur, rendert niets (SHOTS leeg)
import numpy as np
FPS, DUUR = 30, 10.0; N = int(FPS * DUUR)
def zeg(t): print(f"[plank] {t}", flush=True)
if len(J) < 8: zeg(f"FOUT: {len(J)} gewrichten, 8 verwacht"); sys.exit(1)
kleur("eigen")

# ---------- houdingen: dezelfde als de goedgekeurde winkelbeelden (reeks.json: G3_ZIJ, G3_ZWAAI, G3_KNIE)
ACHTER_LAAG, ACHTER_HOOG = twist("left", (NEER - VOORR).normalized()), twist("left", (OP - VOORR).normalized())
def stand(rechts, benR, linksarm, linkself): return {**houding(("neer", 0, 0, 0), rechts, (0, 0), benR, (0, 0, 0)), "left upper arm": linksarm, "left forearm": linkself}
ZIJ = stand(("neer", -18, 6, 78), (5, 8), (ACHTER_LAAG, -15, 10), 34)
ZWAAI = stand(("op", 18, 0, 58), (6, 10), (ACHTER_LAAG, -13, 13), 50)
KNIE = stand(("neer", -18, 6, 70), (16, 80), (ACHTER_HOOG, 13, 13), 48)
SLOT = stand(("neer", -14, 10, 52), (12, 52), (ACHTER_HOOG, 15, 8), 74)
ROUTE = [(-0.6, ZIJ), (2.7, ZWAAI), (4.9, ZWAAI), (7.6, KNIE), (10.6, SLOT)]        # begint en eindigt buiten beeld: nooit een stilstaand begin of eind
LAG = {"left upper arm": 0.35, "left forearm": 0.60, "right upper arm": 0.0, "right forearm": 0.25, "right thigh": -0.30, "right shin": 0.10}
def meng_kort(a, b, t):
    if isinstance(a, tuple) or isinstance(b, tuple):
        a, b = (x if isinstance(x, tuple) else (0, 0, float(x or 0)) for x in (a, b)); d = (b[0] - a[0] + 180) % 360 - 180      # bovenarm langs de korte kant
        return (a[0] + d * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t)
    return float(a or 0) + (float(b or 0) - float(a or 0)) * t
def glad(t): t = max(0.0, min(1.0, t)); return 0.75 * (t * t * (3 - 2 * t)) + 0.25 * t       # vloeiend, maar in de standen valt de beweging niet helemaal stil
def houding_op(t, extra=0.0):
    p = {}
    for d in J:
        s = t - LAG.get(d, 0.0); i = next((q for q in range(len(ROUTE) - 1) if s < ROUTE[q + 1][0]), len(ROUTE) - 2)
        (t0, a), (t1, b) = ROUTE[i], ROUTE[i + 1]; p[d] = meng_kort(a.get(d, 0), b.get(d, 0), glad((s - t0) / (t1 - t0)))
    zwaai = zacht((t - 2.3) / 0.6) * (1 - zacht((t - 4.7) / 0.7)); p["right forearm"] += 17 * zwaai * math.sin(2 * math.pi * 1.05 * (t - 2.3))     # twee keer zwaaien
    for z, f in (("left", 0.0), ("right", 1.3)):                                      # adem: een graad op en neer
        tw, op, voor = p[f"{z} upper arm"]; p[f"{z} upper arm"] = (tw, op + 1.1 * math.sin(2 * math.pi * t / 3.4 + f), voor)
    dij = p["right thigh"]; p["right thigh"] = (dij[0], dij[1], dij[2] + extra) if isinstance(dij, tuple) else dij + extra
    return p
def draai_op(t): return 40 - 17 * (0.6 * t / DUUR + 0.4 * zacht(t / DUUR))            # het figuur draait heel langzaam mee, de camera staat vast
def punten(d): c = np.empty(len(P[d].data.vertices) * 3, np.float32); P[d].data.vertices.foreach_get("co", c); return c.reshape(-1, 3)[::5]
VOET = {d: punten(d) for d in ("left shin", "right shin")}
def laagste(d): m = np.array(P[d].matrix_world); return float((VOET[d] @ m[2, :3].T + m[2, 3]).min())
def zet_op(t, extra=0.0):
    zet(houding_op(t, extra), 0.0, draai_op(t)); laag = laagste("left shin")          # het linkerbeen is het standbeen en blijft op de plaat
    for d in VOLG: P[d].matrix_world = Matrix.Translation((0, 0, -laag)) @ P[d].matrix_world
    bpy.context.view_layer.update()

# ---------- vooraf doortellen: voet en breedte
t0 = time.time(); til = np.zeros(N)
for n in range(N):
    zet_op(n / FPS)
    while laagste("right shin") < -0.0003 and til[n] < 24: til[n] += 1.5; zet_op(n / FPS, til[n])
breed = np.array([til[max(0, n - 8):n + 9].max() for n in range(N)]); w = np.exp(-0.5 * (np.arange(-15, 16) / 5.0) ** 2); TIL = np.convolve(np.pad(breed, 15, mode="edge"), w / w.sum(), "valid")
uiterst, top, diep, hoek_oud, stap = 0.0, 0.0, 0.0, None, 0.0
for n in range(N):
    zet_op(n / FPS, TIL[n]); q = [o.matrix_world @ Vector(c) for o in P.values() for c in o.bound_box]
    uiterst = max(uiterst, max(abs(p.x) for p in q)); top = max(top, max(p.z for p in q)); diep = min(diep, laagste("right shin"))
    hand_ = P["right forearm"].matrix_world @ Vector(P["right forearm"].bound_box[0]); stap = max(stap, (hand_ - hoek_oud).length if hoek_oud else 0); hoek_oud = hand_
ZD = 0.140; per_m = 36 / 98                                                           # beeldhoogte per meter afstand bij lens 98
AFSTAND = max(float(os.environ.get("AFST", "1.30")), 2 * uiterst * 1.10 / (per_m * 9 / 16), 2 * (top - ZD) * 1.12 / per_m)
zeg(f"doorgeteld in {time.time() - t0:.0f} s: halve breedte {uiterst*1000:.0f} mm, hoogste punt {top*1000:.0f} mm, camera op {AFSTAND:.2f} m, been extra opgetild tot {TIL.max():.1f} graden, "
    f"rechtervoet diepste {diep*1000:.1f} mm (moet boven -1 zijn), grootste stap van de hand {stap*1000:.1f} mm per beeld")
if diep < -0.001: zeg("LET OP: de rechtervoet gaat door de plaat; zet in KNIE of ZWAAI de eerste beenhoek hoger")
camera(AFSTAND, 0.185, ZD, 98, 5.6, 0.5)

# ---------- licht dat rustig beweegt: hoofdlamp in een boog, randlicht wisselt langzaam van kant
LAMP = {n: (sc.objects[n], sc.objects[n].data.energy, sc.objects[n].location.copy()) for n in ("hoofd", "randL", "randR")}
def licht_op(t):
    o, e, p = LAMP["hoofd"]; f = math.sin(2 * math.pi * (t - 1.5) / 11.0); h = math.radians(16 * f); c, s = math.cos(h), math.sin(h)
    o.location = (p.x * c - p.y * s, p.x * s + p.y * c, p.z + 0.03 * f); o.rotation_euler = (Vector((0, 0, 0.15)) - o.location).to_track_quat("-Z", "Y").to_euler(); o.data.energy = e * (1 + 0.08 * math.sin(2 * math.pi * t / 4.3))
    LAMP["randL"][0].data.energy = LAMP["randL"][1] * (1 + 0.30 * f); LAMP["randR"][0].data.energy = LAMP["randR"][1] * (1 - 0.30 * f)

# ---------- Eevee, licht gehouden voor 16 GB
ids = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]; r.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in ids else "BLENDER_EEVEE_NEXT"
S = int(os.environ.get("SAMPLES", {"proef": 24, "beweging": 8, "vol": 32}[WIJS]))
for k, v in (("taa_render_samples", S), ("use_shadows", True), ("shadow_ray_count", 1), ("shadow_step_count", 6), ("use_raytracing", os.environ.get("RT") == "1"), ("use_gtao", True)):
    if hasattr(sc.eevee, k):
        try: setattr(sc.eevee, k, v)
        except (TypeError, ValueError) as e: zeg(f"eevee {k} overgeslagen: {e}")
r.fps = FPS; r.resolution_percentage = {"proef": 50, "beweging": 34, "vol": 100}[WIJS]
rij = {"proef": [30, 120, 250], "beweging": list(range(0, N, 3)), "vol": list(range(N))}[WIJS]
if os.environ.get("BEELDEN"): rij = [int(x) for x in os.environ["BEELDEN"].split(",")]
t0, klaar, eerste = time.time(), 0, True
for i, n in enumerate(rij):
    naam = f"proef-{n:03d}" if WIJS == "proef" else f"plank_{(n // 3 if WIJS == 'beweging' else n) + 1:04d}"; pad = os.path.join(MAP, naam + ".png")
    if WIJS != "proef" and os.path.exists(pad) and os.path.getsize(pad) > 20000: continue
    zet_op(n / FPS, TIL[n]); licht_op(n / FPS)
    if eerste: bpy.ops.render.render(write_still=False); eerste = False; t0 = time.time()     # de eerste Eevee-render na een wijziging was in deze repo wel eens zwart
    r.filepath = os.path.join(MAP, naam + ".deel.png"); bpy.ops.render.render(write_still=True); os.replace(r.filepath, pad); klaar += 1
    if klaar in (1, 3) or klaar % 25 == 0: zeg(f"{naam}: {(time.time() - t0) / klaar:.1f} s per beeld, nog {(len(rij) - i - 1) * (time.time() - t0) / klaar / 60:.0f} min")
zeg(f"KLAAR {klaar} nieuw, {len(rij)} in totaal: {MAP}")
