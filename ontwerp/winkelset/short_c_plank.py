"""Short C, het eindbeeld: onze hond op hetzelfde podium als proef A, 10 seconden, 1080 x 1920, 30 beelden per seconde, Eevee. Starten met short_c.sh plank-proef,
plank-beweging of plank. Decor, kleuren (B: roze, wit, blauw) en gewrichten komen uit atelier.py; short_a_plank.py blijft ongemoeid.
Vaste camera. De hond tilt een voorpoot op, houdt de kop scheef en zet de poot weer neer. De andere drie poten blijven precies in de ruststand op de plaat.
Hoeken blijven binnen wat Pro gaf: kogel 20 graden (hier hooguit 19), elleboog 120. Begin en eind zijn dezelfde stand, dus de Short loopt mooi rond.
De snijvlakken krijgen de kleur van hun eigen deel: in atelier.py zijn ze donkerder, dat gaf een vlak grijs stuk in de ellebogen en banden om de romp.
Afgebroken? Zelfde regel nog eens: beelden die er al zijn slaat hij over.
Omgeving: POOT=left|right  SAMPLES=32  AFST=1.15 (kleinste afstand)  SNIJKLEUR=1 (donkere snijvlakken terug)  RT=1  BEELDEN=0,120 (alleen deze)"""
import math, os, sys, time
_I = sys.argv.index("--"); MAP, WIJS = sys.argv[_I + 1], (sys.argv[_I + 2] if len(sys.argv) > _I + 2 else "proef")
if WIJS not in ("proef", "beweging", "vol"): sys.exit("[plank] kies proef, beweging of vol")
os.makedirs(MAP, exist_ok=True)
sys.argv[_I + 1:] = [MAP, "100"]
for _k in ("LUS", "EXTRA_SHOTS", "BEWAAR", "KLEUR", "REEKS"): os.environ.pop(_k, None)
os.environ.update(SHOTS="", RX="1080", RY="1920", VOOR="-y")
_A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "atelier.py")
exec(compile(open(_A, encoding="utf-8").read(), _A, "exec"), globals())      # bouwt decor en figuur, rendert niets (SHOTS leeg)
import numpy as np
FPS, DUUR = 30, 10.0; N = int(FPS * DUUR)
def zeg(t): print(f"[plank] {t}", flush=True)
if len(J) != 9: zeg(f"FOUT: {len(J)} gewrichten, 9 verwacht"); sys.exit(1)
kleur("B")
if os.environ.get("SNIJKLEUR") != "1":
    for o in P.values(): o.data.materials[1] = o.data.materials[0]

# ---------- beweging
POOT = os.environ.get("POOT", "left")
if POOT not in ("left", "right"): sys.exit("[plank] POOT is left of right")
_lokaal = lokaal
def lokaal(d, pose):                                # de kop apart: in atelier.py knikken bij een hond allebei de assen, en dan kantelt hij nooit opzij
    if d != "head": return _lokaal(d, pose)
    kant, knik = pose.get("head", (0, 0)); a, lim = J["head"]["a"], J["head"]["max"] - 1; tot = math.hypot(kant, knik)
    if tot > lim: kant, knik = kant * lim / tot, knik * lim / tot
    opzij = a.cross(Vector((1, 0, 0))).normalized()  # draaien hierom brengt de nek naar +x, dus de kop scheef
    return rond(J["head"]["p"], Matrix.Rotation(math.radians(kant), 3, opzij) @ Matrix.Rotation(math.radians(knik), 3, Vector((1, 0, 0))))
def loop_(t, punten):                               # vloeiend langs (tijd, waarde), zacht bij elk punt
    for (t0, a), (t1, b) in zip(punten, punten[1:]):
        if t <= t1: return a + (b - a) * zacht((t - t0) / (t1 - t0))
    return punten[-1][1]
KANT = 1 if POOT == "left" else -1
def houding_op(t):
    op_ = loop_(t, [(0.9, 0), (2.9, 1), (6.6, 1), (8.9, 0)])
    wieg = op_ * math.sin(2 * math.pi * (t - 2.9) / 2.6)                      # de poot hangt niet doodstil
    p = {f"{POOT} upper arm": (0, 0, 17 * op_), f"{POOT} forearm": max(0.0, 78 * loop_(t, [(0.7, 0), (2.7, 1), (6.8, 1), (9.1, 0)]) + 4 * wieg)}
    kant = loop_(t, [(-0.8, -4), (1.6, -6), (3.6, 17), (5.9, 17), (8.2, -5), (10.8, -4)]) + 0.8 * math.sin(2 * math.pi * t / 3.3)
    p["head"] = (KANT * kant, 2.0 * math.sin(2 * math.pi * t / 5.0)); return p
def draai_op(t): return -KANT * (33 - 6 * math.sin(math.pi * t / DUUR))       # heen en terug, dus begin en eind passen op elkaar; opgetilde poot aan de camerakant
STEUN = [f"{z} {n}" for z in ("left", "right") for n in ("forearm", "shin") if (z, n) != (POOT, "forearm")]
def punten(d): c = np.empty(len(P[d].data.vertices) * 3, np.float32); P[d].data.vertices.foreach_get("co", c); return c.reshape(-1, 3)[::5]
VOET = {d: punten(d) for d in STEUN + [f"{POOT} forearm"]}
def laagste(d): m = np.array(P[d].matrix_world); return float((VOET[d] @ m[2, :3].T + m[2, 3]).min())
def zet_op(t):
    zet(houding_op(t), 0.0, draai_op(t)); laag = min(laagste(d) for d in STEUN)
    for d in VOLG: P[d].matrix_world = Matrix.Translation((0, 0, -laag)) @ P[d].matrix_world
    bpy.context.view_layer.update()

# ---------- vooraf doortellen: poot, breedte en voeten
t0 = time.time(); uiterst, top, diep, scheef, hoog_, stap, oud = 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, None
for n in range(N):
    zet_op(n / FPS); q = [o.matrix_world @ Vector(c) for o in P.values() for c in o.bound_box]
    uiterst = max(uiterst, max(abs(p.x) for p in q)); top = max(top, max(p.z for p in q))
    l = laagste(f"{POOT} forearm"); diep, hoog_ = min(diep, l), max(hoog_, l); s = [laagste(d) for d in STEUN]; scheef = max(scheef, max(s) - min(s))
    nu = P["head"].matrix_world @ Vector(P["head"].bound_box[0]); stap = max(stap, (nu - oud).length if oud else 0); oud = nu
ZD = 0.146; per_m = 36 / 98                                                    # beeldhoogte per meter afstand bij lens 98
AFSTAND = max(float(os.environ.get("AFST", "1.15")), 2 * uiterst * 1.10 / (per_m * 9 / 16), 2 * (top - ZD) * 1.12 / per_m)
zeg(f"doorgeteld in {time.time() - t0:.0f} s: halve breedte {uiterst*1000:.0f} mm, hoogste punt {top*1000:.0f} mm, camera op {AFSTAND:.2f} m, poot gaat {hoog_*1000:.0f} mm omhoog, "
    f"diepste punt van die poot {diep*1000:.1f} mm (moet boven -1 zijn), hoogteverschil tussen de drie standpoten {scheef*1000:.1f} mm, grootste stap van de kop {stap*1000:.1f} mm per beeld")
if hoog_ < 0.02: zeg("FOUT: de poot komt nauwelijks omhoog, de buigkant klopt niet"); sys.exit(1)
if diep < -0.001: zeg("LET OP: de poot gaat door de plaat; laat in houding_op de elleboog eerder beginnen dan de schouder")
if scheef > 0.003: zeg("LET OP: niet alle drie de standpoten raken de plaat")
camera(AFSTAND, 0.200, ZD, 98, 5.6, 0.5)

# ---------- licht dat rustig beweegt, zelfde als proef A maar in 10 s rond
LAMP = {n: (sc.objects[n], sc.objects[n].data.energy, sc.objects[n].location.copy()) for n in ("hoofd", "randL", "randR")}
def licht_op(t):
    o, e, p = LAMP["hoofd"]; f = math.sin(2 * math.pi * t / DUUR); h = math.radians(16 * f); c, s = math.cos(h), math.sin(h)
    o.location = (p.x * c - p.y * s, p.x * s + p.y * c, p.z + 0.03 * f); o.rotation_euler = (Vector((0, 0, 0.15)) - o.location).to_track_quat("-Z", "Y").to_euler()
    LAMP["randL"][0].data.energy = LAMP["randL"][1] * (1 + 0.30 * f); LAMP["randR"][0].data.energy = LAMP["randR"][1] * (1 - 0.30 * f)

# ---------- Eevee, zelfde instellingen als proef A
ids = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]; r.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in ids else "BLENDER_EEVEE_NEXT"
S_ = int(os.environ.get("SAMPLES", {"proef": 24, "beweging": 8, "vol": 32}[WIJS]))
for k, v in (("taa_render_samples", S_), ("use_shadows", True), ("shadow_ray_count", 1), ("shadow_step_count", 6), ("use_raytracing", os.environ.get("RT") == "1"), ("use_gtao", True)):
    if hasattr(sc.eevee, k):
        try: setattr(sc.eevee, k, v)
        except (TypeError, ValueError) as e: zeg(f"eevee {k} overgeslagen: {e}")
r.fps = FPS; r.resolution_percentage = {"proef": 50, "beweging": 34, "vol": 100}[WIJS]
rij = {"proef": [0, 75, 140, 230], "beweging": list(range(0, N, 3)), "vol": list(range(N))}[WIJS]
if os.environ.get("BEELDEN"): rij = [int(x) for x in os.environ["BEELDEN"].split(",")]
t0, klaar, eerste = time.time(), 0, True
for i, n in enumerate(rij):
    naam = f"proef-{n:03d}" if WIJS == "proef" else f"plank_{(n // 3 if WIJS == 'beweging' else n) + 1:04d}"; pad = os.path.join(MAP, naam + ".png")
    if WIJS != "proef" and os.path.exists(pad) and os.path.getsize(pad) > 20000: continue
    zet_op(n / FPS); licht_op(n / FPS)
    if eerste: bpy.ops.render.render(write_still=False); eerste = False; t0 = time.time()     # de eerste Eevee-render na een wijziging was in deze repo wel eens zwart
    r.filepath = os.path.join(MAP, naam + ".deel.png"); bpy.ops.render.render(write_still=True); os.replace(r.filepath, pad); klaar += 1
    if klaar in (1, 3) or klaar % 25 == 0: zeg(f"{naam}: {(time.time() - t0) / klaar:.1f} s per beeld, nog {(len(rij) - i - 1) * (time.time() - t0) / klaar / 60:.0f} min")
zeg(f"KLAAR {klaar} nieuw, {len(rij)} in totaal: {MAP}")
