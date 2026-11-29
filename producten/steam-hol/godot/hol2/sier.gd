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
		# vloer: een ton en een kist bij de randen, ver van de bouwplekken in het midden
		if x1 - x0 > 170:
			if _vrij(k, x0 + 14, 8, kam.niveau):
				_ton(k, x0 + 14, vloer)
			if _vrij(k, x1 - 24, 8, kam.niveau) and r.randf() < 0.7:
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
