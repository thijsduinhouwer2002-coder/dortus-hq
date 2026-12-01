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
const TINT := [Color(0, 0, 0, 0), Color(0.46, 0.58, 0.82, 0.13), Color(0.86, 0.42, 0.32, 0.12)]
# Mila #688: wandkleur per thema (zie stap 0 in teken). Daan #700 moet 1 en 2: geen twee thema's die op ware maat
# dezelfde kleur lezen. Op de warme crème wand verdween blauw en paars bij alpha 0,28 (kleinste verschil tussen twee
# kamers was 4 in Lab, kerker en kerker); nu alpha 0,40 tot 0,44 en elke tint een eigen kleurhoek, kleinste verschil 22
# (GEZIEN, berekend op de wandkleur 204,172,136). Onder 0,5, dus de stenen blijven zichtbaar; de bouwplekken worden
# erna getekend (kaart.gd), dus de tint ligt er nooit overheen (toets hol2_sier).
const WAND_TINT := {
	"schat": Color(1.0, 0.80, 0.10, 0.40),      # schatkamer: goud
	"kookpot": Color(0.88, 0.18, 0.08, 0.40),   # keuken: terracotta rood (was oranje, leek op slaapkamer en goud)
	"bed": Color(1.0, 0.46, 0.74, 0.40),        # slaapkamer: roze
	"boeken": Color(0.24, 0.74, 0.30, 0.40),    # bibliotheek: groen
	"spin": Color(0.08, 0.42, 0.46, 0.42),      # kerker met spin: mossig blauwgroen
	"harnas": Color(0.40, 0.66, 1.0, 0.44),     # wapenkamer: staalblauw
	"botten": Color(0.20, 0.14, 0.46, 0.42),    # kerker met geraamte: donker paars
	"hoedenrek": Color(0.66, 0.22, 1.0, 0.42),  # hoedenkamer: echt paars (was lila, leek op roze)
}
const BREED := {"bed": 24, "schat": 26, "kookpot": 20, "boeken": 24, "spin": 22, "harnas": 16, "botten": 22, "hoedenrek": 16}
const BOT := Color8(228, 220, 198)
const BOT_D := Color8(176, 166, 146)
const STAAL := Color8(170, 176, 186)
const STAAL_L := Color8(218, 224, 232)
const STAAL_D := Color8(120, 126, 140)
const MOS := [Color8(86, 150, 70), Color8(110, 176, 84), Color8(66, 120, 58)]

static var thema_n := {}   # per kamer hoeveel themastukken er staan (voor de toets)
static var doek   # waar op getekend wordt: de kaart zelf, of in de toets een opnemer (hol2_sier.gd)

static func teken(k, op = null) -> void:
	doek = k if op == null else op
	thema_n = {}
	var r := RandomNumberGenerator.new()
	r.seed = 4977
	# 0. Mila #688: elke kamer de kleur van zijn thema (was: drie zachte tinten om en om, Daan #602 kan 1). Op de
	# lichte crème wand leest dat op ware maat als een eigen sfeer: schatkamer goud, keuken terracotta, kerker koel
	# blauw, wapenkamer staal. Buren hebben nooit hetzelfde thema, dus ook nooit dezelfde kleur.
	for kam in k.kamers:
		if kam.niveau > k.open_tot:
			continue
		var y_0: int = k.voet_y(kam.niveau) - VERD + 3
		var st: String = STUK[k.kamers.find(kam) % STUK.size()]
		doek.draw_rect(Rect2(kam.x0, y_0, kam.x1 - kam.x0, VERD - 3), WAND_TINT[st])
		# licht van boven: de bovenste rij stenen een tint lichter, de onderste schaduw bij de vloer
		doek.draw_rect(Rect2(kam.x0, y_0, kam.x1 - kam.x0, 6), Color(1.0, 0.97, 0.88, 0.16))
		doek.draw_rect(Rect2(kam.x0, y_0 + VERD - 6, kam.x1 - kam.x0, 3), Color(0.3, 0.16, 0.1, 0.12))
	# 1. warme gloed rond elke fakkel (drie lagen, getrapt zoals pixelkunst)
	for f in k.fakkels:
		var kam = _kamer_bij(k, f)
		if kam == null or kam.niveau > k.open_tot:
			continue
		var c: Vector2 = f + Vector2(2, 3)
		var klem := Rect2(kam.x0, k.voet_y(kam.niveau) - VERD + 3, kam.x1 - kam.x0, VERD - 3)
		for laag in [[32, 0.09], [21, 0.11], [12, 0.15]]:   # Mila #688: feller (was 0,07 / 0,08 / 0,10)
			_gloed(k, c, laag[0], Color(1.0, 0.82, 0.42, laag[1]), klem)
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
		# Daan #602: elke kamer een eigen stuk dat het grootste ding in de kamer is (14 tot 25 spelpx hoog, op 1x te
		# lezen), om en om links en rechts; buren nooit gelijk
		var ki: int = k.kamers.find(kam)
		var pl: Dictionary = plek_stuk(k, ki)
		var stuk: String = pl.stuk
		var st_links: bool = pl.links
		if pl.vrij:
			if stuk == "spin":
				_spin(k, pl.x, y0)
			else:
				_stuk(k, stuk, pl.x, vloer)
			thema_n[ki] = _thema(k, stuk, pl, kam, y0, vloer, ki % 3 == 2)
		# Daan #602 moet 2: vlag en plank niet meer in elke kamer op dezelfde plek; drie indelingen, buren nooit gelijk
		var lay: int = ki % 3
		var ver := m + 34 if st_links else m - 42    # wandplek aan de kant zonder stuk
		var eind := x1 - 22 if st_links else x0 + 14  # vloerplek aan het eind van die kant
		if lay == 0:
			if _vrij(k, ver, 8, kam.niveau):
				_vlag(k, ver, y0 + 4, VLAG[r.randi_range(0, VLAG.size() - 1)])
			if x1 - x0 > 170 and _vrij(k, eind, 9, kam.niveau):
				_kist(k, eind, vloer)
		elif lay == 1:
			var px := ver - 4
			if _vrij(k, px, 16, kam.niveau):
				_plank(k, px, y0 + 16, r)
			if x1 - x0 > 170 and _vrij(k, eind, 8, kam.niveau):
				_ton(k, eind, vloer)
		else:   # twee vlaggen hoog naast de bouwplekken, als een hal
			var kl: Color = VLAG[r.randi_range(0, VLAG.size() - 1)]
			for vx in [m - 31, m + 24]:
				if _vrij(k, vx, 7, kam.niveau):
					_vlag(k, vx, y0 + 3, kl)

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
						doek.draw_rect(Rect2(x + (1 if i > lang / 2 else 0), y0 + i, 1, 1), Color8(98, 60, 36))
				elif r.randf() < 0.05:
					_paddo(k, x, k.voet_y(v), r)
			x += 3
	_aarde_vol(k)

# 4. Sanne 1 dec (#686, Daan #712 kan 2): "Rusty heeft geen enkele lege tegel", bij ons lag tussen de kamers veel kale
# bruine aarde. Nu zit er in de bovenste helft van die aarde om de 8 tot 16 spelpx iets: steentjes, een bot, een
# kristal, een oude pot met munten of een wormgang. Alleen boven de 20 spelpx waar helden lopen, nooit over een ladder.
# Eigen rng (zaad 6861), dus stap 1 tot 3, de kaart en de balans blijven precies gelijk.
static var aarde_n := 0   # hoeveel dingen er in de aarde liggen (voor de toets)
static func _aarde_vol(k) -> void:
	aarde_n = 0
	var r := RandomNumberGenerator.new()
	r.seed = 6861
	for v in range(1, k.open_tot + 1):
		var y0: int = k.voet_y(v) - VERD
		var x := 4
		while x < k.breed - 10:
			var w := 12
			if not _in_kamer(k, x - 2, v) and not _in_kamer(k, x + w, v) and _lad_vrij(k, x - 2, w + 4, v):
				var y := y0 + r.randi_range(5, 17)
				match r.randi_range(0, 5):
					0, 1: _steenhoop(x, y, r)
					2: _bot(x, y)
					3: _kristal(x, y, r)
					4: _pot(x, y)
					_: _wormgang(x, y, r)
				aarde_n += 1
				x += r.randi_range(8, 16)
			else:
				x += 3

static func _steenhoop(x: int, y: int, r: RandomNumberGenerator) -> void:
	var n := r.randi_range(2, 3)
	var sx := x
	for i in n:
		var w := r.randi_range(3, 4)
		var h := 2 if w == 3 else 3
		var yy := y + (1 if i == 1 else 0)
		_r(sx, yy, w, h, Color8(132, 118, 106))
		_r(sx + 1, yy, w - 2, 1, Color8(176, 164, 150))
		_r(sx, yy + h, w, 1, Color8(70, 46, 30))
		sx += w
static func _bot(x: int, y: int) -> void:
	_r(x + 1, y + 1, 5, 1, BOT)
	_r(x, y, 1, 3, BOT)
	_r(x + 6, y, 1, 3, BOT)
	_r(x + 1, y + 2, 5, 1, BOT_D)
static func _kristal(x: int, y: int, r: RandomNumberGenerator) -> void:
	var kl := Color8(110, 226, 236) if r.randf() < 0.5 else Color8(196, 128, 240)
	_r(x, y + 2, 2, 3, kl.darkened(0.2))
	_r(x + 2, y, 2, 5, kl)
	_r(x + 4, y + 3, 2, 2, kl.darkened(0.2))
	_r(x + 2, y, 1, 2, kl.lightened(0.6))
	_r(x - 1, y + 5, 8, 1, Color8(70, 46, 30))
static func _pot(x: int, y: int) -> void:
	_r(x + 1, y, 4, 1, Color8(150, 82, 52))
	_r(x, y + 1, 6, 4, Color8(176, 98, 60))
	_r(x, y + 1, 1, 4, Color8(130, 70, 44))
	_r(x + 1, y + 2, 1, 1, Color8(214, 138, 90))
	_r(x + 6, y + 4, 2, 1, GOUD)    # een paar munten die eruit gerold zijn
	_r(x + 7, y + 3, 1, 1, GOUD.lightened(0.4))
static func _wormgang(x: int, y: int, r: RandomNumberGenerator) -> void:
	var gy := y
	for i in 10:
		_r(x + i, gy, 1, 2, Color8(72, 44, 28))
		if r.randf() < 0.35:
			gy += 1 if gy < y + 2 else -1
	_r(x + 9, gy, 2, 1, Color8(232, 140, 150))   # de worm kijkt aan het eind van zijn gang naar buiten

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
	# Iris #655: de troon staat op één verdieping; daarboven en -onder mag de kamer tot de rand gevuld worden
	return x > 2 and (x + w < k.troon_x - 20 or v != k.troon_niveau) and x + w < k.breed - 2

# waar het eigen stuk van kamer ki staat; ook gebruikt door de toets (hol2_sier.gd)
static func plek_stuk(k, ki: int) -> Dictionary:
	var kam: Dictionary = k.kamers[ki]
	var stuk: String = STUK[ki % STUK.size()]
	var w: int = BREED[stuk]
	# Iris #655 punt 2: hetzelfde thema komt pas na 8 kamers terug, en dan gespiegeld (stuk aan de andere kant),
	# zodat twee bibliotheken in één strook geen stempel zijn
	var links: bool = (ki % 2 == 0) != (int(ki / STUK.size()) % 2 == 1)
	var vrij_op := func(xx: int) -> bool: return _lad_vrij(k, xx, w, kam.niveau) if stuk == "spin" else _vrij(k, xx, w, kam.niveau)
	var x: int = kam.x0 + 16 if links else kam.x1 - 16 - w
	if vrij_op.call(x):
		return {"stuk": stuk, "x": x, "w": w, "links": links, "vrij": true, "geschoven": false}
	# Iris #655 punt 1: geen lege kamer meer. Staat een ladder of bouwplek in de weg, schuif het stuk naar het midden
	# (tot 40 px), en lukt dat niet, probeer de andere kant
	var m := int((kam.x0 + kam.x1) / 2.0)
	for kant in [links, not links]:
		var xx: int = kam.x0 + 16 if kant else kam.x1 - 16 - w
		var stap := 0
		while stap <= 40:
			var binnen: bool = xx >= kam.x0 + 3 and xx + w <= kam.x1 - 3 and (xx + w <= m + 12 if kant else xx >= m - 12)
			if binnen and vrij_op.call(xx):
				return {"stuk": stuk, "x": xx, "w": w, "links": kant, "vrij": true, "geschoven": true}
			stap += 2
			xx += 2 if kant else -2
	return {"stuk": stuk, "x": x, "w": w, "links": links, "vrij": false, "geschoven": false}

static func _r(x: int, y: int, w: int, h: int, kl: Color) -> void:
	doek.draw_rect(Rect2(x, y, w, h), kl)

# Daan #602 moet 1: de eigen stukken, elk het grootste ding in de kamer (breedte in BREED, 14 tot 25 spelpx hoog)
static func _stuk(k, stuk: String, x: int, v: int) -> void:
	match stuk:
		"bed":   # bed met hoofdeinde, wit kussen met slaapmuts, rode deken die over de rand hangt
			_r(x, v - 15, 3, 15, HOUT_D); _r(x, v - 16, 3, 1, HOUT); _r(x + 1, v - 17, 1, 1, HOUT)
			_r(x + 21, v - 10, 3, 10, HOUT_D); _r(x + 21, v - 11, 3, 1, HOUT)
			_r(x + 3, v - 6, 18, 3, HOUT); _r(x + 3, v - 4, 18, 1, HOUT_D)
			_r(x + 3, v - 3, 2, 3, HOUT_D); _r(x + 19, v - 3, 2, 3, HOUT_D)
			_r(x + 3, v - 9, 18, 3, Color8(236, 230, 214))
			_r(x + 3, v - 12, 6, 3, Color8(248, 244, 234)); _r(x + 3, v - 10, 6, 1, Color8(208, 202, 188))
			_r(x + 4, v - 14, 4, 2, VLAG[1]); _r(x + 7, v - 15, 2, 1, VLAG[1]); _r(x + 9, v - 15, 1, 1, Color8(248, 244, 234))
			_r(x + 9, v - 11, 12, 5, Color8(196, 60, 66)); _r(x + 9, v - 11, 12, 1, Color8(230, 104, 100))
			_r(x + 9, v - 11, 1, 6, Color8(150, 40, 48)); _r(x + 9, v - 6, 12, 2, Color8(150, 40, 48))
			_r(x + 13, v - 9, 1, 1, Color8(240, 200, 80)); _r(x + 17, v - 8, 1, 1, Color8(240, 200, 80))
		"schat":   # open kist vol goud, met munten en een hoge hoed op de hoop ernaast
			_r(x + 6, v - 17, 14, 7, HOUT_D); _r(x + 7, v - 16, 12, 5, Color8(98, 64, 40))
			_r(x + 6, v - 9, 14, 9, Color8(140, 94, 54)); _r(x + 6, v - 9, 14, 1, Color8(176, 124, 72))
			_r(x + 6, v - 5, 14, 1, HOUT_D); _r(x + 6, v - 9, 1, 9, STAAL_D); _r(x + 19, v - 9, 1, 9, STAAL_D)
			_r(x + 12, v - 7, 2, 2, GOUD)
			_r(x + 7, v - 11, 12, 2, GOUD); _r(x + 9, v - 12, 8, 1, GOUD); _r(x + 11, v - 13, 4, 1, GOUD)
			_r(x + 10, v - 12, 1, 1, Color8(255, 248, 210)); _r(x + 15, v - 11, 1, 1, Color8(255, 248, 210))
			_r(x + 13, v - 12, 1, 1, Color8(230, 70, 80))
			_r(x, v - 2, 6, 2, Color8(214, 164, 50)); _r(x + 1, v - 3, 4, 1, GOUD); _r(x + 2, v - 3, 1, 1, Color8(96, 196, 236))
			_r(x + 20, v - 3, 6, 3, Color8(214, 164, 50)); _r(x + 21, v - 4, 4, 1, GOUD)
			_r(x + 20, v - 5, 6, 1, VLAG[3]); _r(x + 21, v - 9, 4, 4, VLAG[3]); _r(x + 21, v - 6, 4, 1, GOUD)
		"kookpot":   # zwarte pot aan een stelletje boven een vuur, groene soep, bubbels en damp
			_r(x, v - 9, 20, 9, Color(1.0, 0.6, 0.2, 0.14))
			_r(x + 1, v - 19, 1, 19, HOUT_D); _r(x + 18, v - 19, 1, 19, HOUT_D); _r(x + 1, v - 19, 18, 1, HOUT)
			_r(x + 10, v - 18, 1, 4, STAAL_D)
			_r(x + 3, v - 2, 14, 2, HOUT_D); _r(x + 5, v - 3, 10, 1, HOUT)
			_r(x + 5, v - 5, 10, 2, Color8(232, 112, 40)); _r(x + 7, v - 6, 6, 1, Color8(250, 170, 50))
			_r(x + 9, v - 7, 2, 1, Color8(255, 232, 120))
			_r(x + 4, v - 13, 12, 7, Color8(44, 40, 46)); _r(x + 5, v - 12, 1, 4, Color8(92, 88, 98))
			_r(x + 3, v - 14, 14, 1, Color8(74, 70, 78)); _r(x + 4, v - 13, 12, 1, Color8(120, 200, 90))
			_r(x + 7, v - 15, 1, 1, Color8(170, 236, 130)); _r(x + 12, v - 15, 1, 1, Color8(170, 236, 130))
			_r(x + 6, v - 17, 2, 1, Color(1, 1, 1, 0.4)); _r(x + 12, v - 18, 2, 1, Color(1, 1, 1, 0.35))
			_r(x + 9, v - 17, 1, 1, Color(1, 1, 1, 0.3))
		"boeken":   # hoge boekenkast tot halverwege de wand, drie planken, een kaars erop en een boek op de vloer
			_r(x - 1, v - 25, 20, 1, HOUT); _r(x, v - 24, 18, 24, HOUT_D); _r(x + 1, v - 23, 16, 22, Color8(70, 46, 30))
			for rij in 3:
				var by: int = v - 23 + rij * 7
				var bx := x + 1
				var i := 0
				while bx < x + 16:
					var kl: Color = DRANK[(i + rij * 2) % DRANK.size()].darkened(0.1)
					var h := 6 if (i + rij) % 3 else 5
					var bw := 1 if i % 2 else 2
					_r(bx, by + 6 - h, mini(bw, x + 17 - bx), h, kl)
					bx += bw + 1 if i % 3 == 2 else bw
					i += 1
				_r(x + 1, by + 6, 16, 1, HOUT)
			_r(x + 14, v - 28, 1, 3, Color8(240, 232, 210)); _r(x + 14, v - 29, 1, 1, Color8(255, 210, 90))
			_r(x + 19, v - 2, 5, 2, Color8(196, 60, 66)); _r(x + 19, v - 2, 5, 1, Color8(236, 228, 206))
		"harnas":   # ridderharnas op een standaard, met helm en rode pluim
			_r(x + 4, v - 2, 8, 2, HOUT_D); _r(x + 7, v - 6, 2, 4, HOUT_D)
			_r(x + 5, v - 10, 2, 5, STAAL_D); _r(x + 9, v - 10, 2, 5, STAAL_D)
			_r(x + 4, v - 17, 8, 7, STAAL); _r(x + 4, v - 17, 2, 7, STAAL_L); _r(x + 4, v - 11, 8, 1, Color8(110, 76, 50))
			_r(x + 7, v - 11, 2, 1, GOUD)
			_r(x + 2, v - 17, 2, 3, STAAL_D); _r(x + 12, v - 17, 2, 3, STAAL_D)
			_r(x + 2, v - 14, 2, 5, STAAL); _r(x + 12, v - 14, 2, 5, STAAL)
			_r(x + 5, v - 22, 6, 5, STAAL); _r(x + 5, v - 22, 1, 5, STAAL_L); _r(x + 6, v - 20, 4, 1, Color8(36, 32, 40))
			_r(x + 7, v - 25, 3, 3, Color8(206, 56, 60)); _r(x + 9, v - 26, 3, 2, Color8(230, 90, 90))
		"botten":   # het geraamte van een gevallen held tegen de wand, met zijn hoed nog op en zijn zwaard ernaast
			_r(x, v - 1, 4, 1, BOT); _r(x + 1, v - 2, 1, 1, BOT_D)
			_r(x + 8, v - 2, 9, 1, BOT); _r(x + 16, v - 3, 2, 1, BOT)
			_r(x + 6, v - 4, 5, 2, BOT); _r(x + 8, v - 10, 1, 6, BOT)
			_r(x + 6, v - 9, 5, 1, BOT); _r(x + 6, v - 7, 5, 1, BOT); _r(x + 7, v - 8, 3, 1, BOT_D)
			_r(x + 11, v - 8, 1, 4, BOT); _r(x + 12, v - 4, 2, 1, BOT)
			_r(x + 5, v - 15, 7, 5, BOT); _r(x + 6, v - 13, 2, 2, Color8(40, 30, 30)); _r(x + 9, v - 13, 2, 2, Color8(40, 30, 30))
			_r(x + 6, v - 10, 5, 1, BOT_D)
			_r(x + 3, v - 16, 11, 1, VLAG[3]); _r(x + 5, v - 19, 7, 3, VLAG[3]); _r(x + 5, v - 17, 7, 1, GOUD)
			_r(x + 14, v - 1, 8, 1, STAAL); _r(x + 13, v - 3, 1, 3, HOUT_D); _r(x + 12, v - 2, 3, 1, GOUD)
		"hoedenrek":   # hoge kapstok met vier hoeden, en eentje op de vloer
			_r(x + 3, v - 1, 10, 1, HOUT_D); _r(x + 5, v - 2, 6, 1, HOUT_D)
			_r(x + 7, v - 22, 2, 20, HOUT); _r(x + 7, v - 23, 2, 1, HOUT_D)
			_r(x + 3, v - 20, 10, 1, HOUT_D); _r(x + 4, v - 13, 8, 1, HOUT_D)
			_r(x, v - 21, 6, 1, VLAG[0]); _r(x + 1, v - 23, 4, 2, VLAG[0]); _r(x + 2, v - 25, 2, 2, VLAG[0]); _r(x + 3, v - 26, 1, 1, VLAG[0])
			_r(x + 10, v - 21, 6, 1, VLAG[1]); _r(x + 11, v - 25, 4, 4, VLAG[1]); _r(x + 11, v - 22, 4, 1, GOUD)
			_r(x + 1, v - 14, 6, 1, VLAG[2]); _r(x + 2, v - 16, 4, 2, VLAG[2])
			_r(x + 10, v - 14, 6, 1, GOUD); _r(x + 11, v - 16, 4, 2, Color8(214, 164, 50))
			_r(x + 11, v - 1, 5, 1, VLAG[3]); _r(x + 12, v - 3, 3, 2, VLAG[3])

# Daan #617 moet 1: het thema in de hele kamer. Rond het eigen stuk 2 tot 3 kleinere stukken in hetzelfde thema,
# naar het midden toe (tot de bouwplekken), op de vloer en aan de wand. Elk stuk alleen als het vrij staat.
# Per thema: [naam, breedte, op de wand (true) of de vloer]
const THEMA := {
	"bed": [["kastje", 7, false], ["kleed", 18, false], ["lijst", 9, true]],
	"schat": [["munten", 7, false], ["kandelaar", 5, false], ["munten2", 9, false], ["beker", 7, true]],
	"kookpot": [["tafel", 15, false], ["potten", 13, true], ["zak", 6, false]],
	"boeken": [["stoel", 9, false], ["perkament", 10, true], ["lessenaar", 9, false], ["kast2", 15, false], ["globe", 7, false], ["stapel", 7, false]],
	"harnas": [["speren", 9, false], ["schild", 9, true], ["helm", 6, false]],
	"spin": [["vloerweb", 15, false], ["kistweb", 11, false], ["cocons", 11, true], ["botdraad", 9, false], ["eieren", 7, false], ["webje2", 7, true]],
	"botten": [["kapot_schild", 8, false], ["botjes", 7, false], ["krassen", 9, true]],
	"hoedenrek": [["spiegel", 8, false], ["dozen", 9, false], ["haak", 7, true]],
}

static func _thema(k, stuk: String, pl: Dictionary, kam: Dictionary, y0: int, vloer: int, hal: bool) -> int:
	var n := 0
	var m := int((kam.x0 + kam.x1) / 2.0)
	var gezet := []
	var rand_x: int = pl.x + pl.w + 4 if pl.links else pl.x - 4
	if stuk == "spin":   # het web hangt bovenin; op de vloer eronder is nog plek
		rand_x = pl.x if pl.links else pl.x + pl.w
	for d in THEMA[stuk]:
		var w: int = d[1]
		var x: int = rand_x if pl.links else rand_x - w
		# Daan #631: staat er een ladder of bouwplek in de weg, schuif dan verder (tot 40 px), maar blijf aan de kant van het stuk
		# alleen in bibliotheek en spinnenkamer, de andere zes blijven zoals Daan ze goedkeurde. Een stuk aan de wand hangt
		# boven de bouwplek, dus daar telt alleen de ladder.
		var los: bool = true   # Iris #655: overal schuiven als iets in de weg staat (was alleen bibliotheek en spinnenkamer)
		if not los:
			if x < kam.x0 + 3 or x + w > kam.x1 - 3 or not _vrij(k, x, w, kam.niveau):
				continue
		else:
			var vrij_hier := func(xx: int) -> bool: return _lad_vrij(k, xx, w, kam.niveau) if d[2] else _vrij(k, xx, w, kam.niveau)
			var stap := 0
			while stap < 40 and not vrij_hier.call(x):
				stap += 2
				x += 2 if pl.links else -2
			if not vrij_hier.call(x) or x < kam.x0 + 3 or x + w > kam.x1 - 3 or (x + w > m + 20 if pl.links else x < m - 20):
				continue
			rand_x = x if pl.links else x + w
		if hal and d[2] and (x + w > m - 33 if pl.links else x < m + 33):   # niet tegen de hoge vlaggen van de hal
			continue
		_klein(d[0], x, y0, vloer)
		gezet.append(d[0])
		n += 1
		if not d[2] or stuk == "spin":
			rand_x += (w + 3) if pl.links else -(w + 3)
	# Iris #655: in een smalle kamer staat de bouwplek vlak naast het stuk; zet wat niet paste dan tussen stuk en muur
	var genoeg := 3 if stuk in ["boeken", "spin"] else 2
	if n < genoeg:
		var gx0: int = kam.x0 + 3 if pl.links else pl.x + pl.w + 2
		var gx1: int = pl.x - 2 if pl.links else kam.x1 - 3
		for d in THEMA[stuk]:
			var w: int = d[1]
			if n >= genoeg or d[0] in gezet or gx1 - gx0 < w:
				continue
			var x: int = gx1 - w if pl.links else gx0   # tegen het stuk aan, en schuif naar de muur als er een ladder staat
			var vrij_g := func(xx: int) -> bool: return _lad_vrij(k, xx, w, kam.niveau) if d[2] else _vrij(k, xx, w, kam.niveau)
			while not vrij_g.call(x) and (x - 2 >= gx0 if pl.links else x + w + 2 <= gx1):
				x += -2 if pl.links else 2
			if not vrij_g.call(x):
				continue
			_klein(d[0], x, y0, vloer)
			gezet.append(d[0])
			n += 1
			if pl.links:
				gx1 = x - 2
			else:
				gx0 = x + w + 2
	return n

static func _klein(naam: String, x: int, y0: int, v: int) -> void:
	match naam:
		"kastje":   # nachtkastje met een brandende kaars
			_r(x, v - 7, 7, 7, HOUT); _r(x, v - 7, 7, 1, Color8(160, 112, 66)); _r(x + 1, v - 4, 5, 1, HOUT_D); _r(x + 3, v - 3, 1, 1, GOUD)
			_r(x + 3, v - 11, 1, 4, Color8(240, 232, 210)); _r(x + 3, v - 12, 1, 1, Color8(255, 200, 80))
			_r(x + 1, v - 14, 5, 5, Color(1.0, 0.8, 0.45, 0.12))
		"kleed":   # rond kleedje op de vloer met een rand
			_r(x, v - 1, 18, 1, Color8(64, 104, 178)); _r(x + 2, v - 2, 14, 1, Color8(64, 104, 178))
			_r(x + 4, v - 2, 10, 1, Color8(240, 200, 80)); _r(x + 7, v - 1, 4, 1, Color8(178, 58, 62))
		"lijst":   # schilderijtje van een hoed in een gouden lijst
			var y := y0 + 13
			_r(x, y, 9, 8, Color8(196, 150, 60)); _r(x + 1, y + 1, 7, 6, Color8(150, 196, 226))
			_r(x + 1, y + 5, 7, 2, Color8(110, 176, 84)); _r(x + 2, y + 4, 5, 1, VLAG[3]); _r(x + 3, y + 2, 3, 2, VLAG[3])
		"munten", "munten2":   # losse hoopjes goud
			var b := 7 if naam == "munten" else 9
			_r(x, v - 2, b, 2, Color8(214, 164, 50)); _r(x + 1, v - 3, b - 2, 1, GOUD); _r(x + 2, v - 4, b - 4, 1, GOUD)
			_r(x + 2, v - 3, 1, 1, Color8(255, 248, 210))
			if naam == "munten2":
				_r(x + 6, v - 5, 2, 2, Color8(230, 70, 80))   # een robijn op de hoop
		"beker":   # Iris #655: plankje aan de wand met een gouden beker en een kroontje (past ook naast de troon)
			var y := y0 + 20
			_r(x, y, 7, 1, HOUT); _r(x, y + 1, 7, 1, HOUT_D); _r(x + 1, y + 2, 1, 1, HOUT_D)
			_r(x + 1, y - 4, 3, 2, GOUD); _r(x + 2, y - 2, 1, 1, Color8(214, 164, 50)); _r(x + 1, y - 1, 3, 1, Color8(214, 164, 50))
			_r(x + 1, y - 4, 1, 1, Color8(255, 248, 210))
			_r(x + 5, y - 2, 2, 2, GOUD); _r(x + 5, y - 3, 1, 1, GOUD); _r(x + 6, y - 3, 1, 1, Color8(230, 70, 80))
		"kandelaar":   # gouden kandelaar met drie kaarsen
			_r(x, v - 1, 5, 1, Color8(214, 164, 50)); _r(x + 2, v - 8, 1, 7, Color8(214, 164, 50)); _r(x, v - 8, 5, 1, GOUD)
			for cx in [x, x + 2, x + 4]:
				_r(cx, v - 11, 1, 3, Color8(240, 232, 210)); _r(cx, v - 12, 1, 1, Color8(255, 200, 80))
			_r(x - 2, v - 15, 9, 6, Color(1.0, 0.8, 0.45, 0.12))
		"tafel":   # tafel met twee kommen en een brood
			_r(x, v - 7, 15, 2, HOUT); _r(x, v - 7, 15, 1, Color8(160, 112, 66)); _r(x + 1, v - 5, 1, 5, HOUT_D); _r(x + 13, v - 5, 1, 5, HOUT_D)
			_r(x + 2, v - 9, 4, 2, Color8(214, 214, 220)); _r(x + 3, v - 9, 2, 1, Color8(120, 200, 90))
			_r(x + 9, v - 9, 5, 2, Color8(200, 140, 70)); _r(x + 10, v - 10, 3, 1, Color8(226, 170, 96))
		"potten":   # plank aan de wand met potten en een hangende pan
			var y := y0 + 15
			_r(x, y, 13, 2, HOUT); _r(x, y + 1, 13, 1, HOUT_D)
			_r(x + 1, y - 4, 3, 4, Color8(176, 98, 60)); _r(x + 5, y - 3, 3, 3, Color8(214, 214, 220)); _r(x + 9, y - 5, 3, 5, Color8(96, 140, 90))
			_r(x + 1, y - 5, 3, 1, HOUT_D); _r(x + 9, y - 6, 3, 1, HOUT_D)
			_r(x + 5, y + 3, 1, 3, STAAL_D); _r(x + 3, y + 6, 5, 2, Color8(60, 58, 66))
		"zak":   # zak meel
			_r(x, v - 6, 6, 6, Color8(226, 210, 170)); _r(x + 1, v - 7, 4, 1, Color8(226, 210, 170)); _r(x + 2, v - 8, 2, 1, Color8(176, 156, 120))
			_r(x, v - 6, 1, 6, Color8(190, 172, 132)); _r(x + 2, v - 4, 2, 1, Color8(176, 156, 120))
		"stoel":   # leesstoel met hoge rug en rode zitting
			_r(x, v - 12, 2, 12, HOUT_D); _r(x, v - 13, 2, 1, HOUT)
			_r(x + 2, v - 6, 7, 2, Color8(178, 58, 62)); _r(x + 2, v - 6, 7, 1, Color8(220, 96, 96))
			_r(x + 2, v - 11, 2, 5, Color8(150, 40, 48)); _r(x + 7, v - 4, 2, 4, HOUT_D); _r(x + 2, v - 4, 1, 4, HOUT_D)
		"stapel":   # stapel boeken op de vloer
			_r(x, v - 2, 7, 2, VLAG[1]); _r(x + 1, v - 4, 6, 2, VLAG[2]); _r(x, v - 6, 6, 2, Color8(196, 60, 66))
			_r(x + 6, v - 2, 1, 2, Color8(236, 228, 206)); _r(x, v - 4, 1, 2, Color8(236, 228, 206)); _r(x + 5, v - 6, 1, 2, Color8(236, 228, 206))
		"perkament":   # oude kaart aan de wand, met opgerolde randen, een pad en een rood kruis (Daan #631: groter, leest op 1x)
			var y := y0 + 10
			_r(x, y, 10, 11, Color8(232, 214, 168)); _r(x - 1, y, 12, 2, Color8(200, 178, 130)); _r(x - 1, y + 10, 12, 2, Color8(200, 178, 130))
			_r(x + 1, y + 3, 3, 1, Color8(110, 150, 190)); _r(x + 1, y + 4, 2, 2, Color8(110, 150, 190))
			_r(x + 3, y + 4, 3, 1, Color8(120, 90, 60)); _r(x + 5, y + 5, 1, 2, Color8(120, 90, 60)); _r(x + 6, y + 7, 2, 1, Color8(120, 90, 60))
			_r(x + 7, y + 6, 1, 1, Color8(210, 50, 50)); _r(x + 8, y + 7, 1, 1, Color8(210, 50, 50)); _r(x + 6, y + 8, 1, 1, Color8(210, 50, 50)); _r(x + 8, y + 5, 1, 1, Color8(210, 50, 50))
		"lessenaar":   # leesstandaard met een open boek en een ganzenveer
			_r(x + 1, v - 1, 7, 1, HOUT_D); _r(x + 4, v - 9, 1, 8, HOUT_D)
			_r(x, v - 11, 9, 2, HOUT); _r(x, v - 9, 9, 1, HOUT_D)
			_r(x, v - 13, 4, 2, Color8(244, 238, 222)); _r(x + 5, v - 13, 4, 2, Color8(244, 238, 222)); _r(x + 4, v - 13, 1, 2, Color8(150, 40, 48))
			_r(x + 1, v - 13, 2, 1, Color8(150, 140, 130)); _r(x + 6, v - 13, 2, 1, Color8(150, 140, 130))
			_r(x + 8, v - 17, 1, 4, Color8(250, 250, 250)); _r(x + 7, v - 16, 1, 2, Color8(220, 220, 228))
		"kast2":   # lage brede boekenkast met twee planken, een schedel en een kaars erop
			_r(x, v - 13, 15, 1, HOUT); _r(x, v - 12, 15, 12, HOUT_D); _r(x + 1, v - 11, 13, 10, Color8(70, 46, 30))
			for rij in 2:
				var by: int = v - 11 + rij * 5
				var bx := x + 1
				var i := 0
				while bx < x + 13:
					var kl: Color = DRANK[(i + rij * 3 + 1) % DRANK.size()].darkened(0.1)
					var h := 4 if (i + rij) % 3 else 3
					_r(bx, by + 4 - h, 1, h, kl)
					bx += 2 if i % 4 == 3 else 1
					i += 1
				_r(x + 1, by + 4, 13, 1, HOUT)
			_r(x + 2, v - 16, 3, 3, BOT); _r(x + 2, v - 15, 1, 1, Color8(40, 30, 30)); _r(x + 4, v - 15, 1, 1, Color8(40, 30, 30))
			_r(x + 11, v - 17, 1, 4, Color8(240, 232, 210)); _r(x + 11, v - 18, 1, 1, Color8(255, 210, 90))
			_r(x + 8, v - 21, 7, 7, Color(1.0, 0.8, 0.45, 0.12))
		"globe":   # wereldbol op een houten voet
			_r(x + 1, v - 1, 5, 1, HOUT_D); _r(x + 3, v - 4, 1, 3, HOUT_D)
			_r(x + 1, v - 10, 5, 6, Color8(80, 140, 200)); _r(x, v - 9, 7, 4, Color8(80, 140, 200))
			_r(x + 2, v - 9, 2, 2, Color8(110, 176, 84)); _r(x + 4, v - 7, 2, 2, Color8(110, 176, 84)); _r(x + 1, v - 6, 1, 1, Color8(110, 176, 84))
			_r(x + 6, v - 11, 1, 8, Color8(196, 150, 60)); _r(x + 3, v - 11, 3, 1, Color8(196, 150, 60))
		"speren":   # rek met drie speren
			_r(x, v - 2, 9, 2, HOUT_D); _r(x, v - 10, 9, 1, HOUT_D)
			for sx in [x + 1, x + 4, x + 7]:
				_r(sx, v - 17, 1, 15, HOUT); _r(sx, v - 19, 1, 2, STAAL_L)
		"schild":   # rond schild aan de wand
			var y := y0 + 12
			_r(x + 1, y, 7, 9, VLAG[1]); _r(x, y + 1, 9, 7, VLAG[1]); _r(x + 4, y, 1, 9, GOUD); _r(x, y + 4, 9, 1, GOUD)
			_r(x + 3, y + 3, 3, 3, STAAL_L)
		"helm":   # losse helm op de vloer
			_r(x, v - 4, 6, 4, STAAL); _r(x, v - 4, 1, 4, STAAL_L); _r(x + 1, v - 5, 4, 1, STAAL); _r(x + 1, v - 2, 4, 1, Color8(36, 32, 40))
		"webje", "webje2":   # klein web in een hoek
			var kl := Color(0.95, 0.93, 0.9, 0.55)
			var y := v - 7 if naam == "webje" else y0 + 14
			for i in 7:
				_r(x + i, y + i, 1, 1, kl); _r(x + 6 - i, y + i, 1, 1, kl)
			_r(x + 3, y, 1, 7, kl); _r(x, y + 3, 7, 1, kl)
			if naam == "webje":
				_r(x + 3, y + 3, 1, 1, Color8(28, 22, 28))
		"cocons":   # drie ingesponnen prooien aan draden van het plafond, groot en licht (Daan #631: los van het web)
			var dr := Color(0.95, 0.93, 0.9, 0.7)
			var wit := Color8(246, 244, 236)
			var sch := Color8(204, 198, 186)
			for c in [[0, 6, 8], [4, 11, 7], [8, 4, 6]]:
				var cx: int = x + c[0]
				var cy: int = y0 + c[1]
				_r(cx + 1, y0, 1, cy - y0, dr)
				_r(cx, cy, 3, c[2], wit); _r(cx + 1, cy + c[2], 1, 1, wit)
				_r(cx, cy + 2, 3, 1, sch); _r(cx, cy + c[2] - 2, 3, 1, sch); _r(cx + 2, cy, 1, c[2], sch)
		"vloerweb":   # groot web in de vloerhoek, met een tweede spin erin
			var kl := Color(0.95, 0.93, 0.9, 0.62)
			var c := Vector2(x + 7, v - 1)
			for hoek in [190.0, 215.0, 240.0, 270.0, 300.0, 325.0, 350.0]:
				for rr in range(1, 9):
					var q: Vector2 = c + Vector2(cos(deg_to_rad(hoek)), sin(deg_to_rad(hoek))) * rr
					_r(int(q.x), int(q.y), 1, 1, kl)
			for rr in [3, 5, 8]:
				for g in range(190, 351, 12):
					var q: Vector2 = c + Vector2(cos(deg_to_rad(g)), sin(deg_to_rad(g))) * rr
					_r(int(q.x), int(q.y), 1, 1, kl)
			var zw := Color8(28, 22, 28)
			_r(x + 9, v - 7, 3, 2, zw); _r(x + 8, v - 8, 1, 1, zw); _r(x + 12, v - 8, 1, 1, zw); _r(x + 8, v - 5, 1, 1, zw); _r(x + 12, v - 5, 1, 1, zw)
			_r(x + 10, v - 7, 1, 1, Color8(230, 70, 80))
		"kistweb":   # een kistje helemaal ingesponnen, er steekt nog een munt uit
			_r(x + 1, v - 8, 9, 8, Color8(136, 92, 54)); _r(x + 1, v - 8, 9, 1, Color8(172, 122, 72)); _r(x + 1, v - 5, 9, 1, HOUT_D)
			var wd := Color(0.97, 0.96, 0.92, 0.8)
			for i in 8:
				_r(x + 1 + i, v - 8 + i, 1, 1, wd); _r(x + 9 - i, v - 8 + i, 1, 1, wd)
			_r(x, v - 6, 11, 1, wd); _r(x, v - 3, 11, 1, wd); _r(x + 5, v - 9, 1, 9, wd)
			_r(x + 8, v - 10, 2, 2, GOUD)
		"botdraad":   # schedel en botjes vastgeplakt in draad
			_r(x + 1, v - 5, 5, 4, BOT); _r(x + 2, v - 4, 1, 1, Color8(40, 30, 30)); _r(x + 4, v - 4, 1, 1, Color8(40, 30, 30)); _r(x + 2, v - 1, 3, 1, BOT_D)
			_r(x + 5, v - 1, 4, 1, BOT); _r(x + 7, v - 3, 1, 2, BOT)
			var wd2 := Color(0.97, 0.96, 0.92, 0.75)
			_r(x, v - 3, 9, 1, wd2); _r(x + 3, v - 7, 1, 7, wd2); _r(x + 8, v - 6, 1, 6, wd2)
		"eieren":   # een hoopje witte spinneneitjes
			var e := Color8(244, 240, 226)
			_r(x, v - 2, 3, 2, e); _r(x + 4, v - 2, 3, 2, e); _r(x + 2, v - 4, 3, 2, e)
			_r(x + 1, v - 2, 1, 1, Color8(204, 198, 186)); _r(x + 5, v - 2, 1, 1, Color8(204, 198, 186)); _r(x + 3, v - 4, 1, 1, Color8(204, 198, 186))
		"cocon":   # ingesponnen vlieg aan een draad
			_r(x + 1, y0 + 1, 1, 8, Color(0.95, 0.93, 0.9, 0.6)); _r(x, y0 + 9, 3, 5, Color8(236, 232, 222)); _r(x + 1, y0 + 14, 1, 1, Color8(236, 232, 222))
			_r(x, y0 + 11, 3, 1, Color8(196, 190, 176))
		"kapot_schild":   # kapot schild tegen de wand
			_r(x + 1, v - 8, 6, 8, Color8(178, 58, 62)); _r(x, v - 7, 1, 6, Color8(150, 40, 48)); _r(x + 3, v - 8, 1, 8, GOUD)
			_r(x + 5, v - 8, 2, 3, Color8(84, 56, 34)); _r(x + 4, v - 5, 1, 1, Color8(84, 56, 34)); _r(x + 7, v - 2, 1, 2, Color8(178, 58, 62))
		"botjes":   # losse botten op de vloer
			_r(x, v - 1, 5, 1, BOT); _r(x, v - 2, 1, 1, BOT); _r(x + 4, v - 2, 1, 1, BOT)
			_r(x + 3, v - 3, 4, 1, BOT_D); _r(x + 5, v - 4, 2, 1, BOT)
		"krassen":   # turfstreepjes in de muur: hoeveel dagen hij het volhield
			var y := y0 + 15
			for i in 4:
				_r(x + i * 2, y, 1, 6, Color8(70, 50, 40))
			_r(x, y + 3, 8, 1, Color8(70, 50, 40))
		"spiegel":   # staande spiegel om je hoed te passen
			_r(x, v - 16, 8, 1, Color8(196, 150, 60)); _r(x, v - 16, 1, 14, Color8(196, 150, 60)); _r(x + 7, v - 16, 1, 14, Color8(196, 150, 60))
			_r(x, v - 3, 8, 1, Color8(196, 150, 60)); _r(x + 1, v - 15, 6, 12, Color8(170, 206, 226))
			_r(x + 2, v - 14, 1, 4, Color(1, 1, 1, 0.8)); _r(x + 3, v - 13, 1, 2, Color(1, 1, 1, 0.6))
			_r(x + 1, v - 2, 1, 2, HOUT_D); _r(x + 6, v - 2, 1, 2, HOUT_D)
		"dozen":   # twee hoedendozen op elkaar
			_r(x, v - 5, 9, 5, Color8(200, 120, 170)); _r(x, v - 5, 9, 1, Color8(230, 160, 200)); _r(x + 4, v - 5, 1, 5, GOUD)
			_r(x + 1, v - 9, 7, 4, Color8(96, 160, 200)); _r(x + 1, v - 9, 7, 1, Color8(150, 200, 230)); _r(x + 4, v - 9, 1, 4, Color8(240, 232, 210))
		"haak":   # haakjes aan de wand met een sjaal en een hoedje
			var y := y0 + 13
			_r(x, y, 7, 1, HOUT_D); _r(x + 1, y + 1, 1, 1, STAAL_D); _r(x + 5, y + 1, 1, 1, STAAL_D)
			_r(x + 1, y + 2, 2, 8, Color8(110, 176, 84)); _r(x + 1, y + 9, 1, 2, Color8(110, 176, 84))
			_r(x + 4, y + 4, 3, 1, VLAG[0]); _r(x + 5, y + 2, 1, 2, VLAG[0])

# een groot web in de bovenhoek van de kamer met een dikke spin aan een draadje
static func _spin(k, x: int, y0: int) -> void:
	var kl := Color(0.95, 0.93, 0.9, 0.55)
	var c := Vector2(x + 11, y0)
	for hoek in [15.0, 45.0, 75.0, 105.0, 135.0, 165.0]:
		for rr in range(1, 12):
			var q: Vector2 = c + Vector2(cos(deg_to_rad(hoek)), sin(deg_to_rad(hoek))) * rr
			doek.draw_rect(Rect2(int(q.x), int(q.y), 1, 1), kl)
	for rr in [4, 7, 10]:
		for g in range(10, 171, 9):
			var q: Vector2 = c + Vector2(cos(deg_to_rad(g)), sin(deg_to_rad(g))) * rr
			doek.draw_rect(Rect2(int(q.x), int(q.y), 1, 1), kl)
	var sx := x + 11
	_r(sx, y0 + 1, 1, 13, Color(0.95, 0.93, 0.9, 0.7))
	var zw := Color8(28, 22, 28)
	_r(sx - 2, y0 + 14, 5, 4, zw); _r(sx - 1, y0 + 13, 3, 1, zw)
	for dy in [14, 16]:
		_r(sx - 4, y0 + dy, 2, 1, zw); _r(sx + 3, y0 + dy, 2, 1, zw)
	_r(sx - 5, y0 + 17, 1, 2, zw); _r(sx + 5, y0 + 17, 1, 2, zw); _r(sx - 4, y0 + 13, 1, 1, zw); _r(sx + 4, y0 + 13, 1, 1, zw)
	_r(sx, y0 + 15, 1, 2, Color8(230, 70, 80))
	_r(sx - 1, y0 + 17, 1, 1, Color(1, 1, 1)); _r(sx + 1, y0 + 17, 1, 1, Color(1, 1, 1))
