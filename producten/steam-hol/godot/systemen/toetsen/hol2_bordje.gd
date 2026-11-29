extends RefCounted
# Olaf 29 nov 2026 (issue #532): toetsregels voor het bordje en het les-kader van de Hol 2.0 proef, apart gehouden
# zodat toets_hol2.gd niet verder groeit. toets_hol2 roept toets() aan; de uitslag staat in zijn eigen regels.
# - Iris #516: het bordje blijft open zolang de muis op de plek of val staat waar het bij hoort (niet alleen op het bordje).
# - Daan #510 kan 2: het gele les-kader is 2 spelpx dik, net buiten het doel.

const LUS_T := preload("res://hol2/lus_teken.gd")

static func toets(t, k, lus, p: Dictionary) -> void:
	var gs := GDScript.new()
	gs.source_code = "extends RefCounted\nvar lus\nvar kaart\nvar breed := 1920.0\nvar scroll := 0.0\nvar spel_h := 120\nfunc log_regel(_r):\n\tpass\n"
	gs.reload()
	var s = gs.new()
	s.lus = lus
	s.kaart = k
	lus.menu = {}
	t.ok(not LUS_T.muis_houdt_bordje(s, LUS_T.plek_rect(s, p).get_center()), "geen bordje open: de muis houdt niets open")
	lus.open_menu(p, false)
	var t0: float = lus.t
	var op_val: Vector2 = LUS_T.plek_rect(s, p).get_center()
	var ernaast := Vector2(p.x - 40.0, op_val.y)
	t.ok(not LUS_T.menu_rect(s).has_point(op_val) and LUS_T.muis_houdt_bordje(s, op_val) and not LUS_T.muis_houdt_bordje(s, ernaast),
		"muis op de val onder het bordje houdt het open, 40 spelpx ernaast niet (Iris #516)")
	# zoals hol2.gd elke stap doet: 9 s lang de muis op de val, dan is het bordje nog open
	for i in 9:
		lus.t += 1.0
		if LUS_T.muis_houdt_bordje(s, op_val):
			lus.menu_houd_open()
		lus.werk(0.0, null)
	t.ok(not lus.menu.is_empty(), "bordje staat na 9 s met de muis op de val nog open (was dicht na 5 s)")
	lus.t += 5.5
	lus.werk(0.0, null)
	t.ok(lus.menu.is_empty(), "muis van de val af: bordje sluit 5 s later")
	# Daan #535 kan 2: muis blijft op de val hangen, maar een klik sluit het bordje toch (ernaast, of nog eens op de val)
	lus.open_menu(p, false)
	LUS_T.klik(s, ernaast)
	var dicht_ernaast: bool = lus.menu.is_empty() and not LUS_T.muis_houdt_bordje(s, op_val)
	lus.open_menu(p, false)
	LUS_T.klik(s, op_val)
	t.ok(dicht_ernaast and lus.menu.is_empty() and not LUS_T.muis_houdt_bordje(s, op_val),
		"open bordje met de muis op de val: klik ernaast of nog eens op de val sluit het, en het blijft dicht")
	LUS_T.klik(s, op_val)
	t.ok(not lus.menu.is_empty(), "daarna weer op de val klikken opent het bordje opnieuw")
	lus.menu = {}
	var bed: Dictionary = k.bedplekken.filter(func(b): return not b.bed)[0]
	lus.open_menu(bed, true)
	t.ok(LUS_T.muis_houdt_bordje(s, LUS_T.bed_rect(s, bed).get_center()), "ook in de tuin: muis op het lege bedvak houdt het bordje open")
	lus.menu = {}
	lus.t = t0
	var d := Rect2(100, 50, 28, 12)
	var r: Array = LUS_T.les_kader(d)
	var dik := true
	for q in r:
		dik = dik and minf(q.size.x, q.size.y) == 2.0 and not q.intersects(d)
	t.ok(r.size() == 4 and dik and r[0].position == Vector2(98, 48) and r[3].end == Vector2(130, 64),
		"les-kader: 4 stroken van 2 spelpx, net buiten het doel (Daan #510 kan 2, was 1)")
