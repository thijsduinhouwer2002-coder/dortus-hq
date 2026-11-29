extends SceneTree
# Olaf 29 nov 2026 (issue #462): de kernlus van Hol 2.0 headless meten met een koper (zoals platformen/steam/data/koop2/).
# De koper oogst elke rijpe hoed meteen, koopt een tuinbed als alle bedden vol zijn (tot 4) en koopt anders de
# goedkoopste val op de beste plek (meeste helden erlangs). Helden komen zoals in hol2.gd (om de 9 tot 16 s).
# Per zaad: eerste en tweede koop, langste stuk zonder koop of oogst, wanneer verdieping 3 opengaat.
# Punt 8b (Sanne, Daan #481 moet 2): twee kopers.
#   koper=a (snel, bovengrens): kijkt elke seconde, volgorde oogsten, bed als alle bedden vol, val op een lege plek op
#           de route, goedkoopste opwaardering, Gloop groeien; hij spaart voor het eerste in die rij dat er is.
#   koper=b (lui, hier gelden de eisen): kijkt maar eens per 45 s, oogst dan alles en koopt het duurste wat hij kan
#           betalen, en dat opnieuw tot hij niets meer kan betalen (bouwen, bed, opwaarderen of Gloop).
#   koper=b1: als b, maar één koop per keer kijken (ter vergelijking).
#   koper=n: nieuwe speler zoals Iris in #498 (Sanne, #497): doet de eerste 42 s niets (lezen, klikken, Gloop loopt
#           erheen), kijkt daarna elke 10 s en doet dan wat koper a doet. Voor de eerste 3 minuten (koop2_s).
#   koper=s: nieuwe speler die niet ziet waar helden lopen (Sanne 29 nov, Iris #533 tweede punt: haar eerste 5 vallen
#           stonden links, de helden liepen rechts, verdieping 3 pas op 1023 s). Als n, maar elke nieuwe val op een
#           willekeurige lege plek van een open verdieping, ook waar niemand langskomt.
#   koper=v: als s, maar hij kiest alleen uit plekken met voetstapjes (route > 0): wat de speler ziet sinds de
#           voetstapjes op lege plekken (lus_teken.gd).
# Gebruik: godot --headless --path . -s systemen/toetsen/koper_hol2.gd -- zaden=12 duur=1500 koper=b [gloop=45/65/85] [uit=<pad.csv>]
# KOPER_LOG=1 drukt per zaad alle kopen af.

const STAP := 0.1

func _init() -> void:
	var zaden := 8
	var duur := 900.0
	var uit := ""
	var koper := "a"
	var gloop := ""   # bv. gloop=100/150/200 om andere prijzen te proberen (#499)
	for a in OS.get_cmdline_user_args():
		var kv := a.split("=", true, 1)
		if kv.size() == 2:
			match kv[0]:
				"zaden": zaden = int(kv[1])
				"duur": duur = float(kv[1])
				"uit": uit = kv[1]
				"koper": koper = kv[1]
				"gloop": gloop = kv[1]
	var rijen: Array = ["zaad,koop1_s,koop2_s,langste_gat_s,verd3_s,kopen,oogsten,vangsten,gestolen,hoeden,goud_eind,vallen_eind,breed_eind,bedden_eind,gat_na_5min_s,opwaarderingen,gloop_groei,gat_kopen_s,gloop_t,gat_15_s"]
	for z in range(1, zaden + 1):
		rijen.append(_run(z, duur, koper, gloop))
		print("[koper] " + rijen[-1])
	if uit != "":
		var f := FileAccess.open(uit, FileAccess.WRITE)
		f.store_string("\n".join(rijen) + "\n")
	quit(0)

func _run(zaad: int, duur: float, koper: String, gloop: String) -> String:
	var rng := RandomNumberGenerator.new()
	rng.seed = zaad
	var kaart := Node2D.new()
	kaart.set_script(load("res://hol2/kaart.gd"))
	root.add_child(kaart)
	kaart.maak(1920, 3, rng)
	var lus = load("res://hol2/lus.gd").new()
	lus.maak(kaart)
	if gloop != "":
		lus.GLOOP_PRIJS = Array(gloop.split("/")).map(func(x): return int(x))
	var helden: Array = []
	var volgende := 2.0
	var n := 0
	var vang := 0
	var gestolen := 0
	var t := 0.0
	var laatst := 0.0
	var gat := 0.0
	var acties: Array = []
	var bezig := 45.0 if koper.begins_with("b") else 0.0   # de luie koper kijkt ook meteen bij de start
	while t < duur:
		lus.werk(STAP, null)
		volgende -= STAP
		if volgende <= 0.0 and helden.size() < lus.max_helden():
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
		# de koper kijkt elke seconde (a) of elke 45 s (b)
		bezig += STAP
		if koper in ["n", "s", "v"] and t < 42.0:
			bezig = 0.0
		if bezig >= ({"a": 1.0, "n": 10.0, "s": 10.0, "v": 10.0}.get(koper, 45.0)) - 0.001:
			bezig = 0.0
			var deed := false
			for b in kaart.bedplekken:
				for i in range(b.hoeden.size() - 1, -1, -1):
					if lus.oogst(b, i, "koper"):
						deed = true
			if koper == "a" or koper == "n":
				deed = _koop_a(lus, kaart) or deed
			elif koper == "s" or koper == "v":
				deed = _koop_a(lus, kaart, rng, koper == "v") or deed
			elif koper == "b1":   # nog strenger: één koop per keer kijken
				deed = _koop_b(lus, kaart) or deed
			else:
				while _koop_b(lus, kaart):
					deed = true
			if deed:
				gat = maxf(gat, t - laatst)
				laatst = t
		t += STAP
	gat = maxf(gat, t - laatst)
	# langste stuk tussen twee kopen na minuut 5 (8b eis 1), het stuk tot het eind telt mee
	var gat5 := 0.0
	var vorige := 300.0
	var ops := 0
	for g in lus.gekocht:
		if g[1] == "op":
			ops += 1
		if g[0] >= 300.0:
			gat5 = maxf(gat5, g[0] - vorige)
			vorige = g[0]
	gat5 = maxf(gat5, duur - vorige)
	# #499: langste stuk tussen twee kopen over de hele run (vanaf 0, stuk tot het eind telt mee), en tot minuut 15
	var gatk := 0.0
	var gat15 := 0.0
	var vk := 0.0
	var gt: Array = []
	for g in lus.gekocht:
		gatk = maxf(gatk, g[0] - vk)
		if g[0] <= 900.0:
			gat15 = maxf(gat15, g[0] - vk)
		vk = g[0]
		if g[1] == "gloop":
			gt.append("%.0f" % g[0])
	gatk = maxf(gatk, duur - vk)
	if OS.get_environment("KOPER_LOG") != "":
		print("[log] ", lus.gekocht)
	var k1: float = lus.gekocht[0][0] if lus.gekocht.size() > 0 else -1.0
	var k2: float = lus.gekocht[1][0] if lus.gekocht.size() > 1 else -1.0
	var breed := 0
	for v in kaart.vallen:
		if v.breed:
			breed += 1
	var bedn: int = kaart.bedplekken.filter(func(b): return b.bed).size()
	var r := "%d,%.0f,%.0f,%.0f,%.0f,%d,%d,%d,%d,%d,%d,%d,%d,%d,%.0f,%d,%d,%.0f,%s,%.0f" % [zaad, k1, k2, gat, lus.open_t.get(3, -1.0),
		lus.gekocht.size(), lus.geoogst.size(), vang, gestolen, lus.hoeden.size(), lus.goud, kaart.vallen.size(), breed, bedn,
		gat5, ops, lus.gloop_groei, gatk, "/".join(gt) if not gt.is_empty() else "-", gat15]
	kaart.free()
	return r

# Koper a: het eerste in de rij dat er is; kan hij het niet betalen, dan spaart hij ervoor.
func _koop_a(lus, kaart, rng = null, voet := false) -> bool:
	var bedden: Array = kaart.bedplekken.filter(func(b): return b.bed)
	# zoals de koper van #462: een bed als alle bedden vol zijn en hij het kan betalen, anders een valluik
	if lus.vrij_bed() == null and bedden.size() < 4 and lus.goud >= lus.PRIJS.bed:
		for b in kaart.bedplekken:
			if not b.bed:
				return lus.koop(b, "bed")
	var p: Dictionary = lus.les_plek() if kaart.vallen.is_empty() else lus.beste_plek("luik")
	if rng != null and not kaart.vallen.is_empty():   # koper s en v: een plek op de gok (v alleen met voetstapjes)
		var vrij: Array = kaart.plekken.filter(func(q): return q.val.is_empty() and q.niveau <= kaart.open_tot and (not voet or lus.route(q) > 0))
		p = vrij[rng.randi_range(0, vrij.size() - 1)] if not vrij.is_empty() else {}
	if not p.is_empty():
		return lus.koop(p, "luik")
	var op: Dictionary = lus.goedkoopste_op()
	if not op.is_empty():
		return lus.koop(op, "op")
	return lus.koop(lus.gloop_plek(), "gloop")

# Koper b: van alles wat er nu kan, het duurste dat hij kan betalen.
func _koop_b(lus, kaart) -> bool:
	var keus: Array = []   # [prijs, plek, soort]
	var bedden: Array = kaart.bedplekken.filter(func(b): return b.bed)
	if lus.vrij_bed() == null and bedden.size() < 4:
		for b in kaart.bedplekken:
			if not b.bed:
				keus.append([lus.PRIJS.bed, b, "bed"])
				break
	if kaart.vallen.is_empty():
		keus.append([lus.PRIJS.luik, lus.les_plek(), "luik"])
	else:
		for soort in ["luik", "stekels"]:
			var p: Dictionary = lus.beste_plek(soort)
			if not p.is_empty():
				keus.append([lus.PRIJS[soort], p, soort])
	for v in kaart.vallen:
		if v.get("lv", 1) < 3:
			keus.append([lus.prijs("op", v.plekken[0]), v.plekken[0], "op"])
	if lus.gloop_groei < lus.GLOOP_PRIJS.size():
		keus.append([lus.prijs("gloop", {}), lus.gloop_plek(), "gloop"])
	var beste: Array = []
	for k in keus:
		if not k[1].is_empty() and k[0] <= lus.goud and (beste.is_empty() or k[0] > beste[0]):
			beste = k
	return not beste.is_empty() and lus.koop(beste[1], beste[2])
