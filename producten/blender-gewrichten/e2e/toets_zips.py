"""Draait met: python3 e2e/toets_zips.py <gratis zip> <betaalde zip>   (geen Blender nodig)
Twee builds uit één bron (ontwerp betaald v1.1, eis 7): de gratis zip bevat niets uit betaald/ en
noemt de betaalde versie nergens (hele woorden, zodat "Properties" niet telt); de gratis zip is precies
de map click_joints/ zonder betaald/ en __pycache__ en gelijk aan een vaste sha256-lijst van de gekeurde stand;
de betaalde zip heeft betaald/ en de registratie."""
import hashlib
import os
import re
import sys
import zipfile

gratis, betaald = sys.argv[1], sys.argv[2]
hier = os.path.dirname(os.path.abspath(__file__))
bron = os.path.join(hier, "..", "click_joints")
fout = 0


def stap(naam, ok, extra=""):
    global fout
    print(f"[cj-zips] {'OK' if ok else 'FOUT'} {naam} {extra}".rstrip())
    fout += 0 if ok else 1


zg = zipfile.ZipFile(gratis)
namen = sorted(n for n in zg.namelist() if not n.endswith("/"))
stap("gratis zip zonder betaald/", not any(n.startswith("betaald/") for n in namen))
woorden = re.compile(r"\b(hinge|pro|superhive|betaald)\b", re.I)
# Zelftoets van de regex: losse woorden tellen, delen van langere woorden niet.
moet = ["Click Joints Pro", "Pro.", "(Pro)", "'Pro'", "Get Pro now", "Hinge joint", "on Superhive", "PRO", "HINGE"]
niet = ["Properties", "Project", "bpy.props", "Prothese", "Hinged", "Hinges", "ProFile", "Pro_mode", "superhives"]
stap("regex vangt het hele woord", all(woorden.search(z) for z in moet), str([z for z in moet if not woorden.search(z)]))
stap("regex negeert delen van woorden", not any(woorden.search(z) for z in niet),
     str([z for z in niet if woorden.search(z)]))
treffers = []
for n in namen:
    tekst = zg.read(n).decode("utf-8", "replace")
    treffers += [f"{n}: {m.group(0)}" for m in woorden.finditer(tekst)]
stap("gratis code noemt de betaalde versie niet", not treffers, "; ".join(treffers[:5]))

verwacht = []
for wortel, mappen, bestanden in os.walk(bron):
    mappen[:] = [m for m in mappen if m not in ("__pycache__", "betaald")] if wortel == bron else \
        [m for m in mappen if m != "__pycache__"]
    for b in bestanden:
        verwacht.append(os.path.relpath(os.path.join(wortel, b), bron).replace(os.sep, "/"))
stap("gratis zip is precies de bronmap", namen == sorted(verwacht), f"{len(namen)} bestanden")
for n in namen:
    with open(os.path.join(bron, n), "rb") as f:
        if f.read() != zg.read(n):
            stap(f"gratis zip gelijk aan bron: {n}", False)

# Controleur eis 6: het gratis deel is gekeurd op 014172e; elke verandering moet opvallen (lijst dan bewust bijwerken).
# Bewust bijgewerkt 16 nov (Bram): 0.1.1, een_lid.py nieuw, gewricht.py en manifest veranderd (kniefout).
# Opnieuw 16 nov ±02:20 (Bram): een_lid.py ronde 2 (H = omhulsel rond het vlak plus het lid zelf; Meshy man_backpack).
# Opnieuw 16 nov ±20:30 (Ruben): een_lid.py voetfout (UNION liet het lid weg, zool los in B; Chris army_man). Gaat mee in gratis 0.1.2.
# Opnieuw 19 nov (roestagent R5): meld.py nieuw (knop Report a problem, zonder enige verwijzing naar de betaalde versie) en __init__.py registreert meld.
# Opnieuw 25 nov (Bram, issue 70): paneel.py krijgt vier lege plekken (BOVEN, STAP2, STAP2_KEUS, STAP3) waar de betaalde
# versie haar knoppen in haar eigen stap zet; in de gratis versie leeg, dus hetzelfde paneel. meld.py: na een Good fit één
# regel "Happy with it? Leave a rating:" met een knop naar de reviews op extensions.blender.org. Nergens de betaalde versie.
# Opnieuw 25 nov (Bram, issue 100): meld.py vraagt pas na een export, en niet meer na een klik op de winkel (merkje in de
# gebruikersmap van de extensie), met een kruisje "Don't ask again". Geen netwerk vanzelf, nergens de betaalde versie.
# Opnieuw 26 nov (Olaf, issue 115): manifest naar 0.1.2, tagline en tag Sculpt uit de gekeurde tak claude/blender-0.1.2b. Geen Pro-regel in de extensions-zip (regels 6.1 en 6.3), die zit alleen in de direct-zip.
# Opnieuw 27 nov (Bram, issue 306): een_lid.py controleert of het omhulsel het hele lid bevat (tenen van Human Base Meshes
# bleven als losse stukjes in deel A) en valt dan terug op een voxelvorm; manifest naar 0.1.3. Wacht op keuring Daan.
# Opnieuw 30 nov (Bram, issue 660): meld.py vraagt in de gratis versie al na het eerste gewricht met Good fit, zonder export
# (Pro zet EXPORT_NODIG en houdt issue 100). Nog steeds één regel, één keer, nergens de betaalde versie.
# Opnieuw 1 dec (Bram, issue 675): gesloten.py neemt bij Make watertight alle zichtbare meshes op dezelfde rig mee (haar,
# kleren), zonder rig de geselecteerde; paneel.py toont in stap 1 "+ n parts on this rig". Nergens de betaalde versie.
# Opnieuw 1 dec middag (Bram, Daan #745 moet 1): gesloten.py dicht eerst de gaten van open delen (MPFB-pak, mond) en
# begrenst de voxels op 600 langs de langste zijde (mens van 1,7 m liep vol). Nergens de betaalde versie.
# Opnieuw 1 dec avond (Bram, Daan #755 moet 1): gesloten.py houdt met de Exact-solver (Blender 4.2) en meer delen hooguit 120.000 vlakken
# na de remesh (1,7 m liep in 4.2 nog vol). Nergens de betaalde versie.
# Opnieuw 1 dec nacht (Bram, Daan #758 kan 1): die grotere voxel wordt nu hooguit 3 keer geprobeerd in plaats van 1 keer. Nergens de betaalde versie.
# Opnieuw 3 dec (Bram, issue 784, Daan #786 ja): gesloten.py dicht ook bij één mesh eerst de gaten en weigert een kopie die
# veel kleiner uitvalt ("much smaller", raad uit Daan #786 moet 1); losse punten tellen niet mee in de maat (#786 kan 2). Nergens de betaalde versie.
# Opnieuw 6 dec (Bram, issue 981): meld.py vraagt in de gratis versie niet meer om een beoordeling (BEOORDEEL_GRATIS leeg);
# Click Cuts Lite is op extensions.blender.org afgewezen op een "intrusive pop-up asking for rating". Pro vraagt nog wel.
# Opnieuw 9 dec (kapitein Click Joints): #1182 b49f7bbc plus fix, gekeurd 9 dec (Mixamo op ware grootte, voxel volgt
# objectschaal; mm gaat voor als die binnen bereik valt): gesloten.py, gewricht.py, schaal.py. Nergens de betaalde versie.
# Opnieuw 30 nov (Bram, issue 585): alleen de tagline van 0.1.3, met "articulated" en "poseable" zodat het zoekvak in
# Blender (zoekt in naam en tagline) ons vindt op de woorden van de koper. Code gelijk.
# Opnieuw 30 nov (Bram, issue 639): alleen de website in het manifest krijgt utm_source=blender&utm_medium=addon-prefs,
# zodat de Meter de klik op "Website" in de voorkeuren van Blender ziet. Geen tekst over Pro, code gelijk. Voor 0.1.4.
# Opnieuw 30 nov (Bram, issue 593): cursor_lid.py komt uit betaald/ naar het gratis deel (docstring zonder verwijzing naar de
# betaalde versie); gewricht.py schuift een cursor op de huid (Shift + rechtsklik) naar het midden van het lid. Gaat mee in gratis 0.1.4.
# Opnieuw 30 nov (Bram, keuring Daan 614): cursor_lid.py kantelt de geschatte lidas ook uit het schermvlak (schuin kijken).
# Opnieuw 30 nov middag (Bram, issue 593): kantel kiest op de kleinste gemiddelde breedte in plaats van de grootste (robotknie schuin van boven).
# Opnieuw 30 nov (Bram, issue 660): meld.py vraagt in de gratis versie al na het eerste gewricht met Good fit, zonder export
# (Pro zet EXPORT_NODIG en houdt issue 100). Nog steeds één regel, één keer, nergens de betaalde versie.
# Opnieuw 1 dec (Bram, issue 660 en 689): gratis 0.1.4 op tak claude/blender-014 = 0.1.3 + #639 (website) + #593
# (cursor op de huid, gewricht.py en cursor_lid.py) + #660 (meld.py). Manifest naar 0.1.4. Nergens de betaalde versie.
# Opnieuw 8 dec (conversie): gratis 0.1.6 = 0.1.5 zoals live (meld.py zonder winkels, #981) plus de knop "Rate Click Joints"
# na de eerste Good fit (meld.py, knoptekst_beoordeel, tooltip "Open the reviews on Blender Extensions") en manifest 0.1.6 met kale website (A6). Geen venster, nergens de betaalde versie.
# 9 dec (SCHARNIER, tak claude/blender-gratis-017): gratis 0.1.7 = 0.1.6 (744d3abf) plus #1182 met de mm-fix: schaal.py
# (Convert to mm: Mixamo 1,65 m wordt 165 mm, mm blijft mm, klein_noot), gewricht.py (klein_noot bij Too thin), gesloten.py
# (voxel gedeeld door de objectschaal), manifest 0.1.7. Keuring: zie de tak.
# 10 dec (GRATIS-018, tak claude/blender-gratis-018): gratis 0.1.8 = 0.1.7 (824a467a) plus voorbeeld.py (knop "Load sample character":
# een in code gebouwd figuur, geen modelbestand, eigen werk onder GPL), paneel.py (die knop in stap 1), __init__.py (registreert
# voorbeeld) en manifest 0.1.8. Geen Pro-knop: voorwaarden extensions.blender.org 6.1 en 6.3 verbieden dat in de Blender-UI.
# Nakeuring 10 dec: voorbeeld.py zet het figuur in de scene zelf als de actieve collectie uitgesloten of verborgen is.
# Opnieuw 10 dec (kapitein Click Joints, tak claude/blender-stap2): samenvoeging Pro 1.2.21 met gratis 0.1.8 plus gratis
# 0.1.9 (voorbeeld bovenaan, rustige beoordeelregel na export, kogelplek vooraf, voortgang), gekeurd en nagekeurd 10 dec
# (keuring/2026-12-10-stap2.md): blender_manifest.toml, gesloten.py (= Pro-stand dac2e31a), gewricht.py, meld.py, paneel.py (kortere
# paneelteksten na het schermbeeld, nakeuring 2).
# Opnieuw 11 dec (kapitein Click Joints, kopersreis): exporteer.py (melding tijdelijke map als de .blend nog niet bewaard is,
# keuring/2026-12-11-kopersreis.md), een_lid.py (vlag HEEL_VLAK voor de nek, hier altijd uit) en gewricht.py (meld/STIL,
# hier altijd uit; HEEL_VLAK gelezen), keuring/2026-12-11-pro-1224.md. Het gratis gedrag verandert alleen in de exportmelding.
# Opnieuw 13 dec (kapitein Click Joints, R12): gratis 0.1.10 = 0.1.9 plus schaal.py (Convert to mm: een mesh aan een rig
# kiest de grootste maat, MakeHuman-FBX van 17,48 m wordt 174,8 mm in plaats van 17,5 mm) en manifest 0.1.10. Keuring
# keuring/2026-12-13-gratis-0110.md. Nergens de betaalde versie.
# Opnieuw 13 dec (kapitein Click Joints, masterplan stap 2): gratis 0.1.11 = 0.1.10 plus meld.py (knop "Rate Click Joints"
# naar de reviews op extensions.blender.org na de eerste Good fit, zoals 0.1.6; geen tekstregel meer) en manifest 0.1.11.
# Keuring keuring/2026-12-13-gratis-0111.md. Nergens de betaalde versie.
# Opnieuw 14 dec (b8046807, kern 0.1.12): passing.py (nieuwe straal(): een gemiste straal langs een rand nog eens licht
# gedraaid) en cursor_lid.py (gebruikt passing.straal). Keuring keuring/2026-12-14-verschoven-straal.md, akkoord ja voor
# de code; deze lijst was in die commit vergeten (e2e run 49260976103 rood op deze stap).
# Opnieuw 14 dec (uitgave 0.1.12): alleen de versie in blender_manifest.toml naar 0.1.12, na groene e2e-run 49265620444
# op fe0b1615. Kern gelijk aan die run. Nergens de betaalde versie.
# Opnieuw 14 dec avond (kogelreparatie na de eerste klantprint, nog niet uitgebracht): klikopening 0,98 en schuif Opening
# (316fdc8ec tot 2c4a2f221: eigenschappen.py, gewricht.py, maat.py, paneel.py, passing.py, vormen.py) en de sterkere nek
# (6485acd5c, 3756ee16d: maat.py, gewricht.py). Keuring keuring/2026-12-14-kogel-opening.md en de nakeuring
# keuring/2026-12-14-kogel-nek.md (N3: tooltip Opening zonder verwijzing naar de Pro-teststrip). maat.py daarna Auto met de vorm van voor 14 dec (nakeuring 4) en in Figure from rig nooit Tight, Good fit met de dikste steel, grens 2,5 mm (nakeuring 6), tekst Auto bij Tight in maat.py, gewricht.py en eigenschappen.py (nakeuring 7), manifest 0.1.13 (nakeuring 8 en 9, 15 dec). De gratis uitgave volgt pas na een besluit van de hoofdchat.
# Opnieuw 15 dec (kraag-naad, tak claude/blender-kraag-naad-2 op d5ef095a, merge van main met de kraag): eigenschappen.py,
# gewricht.py, maat.py, paneel.py en vormen.py naar die stand. Keuring keuring/2026-12-14-kraag-naad.md (merge akkoord ja).
# Uitgave 15 dec (gratis 0.1.14, Pro 1.2.29): alleen de versie in blender_manifest.toml naar 0.1.14, na groene e2e op main
# aaeff872 (merge van de kraag-naad). Nergens de betaalde versie.
# Opnieuw 16 dec (watertight-schil, Codex zag gaten in haar en kraag van de gratis VRoid-kit): gesloten.py geeft elke open
# mesh voor de remesh een schil van 2 voxels. Keuring keuring/2026-12-16-watertight-schil.md (nakeuring nee op de
# STL-controle en de ontbrekende vroid-toets); daarna op verzoek van de hoofdchat afgewerkt: 0 open randen in de kit-STL's,
# toetsen_vroid_haar 9 van 9 (proef/2026-12-16-watertight/). Gratis uitgave pas na besluit van de hoofdchat.
# Opnieuw 26 dec (Pro 1.2.31, koperscontrole): los_stuk.py (nieuw), drie_mf.py, een_lid.py, exporteer.py, gesloten.py, gewricht.py,
# paneel.py en schaal.py. Keuring keuring/1.2.31/: eerst nee (drie punten), nakeuring en slotkeuring akkoord ja. Dit gaat
# over de kern in de Pro-zip; de gratis uitgave 0.1.16 vraagt een eigen keuring. Uitgave pas na besluit van de hoofdchat.
# Opnieuw 29 dec (Pro 1.2.34, geheugen vol op zware modellen): zwaar.py (nieuw), een_lid.py en gewricht.py. Keuring
# keuring/1.2.34/. Dit gaat over de kern in de Pro-zip en over gratis 0.1.16 (nog niet uitgebracht).
# 31 dec: gesloten.py (kopie heet _watertight) en waaier.py (vlak achter het getal), bij Pro 1.2.35, keuring/1.2.35.
GEKEURD = {
    "__init__.py": "2948cf491efbd565f52a490a56de2a270e3fc01497c62c695885cc3e6151d699",
    "beweeg.py": "f7d9f2f26d2e780984b3b94e4e21ec983557f79e6d54f6f406b1ff83517219c6",
    "blender_manifest.toml": "14c70cedb2322afd828b2ed9e2e2142a9c4ad37cb55e71e3a4f0632bb30d904b",
    "cursor_lid.py": "9c5586fab2b0a0753eaec33d5b9903904ad6c584ae1f2794b6df756dcf0f25cd",
    "drie_mf.py": "c4c908cd4a1a7ad62f22b9beff0ef7f56f28886139f53712604ad2926e2bef37",
    "een_lid.py": "a003d22602b737296418ddc32ece718d00c74874644c9b488000a57be0f32139",
    "eigenschappen.py": "21f4025730aa40ce5037e892961bab76f0784716661625674541e049c3bdb89b",
    "exporteer.py": "67dc2b7fa873ebbd2a1eadd39b43bd1d8bc91b78e2f959a018a287d832d525dc",
    "gesloten.py": "72170ff0588caa0b4640c03751f6b1856b334f095811376f8933b96354c3f459",
    "gewricht.py": "594591cf5073f53e6f39b393246b420e1f646ab627b5e25fcc566479ebcbec17",
    "gradenboog.py": "159a503b3621da1073c8c29ee026454c9146a9b46a90d0028fec97096612e251",
    "kleur.py": "9f98ca165bfbe06d5c5737185bd4eee973accb8818563dbec0c794c2e5c9e1c4",
    "los_stuk.py": "8499f8062a4b8fc639fba844eedc5db2bf5369010ff5f5509c7f45ea5b2411d0",
    "maat.py": "4193f0e1149b8bc25d0d7322fa9b93aab90535bf2a603e4784126e3b2b1f0806",
    "meld.py": "3ee6859ec72152e14178b9f9560302a10fa1a841d9aab7deb1b92b08ca5dfd3c",
    "paneel.py": "1f1ace758d9e2e98e6538a06812c3fff9e19bd7c4cd68f3ba2a8f0dbdef8e182",
    "passing.py": "184a3265a7c5a4925f8c9bcd88727ef735df6fcb2e2ef4f88445898666675671",
    "schaal.py": "57193bc8b3ba76a8b917691fa8f913688fdbd35935e508d43fb216f662ff3db0",
    "uit_elkaar.py": "164a8308dc78c10bfb03def8da4f1d6e03ec3577b03fb671a42933a619a142ea",
    "voorbeeld.py": "556d56a5b799312d727b53a416968e7a13126592b694e8b0dff2e2e5af88d12e",
    "vormen.py": "03575cd00fad6b14044a87d132fca53e4c34b045afc9cc77ba993030bb1b8af6",
    "waaier.py": "5ec6aa888801029e93d68f1d4bb752e74bce2f38aac9aefb949ce067c32b0043",
    "zwaar.py": "3ea38beecad243629ad7f276058b805edba15f3607239d0225d7531c2121234e",
}
anders = sorted(set(namen) ^ set(GEKEURD))
anders += [n for n in namen if n in GEKEURD and hashlib.sha256(zg.read(n)).hexdigest() != GEKEURD[n]]
stap("gratis zip gelijk aan de gekeurde stand, zie GEKEURD (sha256 per bestand)", not anders, "; ".join(anders))

man_g = zg.read("blender_manifest.toml").decode()
tag_g = [r.split('"')[1] for r in man_g.splitlines() if r.startswith("tagline")]
stap("gratis tagline hooguit 64 tekens, zonder punt, met articulated of poseable, ball joint en 3d print (#585)",
     len(tag_g) == 1 and len(tag_g[0]) <= 64 and not tag_g[0].endswith(".")
     and ("articulated" in tag_g[0].lower() or "poseable" in tag_g[0].lower())
     and "ball joint" in tag_g[0].lower() and "3d print" in tag_g[0].lower(), tag_g[0] if tag_g else "geen tagline")

web_g = [r.split('"')[1] for r in man_g.splitlines() if r.startswith("website")]
# 8 dec (conversie, keuring A6, besluit hoofdchat): de website zonder utm. Met utm_source=blender toonde dortus.com het
# verkoopblok #from-blender voor Pro, en de knop Website in de voorkeuren is Blender-UI (voorwaarden 6.1 en 6.3).
stap("gratis website kaal https://dortus.com/click-joints/, zonder utm (keuring A6, voorwaarden 6.1 en 6.3)",
     web_g == ["https://dortus.com/click-joints/"], web_g[0] if web_g else "geen website")

zb = zipfile.ZipFile(betaald)
nb = zb.namelist()
stap("betaalde zip heeft betaald/__init__.py", "betaald/__init__.py" in nb)
init_b = zb.read("__init__.py").decode()
stap("betaalde __init__ registreert betaald", "from . import betaald as _betaald" in init_b)
stap("betaalde __init__ begint met de gratis __init__", init_b.startswith(zg.read("__init__.py").decode()))
stap("betaalde zip zonder __pycache__", not any("__pycache__" in n for n in nb))
man_b = zb.read("blender_manifest.toml").decode()
pro_versie = os.environ.get("PRO_VERSIE", "1.0.0")
stap(f"betaalde manifest: naam Click Joints Pro, versie {pro_versie}, id gelijk",
     'name = "Click Joints Pro"' in man_b and re.search(r'^version = "' + re.escape(pro_versie) + '"$', man_b, re.M) is not None and 'id = "click_joints"' in man_b)
stap("betaalde tagline hooguit 64 tekens zonder punt aan het eind",
     all(len(r.split('"')[1]) <= 64 and not r.split('"')[1].endswith(".") for r in man_b.splitlines() if r.startswith("tagline")))
print(f"[cj-zips] klaar: {fout} FOUT")
sys.exit(1 if fout else 0)
