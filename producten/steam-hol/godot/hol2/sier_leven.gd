# Hol 2.0 proef (Sanne, #497, Iris #594 punt 2): wat op ware maat beweegt naast helden en Gloop.
# Fakkellicht dat flakkert (elke fakkel een eigen ritme) en vleermuizen die door een kamer fladderen en aan het plafond
# gaan hangen. Alles volgt uit de speltijd s.t en de kaart, geen rng: kaart, kopers en balans blijven precies gelijk.
# Wordt elk beeld getekend in de levende laag (bord.gd), een paar kleine rechthoeken per fakkel en per vleermuis.
extends RefCounted

const VLEER := Color8(30, 22, 36)     # bijna zwart: valt op tegen de lichte zandsteen (Daan #602 kan 2)
const VLEER_L := Color8(62, 46, 76)
const OOG := Color8(255, 222, 96)     # twee gele oogjes, ook op ware maat te zien
const RONDE := 22.0   # s: zo lang vliegt en hangt één vleermuis samen
const SIER := preload("res://hol2/sier.gd")
const STOF := Color(1.0, 0.95, 0.78, 0.8)
const VUUR := Color8(255, 226, 110)
const DRUP := Color8(150, 210, 250)
const WIT := Color8(255, 255, 240)

static var stukken := []      # Mila #688: [kamer, plek_stuk] van elke open kamer, één keer per stand berekend
static var stukken_sleutel := ""

static func teken(s, laag: CanvasItem, boven: float, onder: float) -> void:
	var k = s.kaart
	var t: float = s.t
	# 1. flakkerend licht: een kleine warme vlek die per fakkel anders op en neer ademt
	for i in k.fakkels.size():
		var p: Vector2 = k.fakkels[i]
		if p.y < boven or p.y > onder or p.y > k.voet_y(k.open_tot):
			continue
		var a: float = flakker(t, i)
		var c := p + Vector2(2, 3)
		for dy in range(-9, 10, 2):
			var w := int(sqrt(float(81 - dy * dy)))
			laag.draw_rect(Rect2(c.x - w, c.y + dy, w * 2, 2), Color(1.0, 0.72, 0.36, a))
		# Mila #688: de vlam zelf leeft (een tong van 1 tot 3 px die op en neer gaat) en er zweeft stof omhoog
		var tong: int = 1 + int(2.5 * (0.5 + 0.5 * sin(t * 9.0 + i * 2.1)))
		laag.draw_rect(Rect2(p.x + 2, p.y - tong, 1, tong), VUUR)
		for m in 2:
			var f: float = fmod(t * 2.2 + i * 3.7 + m * 4.5, 9.0)
			var q := c + Vector2(roundf(sin(t * 0.8 + i + m * 2.0) * (4 + m * 3)), roundf(6.0 - f * 2.0))
			laag.draw_rect(Rect2(q, Vector2.ONE), Color(STOF, 0.85 - f * 0.08))
	# Mila #688: in elke kamer beweegt iets dat bij het thema hoort
	_vul_stukken(k)
	for e in stukken:
		var kam: Dictionary = e[0]
		var pl: Dictionary = e[1]
		var vl: int = k.voet_y(kam.niveau)
		if vl < boven or vl - k.VERD > onder:
			continue
		_thema_leven(laag, pl, kam, vl - k.VERD + 3, vl, t)
	# 2. vleermuizen: één per drie open kamers
	for ki in k.kamers.size():
		var kam: Dictionary = k.kamers[ki]
		if ki % 3 != 1 or kam.niveau > k.open_tot:
			continue
		var y0: float = k.voet_y(kam.niveau) - k.VERD + 3
		if y0 < boven - 20 or y0 > onder:
			continue
		var b: Dictionary = vleermuis(t, ki, kam, y0)
		_teken_vleer(laag, b.pos, b.vleugel, b.hangt)

# 0,022 tot 0,138: twee golven door elkaar, per fakkel verschoven, zodat het niet als knipperen leest
static func flakker(t: float, i: int) -> float:
	return 0.08 + 0.04 * sin(t * 5.3 + i * 1.7) + 0.018 * sin(t * 13.1 + i * 0.9)   # Mila #688: iets wijder (was 0,035 en 0,015), onder 0,14 (toets)

# Vliegt 14 s heen en weer langs het plafond van zijn kamer (golvend), hangt dan 8 s ondersteboven in een hoek.
static func vleermuis(t: float, ki: int, kam: Dictionary, y0: float) -> Dictionary:
	var f: float = fmod(t + ki * 7.3, RONDE)
	var x0: float = kam.x0 + 12
	var x1: float = kam.x1 - 14
	if f > 14.0:
		return {"pos": Vector2(x0 + 6, y0 + 1).round(), "vleugel": 0, "hangt": true}
	var u: float = f / 14.0
	var x: float = lerpf(x0, x1, 0.5 - 0.5 * cos(u * TAU * 1.5))
	var y: float = y0 + 9 + 3.0 * sin(f * 2.6) + 2.0 * sin(f * 0.9)
	return {"pos": Vector2(x, y).round(), "vleugel": int(t * 8.0 + ki) % 2 + 1, "hangt": false}

static func _teken_vleer(laag: CanvasItem, p: Vector2, vleugel: int, hangt: bool) -> void:
	if hangt:   # opgevouwen druppel aan het plafond
		laag.draw_rect(Rect2(p.x, p.y, 1, 1), VLEER)
		laag.draw_rect(Rect2(p.x - 1, p.y + 1, 3, 3), VLEER)
		laag.draw_rect(Rect2(p.x, p.y + 4, 1, 1), VLEER)
		laag.draw_rect(Rect2(p.x - 1, p.y + 3, 1, 1), OOG)
		laag.draw_rect(Rect2(p.x + 1, p.y + 3, 1, 1), OOG)
		return
	laag.draw_rect(Rect2(p.x - 1, p.y - 1, 3, 3), VLEER)
	laag.draw_rect(Rect2(p.x - 1, p.y - 2, 1, 1), VLEER)
	laag.draw_rect(Rect2(p.x + 1, p.y - 2, 1, 1), VLEER)
	laag.draw_rect(Rect2(p.x - 1, p.y, 1, 1), OOG)
	laag.draw_rect(Rect2(p.x + 1, p.y, 1, 1), OOG)
	if vleugel == 1:   # vleugels omhoog
		laag.draw_rect(Rect2(p.x - 4, p.y - 3, 3, 1), VLEER_L)
		laag.draw_rect(Rect2(p.x - 2, p.y - 2, 1, 1), VLEER_L)
		laag.draw_rect(Rect2(p.x + 2, p.y - 3, 3, 1), VLEER_L)
		laag.draw_rect(Rect2(p.x + 2, p.y - 2, 1, 1), VLEER_L)
	else:   # vleugels omlaag
		laag.draw_rect(Rect2(p.x - 4, p.y, 3, 1), VLEER_L)
		laag.draw_rect(Rect2(p.x - 5, p.y + 1, 2, 1), VLEER_L)
		laag.draw_rect(Rect2(p.x + 2, p.y, 3, 1), VLEER_L)
		laag.draw_rect(Rect2(p.x + 4, p.y + 1, 2, 1), VLEER_L)

static func _vul_stukken(k) -> void:
	var sl := "%d %d %d" % [k.kamers.size(), k.open_tot, k.breed]
	if sl == stukken_sleutel:
		return
	stukken_sleutel = sl
	stukken = []
	for ki in k.kamers.size():
		var kam: Dictionary = k.kamers[ki]
		if kam.niveau > k.open_tot:
			continue
		var pl: Dictionary = SIER.plek_stuk(k, ki)
		if pl.vrij:
			stukken.append([kam, pl])

# Per thema één klein ding dat altijd beweegt, op de plek van het eigen stuk (sier.gd _stuk). Alles volgt uit t.
static func _thema_leven(laag: CanvasItem, pl: Dictionary, kam: Dictionary, y0: int, v: int, t: float) -> void:
	var x: int = pl.x
	var ofs: float = float(x % 97) * 0.13   # elke kamer een eigen ritme
	match pl.stuk:
		"bed":   # zzz stijgt op uit het kussen
			for n in 2:
				var f: float = fmod(t + ofs + n * 2.0, 4.0)
				if f < 3.2:
					var q := Vector2(x + 7 + roundf(f * 2.0 + sin(f * 3.0)), v - 15 - roundf(f * 3.5))
					var kl := Color(0.24, 0.30, 0.72, 1.0 - f * 0.22)   # donkerblauw: leest op de lichte wand
					laag.draw_rect(Rect2(q, Vector2(3, 1)), kl)
					laag.draw_rect(Rect2(q + Vector2(1, 1), Vector2.ONE), kl)
					laag.draw_rect(Rect2(q + Vector2(0, 2), Vector2(3, 1)), kl)
		"kookpot":   # bubbels in de soep en damp die opstijgt
			var b: int = int(t * 3.0 + ofs) % 4
			laag.draw_rect(Rect2(x + 6 + b * 2, v - 14 - (int(t * 6.0) % 2), 1, 1), Color8(200, 250, 150))
			for n in 3:
				var f: float = fmod(t * 0.9 + ofs + n * 1.1, 3.3)
				var q := Vector2(x + 8 + roundf(sin(f * 2.4 + n) * 2.0), v - 16 - roundf(f * 4.0))
				laag.draw_rect(Rect2(q, Vector2(2, 1)), Color(1, 1, 1, 0.75 - f * 0.2))
		"schat":   # een ster die over het goud springt
			var plekken := [Vector2(x + 10, v - 13), Vector2(x + 16, v - 12), Vector2(x + 2, v - 4), Vector2(x + 13, v - 8)]
			var f: float = fmod(t * 1.4 + ofs, 1.0)
			if f < 0.55:
				var q: Vector2 = plekken[int(t * 1.4 + ofs) % plekken.size()]
				laag.draw_rect(Rect2(q, Vector2.ONE), WIT)
				if f > 0.12 and f < 0.42:
					laag.draw_rect(Rect2(q.x - 1, q.y, 3, 1), Color8(255, 246, 170))
					laag.draw_rect(Rect2(q.x, q.y - 1, 1, 3), Color8(255, 246, 170))
					laag.draw_rect(Rect2(q, Vector2.ONE), WIT)
		"spin", "botten":   # kerker: een druppel valt van het plafond en spat op de vloer
			var dx: int = x + pl.w + 5
			if dx > kam.x1 - 4:
				dx = x - 5
			var f: float = fmod(t + ofs, 3.0)
			if f < 1.6:   # druppel groeit aan het plafond
				laag.draw_rect(Rect2(dx, y0, 1, 1 + int(f)), DRUP)
			elif f < 2.2:   # valt
				var u: float = (f - 1.6) / 0.6
				laag.draw_rect(Rect2(dx, y0 + roundf(u * u * float(v - y0 - 3)), 1, 2), DRUP)
			elif f < 2.5:   # spat
				laag.draw_rect(Rect2(dx - 2, v - 2, 1, 1), DRUP)
				laag.draw_rect(Rect2(dx + 2, v - 2, 1, 1), DRUP)
				laag.draw_rect(Rect2(dx - 1, v - 1, 3, 1), DRUP)
		"harnas":   # de pluim wappert en er glijdt een glans over het borststuk
			var w: int = int(t * 2.5 + ofs) % 2
			laag.draw_rect(Rect2(x + 11 + w, v - 26 + w, 2, 1), Color8(240, 110, 110))
			var g: float = fmod(t * 0.6 + ofs, 2.0)
			if g < 1.0:
				laag.draw_rect(Rect2(x + 5 + int(g * 6.0), v - 16 + int(g * 5.0), 1, 1), WIT)
		"boeken":   # de kaars op de kast flakkert en een boek op de plank wiebelt
			var tong: int = 1 + int(t * 7.0 + ofs) % 2
			laag.draw_rect(Rect2(x + 14, v - 29 - tong, 1, tong), VUUR)
			laag.draw_rect(Rect2(x + 13, v - 30, 3, 2), Color(1.0, 0.85, 0.4, 0.25))
			if fmod(t * 0.5 + ofs, 3.0) < 0.6:
				laag.draw_rect(Rect2(x + 4, v - 25 + 7, 2, 1), Color8(255, 236, 160))
		"hoedenrek":   # een muisje rent heen en weer langs de vloer
			var f: float = fmod(t + ofs * 3.0, 10.0)
			if f < 4.0:
				var heen: bool = f < 2.0
				var u: float = fmod(f, 2.0) / 2.0
				var weg: float = (u if heen else 1.0 - u) * 20.0   # naar het midden van de kamer en terug, niet tot de bouwplekken
				var bx: float = x + 18 + weg if pl.links else x - 5 - weg
				var q := Vector2(roundf(bx), v - 2)
				var grijs := Color8(150, 140, 150)
				laag.draw_rect(Rect2(q, Vector2(3, 2)), grijs)
				var rechts: bool = heen == pl.links   # de neus wijst waar hij heen rent
				laag.draw_rect(Rect2(q + Vector2(3 if rechts else -1, 1), Vector2.ONE), Color8(240, 160, 170))
				laag.draw_rect(Rect2(q + Vector2(-2 if rechts else 3, 1), Vector2(2, 1)), Color8(120, 110, 120))
				laag.draw_rect(Rect2(q + Vector2(2 if rechts else 0, -1), Vector2.ONE), grijs)
