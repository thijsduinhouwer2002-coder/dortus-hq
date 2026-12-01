extends SceneTree
# Olaf 28 nov 2026 (issue #388): Hol 2.0 proef, zonder beeld.
# - indeling: elke twee niveaus naast elkaar hebben een ladder, vallen staan niet op een ladder;
# - klikken om te lopen: Gloop komt vanaf de troon op elk niveau aan (tuin, 1, 2, 3) en weer terug;
# - scharrelen: 15 min spel met de tabel, Gloop staat nooit 40 s stil zonder gedraging, minstens 8 soorten gedrag;
# - helden: in 15 min vallen er helden op verdieping 1 en 2, en niemand blijft hangen;
# - besturen: W/S klimt alleen bij een ladder.
# - maat (#401, Daan #394 moet 1): op elk scherm 120 spelpx en 3 lagen in beeld; het venster is hoogte x schaal.
# - Height (#401, Sanne): 120, 168, 216 spelpx = tuin plus 2, 3, 4 verdiepingen; andere getallen naar de dichtste.
# - muis (#401, Sanne punt 6): muis bij Gloop laat hem stilstaan (klim maakt hij af), daarna loopt hij verder;
#   klikvak is zijn lijf plus 4 spelpx; een muis die 3 s stil ligt telt niet meer (Daan #414 kan 1).
# - pijltjes (Daan #414 kan 2): klikvak 14 x 12 per pijltje, plaatje van 9 erin, de twee vakken raken elkaar niet.
# Gebruik: godot --headless --path . -s systemen/toetsen/toets_hol2.gd  (0 fouten = groen)

var fout := 0

func ok(voorwaarde: bool, wat: String) -> void:
	if voorwaarde:
		print("[hol2] OK " + wat)
	else:
		fout += 1
		print("[hol2] FOUT " + wat)

func _init() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = 7
	var kaart := Node2D.new()
	kaart.set_script(load("res://hol2/kaart.gd"))
	root.add_child(kaart)
	kaart.maak(1920, 3, rng)
	kaart.open_tot = 3   # indeling en lopen toetsen met alle verdiepingen open; dicht en dieper staan in _kernlus
	for n in range(0, 3):
		ok(not kaart.ladder_tussen(n, n + 1, 900.0).is_empty(), "ladder tussen niveau %d en %d" % [n, n + 1])
	var op_ladder := 0
	for v in kaart.plekken:
		for l in kaart.ladders:
			if (l.boven == v.niveau or l.onder == v.niveau) and absf(l.x - v.x) < 14:
				op_ladder += 1
	ok(op_ladder == 0 and kaart.plekken.size() >= 10, "%d bouwplekken, geen op een ladder (%d)" % [kaart.plekken.size(), op_ladder])
	ok(kaart.voet_y(0) == 22 and kaart.voet_y(1) == 70 and kaart.voet_y(2) == 118, "maten uit het ontwerpblad (22, 70, 118)")
	ok(kaart.niveau_bij(10) == 0 and kaart.niveau_bij(50) == 1 and kaart.niveau_bij(100) == 2 and kaart.niveau_bij(150) == 3, "klik-y naar niveau")

	var logs: Array = []
	var gl = load("res://hol2/gloop2.gd").new()
	gl.rng = rng
	gl.log_f = func(r): logs.append(r)
	gl.helden_ref = []
	gl.zet(kaart, kaart.troon_niveau, kaart.troon_x - 8)
	for doel in [[0, 300.0], [3, 1500.0], [1, 100.0], [2, 1900.0]]:
		gl.klik_naar(doel[0], doel[1])
		var t := 0.0
		while gl.loopt() and t < 400.0:
			gl.werk(0.1)
			t += 0.1
		ok(gl.niveau == doel[0] and absf(gl.x - clampf(doel[1], 4.0, 1916.0)) < 1.0 and not gl.klimt,
			"klik naar niveau %d x %d: aangekomen in %.0f s (niveau %d x %d)" % [doel[0], doel[1], t, gl.niveau, gl.x])

	_kernlus()
	kaart.vallen.clear()
	for p in kaart.plekken:
		p.val = {}
	# scharrelen met de tabel, met helden; eerst vallen bouwen op verdieping 1 en 2 (#462: er staan er geen meer vast)
	var lus0 = load("res://hol2/lus.gd").new()
	lus0.maak(kaart)
	lus0.goud = 1000
	for i in 4:
		lus0.koop(lus0.beste_plek("luik"), "luik")
	lus0.koop(lus0.les_plek(), "luik")
	var helden: Array = []
	gl.helden_ref = helden
	gl.zet(kaart, kaart.troon_niveau, kaart.troon_x - 8)
	gl.doet = ""
	gl.kies()
	var gezien := {}
	var stil := 0.0
	var langst := 0.0
	var vorig: Vector2 = gl.pos()
	var vallen := {1: 0, 2: 0, 3: 0}
	var schat := 0
	var volgende := 2.0
	var n := 0
	var oud := 0
	var t2 := 0.0
	while t2 < 900.0:
		gl.werk(0.1)
		if gl.gekozen != "":
			gezien[gl.gekozen] = true
		if gl.pos() == vorig and gl.doet in ["", "op_weg"]:
			stil += 0.1
			langst = maxf(langst, stil)
		else:
			stil = 0.0
		vorig = gl.pos()
		volgende -= 0.1
		if volgende <= 0.0 and helden.size() < 10:
			var h = load("res://hol2/held2.gd").new()
			h.start(kaart, rng, "held0", "h%d" % n)
			n += 1
			helden.append(h)
			volgende = rng.randf_range(9.0, 16.0)
		for h in helden.duplicate():
			var e: String = h.werk(0.1)
			if e == "val":
				vallen[h.niveau] += 1
			elif e == "schat":
				schat += 1
			if h.weg:
				helden.erase(h)
			elif h.t > 400.0:
				oud += 1
				helden.erase(h)
		t2 += 0.1
	ok(langst < 40.0, "Gloop staat nooit lang stil zonder gedraging (langst %.1f s)" % langst)
	ok(gezien.size() >= 8, "minstens 8 soorten gedrag in 15 min (%d: %s)" % [gezien.size(), ", ".join(gezien.keys())])
	ok(vallen[1] > 0 and vallen[2] > 0, "helden vallen op verdieping 1 (%d) en 2 (%d)" % [vallen[1], vallen[2]])
	ok(oud == 0, "geen held blijft langer dan 400 s hangen (%d)" % oud)
	print("[hol2] info: %d helden, schat gepakt %d keer" % [n, schat])

	# besturen: W/S klimt alleen bij een ladder
	gl.zet(kaart, 1, 960.0)
	gl.pad.clear()
	var l: Dictionary = kaart.ladder_tussen(1, 2, 960.0)
	var ver := 960.0
	ok(not gl.klim_toets(false) or absf(l.x - 960.0) < 8.0, "S klimt niet zonder ladder")
	gl.pad.clear()
	gl.x = l.x + kaart.LAD_B / 2.0
	ok(gl.klim_toets(false), "S klimt bij een ladder naar beneden")
	var t3 := 0.0
	while gl.loopt() and t3 < 20.0:
		gl.stap(0.1)
		t3 += 0.1
	ok(gl.niveau == 2, "na het klimmen op verdieping 2 (%d)" % gl.niveau)

	# maat op elk scherm
	var H2 = load("res://hol2/hol2.gd")
	for sc in [[1, Vector2i(1920, 1080)], [2, Vector2i(3840, 2160)], [3, Vector2i(5760, 3240)]]:
		var m: Dictionary = H2.maten(120, sc[0], sc[1])
		ok(m.spel_h == 120 and m.venster_h == 120 * sc[0] and m.breed == 1920 and H2.lagen_in_beeld(m.spel_h) == 3,
			"schaal %d op %s: 120 spelpx, venster %d, breed %d, %d lagen in beeld" % [sc[0], sc[1], m.venster_h, m.breed, H2.lagen_in_beeld(m.spel_h)])
	# standaard groter (#687): op 1080 schaal 2, dus 240 schermpx (Rusty ±290); de maat past altijd op het scherm
	for ss in [[720, 1], [768, 1], [1080, 2], [1200, 2], [1440, 3], [2160, 4]]:
		var sc: int = H2.standaard_schaal(ss[0])
		var mm: Dictionary = H2.maten(216, sc, Vector2i(1920, ss[0]))
		ok(sc == ss[1] and mm.venster_h <= ss[0] / 2, "scherm %d hoog: standaard schaal %d, strook 120 is %d schermpx, Height 216 past (%d)" % [ss[0], sc, 120 * sc, mm.venster_h])
	var m1080: Dictionary = H2.maten(120, H2.standaard_schaal(1080), Vector2i(1920, 1080))
	ok(m1080.venster_h == 240 and m1080.breed == 960 and m1080.spel_h == 120, "1080p: venster 240, 960 spelpx breed, 120 spelpx hoog")
	var klein: Dictionary = H2.maten(240, 3, Vector2i(1280, 720))
	ok(klein.venster_h <= 360 and klein.spel_h == 240, "te grote schaal op een klein scherm gaat omlaag (schaal %d)" % klein.schaal)
	ok(H2.lagen_in_beeld(96) == 2 and H2.lagen_in_beeld(240) == 5, "96 spelpx 2 lagen, 240 spelpx 5 lagen")
	for hh in [[96, 120, 3], [120, 120, 3], [150, 168, 4], [168, 168, 4], [200, 216, 5], [216, 216, 5], [240, 216, 5]]:
		var st: int = H2.hoogte_stap(hh[0])
		ok(st == hh[1] and H2.lagen_in_beeld(st) == hh[2] and H2.maten(st, 1, Vector2i(1920, 1080)).n_verd == hh[2],
			"Height %d wordt %d spelpx, %d lagen in beeld en één verdieping eronder om te schuiven" % [hh[0], st, H2.lagen_in_beeld(st)])

	# muis bij Gloop: lopend stopt hij op een hele spelpx en blijft staan; muis weg: hij loopt verder
	gl.bestuurd = false
	gl.zet(kaart, 1, 400.0)
	gl.pad.clear()
	gl.klik_naar(1, 900.0)
	for i in 10:
		gl.werk(0.1)
	gl.muis_dicht = true
	gl.muis_x = gl.x + 10.0
	gl.werk(0.1)
	var stil_x: float = gl.x
	for i in 50:
		gl.werk(0.1)
	ok(gl.x == stil_x and stil_x == roundf(stil_x) and gl.loopt() and gl.naar_rechts, "muis bij Gloop: hij staat stil op x %d en kijkt naar de muis" % stil_x)
	gl.muis_dicht = false
	for i in 20:
		gl.werk(0.1)
	ok(gl.x > stil_x + 5.0, "muis weg: Gloop loopt verder (x %d naar %d)" % [stil_x, gl.x])
	# een klim maakt hij af
	gl.zet(kaart, 1, kaart.ladder_tussen(1, 2, 960.0).x + kaart.LAD_B / 2.0)
	gl.pad.clear()
	gl.klik_naar(2, gl.x)
	var t4 := 0.0
	while not gl.klimt and t4 < 5.0:
		gl.werk(0.1)
		t4 += 0.1
	gl.muis_dicht = true
	t4 = 0.0
	while gl.klimt and t4 < 20.0:
		gl.werk(0.1)
		t4 += 0.1
	ok(gl.niveau == 2 and not gl.klimt, "muis bij Gloop tijdens een klim: hij klimt hem af (niveau %d)" % gl.niveau)
	gl.muis_dicht = false
	var lijf: Rect2 = gl.lijf()
	var g: Vector2 = gl.pos()
	ok(lijf.grow(4).has_point(g + Vector2(14, -5)) and not lijf.grow(4).has_point(g + Vector2(16, -5)) and lijf.size.x == 22,
		"klikvak is het lijf (22 breed, Gloop 24 hoog #716) plus 4 spelpx")
	# stilliggende muis (Daan #414 kan 1): de muis via muis.gd met een nep-hol, film-stand zodat er geen echte muis is
	var M = load("res://hol2/muis.gd")
	var nep := GDScript.new()
	nep.source_code = "extends RefCounted\nvar film := true\nvar muis_film := Vector2(-1, -1)\nvar muis_scherm := Vector2(-1, -1)\nvar muis_vorig := Vector2(-2, -2)\nvar muis_beweeg_t := -100.0\nvar besturen := false\nvar scroll := 0.0\nvar t := 0.0\nvar gloop\nvar logs := []\nvar breed := 1920.0\nvar spel_h := 120.0\nfunc log_regel(r): logs.append(r)\n"
	nep.reload()
	var hs = nep.new()
	hs.gloop = gl
	gl.zet(kaart, 1, 400.0)
	hs.muis_film = gl.pos() + Vector2(10, -6)
	M.werk(hs)
	var dicht0: bool = gl.muis_dicht
	hs.t = 2.9
	M.werk(hs)
	var dicht29: bool = gl.muis_dicht
	hs.t = 3.2
	M.werk(hs)
	var dicht32: bool = gl.muis_dicht
	hs.muis_film += Vector2(1, 0)
	hs.t = 3.3
	M.werk(hs)
	ok(dicht0 and dicht29 and not dicht32 and gl.muis_dicht,
		"stilliggende muis: telt 2,9 s nog, na 3,2 s niet meer, bij een nieuwe beweging weer (%s %s %s %s)" % [dicht0, dicht29, dicht32, gl.muis_dicht])
	ok(hs.logs.any(func(r): return r.contains("muis 3 s stil")), "log zegt waarom Gloop verder gaat (muis 3 s stil)")
	gl.muis_dicht = false
	var pv: Array = M.pijlen(hs)
	var pl0: Rect2 = M.plaat(pv[0], true)
	var pl1: Rect2 = M.plaat(pv[1], false)
	ok(pv[0].size.x >= 12 and pv[0].size.y >= 12 and not pv[0].intersects(pv[1]) and pv[1].end.y == 120.0 and pv[1].end.x == 1920.0,
		"pijltjes: klikvak 14 x 12, boven en onder los, onderste tot de rand van de strook")
	ok(pv[0].encloses(pl0) and pv[1].encloses(pl1) and pl0.size.x == 9 and pl1.position.y - pl0.end.y <= 3.0,
		"pijltjes: plaatje van 9 binnen het klikvak, de twee dicht bij elkaar (%d spelpx ertussen)" % int(pl1.position.y - pl0.end.y))
	var F = load("res://hol2/focus.gd")
	ok(OS.get_name() == "Windows" or F.terug() == "niet op Windows", "focus-hulpje doet niets buiten Windows")
	print("[hol2] FOUT %d" % fout)
	quit(1 if fout > 0 else 0)

# Kernlus (#462): bouwen, vangen, planten, oogsten, samensmelten, dieper.
func _kernlus() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = 3
	var k := Node2D.new()
	k.set_script(load("res://hol2/kaart.gd"))
	root.add_child(k)
	k.maak(1920, 3, rng)
	var L = load("res://hol2/lus.gd")
	var lus = L.new()
	lus.maak(k)
	var bedden: Array = k.bedplekken.filter(func(b): return b.bed)
	ok(lus.goud == 25 and bedden.size() == 1 and lus.doel() == "BUILD A TRAP" and lus.les == 1,
		"start: 25 goud, één gratis tuinbed, doel 'BUILD A TRAP', les stap 1")
	var p: Dictionary = lus.les_plek()
	ok(not p.is_empty() and p.niveau == 1 and lus.route(p) > 0, "les wijst een lege plek op verdieping 1 aan waar helden langskomen")
	ok(lus.open_menu(p, false) and lus.menu.opties == ["luik", "stekels"], "klik op een lege kamer: bordje met valluik en stekelput")
	ok(not lus.koop(p, "stekels") and lus.goud == 25, "stekelput (35) kan niet met 25 goud")
	ok(lus.koop(p, "luik") and lus.goud == 5 and k.vallen.size() == 1 and lus.menu.is_empty(), "valluik gebouwd voor 20, bordje dicht")
	ok(lus.open_menu(p, false) and lus.menu.opties == ["op"] and lus.prijs("op", p) == 40, "klik op een val: bordje met opwaarderen naar niveau 2 voor 40 (8b)")
	lus.menu = {}
	# samensmelten: de buurplek in dezelfde kamer
	var buur := {}
	for q in k.plekken:
		if q != p and q.kamer == p.kamer:
			buur = q
	lus.goud = 100
	lus.t = 10.0
	lus.koop(buur, "luik")
	ok(lus.vang_t == 0.0 and lus.flits.plek == buur and lus.flits.t == 10.0,
		"tweede val zet de zekere klok niet opnieuw (Daan #468 kan 1) en geeft een gouden flits op de plek")
	lus.t = 0.0
	ok(k.vallen.size() == 1 and k.vallen[0].breed and k.vallen[0].w == 28 and is_equal_approx(k.vallen[0].kans, 0.65),
		"twee valluiken naast elkaar smelten tot één brede val (kans 0,65)")
	# vangen: goud en de hoed in het bed
	var g0: int = lus.goud
	lus.vang(4, k.vallen[0])
	ok(lus.goud == g0 + 12 and bedden[0].hoeden.size() == 1 and lus.les == 2, "brede val vangt: 9 + 3 goud, hoed in het tuinbed, les stap 2")
	lus.vang(5, {"breed": false})
	lus.vang(6, {"breed": false})
	ok(bedden[0].hoeden.size() == 2 and lus.hoeden.size() == 1, "bed vol (2): de derde hoed gaat meteen naar de toren")
	ok(lus.max_helden() == 10, "met een val staan er tot 10 helden in het hol")
	var g_st: int = lus.goud
	ok(lus.steel() == 0 and lus.goud == g_st, "in de eerste 3 minuten pakt een held niets van de schat (Iris #498 punt 1)")
	var t_oud: float = lus.t
	lus.t = 180.0
	ok(lus.steel() == 2, "na 3 minuten pakt een held die de schat haalt 2 goud en laat geen hoed achter")
	ok(lus.gestolen and lus.groot == "A HERO STOLE 2 GOLD!" and lus.groot_t == 180.0, "het eerste stelen geeft één keer de grote regel (Daan #515 kan 1)")
	lus.groot = ""
	lus.goud += 2
	lus.steel()
	ok(lus.groot == "", "het tweede stelen geeft geen grote regel meer")
	lus.goud += 2
	lus.t = t_oud
	lus.open_menu(k.vallen[0].plekken[0], false)
	lus.t = t_oud + 4.0
	lus.menu_houd_open()
	lus.t = t_oud + 8.0
	lus.werk(0.0, null)
	ok(not lus.menu.is_empty(), "bordje blijft open zolang de muis erop staat (Iris #498 punt 3)")
	lus.t = t_oud + 9.5
	lus.werk(0.0, null)
	ok(lus.menu.is_empty(), "muis eraf: bordje sluit 5 s na de laatste keer dat de muis erop stond")
	lus.t = t_oud
	ok(L.hoed_x(bedden[0], 1) - L.hoed_x(bedden[0], 0) == 10.0, "twee hoeden in een bed 10 spelpx uit elkaar (paddenstoel van 10 breed)")
	# groeien en oogsten
	lus.werk(30.0, null)
	ok(not lus.oogst(bedden[0], 0, "klik"), "na 30 s nog niet rijp")
	lus.werk(31.0, null)
	ok(lus.les == 3 and lus.doel() == "HARVEST A HAT", "na 61 s rijp: les stap 3 en doel 'HARVEST A HAT'")
	var g1: int = lus.goud
	ok(lus.oogst(bedden[0], 0, "klik") and lus.goud == g1 + 5 and lus.hoeden.size() == 2 and lus.les == 0,
		"oogst: 5 goud, hoed naar de toren, les klaar")
	# Gloop oogst zelf in de tuin
	var nep := {"niveau": 0, "klimt": false, "x": bedden[0].x + 4.0}
	var gl := GDScript.new()
	gl.source_code = "extends RefCounted\nvar niveau := 0\nvar klimt := false\nvar x := 0.0\n"
	gl.reload()
	var gloop = gl.new()
	gloop.x = nep.x
	lus.werk(1.0, gloop)
	ok(bedden[0].hoeden.is_empty() and lus.hoeden.size() == 3, "Gloop oogst een rijpe hoed als hij erlangs scharrelt")
	# Iris #533 (Sanne, #497): vóór verdieping 3 noemt het doel een tuinbed als alle bedden vol zitten en je 25 goud hebt
	var goud_b: int = lus.goud
	var vol: Array = []
	for b in k.bedplekken:
		vol.append(b.hoeden.duplicate(true))
		if b.bed:
			while b.hoeden.size() < L.PLEK_BED:
				b.hoeden.append({"soort": 0, "t": 0.0})
	lus.goud = 25
	ok(lus.les == 0 and lus.doel() == "BUILD A HAT BED: 25", "bedden vol en 25 goud: doel BUILD A HAT BED: 25 (%s)" % lus.doel())
	lus.goud = 24
	ok(lus.doel() != "BUILD A HAT BED: 25", "met 24 goud geen bed als doel (%s)" % lus.doel())
	lus.goud = 118
	k.bedplekken.filter(func(b): return b.bed)[0].hoeden[0].t = 999.0
	ok(lus.doel() == "BUILD A HAT BED: 25", "met 118 goud en een rijpe hoed eerst het bed, niet HARVEST A HAT (Iris 1001 s: %s)" % lus.doel())
	for i in k.bedplekken.size():
		k.bedplekken[i].hoeden = vol[i]
	ok(lus.doel() != "BUILD A HAT BED: 25", "is er nog plek in een bed, dan geen bed als doel (%s)" % lus.doel())
	lus.goud = goud_b
	# tuinbed kopen
	var leeg = k.bedplekken.filter(func(b): return not b.bed)[0]
	ok(lus.open_menu(leeg, true) and lus.menu.opties == ["bed"] and lus.koop(leeg, "bed") and leeg.bed, "leeg plekje in de tuin: tuinbed voor 25")
	# dieper
	ok(k.open_tot == 2 and k.ladder_tussen(2, 3, 900.0).is_empty() and k.niveau_bij(150) == 2, "verdieping 3 dicht: geen ladder, klik blijft op 2")
	while lus.hoeden.size() < L.DIEPER[3] - 1:
		lus.hoeden.append(0)
	ok(k.open_tot == 2 and lus.doel().ends_with("DIG DEEPER"), "doel telt naar verdieping 3 (%s)" % lus.doel())
	lus.vang(1, {"breed": false})   # bedden vol? dan naar de toren; anders oogsten
	for b in k.bedplekken:
		for h in b.hoeden:
			h.t = 999.0
	for b in k.bedplekken:
		while not b.hoeden.is_empty():
			lus.oogst(b, 0, "klik")
	ok(k.open_tot == 3 and k.troon_niveau == 3 and not k.ladder_tussen(2, 3, 900.0).is_empty() and lus.groot.contains("FLOOR 3"),
		"bij %d hoeden gaat verdieping 3 open, de schat zakt mee en de ladder is er" % L.DIEPER[3])
	load("res://systemen/toetsen/hol2_bordje.gd").toets(self, k, lus, p)   # #532: bordje en les-kader
	load("res://systemen/toetsen/hol2_rand.gd").toets(self, k, lus)        # #545: les, bordje en tuin in beeld
	load("res://systemen/toetsen/hol2_voet.gd").toets(self, k, lus)        # #497: voetstapjes waar helden lopen
	load("res://systemen/toetsen/hol2_sier.gd").toets(self, k, lus)        # #497: warm licht en leven (Iris #565 mooi)
	load("res://systemen/toetsen/hol2_vloer.gd").toets(self, k, lus)       # #588: klik op de vloerlijn, val niet op de onderrand
	_meer(k, lus, L, p)
	k.free()
	quit(1 if fout > 0 else 0)

# Iris #516 (Sanne, #497): na verdieping 3 eerst iets wat je kunt betalen, HARVEST A HAT alleen als er niets te kopen
# is; en de balk blijft bovenin als je naar de troon schuift. Gloop is hier al 3 keer gegroeid, er ligt een rijpe hoed.
func _koopbaar(k, lus, b) -> void:
	var gg: int = lus.gloop_groei
	var goud0: int = lus.goud
	var lv: Array = k.vallen.map(func(v): return v.get("lv", 1))
	lus.gloop_groei = 0
	lus.goud = 152
	for v in k.vallen:
		v.lv = 3
	ok(lus.doel() == "GROW GLOOP: 45", "na verdieping 3 met 152 goud en een rijpe hoed: doel GROW GLOOP: 45 (%s)" % lus.doel())
	var M := load("res://hol2/muis.gd")
	var tv: float = k.voet_y(k.troon_niveau)
	var sp := {"kaart": k, "lus": lus}
	ok(M.op_plus(sp, Vector2(k.troon_x + 6, tv - 25)) and M.op_plus(sp, Vector2(k.troon_x + 6, tv - 31)) and not M.op_plus(sp, Vector2(k.troon_x + 6, tv - 34))
		and not M.op_troon(sp, Vector2(k.troon_x + 6, tv - 25)), "het plusje (7 spelpx boven het klikvak van de troon) heeft een eigen klikvak (Iris #516)")
	lus.goud = 44
	ok(lus.doel() == "HARVEST A HAT", "met 44 goud is er niets te kopen: doel HARVEST A HAT (%s)" % lus.doel())
	for v in k.vallen:
		v.lv = 1 if v != k.vallen[0] else 3
	lus.goud = 152
	var po: int = lus.prijs("op", lus.goedkoopste_op())
	ok(po <= 45 and lus.doel() == "UPGRADE A TRAP: %d" % po or po > 45 and lus.doel() == "GROW GLOOP: 45",
		"het goedkoopste betaalbare wint (val %d, Gloop 45: %s)" % [po, lus.doel()])
	for i in k.vallen.size():
		k.vallen[i].lv = lv[i]
	lus.gloop_groei = gg
	lus.goud = goud0
	var BORD := load("res://hol2/bord.gd")
	ok(BORD.balk_y({"scroll": 0.0}) == 11.0 and BORD.balk_y({"scroll": 48.0}) == 3.0 and BORD.balk_y({"scroll": 5.0}) == 6.0,
		"balk schuift mee omhoog tot 3 spelpx en blijft dan staan")
	# #716: rand om helden en Gloop; elke kunstpixel blijft op zijn plek (anker_x en h 1 hoger, beeld 2 breder)
	var RAND := load("res://hol2/rand.gd")
	var kj: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://hol2/kunst/kunst.json")).held0
	var w0: int = kj.w
	var h0: int = kj.h
	var a0: int = kj.anker_x
	var inf := {"w": w0, "h": h0, "anker_x": a0}
	var bron: Texture2D = load("res://hol2/kunst/held0.png")
	var tr: Texture2D = RAND.maak(bron, inf)
	var bi: Image = bron.get_image()
	bi.decompress()
	var ti: Image = tr.get_image()
	var zelfde := true
	var rand_n := 0
	for yy in h0:
		for xx in w0:
			if bi.get_pixel(xx, yy).a >= 0.5 and ti.get_pixel(xx + 1, yy + 1).a < 1.0:
				zelfde = false
	for yy in h0 + 1:
		for xx in w0 + 2:
			var c: Color = ti.get_pixel(xx, yy)
			if c.a > 0.98 and c.a < 1.0:
				rand_n += 1
	ok(h0 == 20 and inf.w == w0 + 2 and inf.h == h0 + 1 and inf.anker_x == a0 + 1 and tr.get_width() == 12 * (w0 + 2) and zelfde and rand_n > 20,
		"rand: held 20 hoog (#716), beeld %d x %d, anker %d, figuur" % [inf.w, inf.h, inf.anker_x] + " op dezelfde plek, %d randpixels in het eerste beeld" % rand_n)
	ok(BORD.KAART_TUIN > BORD.balk_y({"scroll": 0.0}) + 7.0, "plank: paaltjes reiken tot in het gras (#716)")
	ok(k.voet_y(3) + 4 - 120 == 50, "op 120 spelpx schuift de rustplek na verdieping 3 naar 50 (troonvloer met luiken heel in beeld, #588)")

# Punt 8b (Sanne, Daan #481): opwaarderen en Gloop groeien.
func _meer(k, lus, L, p: Dictionary) -> void:
	var v: Dictionary = p.val
	ok(lus.les_op_t == lus.t and lus.goedkoopste_op() == v.plekken[0], "bij verdieping 3 één keer de les 'make it stronger' op de goedkoopste val")
	# Daan #503 moet 1: zolang de les staat, wijst het doel ook naar de val (niet naar Gloop van 45)
	ok(lus.doel() == "UPGRADE A TRAP: 80", "doel volgt de les tot de eerste opwaardering (%s)" % lus.doel())
	var t0: float = lus.t
	lus.t = t0 + 31.0
	ok(not lus.les_op_actief() and lus.doel() == "GROW GLOOP: 45", "na 30 s is de les weg en wijst het doel naar het goedkoopste (%s)" % lus.doel())
	lus.t = t0
	lus.goud = 79
	ok(not lus.koop(p, "op") and v.lv == 1, "brede valluik naar niveau 2 kost 80 (2 x 20 x 2): met 79 niet")
	lus.goud = 80
	ok(lus.koop(p, "op") and v.lv == 2 and lus.goud == 0 and is_equal_approx(v.kans, 0.75) and lus.les_op_t < 0.0,
		"niveau 2: kans 0,65 naar 0,75, les weg")
	var g0: int = lus.goud
	lus.vang(1, v)
	ok(lus.goud == g0 + 9 + 3 + 2, "brede val op niveau 2 vangt 9 + 3 + 2 goud")
	lus.goud = 160
	ok(lus.prijs("op", p) == 160 and lus.koop(p, "op") and v.lv == 3 and is_equal_approx(v.kans, 0.85), "niveau 3 voor 160: kans 0,85")
	ok(not lus.open_menu(p, false) and lus.opties(p, false).is_empty(), "niveau 3 is het hoogste: geen bordje meer")
	# een losse stekelput op niveau 3 komt niet boven 95%
	var q := {}
	for r in k.plekken:
		if r.val.is_empty() and r.niveau <= k.open_tot and r.kamer != p.kamer:
			q = r
			break
	lus.goud = 35 + 70 + 140
	lus.koop(q, "stekels")
	lus.koop(q, "op")
	lus.koop(q, "op")
	ok(q.val.lv == 3 and lus.goud == 0 and is_equal_approx(q.val.kans, 0.95), "stekels 35, niveau 2 voor 70, 3 voor 140: kans hoogstens 0,95")
	# een opgewaardeerde val smelt niet met een nieuwe buur
	var buur := {}
	for r in k.plekken:
		if r != q and r.kamer == q.kamer and r.val.is_empty():
			buur = r
	if not buur.is_empty():
		lus.goud = 35
		lus.koop(buur, "stekels")
		ok(not buur.val.breed and q.val.lv == 3, "een opgewaardeerde val smelt niet met een nieuwe buur")
	# Gloop groeien aan de troon
	var gp: Dictionary = lus.gloop_plek()
	ok(lus.open_menu(gp, false) and lus.menu.opties == ["gloop"] and lus.prijs("gloop", gp) == 45, "troon: bordje Gloop groeien voor 45")
	lus.goud = 44
	ok(not lus.koop(gp, "gloop") and lus.gloop_groei == 0, "met 44 groeit Gloop niet")
	lus.goud = 45 + 65 + 85
	ok(lus.koop(gp, "gloop") and lus.koop(gp, "gloop") and lus.koop(gp, "gloop") and lus.gloop_groei == 3 and lus.goud == 0,
		"Gloop groeit 3 keer voor 45, 65 en 85")
	ok(not lus.open_menu(gp, false) and not lus.koop(gp, "gloop"), "na 3 keer groeit hij niet verder (26 px)")
	var b = k.bedplekken.filter(func(x): return x.bed)[0]
	b.hoeden = [{"soort": 2, "t": 999.0}]
	_koopbaar(k, lus, b)
	ok(lus.oogst(b, 0, "klik") and lus.goud == 5 + 6, "oogst na 3 keer groeien: 5 + 3 x 2 goud")
