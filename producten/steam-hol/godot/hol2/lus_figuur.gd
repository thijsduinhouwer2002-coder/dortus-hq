# Hol 2.0 proef (Olaf, #588): figuren van de kernlus, uit lus_teken.gd gehaald zodat dat bestand onder de 400 regels
# blijft: de voetstapjes op lege plekken (Sanne #497), de rijpe hoedpaddenstoel en het valluik in het keuzebordje.
# Statische functies met hol2.gd als `s`; niets veranderd aan wat je ziet.
extends RefCounted

const GOUD := Color8(246, 204, 76)
const LICHT := Color8(236, 230, 214)
const LUS := preload("res://hol2/lus.gd")

static var _kleur_hoed: Array = []   # hoofdkleur per hoed uit hoeden.png, één keer uitgerekend

# Sanne 29 nov (#497, Iris #533 tweede punt): een nieuwe speler zag niet waar de helden lopen (haar eerste 5 vallen
# links, de helden rechts, verdieping 3 pas op 1023 s). Op een lege plek waar helden langskomen staan nu voetstapjes in
# de looprichting (één rijtje per kant); een lege plek waar niemand komt wijkt terug in de wand (vage stippellijn, Iris #623). Koper s (plek op de gok) haalt
# verdieping 3 mediaan op 691,5 s, koper v (alleen plekken met voetstapjes) op 542 s (koper_hol2.gd, 12 zaden).
const VOET := Color(0.93, 0.88, 0.76, 0.9)
static func voetstappen(s, laag: CanvasItem) -> void:
	var lus = s.lus
	var k = s.kaart
	for p in k.plekken:
		if p.niveau > k.open_tot or not p.val.is_empty():
			continue
		var kant: Array = lus.kant_cached(p)
		var voet: float = k.voet_y(p.niveau)
		if not kant[0] and not kant[1]:
			continue   # Iris #623: geen donker vak meer; de kaart tekent zo'n plek vaag (kaart.dood)
		# een rijtje van 3 stapjes (2 x 1 spelpx, links en rechts voet om en om); van rechts een rij hoger
		for si in 2:
			if not kant[si]:
				continue
			var y0: float = voet - 2.0 - (3.0 if si == 1 and kant[0] else 0.0)
			for i in 3:
				var x: float = p.x + 3.0 + i * 4.0
				if si == 1:
					x = p.x + k.PLEK - 5.0 - i * 4.0
				var y: float = y0 - float(i % 2)
				laag.draw_rect(Rect2(x, y, 2, 1), VOET)
				# het teentje aan de kant waar hij heen loopt
				laag.draw_rect(Rect2(x + (2.0 if si == 0 else -1.0), y, 1, 1), Color(VOET, 0.4))

# De hoofdkleur van hoed `soort`: de kleur die het vaakst voorkomt, zonder bijna zwart (rand) en bijna wit (glans).
static func kleur_hoed(s, soort: int) -> Color:
	if _kleur_hoed.is_empty():
		var img: Image = s.tex_fig.hoeden.get_image()
		var w: int = s.info.hoeden.w
		for n in img.get_width() / w:
			var tel := {}
			for y in img.get_height():
				for xx in range(n * w, n * w + w):
					var c := img.get_pixel(xx, y)
					var l := c.get_luminance()
					if c.a > 0.5 and l > 0.18 and l < 0.92:
						var key := c.to_html(false)
						tel[key] = tel.get(key, 0) + 1
			var beste := "b07a48"
			for key in tel:
				if tel[key] > tel.get(beste, 0):
					beste = key
			_kleur_hoed.append(Color.html(beste))
	return _kleur_hoed[clampi(soort, 0, _kleur_hoed.size() - 1)]

# Rijpe hoedpaddenstoel, x is het midden van de steel, voet de bodem van het bed. Steel 4 x 4, hoed van de paddenstoel
# 10 breed en 5 hoog in de kleur van de hoed (rand donkerder, glans lichter), de echte hoed van 6 x 5 erbovenop.
static func paddenstoel(s, laag: CanvasItem, h: Dictionary, x: float, voet: float, i: int) -> void:
	var c := kleur_hoed(s, h.soort)
	var rand := c.darkened(0.55)
	var glans := c.lightened(0.45)
	var steel := Color8(232, 222, 200)
	var x0 := x - 4.0
	# steel
	laag.draw_rect(Rect2(x - 1, voet - 4, 4, 4), steel)
	laag.draw_rect(Rect2(x + 2, voet - 4, 1, 4), Color8(176, 160, 140))
	laag.draw_rect(Rect2(x - 1, voet - 1, 4, 1), Color8(150, 132, 112))
	# hoed van de paddenstoel: rijen van boven naar onder (begin, breedte)
	var top := voet - 9
	var rijen := [[2, 6], [1, 8], [0, 10], [0, 10]]
	for r in rijen.size():
		laag.draw_rect(Rect2(x0 + rijen[r][0], top + r, rijen[r][1], 1), c)
		laag.draw_rect(Rect2(x0 + rijen[r][0], top + r, 1, 1), rand)
		laag.draw_rect(Rect2(x0 + rijen[r][0] + rijen[r][1] - 1, top + r, 1, 1), rand)
	laag.draw_rect(Rect2(x0 + 2, top - 1, 6, 1), rand)
	laag.draw_rect(Rect2(x0 + 1, top + 4, 8, 1), rand)          # onderkant
	laag.draw_rect(Rect2(x0 + 2, top + 1, 2, 1), glans)          # glans links boven
	laag.draw_rect(Rect2(x0 + 6, top + 2, 1, 1), glans)          # stip
	laag.draw_rect(Rect2(x0 + 4, top + 3, 1, 1), glans)
	# de echte hoed bovenop
	var hi: Dictionary = s.info.hoeden
	laag.draw_texture_rect_region(s.tex_fig.hoeden, Rect2(x - hi.anker_x + 0.0, top - 1 - hi.h, hi.w, hi.h),
		Rect2(h.soort * hi.w, 0, hi.w, hi.h))
	# rijp: een licht van 2 px dat aan en uit gaat, en een gouden glimmer die rondgaat
	if int(s.t * 2.0 + i) % 2 == 0:
		laag.draw_rect(Rect2(x0 + 2, top, 2, 1), Color(1, 1, 0.9))
	var g := int(s.t * 4.0 + i) % 4
	var o: Array = [Vector2(-5, -14), Vector2(5, -15), Vector2(6, -9), Vector2(-6, -9)]
	laag.draw_rect(Rect2(Vector2(x, voet) + o[g], Vector2(1, 1)), GOUD)
	if h.t > LUS.GROEI + 120.0:   # al 2 min rijp: een tweede glimmer (Daan #463 kan 2)
		laag.draw_rect(Rect2(Vector2(x, voet) + o[(g + 2) % 4], Vector2(1, 1)), LICHT)

# Valluik in het keuzebordje, 12 x 6 zoals de stekels (Daan #468 moet 2): twee planken met een donkere spleet in het
# midden, een scharnier aan elke kant en twee ringen bij de spleet.
static func luik_icoon(laag: CanvasItem, p: Vector2) -> void:
	var zw := Color8(20, 16, 20)
	var hout := Color8(140, 98, 58)
	var licht := Color8(176, 122, 72)
	var naad := Color8(104, 70, 42)
	var ijzer := Color8(176, 180, 188)
	laag.draw_rect(Rect2(p, Vector2(12, 6)), zw)
	laag.draw_rect(Rect2(p + Vector2(1, 1), Vector2(10, 4)), hout)
	laag.draw_rect(Rect2(p + Vector2(1, 1), Vector2(10, 1)), licht)
	laag.draw_rect(Rect2(p + Vector2(1, 4), Vector2(10, 1)), naad)
	laag.draw_rect(Rect2(p + Vector2(5, 1), Vector2(2, 4)), zw)      # spleet
	laag.draw_rect(Rect2(p + Vector2(1, 2), Vector2(2, 1)), ijzer)   # scharnieren
	laag.draw_rect(Rect2(p + Vector2(9, 2), Vector2(2, 1)), ijzer)
	laag.draw_rect(Rect2(p + Vector2(4, 3), Vector2(1, 1)), ijzer)   # ringen
	laag.draw_rect(Rect2(p + Vector2(7, 3), Vector2(1, 1)), ijzer)
