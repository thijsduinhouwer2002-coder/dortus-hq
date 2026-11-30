# Hol 2.0 proef (Sanne, #497, Iris #565 mooi 7): warm licht en leven in de kamers.
# Blinde test 61a7870: plek 4 van 4, "too dark, empty", "barren underground tunnel".
# Alles hier wordt één keer gebakken met de vaste achtergrond (kaart.gd _draw), dus het kost geen CPU per beeld.
# Eigen rng met een vast zaad: de kaart en de balans (kopers, toetsen) blijven precies gelijk.
# Vrij gehouden: de bouwplekken (midden van de kamer, onderste 11 spelpx) en de ladders.
extends RefCounted

const VERD := 44
const VLAG := [Color8(178, 58, 62), Color8(64, 104, 178), Color8(70, 140, 82), Color8(132, 78, 160)]
const DRANK := [Color8(232, 84, 92), Color8(96, 196, 236), Color8(130, 220, 110), Color8(240, 200, 80), Color8(200, 120, 230)]
const GOUD := Color8(246, 204, 76)
const HOUT := Color8(122, 84, 50)
const HOUT_D := Color8(84, 56, 34)
const STUK := ["bed", "schat", "kookpot", "boeken", "spin", "harnas", "botten", "hoedenrek"]
const MOS := [Color8(86, 150, 70), Color8(110, 176, 84), Color8(66, 120, 58)]

static var doek   # waar op getekend wordt: de kaart zelf, of in de toets een opnemer (hol2_sier.gd)

static func teken(k, op = null) -> void:
	doek = k if op == null else op
	var r := RandomNumberGenerator.new()
	r.seed = 4977
	# 1. warme gloed rond elke fakkel (drie lagen, getrapt zoals pixelkunst)
	for f in k.fakkels:
		var kam = _kamer_bij(k, f)
		if kam == null or kam.niveau > k.open_tot:
			continue
		var c: Vector2 = f + Vector2(2, 3)
		var klem := Rect2(kam.x0, k.voet_y(kam.niveau) - VERD + 3, kam.x1 - kam.x0, VERD - 3)
		for laag in [[30, 0.07], [20, 0.08], [11, 0.10]]:
			_gloed(k, c, laag[0], Color(1.0, 0.78, 0.45, laag[1]), klem)
	# 2. per kamer: mos aan de bovenrand, spinrag, en iets aan de wand en op de vloer
	for kam in k.kamers:
		if kam.niveau > k.open_tot:
			continue
		var y0: int = k.voet_y(kam.niveau) - VERD + 3
		var vloer: int = k.voet_y(kam.niveau)
		var x0: int = kam.x0
		var x1: int = kam.x1
		for x in range(x0, x1):
			if r.randf() < 0.22 and _lad_vrij(k, x, 1, kam.niveau):
				var lang := r.randi_range(1, 3) if r.randf() < 0.8 else r.randi_range(4, 6)
				doek.draw_rect(Rect2(x, y0, 1, lang), MOS[r.randi_range(0, 2)])
		if _lad_vrij(k, x0, 5, kam.niveau):
			_rag(k, x0, y0, 1)
		if _lad_vrij(k, x1 - 5, 5, kam.niveau):
			_rag(k, x1 - 1, y0, -1)
		var m := int((x0 + x1) / 2.0)
		# wand: een vlag links of rechts van het midden, en in brede kamers een plank met flesjes aan de andere kant
		var links := r.randf() < 0.5
		var vx := m - 40 if links else m + 32
		if _vrij(k, vx, 8, kam.niveau):
			_vlag(k, vx, y0 + 4, VLAG[r.randi_range(0, VLAG.size() - 1)])
		var px := m + 30 if links else m - 46
		if x1 - x0 > 190 and _vrij(k, px, 16, kam.niveau):
			_plank(k, px, y0 + 14, r)
		# Iris #594: elke kamer heeft één stuk dat alleen daar staat (bed, schat, kookpot, boeken, harnas, spin, botten,
		# hoedenrek); buren zijn nooit gelijk, en het staat om en om links en rechts, zodat de kamers geen behang worden
		var ki: int = k.kamers.find(kam)
		var stuk: String = STUK[ki % STUK.size()]
		var st_links: bool = ki % 2 == 0
		var sx: int = x0 + 13 if st_links else x1 - 27
		if stuk == "spin":
			if _lad_vrij(k, sx, 12, kam.niveau):
				_spin(k, sx, y0)
		elif _vrij(k, sx, 13, kam.niveau):
			_stuk(k, stuk, sx, vloer)
		# vloer: een ton of kist aan de andere kant, ver van de bouwplekken in het midden
		if x1 - x0 > 170:
			if not st_links or stuk == "spin":
				if _vrij(k, x0 + 14, 8, kam.niveau):
					_ton(k, x0 + 14, vloer)
			if (st_links or stuk == "spin") and _vrij(k, x1 - 24, 8, kam.niveau) and r.randf() < 0.7:
				_kist(k, x1 - 24, vloer)
	# 3. aarde tussen de kamers: wortels van boven en lichtgevende paddenstoeltjes onderin
	for v in range(1, k.n_verd + 1):
		var dicht: bool = v > k.open_tot
		var y0: int = k.voet_y(v) - VERD
		var x := 0
		while x < k.breed:
			if dicht and r.randf() < 0.03:
				_steen(k, x, y0 + r.randi_range(8, VERD - 8), r)
			elif not dicht and not _in_kamer(k, x, v) and _vrij(k, x, 3, v):
				if r.randf() < 0.08:
					var lang := r.randi_range(4, 12)
					for i in lang:
						doek.draw_rect(Rect2(x + (1 if i > lang / 2 else 0), y0 + i, 1, 1), Color8(62, 40, 26))
				elif r.randf() < 0.05:
					_paddo(k, x, k.voet_y(v), r)
			x += 3

static func _steen(k, x: int, y: int, r: RandomNumberGenerator) -> void:
	var w := r.randi_range(3, 6)
	doek.draw_rect(Rect2(x, y, w, 2), Color8(118, 96, 80))
	doek.draw_rect(Rect2(x, y, w, 1), Color8(150, 126, 104))

static func _gloed(k, c: Vector2, rad: int, kl: Color, klem: Rect2) -> void:
	for dy in range(-rad, rad + 1, 2):
		var w := int(sqrt(float(rad * rad - dy * dy)))
		var rij := Rect2(c.x - w, c.y + dy, w * 2, 2).intersection(klem)
		if rij.size.x > 0 and rij.size.y > 0:
			doek.draw_rect(rij, kl)

static func _rag(k, x: int, y: int, kant: int) -> void:
	var kl := Color(0.92, 0.9, 0.86, 0.45)
	for i in 5:
		doek.draw_rect(Rect2(x + kant * i, y + 4 - i, 1, 1), kl)
	for i in 3:
		doek.draw_rect(Rect2(x + kant * i, y + i, 1, 1), kl)

static func _vlag(k, x: int, y: int, kl: Color) -> void:
	doek.draw_rect(Rect2(x - 1, y - 1, 9, 1), HOUT)
	doek.draw_rect(Rect2(x, y, 7, 11), kl)
	doek.draw_rect(Rect2(x, y, 7, 1), kl.lightened(0.25))
	doek.draw_rect(Rect2(x + 1, y + 11, 2, 1), kl)
	doek.draw_rect(Rect2(x + 4, y + 11, 2, 1), kl)
	doek.draw_rect(Rect2(x, y + 1, 1, 10), kl.darkened(0.25))
	# een hoedje als teken op de vlag (een hol vol hoeden)
	doek.draw_rect(Rect2(x + 2, y + 6, 3, 1), GOUD)
	doek.draw_rect(Rect2(x + 3, y + 4, 1, 2), GOUD)

static func _plank(k, x: int, y: int, r: RandomNumberGenerator) -> void:
	doek.draw_rect(Rect2(x, y, 16, 2), HOUT)
	doek.draw_rect(Rect2(x, y + 1, 16, 1), HOUT_D)
	doek.draw_rect(Rect2(x + 2, y + 2, 1, 2), HOUT_D)
	doek.draw_rect(Rect2(x + 13, y + 2, 1, 2), HOUT_D)
	var bx := x + 1
	while bx < x + 14:
		var kl: Color = DRANK[r.randi_range(0, DRANK.size() - 1)]
		var h := r.randi_range(3, 4)
		doek.draw_rect(Rect2(bx, y - h, 2, h), kl)
		doek.draw_rect(Rect2(bx, y - h, 1, 1), kl.lightened(0.5))
		doek.draw_rect(Rect2(bx, y - h - 1, 1, 1), Color8(150, 110, 80))
		bx += r.randi_range(3, 4)

static func _ton(k, x: int, vloer: int) -> void:
	doek.draw_rect(Rect2(x, vloer - 9, 7, 9), Color8(150, 98, 56))
	doek.draw_rect(Rect2(x + 1, vloer - 9, 1, 9), Color8(176, 120, 70))
	doek.draw_rect(Rect2(x, vloer - 7, 7, 1), Color8(70, 66, 70))
	doek.draw_rect(Rect2(x, vloer - 3, 7, 1), Color8(70, 66, 70))
	doek.draw_rect(Rect2(x + 6, vloer - 9, 1, 9), HOUT_D)

static func _kist(k, x: int, vloer: int) -> void:
	doek.draw_rect(Rect2(x, vloer - 7, 9, 7), Color8(136, 92, 54))
	doek.draw_rect(Rect2(x, vloer - 7, 9, 1), Color8(172, 122, 72))
	doek.draw_rect(Rect2(x, vloer - 4, 9, 1), HOUT_D)
	doek.draw_rect(Rect2(x + 4, vloer - 6, 1, 2), GOUD)

static func _paddo(k, x: int, vloer: int, r: RandomNumberGenerator) -> void:
	var kl := Color8(110, 230, 220) if r.randf() < 0.6 else Color8(240, 130, 190)
	doek.draw_rect(Rect2(x - 2, vloer - 5, 5, 4), Color(kl.r, kl.g, kl.b, 0.18))
	doek.draw_rect(Rect2(x + 1, vloer - 2, 1, 2), Color8(220, 210, 190))
	doek.draw_rect(Rect2(x, vloer - 3, 3, 1), kl)
	doek.draw_rect(Rect2(x + 1, vloer - 4, 1, 1), kl.lightened(0.4))

static func _kamer_bij(k, p: Vector2):
	for kam in k.kamers:
		if p.x >= kam.x0 - 2 and p.x <= kam.x1 + 2 and absf(p.y - (k.voet_y(kam.niveau) - 30)) < 2:
			return kam
	return null

static func _in_kamer(k, x: int, v: int) -> bool:
	for kam in k.kamers:
		if kam.niveau == v and x >= kam.x0 - 3 and x <= kam.x1 + 3:
			return true
	return false

static func _lad_vrij(k, x: int, w: int, v: int) -> bool:
	for l in k.ladders:
		if (l.boven == v or l.onder == v) and x + w > l.x - 1 and x < l.x + k.LAD_B + 1:
			return false
	return true

# vrij van ladders (op dit niveau) en van bouwplekken
static func _vrij(k, x: int, w: int, v: int) -> bool:
	for l in k.ladders:
		if (l.boven == v or l.onder == v) and x + w > l.x - 4 and x < l.x + k.LAD_B + 4:
			return false
	for p in k.plekken:
		if p.niveau == v and x + w > p.x - 3 and x < p.x + k.PLEK + 3:
			return false
	return x > 2 and x + w < k.troon_x - 20

# Iris #594: de stukken die per kamer anders zijn (alles 13 x 14 spelpx of kleiner, op de vloer)
static func _stuk(k, stuk: String, x: int, vloer: int) -> void:
	match stuk:
		"bed":   # houten bed met rode deken en wit kussen
			doek.draw_rect(Rect2(x, vloer - 6, 1, 6), HOUT_D)
			doek.draw_rect(Rect2(x + 12, vloer - 4, 1, 4), HOUT_D)
			doek.draw_rect(Rect2(x, vloer - 3, 13, 2), HOUT)
			doek.draw_rect(Rect2(x + 1, vloer - 4, 3, 1), Color8(236, 230, 214))
			doek.draw_rect(Rect2(x + 4, vloer - 5, 8, 2), Color8(196, 60, 66))
			doek.draw_rect(Rect2(x + 4, vloer - 5, 8, 1), Color8(226, 96, 96))
		"schat":   # hoop goud met een paar hoeden erin
			doek.draw_rect(Rect2(x, vloer - 2, 12, 2), Color8(214, 164, 50))
			doek.draw_rect(Rect2(x + 2, vloer - 4, 8, 2), GOUD)
			doek.draw_rect(Rect2(x + 4, vloer - 6, 4, 2), GOUD)
			doek.draw_rect(Rect2(x + 5, vloer - 6, 1, 1), Color8(255, 246, 200))
			doek.draw_rect(Rect2(x + 9, vloer - 5, 3, 1), Color8(64, 104, 178))
			doek.draw_rect(Rect2(x + 10, vloer - 6, 1, 1), Color8(64, 104, 178))
		"kookpot":   # zwarte pot op een vuurtje, met groene soep
			doek.draw_rect(Rect2(x + 2, vloer - 2, 8, 2), Color8(232, 112, 40))
			doek.draw_rect(Rect2(x + 4, vloer - 3, 4, 1), Color8(250, 200, 70))
			doek.draw_rect(Rect2(x + 1, vloer - 8, 10, 5), Color8(44, 40, 46))
			doek.draw_rect(Rect2(x + 2, vloer - 8, 8, 1), Color8(120, 200, 90))
			doek.draw_rect(Rect2(x, vloer - 8, 1, 1), Color8(44, 40, 46))
			doek.draw_rect(Rect2(x + 11, vloer - 8, 1, 1), Color8(44, 40, 46))
			doek.draw_rect(Rect2(x + 3, vloer - 7, 1, 1), Color8(90, 86, 96))
		"boeken":   # lage boekenkast met gekleurde ruggen
			doek.draw_rect(Rect2(x, vloer - 13, 12, 13), HOUT_D)
			doek.draw_rect(Rect2(x + 1, vloer - 12, 10, 12), Color8(70, 46, 30))
			for rij in 2:
				var by: int = vloer - 12 + rij * 6
				var bx := x + 1
				var i := 0
				while bx < x + 11:
					var kl: Color = DRANK[(i + rij * 2) % DRANK.size()].darkened(0.15)
					var h := 5 if (i + rij) % 3 else 4
					doek.draw_rect(Rect2(bx, by + 5 - h, 1 if i % 2 else 2, h), kl)
					bx += 2 if i % 2 else 3
					i += 1
				doek.draw_rect(Rect2(x + 1, by + 5, 10, 1), HOUT)
		"harnas":   # harnas op een standaard, met een rode pluim
			doek.draw_rect(Rect2(x + 5, vloer - 2, 3, 2), HOUT_D)
			doek.draw_rect(Rect2(x + 4, vloer - 9, 5, 7), Color8(170, 176, 186))
			doek.draw_rect(Rect2(x + 4, vloer - 9, 1, 7), Color8(214, 220, 228))
			doek.draw_rect(Rect2(x + 3, vloer - 9, 1, 3), Color8(140, 146, 158))
			doek.draw_rect(Rect2(x + 9, vloer - 9, 1, 3), Color8(140, 146, 158))
			doek.draw_rect(Rect2(x + 5, vloer - 13, 3, 4), Color8(170, 176, 186))
			doek.draw_rect(Rect2(x + 5, vloer - 11, 3, 1), Color8(40, 36, 44))
			doek.draw_rect(Rect2(x + 6, vloer - 15, 2, 2), Color8(206, 56, 60))
		"botten":   # een schedel en botjes van een gevallen held, met zijn hoed
			doek.draw_rect(Rect2(x, vloer - 1, 11, 1), Color8(220, 212, 190))
			doek.draw_rect(Rect2(x + 2, vloer - 2, 1, 1), Color8(220, 212, 190))
			doek.draw_rect(Rect2(x + 8, vloer - 2, 2, 1), Color8(220, 212, 190))
			doek.draw_rect(Rect2(x + 3, vloer - 5, 4, 3), Color8(236, 228, 206))
			doek.draw_rect(Rect2(x + 4, vloer - 4, 1, 1), Color8(40, 30, 30))
			doek.draw_rect(Rect2(x + 6, vloer - 4, 1, 1), Color8(40, 30, 30))
			doek.draw_rect(Rect2(x + 2, vloer - 6, 6, 1), Color8(132, 78, 160))
			doek.draw_rect(Rect2(x + 4, vloer - 8, 2, 2), Color8(132, 78, 160))
		"hoedenrek":   # kapstok met drie hoeden
			doek.draw_rect(Rect2(x + 5, vloer - 14, 1, 14), HOUT)
			doek.draw_rect(Rect2(x + 3, vloer - 1, 5, 1), HOUT_D)
			doek.draw_rect(Rect2(x + 3, vloer - 12, 5, 1), HOUT_D)
			doek.draw_rect(Rect2(x + 1, vloer - 13, 3, 1), VLAG[0])
			doek.draw_rect(Rect2(x + 2, vloer - 15, 1, 2), VLAG[0])
			doek.draw_rect(Rect2(x + 7, vloer - 13, 3, 1), VLAG[1])
			doek.draw_rect(Rect2(x + 8, vloer - 15, 1, 2), VLAG[1])
			doek.draw_rect(Rect2(x + 3, vloer - 8, 5, 1), HOUT_D)
			doek.draw_rect(Rect2(x + 6, vloer - 9, 4, 1), VLAG[2])
			doek.draw_rect(Rect2(x + 7, vloer - 11, 2, 2), VLAG[2])

# een groot web in de hoek van het plafond met een spin aan een draadje
static func _spin(k, x: int, y0: int) -> void:
	var kl := Color(0.94, 0.92, 0.88, 0.5)
	for i in 9:
		doek.draw_rect(Rect2(x + i, y0 + i / 2, 1, 1), kl)
		doek.draw_rect(Rect2(x + i, y0, 1, 1), kl)
	for i in 5:
		doek.draw_rect(Rect2(x + 2 + i, y0 + 3, 1, 1), kl)
	doek.draw_rect(Rect2(x + 6, y0 + 1, 1, 8), Color(0.94, 0.92, 0.88, 0.6))
	doek.draw_rect(Rect2(x + 5, y0 + 9, 3, 2), Color8(36, 28, 34))
	doek.draw_rect(Rect2(x + 4, y0 + 9, 1, 1), Color8(36, 28, 34))
	doek.draw_rect(Rect2(x + 8, y0 + 9, 1, 1), Color8(36, 28, 34))
	doek.draw_rect(Rect2(x + 4, y0 + 11, 1, 1), Color8(36, 28, 34))
	doek.draw_rect(Rect2(x + 8, y0 + 11, 1, 1), Color8(36, 28, 34))
	doek.draw_rect(Rect2(x + 6, y0 + 10, 1, 1), Color8(230, 70, 80))
