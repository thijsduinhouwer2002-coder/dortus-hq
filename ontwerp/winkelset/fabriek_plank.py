"""Filmfabriek, het eindbeeld: 10 seconden op hetzelfde podium als proef A en C, 1080 x 1920, 30 beelden per seconde, Eevee. Starten met fabriek.sh.
blender -b <na-knop.blend> --factory-startup --python-exit-code 1 --python fabriek_plank.py -- <map> <proef|beweging|vol>
Werkt met elk figuur: alleen gewrichten die Pro echt maakte bewegen, en nooit verder dan het gemeten bereik (atelier.lokaal kapt af). Kleuren komen van
ORIGINEEL, het gewricht zelf is goud. Begin en eind zijn dezelfde stand, dus de Short loopt rond. Het laagste punt van het figuur staat altijd op de plaat.
Telt vooraf alle 300 standen door: breedte en hoogte (camera vanzelf ver genoeg) en de grootste stap per beeld. Afgebroken? Zelfde regel nog eens: beelden
die er al zijn slaat hij over. Schrijft plank.json voor de zelfcontrole. Omgeving: SAMPLES=32  AFST=1.15  RT=1  ZAAD=getal (kiest links of rechts)"""
import json, math, os, sys, time
_I = sys.argv.index("--"); MAP, WIJS = sys.argv[_I + 1], sys.argv[_I + 2]
if WIJS not in ("proef", "beweging", "vol"): sys.exit("[plank] kies proef, beweging of vol")
os.makedirs(MAP, exist_ok=True); sys.argv[_I + 1:] = [MAP, "100"]
for _k in ("LUS", "EXTRA_SHOTS", "BEWAAR", "KLEUR", "REEKS", "OMKLEUR"): os.environ.pop(_k, None)
os.environ.update(SHOTS="", RX="1080", RY="1920", VOOR="-y")
_H = os.path.dirname(os.path.abspath(__file__)); _A = os.path.join(_H, "atelier.py"); _S = open(_A, encoding="utf-8").read()
_K = "VOLG = [d for d in ["                              # hier is OUDER net af. Sloeg Pro een schouder of heup over, dan hangt de onderarm of scheen aan de romp
assert _S.count(_K) == 1, "atelier.py is veranderd: de regel VOLG niet precies een keer gevonden"
_S = _S.replace(_K, "OUDER = {d: (o if o in P else 'torso') for d, o in OUDER.items()}\n" + _K)
import bpy
_n = [o for o in bpy.data.objects if o.name.startswith("ORIGINEEL")]
if not _n: sys.exit("[plank] FOUT: ORIGINEEL ontbreekt, dus geen kleuren")
exec(compile(_S, _A, "exec"), globals())                 # bouwt decor en figuur, rendert niets (SHOTS leeg)
import numpy as np
sys.path.insert(0, _H); import fabriek_kleur as FK
FPS, DUUR = 30, 10.0; N = int(FPS * DUUR); LET = []
def zeg(t): print(f"[plank] {t}", flush=True)
def let(t): LET.append(t); zeg("LET OP: " + t)
if len(J) < 3: zeg(f"FOUT: {len(J)} gewrichten, minstens 3 nodig"); sys.exit(1)

# ---------- kleur: huid en snijvlak van het ongesneden figuur, gewricht goud
if BVH is None: zeg("FOUT: atelier vond geen kleurbron"); sys.exit(1)
_mi = np.empty(len(BRON.data.polygons), np.int32); BRON.data.polygons.foreach_get("material_index", _mi)
for d, o in P.items():
    me = o.data; C, Nm = FK.middens(me, RUST[d]); k, _q, ver, nb = FK.dichtst(BVH, C); huid = (ver < 0.9 * HOOG / 220) & (np.abs((nb * Nm).sum(1)) > 0.6); goud = np.array(GOUDVLAK[d], bool) & ~huid
    me.materials.clear(); [me.materials.append(m) for m in BRON.data.materials]; me.materials.append(GOUD)
    me.polygons.foreach_set("material_index", np.where(goud, len(BRON.data.materials), _mi[k]).astype(np.int32)); me.update()

# ---------- beweging: een arm zwaait, het andere been tilt op, de kop kijkt mee; wat Pro oversloeg staat stil
ZAAD = int(os.environ.get("ZAAD", "0")); W_, S_ = ("left", "right") if ZAAD % 2 else ("right", "left")      # zwaaiarm, standbeen
def loop_(t, punten):                                   # vloeiend langs (tijd, waarde), zacht bij elk punt
    for (t0, a), (t1, b) in zip(punten, punten[1:]):
        if t <= t1: return a + (b - a) * zacht((t - t0) / (t1 - t0))
    return punten[-1][1]
def tw(z, van, naar, u): a, b = TW[(z, van)], TW[(z, naar)]; return a + ((b - a + 180) % 360 - 180) * u      # bovenarm draait langs de korte kant
def houding_op(t):
    op_, been = loop_(t, [(0.3, 0), (2.4, 1), (5.4, 1), (7.6, 0)]), loop_(t, [(3.6, 0), (5.9, 1), (7.2, 1), (9.6, 0)]); adem = math.sin(2 * math.pi * t / 5.0); zw = zacht((t - 2.2) / 0.6) * (1 - zacht((t - 5.2) / 0.7))
    p = {f"{W_} upper arm": (tw(W_, "neer", "op", op_), -6 + 24 * op_ + 1.0 * adem, 4), f"{W_} forearm": 24 + 44 * op_ + 17 * zw * math.sin(2 * math.pi * 1.0 * (t - 2.2)),
         f"{S_} upper arm": (tw(S_, "neer", "neer", 0), -6 - 1.0 * adem, 6 + 5 * been), f"{S_} forearm": 30 + 34 * been + 3 * adem,
         f"{W_} thigh": 18 * been, f"{W_} shin": 6 + (56 if f"{W_} thigh" in J else 40) * been, f"{S_} thigh": 0, f"{S_} shin": 0}
    kant = 1 if W_ == "left" else -1; p["head"] = (0, kant * loop_(t, [(0.0, 0), (2.4, 11), (5.0, 11), (7.8, -5), (10, 0)]), 3 + 2 * adem); return p
def draai_op(t): return (1 if W_ == "right" else -1) * (20 - 14 * math.sin(math.pi * t / DUUR))      # heen en terug, dus begin en eind passen op elkaar
def _pt(d): c = np.empty(len(P[d].data.vertices) * 3, np.float32); P[d].data.vertices.foreach_get("co", c); return c.reshape(-1, 3)[::5]
PT = {d: _pt(d) for d in P}
def wereld(d): m = np.array(P[d].matrix_world); return PT[d] @ m[:3, :3].T + m[:3, 3]
def zet_op(t):
    zet(houding_op(t), 0.0, draai_op(t)); laag = min(float(wereld(d)[:, 2].min()) for d in P)
    for d in VOLG: P[d].matrix_world = Matrix.Translation((0, 0, -laag)) @ P[d].matrix_world
    bpy.context.view_layer.update()

# ---------- vooraf doortellen
t0, uiterst, top, stap, oud = time.time(), 0.0, 0.0, 0.0, {}
for n in range(N):
    zet_op(n / FPS); X = {d: wereld(d)[::7] for d in P}; al = np.concatenate(list(X.values())); uiterst, top = max(uiterst, float(np.abs(al[:, 0]).max())), max(top, float(al[:, 2].max()))

    for d in X:
        if d in oud: stap = max(stap, float(np.linalg.norm(X[d] - oud[d], axis=1).max()))
    oud = X
ZD = max(0.12, top / 2 - 0.004); per_m = 36 / 98; AFSTAND = max(float(os.environ.get("AFST", "1.15")), 2 * uiterst * 1.10 / (per_m * 9 / 16), 2 * max(top - ZD, ZD) * 1.18 / per_m)
zeg(f"doorgeteld in {time.time() - t0:.0f} s: halve breedte {uiterst*1000:.0f} mm, hoogste punt {top*1000:.0f} mm, camera op {AFSTAND:.2f} m, grootste stap {stap*1000:.1f} mm per beeld; beweegt: {', '.join(J)}")
if stap > 0.022: let(f"iets springt: {stap*1000:.0f} mm in een beeld")
if AFSTAND > 2.4: let(f"het figuur is erg breed en komt klein in beeld (camera op {AFSTAND:.1f} m)")
camera(AFSTAND, ZD + 0.045, ZD, 98, 5.6, 0.5)

# ---------- licht en Eevee, zelfde als proef A en C
LAMP = {n: (sc.objects[n], sc.objects[n].data.energy, sc.objects[n].location.copy()) for n in ("hoofd", "randL", "randR")}
def licht_op(t):
    o, e, p = LAMP["hoofd"]; f = math.sin(2 * math.pi * t / DUUR); h = math.radians(16 * f); c, s = math.cos(h), math.sin(h)
    o.location = (p.x * c - p.y * s, p.x * s + p.y * c, p.z + 0.03 * f); o.rotation_euler = (Vector((0, 0, 0.15)) - o.location).to_track_quat("-Z", "Y").to_euler()
    LAMP["randL"][0].data.energy = LAMP["randL"][1] * (1 + 0.30 * f); LAMP["randR"][0].data.energy = LAMP["randR"][1] * (1 - 0.30 * f)
ids = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]; r.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in ids else "BLENDER_EEVEE_NEXT"
for k, v in (("taa_render_samples", int(os.environ.get("SAMPLES", {"proef": 24, "beweging": 8, "vol": 32}[WIJS]))), ("use_shadows", True), ("shadow_ray_count", 1), ("shadow_step_count", 6), ("use_raytracing", os.environ.get("RT") == "1"), ("use_gtao", True)):
    if hasattr(sc.eevee, k):
        try: setattr(sc.eevee, k, v)
        except (TypeError, ValueError) as e: zeg(f"eevee {k} overgeslagen: {e}")
r.fps = FPS; r.resolution_percentage = {"proef": 50, "beweging": 34, "vol": 100}[WIJS]
rij = {"proef": [0, 75, 125, 200], "beweging": list(range(0, N, 3)), "vol": list(range(N))}[WIJS]; t0, klaar, eerste = time.time(), 0, True
for i, n in enumerate(rij):
    naam = f"proef-{n:03d}" if WIJS == "proef" else f"plank_{(n // 3 if WIJS == 'beweging' else n) + 1:04d}"; pad = os.path.join(MAP, naam + ".png")
    if WIJS != "proef" and os.path.exists(pad) and os.path.getsize(pad) > 20000: continue
    zet_op(n / FPS); licht_op(n / FPS)
    if eerste: bpy.ops.render.render(write_still=False); eerste = False; t0 = time.time()     # de eerste Eevee-render na een wijziging was in deze repo wel eens zwart
    r.filepath = os.path.join(MAP, naam + ".deel.png"); bpy.ops.render.render(write_still=True); os.replace(r.filepath, pad); klaar += 1
    if klaar in (1, 3) or klaar % 25 == 0: zeg(f"{naam}: {(time.time() - t0) / klaar:.1f} s per beeld, nog {(len(rij) - i - 1) * (time.time() - t0) / klaar / 60:.0f} min")
json.dump(dict(klaar=WIJS == "vol", beelden=len(rij), gewrichten={d: [j["t"], round(j["max"])] for d, j in J.items()}, stap_mm=round(stap * 1000, 1), camera_m=round(AFSTAND, 2), let_op=LET), open(os.path.join(MAP, "plank.json"), "w"), indent=1)
zeg(f"KLAAR {klaar} nieuw, {len(rij)} in totaal: {MAP}")
