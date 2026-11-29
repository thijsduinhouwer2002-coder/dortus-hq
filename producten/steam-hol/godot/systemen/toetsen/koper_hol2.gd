extends SceneTree
# Olaf 29 nov 2026 (issue #462): de kernlus van Hol 2.0 headless meten met een koper (zoals platformen/steam/data/koop2/).
# De koper oogst elke rijpe hoed meteen, koopt een tuinbed als alle bedden vol zijn (tot 4) en koopt anders de
# goedkoopste val op de beste plek (meeste helden erlangs). Helden komen zoals in hol2.gd (om de 9 tot 16 s).
# Per zaad: eerste en tweede koop, langste stuk zonder koop of oogst, wanneer verdieping 3 opengaat.
# Gebruik: godot --headless --path . -s systemen/toetsen/koper_hol2.gd -- zaden=8 duur=900 [uit=<pad.csv>]

const STAP := 0.1

func _init() -> void:
	var zaden := 8
	var duur := 900.0
	var uit := ""
	for a in OS.get_cmdline_user_args():
		var kv := a.split("=", true, 1)
		if kv.size() == 2:
			match kv[0]:
				"zaden": zaden = int(kv[1])
				"duur": duur = float(kv[1])
				"uit": uit = kv[1]
	var rijen: Array = ["zaad,koop1_s,koop2_s,langste_gat_s,verd3_s,kopen,oogsten,vangsten,gestolen,hoeden,goud_eind,vallen_eind,breed_eind,bedden_eind"]
	for z in range(1, zaden + 1):
		rijen.append(_run(z, duur))
		print("[koper] " + rijen[-1])
	if uit != "":
		var f := FileAccess.open(uit, FileAccess.WRITE)
		f.store_string("\n".join(rijen) + "\n")
	quit(0)

func _run(zaad: int, duur: float) -> String:
	var rng := RandomNumberGenerator.new()
	rng.seed = zaad
	var kaart := Node2D.new()
	kaart.set_script(load("res://hol2/kaart.gd"))
	root.add_child(kaart)
	kaart.maak(1920, 3, rng)
	var lus = load("res://hol2/lus.gd").new()
	lus.maak(kaart)
	var helden: Array = []
	var volgende := 2.0
	var n := 0
	var vang := 0
	var gestolen := 0
	var t := 0.0
	var laatst := 0.0
	var gat := 0.0
	var acties: Array = []
	var bezig := 0.0
	while t < duur:
		lus.werk(STAP, null)
		volgende -= STAP
		if volgende <= 0.0 and helden.size() < 10:
			var h = load("res://hol2/held2.gd").new()
			h.start(kaart, rng, "held0", "h%d" % n, lus.held_kant(rng))
			n += 1
			helden.append(h)
			volgende = lus.held_wacht(rng)
		for h in helden.duplicate():
			var e: String = h.werk(STAP)
			if e == "val":
				vang += 1
				lus.vang(rng.randi_range(0, 9), h.val)
			elif e == "schat":
				gestolen += lus.steel()
			if h.weg:
				helden.erase(h)
		# de koper kijkt elke seconde
		bezig += STAP
		if bezig >= 1.0:
			bezig = 0.0
			var deed := false
			for b in kaart.bedplekken:
				for i in range(b.hoeden.size() - 1, -1, -1):
					if lus.oogst(b, i, "koper"):
						deed = true
			var bedden: Array = kaart.bedplekken.filter(func(b): return b.bed)
			if lus.vrij_bed() == null and bedden.size() < 4 and lus.goud >= lus.PRIJS.bed:
				for b in kaart.bedplekken:
					if not b.bed:
						deed = lus.koop(b, "bed") or deed
						break
			else:
				var p: Dictionary = lus.les_plek() if kaart.vallen.is_empty() else lus.beste_plek("luik")
				if not p.is_empty() and lus.goud >= lus.PRIJS.luik:
					deed = lus.koop(p, "luik") or deed
			if deed:
				gat = maxf(gat, t - laatst)
				laatst = t
		t += STAP
	gat = maxf(gat, t - laatst)
	var k1: float = lus.gekocht[0][0] if lus.gekocht.size() > 0 else -1.0
	var k2: float = lus.gekocht[1][0] if lus.gekocht.size() > 1 else -1.0
	var breed := 0
	for v in kaart.vallen:
		if v.breed:
			breed += 1
	var bedn: int = kaart.bedplekken.filter(func(b): return b.bed).size()
	var r := "%d,%.0f,%.0f,%.0f,%.0f,%d,%d,%d,%d,%d,%d,%d,%d,%d" % [zaad, k1, k2, gat, lus.open_t.get(3, -1.0), lus.gekocht.size(),
		lus.geoogst.size(), vang, gestolen, lus.hoeden.size(), lus.goud, kaart.vallen.size(), breed, bedn]
	kaart.free()
	return r
