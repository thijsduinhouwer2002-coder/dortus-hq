# Hol 2.0 proef (Sanne, #497, Iris #594 punt 2): wat op ware maat beweegt naast helden en Gloop.
# Fakkellicht dat flakkert (elke fakkel een eigen ritme) en vleermuizen die door een kamer fladderen en aan het plafond
# gaan hangen. Alles volgt uit de speltijd s.t en de kaart, geen rng: kaart, kopers en balans blijven precies gelijk.
# Wordt elk beeld getekend in de levende laag (bord.gd), een paar kleine rechthoeken per fakkel en per vleermuis.
extends RefCounted

const VLEER := Color8(30, 22, 36)     # bijna zwart: valt op tegen de lichte zandsteen (Daan #602 kan 2)
const VLEER_L := Color8(62, 46, 76)
const OOG := Color8(255, 222, 96)     # twee gele oogjes, ook op ware maat te zien
const RONDE := 22.0   # s: zo lang vliegt en hangt één vleermuis samen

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
		for dy in range(-8, 9, 2):
			var w := int(sqrt(float(64 - dy * dy)))
			laag.draw_rect(Rect2(c.x - w, c.y + dy, w * 2, 2), Color(1.0, 0.72, 0.36, a))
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

# 0,03 tot 0,13: twee golven door elkaar, per fakkel verschoven, zodat het niet als knipperen leest
static func flakker(t: float, i: int) -> float:
	return 0.08 + 0.035 * sin(t * 5.3 + i * 1.7) + 0.015 * sin(t * 13.1 + i * 0.9)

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
