"""Maakt de stappenlijsten A1 tot A9 uit de gemeten getallen van standen.py. python3 maak_stappen.py getallen.json <uitmap>
Per opname <code>.json (voor neem_op.sh) en stand.json (welke tussenstand erbij hoort). Elk `merk` wordt later een eigen shot (knip.py)."""
import json, os, sys
G = json.load(open(sys.argv[1])); UIT = sys.argv[2]; os.makedirs(UIT, exist_ok=True); N, P = G["namen"], G["punten"]; F = G["factor"]; HMM = G["hoogte_mm"]
MESH3 = [N["lijf"], N["gezicht"], N["haar"]]
BEELD = {"tekst": "", "vak": "beeld"}
STAND = dict(A1="s1-import", A2="", A3="s1-import", A4="s2-pose", A5="s3-dicht", A6="s4-mm", A7="s5-dikte", A8="s6-goed", A9="s7-schoon")
MM = dict(clip=[1, 20000], kijk=[180, 4, [0, 0, HMM * .5], HMM * 2.25])
RUST3D = [560, 780]                          # rustige plek in het 3D-venster, naast het figuur
RUSTIG = "ov=v3d()[1].spaces.active.overlay; ov.show_extras=False; ov.show_object_origins=False; ov.show_floor=True"


class L:
    def __init__(s): s.s = []
    def d(s, doe, **k): s.s.append(dict(doe=doe, **k)); return s
    def merk(s, n, rust=.25): s.d("merk", naam=n); return s.d("wacht", sec=rust)
    def wacht(s, t): return s.d("wacht", sec=t)
    def klik(s, tekst, vak="scherm", duur=.6, na=.35, met="", dubbel=False, label=None, **k): return s.d("klik", op=dict(tekst=tekst, vak=vak, **k), duur=duur, na=na, met=met, dubbel=dubbel, label=label or tekst)
    def op(s, doel, duur=.6, na=.35, **k): return s.d("klik", op=doel, duur=duur, na=na, **k)
    def muis(s, naar, duur=.6): return s.d("muis", naar=naar, duur=duur)
    def toets(s, t, na=.45): return s.d("toets", toets=t, na=na)
    def typ(s, t): return s.d("typ", tekst=t, per_teken=.22)
    def rij(s, naam, met="", duur=.5, na=.25): return s.d("rij", naam=naam, met=met, duur=duur, na=na)
    def eis(s, wat, waar, nood="", **k): return s.d("eis", wat=wat, waar=waar, nood=nood, **k)
    def py(s, c): return s.d("python", code=c)
    def film(s, b): return s.d("opname", aan=b)
    def beeld(s, duur, **k): return s.d("beeld", duur=duur, **k)
    def meet(s, naam, waarde): return s.d("meet", naam=naam, waarde=waarde)
    def veld(s, naam, waarde, wat, waar, nood, welke=0):
        """Dubbelklik op een getal in Properties, alles kiezen, typen, Enter."""
        s.klik(naam, "eigenschappen", vakx=.76, dubbel=True, na=.25, welke=welke).toets("ctrl+a", .15).typ(waarde).wacht(.2).toets("Return", .5)
        return s.eis(wat, waar, nood)
    def eig(s, ctx, naam):
        """Klik op een pictogram in Properties."""
        return s.op({"tab_eig": ctx}, label=naam, na=.4).eis(naam + "-tabblad", f"gebied('PROPERTIES').spaces.active.context=={ctx!r}", f"gebied('PROPERTIES').spaces.active.context={ctx!r}")
    def drie(s): return s.rij(MESH3[0]).rij(MESH3[1], "ctrl").rij(MESH3[2], "ctrl")
    def tab(s, modus, na=.6): return s.toets("Tab", na).eis("Tab naar " + modus, f"bpy.context.mode=={modus!r}", f"with hier(): bpy.ops.object.mode_set(mode={'EDIT' if 'EDIT' in modus else 'OBJECT'!r})")
    def menu(s, titel, *regels, na=.4):
        """Menu in de balk boven het 3D-venster, dan regel voor regel; een submenu gaat open bij het aanwijzen."""
        s.klik(titel, "boven", kies="rechts", na=.5)
        for r in regels: s.klik(r, "nieuw", duur=.55, na=.45 if r != regels[-1] else na)
        return s
    def uit(s, code, **instel):
        json.dump(dict(instel=dict(leeg=False, muis_begin=RUST3D, **instel), stappen=s.s + [dict(doe="merk", naam="einde")]), open(f"{UIT}/{code}.json", "w"), indent=1); print(code, len(s.s), "stappen")


LICHTE = "th=bpy.context.preferences.themes[0].view_3d; th.wire_edit=th.vertex=(.6,.6,.62); th.vertex_size=1"   # na de remesh zijn er zo veel lijnen dat het figuur anders een zwarte vlek is; de film zegt erbij dat ze lichter staan
HALF = dict(kijk=[180, 3], midden=[0, 0, HMM * .84], afstand=HMM * .7)                     # hoofd tot heup: dan zie je het figuur door de lijnen heen
NOODCONV = "with hier(): bpy.ops.object.convert(target='MESH')"
# ---------- A1: waarom het misgaat ----------
a = L().film(False).py(RUSTIG + "; ov.show_bones=False; bpy.data.objects[%r].hide_set(True)" % N["rig"]).muis([120, 1000], .05).film(True)
a.merk("voor", .4).beeld(3.6, kijk=[158, 6], zoom=1.15).merk("jurk", 0).beeld(3.4, kijk=[160, -24], midden=[P["zoom"]], afstand=.95).beeld(1.8, kijk=[176, -30], zoom=1.15)
a.merk("haar", 0).beeld(2.6, kijk=[150, 2], midden=[P["haar"], P["haar"], P["hoofd"]], afstand=.62).beeld(1.6, kijk=[164, 0], zoom=1.15)
a.merk("delen", 0).beeld(1.4, kijk=[165, 4], midden=[0, 0, .95], afstand=3.6).d("schuif", objecten={N["gezicht"]: [-.62, 0, 0], N["haar"]: [.62, 0, 0]}, duur=1.4).wacht(1.6)
a.d("schuif", objecten={N["gezicht"]: [.62, 0, 0], N["haar"]: [-.62, 0, 0]}, duur=1.2).wacht(.3)
a.film(False).py("sp=v3d()[1].spaces.active; sp.show_gizmo=False; sp.overlay.show_text=False").beeld(.05, kijk=[218, 5], midden=[0, 0, .93], afstand=3.0).film(True).merk("draai", 0).beeld(6.0, kijk=[146, 5]).uit("A1")

# ---------- A2: import ----------
a = L().film(False).py(RUSTIG).film(True).merk("kubus", .4).op({"object": "Cube"}, label="Cube").wacht(.3).toets("Delete", .6)
a.eis("kubus weg", "'Cube' not in bpy.context.view_layer.objects", "bpy.data.objects.remove(bpy.data.objects['Cube'])")
a.merk("menu").klik("File", "boven", na=.5).klik("Import", "nieuw", na=.5).muis({"rel": [190, 0]}, .3).klik("glTF 2.0", "nieuw", duur=.5, na=1.0)
a.eis("importvenster open", "bestand_op() is not None", "with hier(): bpy.ops.import_scene.gltf('INVOKE_DEFAULT')")
a.merk("bestand").klik("avatar.glb", na=.7).merk("bonedir")
a.d("klik_tot", op=dict(tekst="Bones & Skin"), zie=dict(tekst="Bone Dir"), max=3).klik("Bone Dir", dx=150, na=.5).klik("Temperance", "nieuw", na=.8)
a.eis("Bone Dir op Temperance", "bestand_op().bone_heuristic=='TEMPERANCE'", "bestand_op().bone_heuristic='TEMPERANCE'", esc=False).merk("klaar").klik("Import glTF 2.0", welke=-1, na=.05)
a.eis("avatar geïmporteerd", "any(o.type=='ARMATURE' for o in bpy.data.objects)", "bpy.ops.import_scene.gltf(filepath=os.path.join(os.path.dirname(bpy.data.filepath),'avatar.glb'), bone_heuristic='TEMPERANCE')", geduld=60)
a.film(False).py("belicht(); stokjes()\nfor o in list(bpy.data.objects):\n    if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)\nov=v3d()[1].spaces.active.overlay; ov.show_bones=False").film(True).wacht(.5).beeld(2.6, kijk=[205, 6]).wacht(.8)
a.uit("A2", kijk=[200, 12, [0, 0, .85], 6.2])

# ---------- A3: pose ----------
a = L().film(False).py(RUSTIG + "; stokjes()").film(True).merk("rust", .5).beeld(3.6, kijk=[212, 9], zoom=1.12).merk("modus").rij(N["rig"]).klik("Object Mode", "boven", na=.5).klik("Pose Mode", "nieuw", na=.6)
a.eis("Pose Mode", "bpy.context.mode=='POSE'", "kies(%r)\nwith hier(): bpy.ops.object.mode_set(mode='POSE')" % N["rig"])
a.merk("voorkant", .1).beeld(1.7, kijk=[180, 3]).wacht(.3)
for m, b, g, d in (("arm1", "J_Bip_L_UpperArm", -60, 1.8), ("arm2", "J_Bip_R_UpperArm", 60, 1.3), ("elleboog", "J_Bip_L_LowerArm", 35, 1.4)): a.merk(m).d("bot_echt", bot=f"{N['rig']}/{b}", graden=g, duur=d).wacht(.3)
a.merk("staat", 0).film(False).py("v3d()[1].spaces.active.overlay.show_bones=False").film(True).beeld(2.4, kijk=[212, 5]).beeld(3.2, kijk=[168, 4], zoom=1.1).meet("hoogte_na_pose", "round(maat()[2],3)").uit("A3", kijk=[180, 3, [0, 0, .92], 4.0])

# ---------- A4: pose vast, naden dicht ----------
a = L().film(False).py(RUSTIG + "; stokjes(); kies(%r)\nwith hier(): bpy.ops.object.mode_set(mode='POSE')" % N["rig"]).film(True)
a.merk("terug", .5).klik("Pose Mode", "boven", na=.5).klik("Object Mode", "nieuw", na=.5).eis("Object Mode", "bpy.context.mode=='OBJECT'", "with hier(): bpy.ops.object.mode_set(mode='OBJECT')").merk("kies").drie()
a.merk("omzetten").menu("Object", "Convert", "Mesh", na=.8).eis("omgezet naar mesh", "not any(o.modifiers for o in meshes())", "kies(*%r)\n%s" % (MESH3, NOODCONV))
a.merk("rig").rij(N["rig"]).muis(RUST3D, .5).toets("h", .6).eis("rig verborgen", "bpy.data.objects[%r].hide_get()" % N["rig"], "bpy.data.objects[%r].hide_set(True)" % N["rig"]).merk("weer").drie().muis(RUST3D, .5)
a.py("import bmesh\npunten0=sum(len(o.data.vertices) for o in meshes())\ndef tel(): return sum(len(bmesh.from_edit_mesh(o.data).verts) for o in meshes())").merk("samen").tab("EDIT_MESH").toets("a", .6).toets("m", .8).klik("By Distance", "nieuw", na=.4)
a.eis("By Distance", "tel()<punten0-10", "with hier():\n    bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles()")
a.merk("melding", 1.8).merk("tab").tab("OBJECT").meet("punten_weg", "punten0-sum(len(o.data.vertices) for o in meshes())")
a.eis("naden dicht", "film['metingen']['punten_weg']>10", "kies(*%r)\nwith hier():\n    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(); bpy.ops.object.mode_set(mode='OBJECT')\nfilm['metingen']['punten_weg']=punten0-sum(len(o.data.vertices) for o in meshes())" % MESH3).wacht(.5).uit("A4")

# ---------- A5: maat ----------
S = "bpy.context.scene.unit_settings"
a = L().film(False).py(RUSTIG + "; kies(*%r)" % MESH3).d("leer_tabs", begin="OBJECT").py("gebied('PROPERTIES').spaces.active.context='OBJECT'").film(True)
a.merk("rust", .8).merk("units").eig("SCENE", "Scene").klik("Units", "eigenschappen", na=.6)
a.veld("Unit Scale", "0.001", "Unit Scale 0.001", f"abs({S}.scale_length-.001)<1e-6", f"{S}.scale_length=.001")
a.klik("Length", "eigenschappen", vakx=.76, na=.6).klik("Millimeters", "nieuw", na=.6).eis("Length Millimeters", f"{S}.length_unit=='MILLIMETERS'", f"{S}.length_unit='MILLIMETERS'")
a.merk("kopie").drie().muis(RUST3D, .4).toets("shift+d", .5).toets("Escape", .4).toets("ctrl+j", .8)
a.eis("losse kopie", "len(meshes())==4", "for o in meshes():\n    if o.name not in %r: bpy.data.objects.remove(o)\nkies(*%r)\nwith hier(): bpy.ops.object.duplicate(); bpy.ops.object.join()" % (MESH3, MESH3), esc=False)
a.py("kopie=next(o for o in meshes() if o.name not in %r); kies(kopie.name)" % MESH3).merk("meet").toets("n", .7).muis(dict(tekst="Dimensions", vak="paneel", dx=60, dy=95), .7).meet("hoogte", "round(kopie.dimensions.z,3)").wacht(1.6)
a.merk("weg").muis(RUST3D, .4).toets("Delete", .6).eis("kopie weg", "len(meshes())==3", "bpy.data.objects.remove(next(o for o in meshes() if o.name not in %r))" % MESH3).toets("n", .4)
a.merk("schaal").drie().muis(RUST3D, .4).toets("s", .4).typ(str(F)).wacht(.3).toets("Return", .5)
a.eis("schaal %d" % F, "abs(maat()[2]-%s)<3" % HMM, "for o in meshes(): o.scale=(%d,)*3; o.location*=%d\nbpy.context.view_layer.update()" % (F, F)).py("sp=v3d()[1].spaces.active; sp.clip_start,sp.clip_end=1,20000")
a.klik("View", "boven", na=.5).klik("Frame Selected", "nieuw", na=.8).eis("figuur in beeld", "v3d()[1].spaces.active.region_3d.view_distance>150", "with hier(): bpy.ops.view3d.view_selected()")
a.merk("apply").muis(RUST3D, .4).toets("ctrl+a", .8).klik("Scale", "nieuw", na=.8).eis("Scale toegepast", "all(abs(o.scale.x-1)<1e-4 for o in meshes())", "with hier(): bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)")
a.meet("hoogte_mm", "round(maat()[2],1)").wacht(1.0).uit("A5", kijk=[180, 3, [0, 0, .88], 4.2])

# ---------- A6: dikte ----------
def dikte(a, naam, modus, mm="1.5", offset=None):
    """Solidify op het actieve deel, zoals de kijker het doet."""
    M = "next((m for m in bpy.context.object.modifiers if m.type=='SOLIDIFY'),None)"
    a.eig("MODIFIER", "Modifiers").klik("Add Modifier", "eigenschappen", na=.6).klik("Generate", "nieuw", na=.5).klik("Solidify", "nieuw", na=.7)
    a.eis("Solidify op " + naam, M + " is not None", "bpy.context.object.modifiers.new('Solidify','SOLIDIFY')")
    if modus == "Complex": a.klik("Simple", "eigenschappen", na=.5).klik("Complex", "nieuw", na=.6)
    wil = "NON_MANIFOLD" if modus == "Complex" else "EXTRUDE"; a.eis(modus + " bij " + naam, f"{M}.solidify_mode=={wil!r}", f"{M}.solidify_mode={wil!r}")
    a.veld("Thickness", mm, mm + " mm bij " + naam, f"abs({M}.thickness-{mm})<1e-3", f"{M}.thickness={mm}", welke=1 if modus == "Complex" else 0)
    return a.veld("Offset", offset, "Offset bij " + naam, f"abs({M}.offset-{offset})<1e-3", f"{M}.offset={offset}") if offset else a


JURK = "=met_stof('CLOTH')"
a = L().film(False).py(RUSTIG + "; kies(%r)" % N["lijf"]).d("leer_tabs", begin="OBJECT").film(True).merk("rust", .5).beeld(4.6, kijk=[158, 4], zoom=1.1).beeld(.6, kijk=[172, 4])
VSEL, NEUS, OGEN = "bpy.context.object.data.total_vert_sel", P["neus_mm"], P["ogen_mm"]
a.film(False).beeld(.05, kijk=[180, 3], midden=NEUS, afstand=HMM * .42).film(True).merk("gezicht", .3).rij(N["gezicht"]).py("g0=len(bpy.context.object.data.vertices)").muis(RUST3D, .4).tab("EDIT_MESH").toets("alt+a", .9).merk("neus", .1).muis({"punt3d": NEUS}, .8).toets("l", 1.0).merk("ogen", .1)
for o in OGEN: a.muis({"punt3d": o}, .7).wacht(.2).toets("l", .8)
a.eis("gezicht gekozen", f"g0*.4<{VSEL}<g0", "import bmesh\nbm=bmesh.from_edit_mesh(bpy.context.object.data)\nz=[min(bm.verts,key=lambda v:(v.co-Vector(q)).length) for q in %r]\nzien=set(z)\nwhile z:\n    for e in z.pop().link_edges:\n        for w in e.verts:\n            if w not in zien: zien.add(w); z.append(w)\nfor v in zien: v.select=True\nbm.select_flush(True); bmesh.update_edit_mesh(bpy.context.object.data)" % [NEUS, *OGEN])
a.merk("wimpers").toets("ctrl+i", .8).eis("losse gezichtsdelen gekozen", f"0<{VSEL}<g0*.6", "with hier(): bpy.ops.mesh.select_all(action='INVERT')").toets("x", .7).klik("Vertices", "nieuw", na=.8).eis("wimpers weg", f"len(bpy.context.object.data.vertices)>0 and {VSEL}==0", "with hier(): bpy.ops.mesh.delete(type='VERT')").tab("OBJECT").wacht(.8)
a.film(False).beeld(.05, kijk=[172, 4], midden=[0, 0, HMM * .5], afstand=HMM * 2.0).film(True).merk("los").rij(N["lijf"]).muis(RUST3D, .4).tab("EDIT_MESH").toets("a", .6).toets("p", .8).klik("By Material", "nieuw", na=.8)
a.eis("losse delen", "len(meshes())>3", "with hier():\n    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='MATERIAL')").tab("OBJECT").merk("jurk", .2).rij(JURK).wacht(.6).merk("dikte", .1)
dikte(a, "de jurk", "Simple")
a.merk("onder", 0).beeld(2.0, kijk=[160, -24], midden=[P["zoom_mm"]], afstand=HMM * .55).wacht(1.2).film(False).beeld(.05, kijk=[166, 4], midden=[0, 0, HMM * .72], afstand=HMM * 1.3).film(True).merk("haar").rij(N["haar"]).wacht(.2)
dikte(a, "het haar", "Simple", "1", "1"); a.merk("haarkijk", 0).beeld(2.6, kijk=[128, 6]).wacht(.6)
if N["achterhaar"]:
    a.merk("achterhaar").rij("=met_stof('HairBack')").wacht(.3); dikte(a, "het achterhaar", "Simple", "1", "1"); a.beeld(1.6, kijk=[60, 6])
a.uit("A6", **MM)

# ---------- A7: een dicht stuk ----------
a = L().film(False).py(RUSTIG).d("leer_tabs", begin="OBJECT").film(True).merk("bewaar", 1.4).toets("ctrl+s", 2.6).merk("kies", .3).muis(RUST3D, .4).toets("a", .7).eis("alles gekozen", "all(o.select_get() for o in meshes())", "for o in meshes(): o.select_set(True)")
a.py("bpy.context.view_layer.objects.active=bpy.data.objects[%r]" % N["lijf"]).merk("omzetten").menu("Object", "Convert", "Mesh", na=.8).eis("omgezet naar mesh", "not any(o.modifiers for o in meshes())", "for o in meshes(): o.select_set(True)\n" + NOODCONV, geduld=40)
a.merk("samen").muis(RUST3D, .4).toets("ctrl+j", 1.0).eis("een object", "len(meshes())==1", "with hier(): bpy.ops.object.join()")
R = "bpy.context.object.data.remesh_voxel_size"
a.merk("remesh").eig("DATA", "Data").klik("Remesh", "eigenschappen", na=.7).eis("Voxel", "bpy.context.object.data.remesh_mode=='VOXEL'", "bpy.context.object.data.remesh_mode='VOXEL'")
a.veld("Voxel Size", str(G["voxel"]), "Voxel Size", f"abs({R}-{G['voxel']})<1e-4", f"{R}={G['voxel']}").klik("Volume", "eigenschappen", na=.4).eis("Preserve Volume uit", "not bpy.context.object.data.use_remesh_preserve_volume", "bpy.context.object.data.use_remesh_preserve_volume=False").py("vlak0=len(bpy.context.object.data.polygons)")
a.merk("knop").klik("Voxel Remesh", "eigenschappen", na=.1).d("wacht_tot", waar="len(bpy.context.object.data.polygons)!=vlak0", max=20, film=.6, mag=True)
a.eis("remesh klaar", "len(bpy.context.object.data.polygons)>3*vlak0", "with hier(): bpy.ops.object.voxel_remesh()", geduld=2)
a.film(False).py("sp=v3d()[1].spaces.active; sp.shading.type='SOLID'").film(True).merk("klaar", .5).beeld(2.4, kijk=[150, 5]).wacht(.5).meet("vlakken", "len(bpy.context.object.data.polygons)").uit("A7", rand_y=390, **MM)      # Properties hoger: het Data-pictogram en de knop Voxel Remesh passen dan in beeld

# ---------- A8: kruimels weg ----------
KR = P.get("kruimel_mm") or P["zoom_mm"]; SEL = "bpy.context.object.data.total_vert_sel"
GROOT = "import bmesh\nbm=bmesh.from_edit_mesh(bpy.context.object.data)\n"
a = L().film(False).py(RUSTIG + "; ov.show_stats=True; me=bpy.context.object.data; totaal=len(me.vertices); " + LICHTE).d("leer_tabs", begin="OBJECT").beeld(.05, **HALF).film(True).merk("tab", .3).muis([430, 640], .5).tab("EDIT_MESH", 1.0).toets("alt+a", .8)
a.eis("niets gekozen", SEL + "==0", "with hier(): bpy.ops.mesh.select_all(action='DESELECT')").merk("kies").muis({"punt3d": [0, 0, HMM * .74]}, .6).toets("l", 1.0)
a.eis("figuur gekozen", f"{SEL}>totaal*.8", GROOT + "z=[v for v in bm.verts if v.is_valid]\nbest=[]\nzien=set()\nfor v in z:\n    if v in zien: continue\n    st=[v]; zien.add(v); g=[]\n    while st:\n        q=st.pop(); g.append(q)\n        for e in q.link_edges:\n            w=e.other_vert(q)\n            if w not in zien: zien.add(w); st.append(w)\n    if len(g)>len(best): best=g\nfor v in best: v.select=True\nbm.select_flush(True); bmesh.update_edit_mesh(bpy.context.object.data)", geduld=20)
if G["kruimels"]: a.merk("omkeer").toets("ctrl+i", 1.0).eis("alleen kruimels gekozen", f"0<{SEL}<totaal*.2", "with hier(): bpy.ops.mesh.select_all(action='INVERT')", geduld=20).meet("kruimelpunten", SEL)
if G["kruimels"]: a.film(False).py("" if G.get("kruimel_te_zien") else "v3d()[1].spaces.active.shading.show_xray=True").beeld(.05, midden=KR, afstand=HMM * .08).film(True).merk("weg", .9).toets("x", .8).klik("Vertices", "nieuw", na=1.0).eis("kruimels weg", f"len(bpy.context.object.data.vertices)>0 and {SEL}==0", "with hier(): bpy.ops.mesh.delete(type='VERT')", geduld=20)
a.film(False).py("v3d()[1].spaces.active.shading.show_xray=False").beeld(.05, **HALF).film(True).merk("glad", .3).tab("OBJECT", .8).meet("punten_over", "len(bpy.context.object.data.vertices)")
GL = "next((m for m in bpy.context.object.modifiers if m.type=='SMOOTH'),None)"
a.eig("MODIFIER", "Modifiers").klik("Add Modifier", "eigenschappen", na=.6).klik("Deform", "nieuw", na=.5).klik("Smooth", "nieuw", na=.8, precies=True, boven=["Smooth Corrective", "Smooth Laplacian"])
a.eis("Smooth erop", GL + " is not None", "bpy.context.object.modifiers.new('Smooth','SMOOTH')").veld("Repeat", "10", "Repeat 10", f"{GL}.iterations==10", f"{GL}.iterations=10").wacht(1.2).uit("A8", licht="SOLID", lussen=2, **MM)

# ---------- A9: controle en STL ----------
STL = "os.path.join(os.path.dirname(bpy.data.filepath),'avatar.stl')"
a = L().film(False).py(RUSTIG + "; ov.show_stats=True; " + LICHTE).muis([430, 640], .05).beeld(.05, **HALF).py("with hier():\n    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT')").film(True)
a.merk("kant", .6).tab("EDIT_MESH", 1.0).toets("2", .8).eis("randen kiezen", "tuple(bpy.context.tool_settings.mesh_select_mode)==(False,True,False)", "with hier(): bpy.ops.mesh.select_mode(type='EDGE')").merk("leeg").toets("alt+a", .8).eis("niets gekozen", "bpy.context.object.data.total_edge_sel==0", "with hier(): bpy.ops.mesh.select_all(action='DESELECT')")
a.merk("trait").klik("Select", "boven", kies="rechts", na=.5).klik("Select All by Trait", "nieuw", na=.5).klik("Non Manifold", "nieuw", na=1.0)
a.eis("Non Manifold gezocht", "any('NON_MANIFOLD' in o.bl_idname.upper() for o in bpy.context.window_manager.operators) or film.get('nm')", "with hier(): bpy.ops.mesh.select_non_manifold()\nfilm['nm']=True", geduld=30).meet("niet_manifold", "bpy.context.object.data.total_edge_sel").merk("niets", .5).beeld(2.0, kijk=[158, 5]).wacht(.4)
a.merk("export").tab("OBJECT", .5).film(False).beeld(.05, kijk=[180, 4], midden=[0, 0, HMM * .5], afstand=HMM * 2.25).film(True).klik("File", "boven", na=.5).klik("Export", "nieuw", na=.5).muis({"rel": [190, 0]}, .3).klik("STL", "nieuw", na=1.0).eis("exportvenster open", "bestand_op() is not None", "with hier(): bpy.ops.wm.stl_export('INVOKE_DEFAULT')")
a.merk("opties").klik("Selection Only", na=.6).eis("Selection Only aan", "bestand_op().export_selected_objects", "bestand_op().export_selected_objects=True", esc=False).muis(dict(tekst="Scene Unit"), .6).eis("Scene Unit uit", "not bestand_op().use_scene_unit", "bestand_op().use_scene_unit=False", esc=False).wacht(.8)
a.merk("opslaan").klik("Export STL", welke=-1, na=.6).eis("STL bewaard", f"os.path.exists({STL}) and os.path.getsize({STL})>1e6", f"with hier(): bpy.ops.wm.stl_export(filepath={STL}, export_selected_objects=True)", geduld=80)
a.meet("stl_mb", f"round(os.path.getsize({STL})/1e6)").wacht(1.2).uit("A9", licht="SOLID", lussen=2, **MM)
json.dump(STAND, open(f"{UIT}/stand.json", "w"), indent=1)
