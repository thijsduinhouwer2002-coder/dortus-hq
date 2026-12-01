# Hol 2.0 proef (Olaf, #388): de indeling van het hol en de vaste achtergrond.
# Maten uit producten/steam-hol/ontwerp-hol2/LEESMIJ.md punt 1, alles in spelpixels:
#   tuin 0-22, maaiveld 22-26, verdieping 1 26-70, balk 70-74, verdieping 2 74-118, balk 118-122, verdieping 3 ...
# Een "niveau" is een loopvlak: 0 = tuin (voeten op y 22), 1 = verdieping 1 (voeten op 70), 2 = verdieping 2 (118), ...
# De achtergrond wordt één keer getekend (Godot bewaart de tekenopdrachten), dus hij kost geen CPU per beeld.
extends Node2D

const TUIN := 22
const MAAI := 4
const VERD := 44
const BALK := 4
const LAD_B := 7
const PLEK := 16         # breedte van een bouwplek; een brede val is er twee (#462)
const BED_B := 16
const SIER := preload("res://hol2/sier.gd")

var breed := 1920
var n_verd := 3          # verdiepingen onder de tuin (de derde zie je alleen door te schuiven)
var ladders: Array = []  # [{x, boven (niveau), onder (niveau)}]
var vallen: Array = []   # [{x, niveau, soort ("luik"/"stekels"), open (s), kans, w, breed, plekken}]: alleen wat de speler bouwde (#462)
var plekken: Array = []  # bouwplekken in de kamers (#462): [{x, niveau, kamer, val}], twee naast elkaar per kamer
var bedplekken: Array = []  # plekken voor een tuinbed (#462): [{x, bed (bool), hoeden [{soort, t}]}]
var zeker := false       # na 30 s zonder vangst valt de volgende held die over een val loopt zeker (lus.gd)
var open_tot := 2        # verdiepingen die open zijn; dieper gaat open bij 38 en 80 hoeden (#462, lus.DIEPER)
var kamers: Array = []   # [{x0, x1, niveau}]
var fakkels: Array = []  # [Vector2]
var bloemen: Array = []  # [{x, soort}]
var troon_x := 0
var troon_niveau := 2
var tex: Texture2D
var dood := Callable()   # Iris #623/#655: zegt per lege plek of er nooit een held langskomt (hol2.gd zet hem, lus.kant_cached)
var vak: Dictionary = {}

static func voet_y(niveau: int) -> int:
	if niveau <= 0:
		return TUIN
	return TUIN + MAAI + niveau * VERD + (niveau - 1) * BALK

static func hoogte_wereld(n: int) -> int:
	return voet_y(n) + BALK

# niveau bij een y in de wereld (voor klikken): het loopvlak waar die y boven ligt
func niveau_bij(y: float) -> int:
	if y < TUIN + MAAI:
		return 0
	for n in range(1, open_tot + 1):
		if y < voet_y(n) + BALK:
			return n
	return open_tot

# Iris #565 nieuw b: een luik ligt in de vloerbalk (voet tot voet + 4). Staat bij schuifstand v de balk van een open
# verdieping half onder de onderrand van de strook (h spelpx hoog), dan schuift het net zo ver omlaag dat hij heel te zien is.
func heel_scroll(v: float, h: float, max_s: float) -> float:
	for n in range(1, open_tot + 1):
		var f := voet_y(n)
		if f < v + h and f + BALK > v + h:
			return clampf(f + BALK - h, 0.0, max_s)
	return v

func maak(w: int, n: int, rng: RandomNumberGenerator) -> void:
	breed = w
	n_verd = n
	troon_x = breed - 150
	# ladders: tuin naar 1 op twee plekken, en tussen elke twee verdiepingen twee ladders, verspringend
	ladders.clear()
	var stuk := breed / 6.0
	ladders.append({"x": int(stuk * 0.8), "boven": 0, "onder": 1})
	ladders.append({"x": int(stuk * 3.4), "boven": 0, "onder": 1})
	for v in range(1, n_verd):
		var a := 1.6 if v % 2 == 1 else 0.4
		ladders.append({"x": int(stuk * (a + 0.3)), "boven": v, "onder": v + 1})
		ladders.append({"x": int(stuk * (a + 3.1)), "boven": v, "onder": v + 1})
	# kamers met een stenen wand, tussen de kamers aarde
	kamers.clear()
	fakkels.clear()
	for v in range(1, n_verd + 1):
		var x := 30 + (v * 47) % 90
		while x < breed - 140:
			var lang := 150 + rng.randi_range(0, 160)
			var x1 := mini(x + lang, breed - 20)
			kamers.append({"x0": x, "x1": x1, "niveau": v})
			fakkels.append(Vector2(x + 8, voet_y(v) - 30))
			if x1 - x > 200:
				fakkels.append(Vector2(x1 - 12, voet_y(v) - 30))
			x = x1 + 40 + rng.randi_range(0, 60)
	# bouwplekken (#462): in elke kamer twee plekken naast elkaar (zodat twee gelijke vallen kunnen samensmelten),
	# niet op of naast een ladder en niet bij de troon (op geen enkele verdieping: de troon zakt mee als je dieper gaat)
	vallen.clear()
	plekken.clear()
	for ki in kamers.size():
		var k: Dictionary = kamers[ki]
		var m := int((k.x0 + k.x1) / 2.0) - PLEK
		for x in [m, m + PLEK]:
			if not _bezet(x, k.niveau):
				plekken.append({"x": x, "niveau": k.niveau, "kamer": ki, "val": {}})
	# vlak voor de schat op elke verdieping vanaf 2 nog een paar plekken: daar komt elke held langs (de schat zakt mee)
	for v in range(2, n_verd + 1):
		for x in [troon_x - 100, troon_x - 100 + PLEK]:
			if not _bezet(x, v) and not plekken.any(func(p): return p.niveau == v and absi(p.x - x) < PLEK):
				plekken.append({"x": x, "niveau": v, "kamer": -v, "val": {}})
	bedplekken.clear()
	var bx0 := 40
	while bx0 < breed - 160:
		if not _bezet(bx0, 0):
			bedplekken.append({"x": bx0, "bed": false, "hoeden": []})
		bx0 += 130
	bloemen.clear()
	var bx := 6
	while bx < breed:
		var r := rng.randf()
		bloemen.append({"x": bx, "soort": "struik" if r < 0.25 else ("kool" if r < 0.4 else "bloem%d" % rng.randi_range(0, 2))})
		bx += rng.randi_range(14, 46)
	queue_redraw()

func _bezet(x: int, v: int) -> bool:
	for l in ladders:
		if (l.boven == v or l.onder == v) and x + PLEK > l.x - 8 and x < l.x + LAD_B + 8:
			return true
	return x > troon_x - 60

func ladder_tussen(a: int, b: int, bij_x: float) -> Dictionary:
	var beste := {}
	var afst := INF
	for l in ladders:
		if l.onder > open_tot:
			continue   # een ladder naar een dichte verdieping bestaat nog niet
		if (l.boven == a and l.onder == b) or (l.boven == b and l.onder == a):
			var d := absf(l.x + LAD_B / 2.0 - bij_x)
			if d < afst:
				afst = d
				beste = l
	return beste

func _tegel(naam: String, pos: Vector2) -> void:
	var v: Array = vak[naam]
	draw_texture_rect_region(tex, Rect2(pos, Vector2(v[2], v[3])), Rect2(v[0], v[1], v[2], v[3]))

func _vul(naam: String, r: Rect2) -> void:
	var v: Array = vak[naam]
	var y := r.position.y
	while y < r.end.y:
		var x := r.position.x
		var h := minf(v[3], r.end.y - y)
		while x < r.end.x:
			var w := minf(v[2], r.end.x - x)
			draw_texture_rect_region(tex, Rect2(x, y, w, h), Rect2(v[0], v[1], w, h))
			x += v[2]
		y += v[3]

func _draw() -> void:
	if tex == null:
		return
	var onder := hoogte_wereld(n_verd)
	# aarde onder het maaiveld, met een donkere rand rond de verdiepingen
	_vul("aarde", Rect2(0, TUIN, breed, onder - TUIN))
	for v in range(1, n_verd + 1):
		var y0 := voet_y(v) - VERD
		draw_rect(Rect2(0, y0, breed, VERD), Color(0.16, 0.11, 0.09, 0.12))   # was 0.4: aarde te donker (Mila #688)
	for v in range(open_tot + 1, n_verd + 1):
		# dichte verdieping: dichte aarde, nog geen kamers of ladders (gaat open bij 38 of 80 hoeden, lus.DIEPER)
		draw_rect(Rect2(0, voet_y(v) - VERD, breed, VERD), Color(0.07, 0.05, 0.05, 0.45))
	for k in kamers:
		if k.niveau > open_tot:
			continue
		var y0 := voet_y(k.niveau) - VERD + 3
		_vul("wand", Rect2(k.x0, y0, k.x1 - k.x0, VERD - 3))
		draw_rect(Rect2(k.x0 - 2, y0 - 1, 2, VERD - 2), Color8(92, 66, 44))
		draw_rect(Rect2(k.x1, y0 - 1, 2, VERD - 2), Color8(92, 66, 44))
		draw_rect(Rect2(k.x0 - 2, y0 - 2, k.x1 - k.x0 + 4, 2), Color8(78, 56, 40))
	SIER.teken(self)   # warm licht, mos, vlaggen, flesjes, tonnen, wortels (Sanne #497, Iris #565 mooi)
	# vloeren (balken)
	_vul("vloer", Rect2(0, TUIN, breed, MAAI))
	for v in range(1, n_verd + 1):
		_vul("vloer", Rect2(0, voet_y(v), breed, BALK))
	# tuin: gras op het maaiveld, bloemen en struiken
	_vul("gras", Rect2(0, TUIN - 4, breed, 6))
	for b in bloemen:
		var v: Array = vak[b.soort]
		_tegel(b.soort, Vector2(b.x, TUIN - v[3] + 1))
	# ladders (gat in de vloer erachter donker)
	for l in ladders:
		if l.onder > open_tot:
			continue
		var y0 := voet_y(l.boven) - 6
		var y1 := voet_y(l.onder)
		draw_rect(Rect2(l.x, voet_y(l.boven), LAD_B, BALK if l.boven > 0 else MAAI), Color8(20, 16, 20))
		_vul("ladder", Rect2(l.x, y0, LAD_B, y1 - y0))
	_tegel("troon", Vector2(troon_x, voet_y(troon_niveau) - 16))
	# lege bouwplekken (#462): grijs vak met een stippellijn; lege bedplekken in de tuin net zo, bedden als donkere aarde
	# Een plek waar nooit een held langskomt, was een donker vak (29 nov); op ware maat las dat als een rooster dat in
	# bijna elke kamer terugkwam (Iris #623 en #655). Nu wijkt zo'n plek terug in de wand: geen vlak, alleen een vage
	# stippellijn. Plekken met voetstapjes houden het lichte vak en springen er zo juist meer uit.
	for p in plekken:
		if p.niveau <= open_tot and p.val.is_empty():
			var stil: bool = dood.is_valid() and dood.call(p)
			_stippel(Rect2(p.x + 1, voet_y(p.niveau) - 11, PLEK - 2, 11), stil)
	for b in bedplekken:
		if b.bed:
			draw_rect(Rect2(b.x, TUIN - 3, BED_B, 4), Color8(58, 38, 28))
			draw_rect(Rect2(b.x, TUIN - 4, BED_B, 1), Color8(110, 78, 50))
			draw_rect(Rect2(b.x - 1, TUIN - 3, 1, 4), Color8(110, 78, 50))
			draw_rect(Rect2(b.x + BED_B, TUIN - 3, 1, 4), Color8(110, 78, 50))
		else:
			_lege_akker(b.x)

# Sanne 1 dec (#686, Daan #712 kan 4): een lege bedplek was een gestippeld vakje op het gras en las op ware maat als
# een fout. Nu is het een omgespit stukje grond met twee paaltjes en een wit labeltje: "hier kun je iets planten".
# Lichter dan een bed (dat donkere aarde in een houten rand is), dus leeg en vol blijven uit elkaar te houden.
func _lege_akker(x: int) -> void:
	draw_rect(Rect2(x + 1, TUIN - 2, BED_B - 2, 3), Color8(132, 92, 60))
	var i := 0
	while i < BED_B - 2:
		draw_rect(Rect2(x + 1 + i, TUIN - 3, 2, 1), Color8(156, 112, 74))   # ruggen
		draw_rect(Rect2(x + 3 + i, TUIN - 1, 1, 1), Color8(92, 62, 40))     # voren
		i += 4
	for px in [x + 1, x + BED_B - 2]:
		draw_rect(Rect2(px, TUIN - 7, 1, 6), Color8(150, 104, 62))
		draw_rect(Rect2(px, TUIN - 7, 1, 1), Color8(190, 140, 90))
	draw_rect(Rect2(x + 2, TUIN - 6, BED_B - 4, 1), Color(0.95, 0.92, 0.84, 0.55))   # touwtje tussen de paaltjes
	draw_rect(Rect2(x + BED_B - 5, TUIN - 9, 3, 2), Color8(238, 232, 214))          # labeltje
	draw_rect(Rect2(x + BED_B - 4, TUIN - 7, 1, 1), Color8(150, 104, 62))

func _stippel(r: Rect2, stil: bool = false) -> void:
	if not stil:
		draw_rect(r, Color(0.2, 0.12, 0.08, 0.3))   # donker vak met lichte stippen: leesbaar op de warme wand (#497)
	var k := Color(1.0, 0.93, 0.78, 0.3 if stil else 0.85)
	var x := r.position.x
	while x < r.end.x:
		draw_rect(Rect2(x, r.position.y, 1, 1), k)
		draw_rect(Rect2(x, r.end.y - 1, 1, 1), k)
		x += 2
	var y := r.position.y
	while y < r.end.y:
		draw_rect(Rect2(r.position.x, y, 1, 1), k)
		draw_rect(Rect2(r.end.x - 1, y, 1, 1), k)
		y += 2
