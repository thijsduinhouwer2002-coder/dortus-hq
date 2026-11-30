extends RefCounted
# Olaf 29 nov 2026 (issue #545, Iris #533 zwaarste punt): na verdieping 3 rust de strook bij de troon (48 spelpx
# omlaag op hoogte 120). Toetsregels, apart gehouden zodat toets_hol2.gd niet verder groeit:
# - de strook schuift niet vanzelf zolang de les of het keuzebordje staat;
# - het bordje van verdieping 1 past niet meer boven de val: het staat eronder, helemaal in beeld;
# - rijpe hoeden in de tuin geven bovenaan een plaatje met het aantal; een klik erop schuift naar de tuin.

const LUS_T := preload("res://hol2/lus_teken.gd")
const TUINW := preload("res://hol2/tuinwijzer.gd")

static func toets(t, k, lus) -> void:
	var gs := GDScript.new()
	gs.source_code = "extends RefCounted\nvar lus\nvar kaart\nvar breed := 1920.0\nvar scroll := 0.0\nvar scroll_doel := 0.0\nvar spel_h := 120\nvar logs := []\nfunc log_regel(r):\n\tlogs.append(r)\n"
	gs.reload()
	var s = gs.new()
	s.lus = lus
	s.kaart = k
	var rust: float = load("res://hol2/schuif.gd").rust_voor(k, 120.0, k.hoogte_wereld(3) - 120.0)
	t.ok(k.troon_niveau == 3 and rust == 50.0, "na verdieping 3 rust de strook 50 spelpx omlaag, troonvloer met luiken heel in beeld (%d, #588)" % rust)
	# les van verdieping 3 staat: strook blijft staan; na 30 s niet meer
	lus.menu = {}
	var les_t: float = lus.les_op_t
	lus.les_op_t = lus.t
	t.ok(lus.les == 0 and not LUS_T.les_nu(s).is_empty() and LUS_T.houdt_strook(s, rust), "les 'make it stronger' staat: strook schuift niet vanzelf naar de troon")
	lus.les_op_t = lus.t - 31.0
	t.ok(LUS_T.les_nu(s).is_empty() and not LUS_T.houdt_strook(s, rust), "les weg en geen bordje: strook mag naar de troon")
	# de les van de eerste minuut (verdieping 1 of tuin) houdt de strook niet weg van de tuin (Windows-run 46283527412)
	var les_oud: int = lus.les
	lus.les = 1
	var vallen_oud: Array = k.vallen.duplicate()
	k.vallen.clear()
	var l1: Dictionary = LUS_T.les_nu(s)
	t.ok(not l1.is_empty() and not LUS_T.houdt_strook(s, 0.0) and LUS_T.houdt_strook(s, rust),
		"les 'build a trap' (y %d): terug naar de tuin mag, omlaag naar de troon niet" % l1.get("doel", Rect2()).position.y)
	k.vallen.assign(vallen_oud)
	lus.les = les_oud
	# bordje op verdieping 1 met de strook bij de troon
	var p1: Dictionary = k.plekken.filter(func(q): return q.niveau == 1)[0]
	lus.open_menu(p1, false)
	t.ok(LUS_T.houdt_strook(s, 0.0) and LUS_T.houdt_strook(s, rust), "bordje open: strook schuift niet vanzelf")
	var boven: Rect2 = LUS_T.menu_rect(s)
	s.scroll = rust
	var r: Rect2 = LUS_T.menu_rect(s)
	var pr: Rect2 = LUS_T.plek_rect(s, p1)
	t.ok(boven.end.y <= pr.position.y and r.position.y >= rust + 1.0 and r.end.y <= rust + 120.0 and not r.intersects(pr)
		and r.position.y > pr.end.y, "bordje van verdieping 1 bij de troon: onder de val, helemaal in beeld (y %d tot %d, beeld %d tot %d; was %d)" % [r.position.y, r.end.y, rust, rust + 120, boven.position.y])
	t.ok(LUS_T.muis_houdt_bordje(s, LUS_T.cel_rect(s, 0).get_center()) and LUS_T.muis_houdt_bordje(s, pr.get_center()),
		"bordje eronder: muis op het bordje of de val houdt het open")
	# Iris #565: de muis gaat recht omlaag van de val naar het bordje, door het gaatje over de vloerbalk; elke stap houdt het open
	var gat_dicht := true
	var y0: int = int(pr.position.y)
	while y0 <= int(r.end.y) - 1:
		var mp := Vector2(pr.get_center().x, y0 + 0.5)
		if not LUS_T.muis_houdt_bordje(s, mp):
			gat_dicht = false
			t.ok(false, "muis op %d,%d tussen val (tot %d) en bordje (vanaf %d) houdt het bordje niet open" % [int(mp.x), int(mp.y), int(pr.end.y), int(r.position.y)])
			break
		y0 += 1
	if gat_dicht:
		t.ok(true, "muis recht omlaag van val naar bordje (y %d tot %d) houdt het bordje elke stap open" % [int(pr.position.y), int(r.end.y)])
	t.ok(not LUS_T.muis_houdt_bordje(s, Vector2(pr.position.x - 30.0, pr.end.y + 2.0)), "naast de val op de vloerbalk houdt het bordje niet open")
	lus.menu = {}
	# tuinwijzer: twee rijpe hoeden in het eerste bed
	var bed: Dictionary = k.bedplekken.filter(func(b): return b.bed)[0] if k.bedplekken.any(func(b): return b.bed) else k.bedplekken[0]
	var oud: Array = bed.hoeden.duplicate(true)
	var was_bed: bool = bed.bed
	bed.bed = true
	bed.hoeden = [{"soort": 4, "t": 999.0}, {"soort": 1, "t": 999.0}]
	s.scroll = 0.0
	t.ok(TUINW.plaatjes(s).is_empty(), "strook bij de tuin: geen tuinwijzer (je ziet de hoeden zelf)")
	s.scroll = rust
	var pl: Array = TUINW.plaatjes(s)
	t.ok(pl.size() == 1 and pl[0].n == 2 and pl[0].soort == 4 and pl[0].r.position.y >= 0.0 and absf(pl[0].r.get_center().x - (bed.x + k.BED_B / 2.0)) < 2.0,
		"strook bij de troon: tuinwijzer boven het bed met 2 rijpe hoeden")
	s.scroll_doel = rust
	t.ok(TUINW.klik(s, pl[0].r.get_center()) and s.scroll_doel == 0.0 and not TUINW.klik(s, Vector2(5, 100)),
		"klik op de tuinwijzer schuift naar de tuin, een klik in het hol niet")
	# Daan #552: via de echte invoer, zodat dit rood wordt als de draad in _unhandled_input weer los raakt
	# het echte hol2.gd (niet in de boom, dus zonder _ready) met dezelfde kaart en lus
	var h2: Node2D = load("res://hol2/hol2.gd").new()
	h2.kaart = k
	h2.lus = lus
	h2.scroll = rust
	h2.scroll_doel = rust
	h2.max_scroll = maxf(rust, k.hoogte_wereld(3) - 120.0)
	var ev := InputEventMouseButton.new()
	ev.button_index = MOUSE_BUTTON_LEFT
	ev.pressed = true
	ev.position = TUINW.plaatjes(h2)[0].r.get_center() if TUINW.plaatjes(h2).size() == 1 else Vector2(-9, -9)
	h2._unhandled_input(ev)
	t.ok(h2.scroll_doel == 0.0, "echte muisklik op de tuinwijzer (door _unhandled_input van hol2.gd) schuift naar de tuin (%d)" % h2.scroll_doel)
	h2.free()
	bed.hoeden = oud
	bed.bed = was_bed
	# Daan #547 kan 1 en 2 (Sanne, #497): doel BUILD A HAT BED wijst naar het eerste lege vak, tuinwijzer erboven
	var bewaar_bed: Array = k.bedplekken.map(func(b): return [b.bed, b.hoeden.duplicate(true)])
	var g_oud: int = lus.goud
	var les_bed: int = lus.les
	for b in k.bedplekken:
		b.bed = false
		b.hoeden = []
	k.bedplekken[0].bed = true
	for i in lus.PLEK_BED:
		k.bedplekken[0].hoeden.append({"soort": 2, "t": 1.0})
	lus.les = 0
	lus.goud = lus.PRIJS["bed"]
	var bd = lus.bed_doel_plek()
	t.ok(bd != null and is_same(bd, k.bedplekken[1]) and lus.doel().begins_with("BUILD A HAT BED"),
		"doel noemt het bed: het eerste lege vak licht op (%s)" % lus.doel())
	s.scroll = rust
	var pb: Array = TUINW.plaatjes(s).filter(func(q): return q.get("bed", false))
	t.ok(pb.size() == 1 and absf(pb[0].r.get_center().x - (k.bedplekken[1].x + k.BED_B / 2.0)) < 2.0 and pb[0].r.position.y >= 0.0,
		"strook bij de troon en doel het bed: tuinwijzer met bedje boven het lege vak")
	s.scroll_doel = rust
	t.ok(TUINW.klik(s, pb[0].r.get_center()) and s.scroll_doel == 0.0 if pb.size() == 1 else false,
		"klik op het bedje in de tuinwijzer schuift naar de tuin")
	s.scroll = 0.0
	t.ok(TUINW.plaatjes(s).is_empty(), "strook bij de tuin: geen bedje bovenin (je ziet het lege vak zelf)")
	lus.goud = lus.PRIJS["bed"] - 1
	s.scroll = rust
	t.ok(lus.bed_doel_plek() == null and TUINW.plaatjes(s).is_empty(), "24 goud: geen oplichtend vak en geen bedje bovenin")
	for i in k.bedplekken.size():
		k.bedplekken[i].bed = bewaar_bed[i][0]
		k.bedplekken[i].hoeden = bewaar_bed[i][1]
	lus.goud = g_oud
	lus.les = les_bed
	lus.les_op_t = les_t
