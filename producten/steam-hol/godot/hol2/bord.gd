# Hol 2.0 proef (Olaf, #388): wat elk beeld opnieuw getekend wordt (vallen, fakkels, hoedenstapel, helden, Gloop)
# en het bord rechts: alleen twee getallen, goud en hoeden (zoals Rusty), plus de gouden rand van de besturen-stand.
# Statische functies met hol2.gd als eerste argument (`s`).
extends RefCounted

const CIJFERS := ["111101101101111", "010110010010111", "111001111100111", "111001111001111", "101101111001001",
	"111100111001111", "111100111101111", "111001010010010", "111101111101111", "111101111001111"]
const GOUD := Color8(246, 204, 76)
const DONKER := Color(0.08, 0.06, 0.07)
const MUIS := preload("res://hol2/muis.gd")
const SIER_LEVEN := preload("res://hol2/sier_leven.gd")
# kleine letters van 5 hoog voor de uitleg bij de stuurknop (Daan #407 kan 2)
const LETTERS := {
	"S": ["111", "100", "111", "001", "111"], "T": ["111", "010", "010", "010", "010"],
	"E": ["111", "100", "110", "100", "111"], "R": ["110", "101", "110", "101", "101"],
	"G": ["111", "100", "101", "101", "111"], "L": ["100", "100", "100", "100", "111"],
	"O": ["111", "101", "101", "101", "111"], "P": ["111", "101", "111", "100", "100"],
	"W": ["10001", "10001", "10101", "10101", "01010"], "A": ["010", "101", "111", "101", "101"],
	"D": ["110", "101", "101", "101", "110"], "(": ["01", "10", "10", "10", "01"], ")": ["10", "01", "01", "01", "10"],
	" ": ["0", "0", "0", "0", "0"],
}

static func _tegel(s, laag: CanvasItem, naam: String, pos: Vector2) -> void:
	var v: Array = s.info.tegels[naam]
	laag.draw_texture_rect_region(s.tex_tegels, Rect2(pos, Vector2(v[2], v[3])), Rect2(v[0], v[1], v[2], v[3]))

static func _rect(naam: String, s) -> Rect2:
	var v: Array = s.info.tegels[naam]
	return Rect2(v[0], v[1], v[2], v[3])

static func teken_leven(s) -> void:
	var laag: CanvasItem = s.leven
	var k = s.kaart
	var boven: float = s.scroll - 50.0
	var onder: float = s.scroll + s.spel_h + 20.0
	SIER_LEVEN.teken(s, laag, boven, onder)   # flakkerend fakkellicht en vleermuizen (Sanne #497, Iris #594)
	for v in k.vallen:
		var y: float = k.voet_y(v.niveau)
		if y < boven or y > onder:
			continue
		# een brede val (#462, twee plekken samengesmolten) is twee tegels met één doorlopend luik en een gouden rand
		var w: int = v.get("w", 12)
		for dx in ([0, w - 12, (w - 12) / 2] if w > 12 else [0]):
			if v.soort == "luik":
				_tegel(s, laag, "luik_open" if v.open > 0.0 else "luik", Vector2(v.x + dx, y))
			else:
				_tegel(s, laag, "stekels", Vector2(v.x + dx, y - 2))
		if w > 12:
			laag.draw_rect(Rect2(v.x - 1, y - 1, w + 2, 1), Color8(246, 204, 76, 200))
		# niveau 2 en 3 (8b, Daan #481 moet 1): stippen boven de val die je op 1x ziet, zilver bij 2, goud bij 3,
		# en bij 3 een gouden rand van 1 spelpx langs de vloer
		var lv: int = v.get("lv", 1)
		if lv >= 2:
			stippen(laag, v.x + w / 2.0, y - (7 if v.soort == "stekels" else 5), lv)
		if lv >= 3:
			laag.draw_rect(Rect2(v.x - 1, y, 1, 3), GOUD)
			laag.draw_rect(Rect2(v.x + w, y, 1, 3), GOUD)
	# Gloop kan groeien (8b, Daan #481 kan): een gouden plusje boven de troon dat knippert zolang je het kunt betalen
	var lus = s.lus
	if lus.gloop_groei < lus.GLOOP_PRIJS.size() and lus.goud >= lus.prijs("gloop", {}) and int(s.t * 2.0) % 2 == 0:
		var tv: float = k.voet_y(k.troon_niveau)
		var c := Vector2(k.troon_x + 6, tv - 25)
		laag.draw_rect(Rect2(c + Vector2(-3, -1), Vector2(7, 3)), Color8(20, 16, 20))
		laag.draw_rect(Rect2(c + Vector2(-1, -3), Vector2(3, 7)), Color8(20, 16, 20))
		laag.draw_rect(Rect2(c + Vector2(-2, 0), Vector2(5, 1)), GOUD)
		laag.draw_rect(Rect2(c + Vector2(0, -2), Vector2(1, 5)), GOUD)
	var f := int(s.t * 3.0) % 2
	for p in k.fakkels:
		if p.y < boven or p.y > onder or p.y > k.voet_y(k.open_tot):
			continue   # geen zwevende fakkels in een dichte verdieping (Sanne #497)
		_tegel(s, laag, "fakkel%d" % f, p)
	# hoedenstapel naast de troon: elke held die viel, is een hoed erbij
	var hi: Dictionary = s.info.hoeden
	var hx: float = k.troon_x - 12
	var hy: float = k.voet_y(k.troon_niveau)
	for i in s.hoeden.size():
		var rij: int = i % 14
		var kol: int = i / 14
		laag.draw_texture_rect_region(s.tex_fig.hoeden, Rect2(hx - kol * 7 - hi.w / 2.0, hy - hi.h - rij * 3, hi.w, hi.h),
			Rect2(s.hoeden[i] * hi.w, 0, hi.w, hi.h))
	for h in s.helden:
		if h.y < boven or h.y > onder + 20:
			continue
		h.teken(laag, s.tex_fig[h.soort], s.info[h.soort])
	s.gloop.teken(laag, s.tex_fig.gloop, s.info.gloop, s.tex_tegels, _rect("munt", s))
	for p in s.poef:
		var r := int(p.t * 14.0)
		for d in [Vector2(-1, -1), Vector2(1, -1), Vector2(-1, 1), Vector2(1, 1), Vector2(0, -1.4)]:
			laag.draw_rect(Rect2((p.pos + d * (2 + r)).round(), Vector2(1, 1)), Color8(210, 210, 200))

# Niveau-stippen (8b): lv 2 twee zilverblauwe sterretjes (#499), lv 3 drie gouden, 2 x 2 spelpx met een schaduw, midden op cx.
static func stippen(laag: CanvasItem, cx: float, y: float, lv: int) -> void:
	var n: int = 2 if lv == 2 else 3
	if lv == 2:
		# #499 (Daan #490 kan 1): twee vierkantjes lazen als oogjes; nu twee sterretjes (kruisje 3 x 3, lichte kern),
		# zilverblauw en 1 spelpx verder uit elkaar dan eerst (gat 3 in plaats van 2)
		var x2: float = floorf(cx - 4.0)
		for i in 2:
			var sx: float = x2 + i * 6
			laag.draw_rect(Rect2(sx + 1, y + 2, 1, 1), Color8(20, 16, 20))
			laag.draw_rect(Rect2(sx, y, 3, 1), Color8(170, 196, 236))
			laag.draw_rect(Rect2(sx + 1, y - 1, 1, 3), Color8(170, 196, 236))
			laag.draw_rect(Rect2(sx + 1, y, 1, 1), Color8(236, 244, 255))
		return
	var kleur: Color = GOUD
	var x0: float = floorf(cx - (n * 4 - 1) / 2.0)
	for i in n:   # elk stipje met een donker schaduwpixel eronder, zodat het op lichte steen ook leest
		laag.draw_rect(Rect2(x0 + i * 4, y + 2, 2, 1), Color8(20, 16, 20))
		laag.draw_rect(Rect2(x0 + i * 4, y, 2, 2), kleur)

static func _getal(laag: CanvasItem, n: int, pos: Vector2, kleur: Color) -> float:
	var txt := str(n)
	var x := pos.x
	for c in txt:
		var m: String = CIJFERS[int(c)]
		for i in 15:
			if m[i] == "1":
				laag.draw_rect(Rect2(x + i % 3, pos.y + i / 3, 1, 1), kleur)
		x += 4
	return x

static func teken_scherm(s) -> void:
	var laag: CanvasItem = s.scherm_laag
	var w: float = s.breed
	var h: float = s.spel_h
	# bord rechts in de tuin: één houten plank op twee paaltjes in het gras onder doel, stuurknop, goud en hoeden
	# (#716, Daan #712 kan 3: de twee zwarte blokken hingen los op de lucht van het bureaublad)
	var y := balk_y(s)
	if true:
		var x0 := w - 70.0
		var links: float = w - 96.0 - s.LUS_T.breedte(s.lus.doel())
		plank(laag, Rect2(links, y - 2, w - 6.0 - links, 9), KAART_TUIN - roundf(s.scroll))
		laag.draw_texture_rect_region(s.tex_tegels, Rect2(x0, y + 1, 3, 3), _rect("munt", s))
		var x := _getal(laag, s.goud, Vector2(x0 + 5, y), GOUD)
		var hi: Dictionary = s.info.hoeden
		laag.draw_texture_rect_region(s.tex_fig.hoeden, Rect2(x + 6, y, hi.w, hi.h), Rect2(0, 0, hi.w, hi.h))
		_getal(laag, s.hoeden.size(), Vector2(x + 8 + hi.w, y), Color8(230, 226, 214))
		var kr := knop_rect(s)
		_knop(laag, kr, s.besturen)
		if kr.grow(1).has_point(s.muis_scherm):
			_uitleg(laag, "STEER GLOOP (WASD)", Vector2(kr.position.x - 3, kr.position.y + 4))
	var pr: Array = MUIS.pijlen(s)
	for i in 2:
		if MUIS.pijl_aan(s, i):
			_pijl(laag, MUIS.plaat(pr[i], i == 0), i == 0)
	if s.besturen:
		laag.draw_rect(Rect2(0, 0, w, 1), GOUD)
		laag.draw_rect(Rect2(0, h - 1, w, 1), GOUD)
		laag.draw_rect(Rect2(0, 0, 1, h), GOUD)
		laag.draw_rect(Rect2(w - 1, 0, 1, h), GOUD)

const KAART_TUIN := 22.0   # paaltjes tot hier (wereld-y), onderin het gras (kaart.gd TUIN)
const HOUT := Color8(104, 70, 44)
const HOUT_LICHT := Color8(146, 102, 62)
const HOUT_RAND := Color8(42, 28, 22)

# Houten plank met een donkere rand en een lichte bovenkant; de paaltjes gaan tot `grond` (scherm-y) en vallen weg
# als de tuin uit beeld geschoven is (dan blijft alleen de plank, 3 spelpx onder de bovenrand).
static func plank(laag: CanvasItem, r: Rect2, grond: float) -> void:
	var onder: float = r.end.y
	if grond > onder:
		for px in [r.position.x + 5.0, r.end.x - 7.0]:
			laag.draw_rect(Rect2(px, onder, 2, grond - onder), HOUT)
			laag.draw_rect(Rect2(px + 1, onder, 1, grond - onder), HOUT_RAND)
	laag.draw_rect(r, HOUT_RAND)
	laag.draw_rect(r.grow(-1), HOUT)
	laag.draw_rect(Rect2(r.position + Vector2(1, 1), Vector2(r.size.x - 2, 1)), HOUT_LICHT)

# Stuurknop (Sanne #401 punt 5, Daan #407 kan 1 en 2): vierkant van 12 spelpx links van het bord met een duidelijk
# pijlkruis; bij hover staat er "STEER GLOOP (WASD)" naast. Een klik zet de besturen-stand aan of uit
# (een klik op Gloop is voor het kaartje van het echte spel).
static func knop_rect(s) -> Rect2:
	return Rect2(s.breed - 89.0, balk_y(s) - 3.0, 12, 12)

# Iris #516 (Sanne, #497): de balk met goud, hoeden, stuurknop en doel schuift met de tuin mee omhoog tot 3 spelpx
# onder de bovenrand en blijft daar staan, zodat je goud en doel ook ziet als je naar de troon schuift.
static func balk_y(s) -> float:
	return maxf(11.0 - roundf(s.scroll), 3.0)

static func _knop(laag: CanvasItem, r: Rect2, aan: bool) -> void:
	laag.draw_rect(r, GOUD if aan else Color(0.08, 0.06, 0.07, 0.85))
	laag.draw_rect(Rect2(r.position + Vector2(0.5, 0.5), r.size - Vector2.ONE), GOUD, false, 1.0)
	var k := DONKER if aan else GOUD
	var c := r.position + Vector2(5, 5)   # midden: een blok van 2 x 2
	laag.draw_rect(Rect2(c, Vector2(2, 2)), k)
	# vier pijlen van 3 breed met hun punt naar buiten
	laag.draw_rect(Rect2(c + Vector2(0, -3), Vector2(2, 1)), k)
	laag.draw_rect(Rect2(c + Vector2(-1, -2), Vector2(4, 1)), k)
	laag.draw_rect(Rect2(c + Vector2(0, 4), Vector2(2, 1)), k)
	laag.draw_rect(Rect2(c + Vector2(-1, 3), Vector2(4, 1)), k)
	laag.draw_rect(Rect2(c + Vector2(-3, 0), Vector2(1, 2)), k)
	laag.draw_rect(Rect2(c + Vector2(-2, -1), Vector2(1, 4)), k)
	laag.draw_rect(Rect2(c + Vector2(4, 0), Vector2(1, 2)), k)
	laag.draw_rect(Rect2(c + Vector2(3, -1), Vector2(1, 4)), k)

# Uitleg met de kleine letters, rechts uitgelijnd tegen `rechts` (x) en verticaal gecentreerd op y.
static func _uitleg(laag: CanvasItem, txt: String, rechts: Vector2) -> void:
	var w := 0
	for c in txt:
		w += LETTERS[c][0].length() + 1
	var p := Vector2(rechts.x - w - 2, rechts.y - 3)
	laag.draw_rect(Rect2(p - Vector2(2, 2), Vector2(w + 3, 9)), Color(0.08, 0.06, 0.07, 0.9))
	var x := p.x
	for c in txt:
		var g: Array = LETTERS[c]
		for rij in 5:
			for k in g[rij].length():
				if g[rij][k] == "1":
					laag.draw_rect(Rect2(x + k, p.y + rij, 1, 1), Color8(236, 230, 214))
		x += g[0].length() + 1

# Terugvalpijltje (Sanne #401, Daan #414 kan 2): een pijl van 7 breed op een donker plaatje van 9 met een gouden
# rand, zodat hij ook op een drukke muur opvalt. Omhoog of omlaag, voor wie geen muiswiel heeft.
static func _pijl(laag: CanvasItem, r: Rect2, omhoog: bool) -> void:
	laag.draw_rect(r, Color(0.06, 0.045, 0.05, 0.92))
	laag.draw_rect(Rect2(r.position + Vector2(0.5, 0.5), r.size - Vector2.ONE), Color(GOUD, 0.55), false, 1.0)
	for i in 4:
		var y: float = r.position.y + (2 + i if omhoog else 6 - i)
		laag.draw_rect(Rect2(r.position.x + 4 - i, y, 1 + 2 * i, 1), GOUD)
