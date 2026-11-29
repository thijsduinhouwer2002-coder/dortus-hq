# Hol 2.0 proef (Olaf, #545, Iris #533): rijpe hoeden in beeld terwijl de strook bij de troon rust.
# Is de tuin uit beeld (strook 12 spelpx of meer omlaag geschoven) en staat er in een tuinbed een rijpe hoed, dan
# hangt er bovenaan het scherm, recht boven dat bed, een plaatje met een pijl omhoog, de hoed en het aantal rijpe
# hoeden. Een klik erop schuift de strook naar de tuin. Statische functies met hol2.gd als eerste argument (`s`).
extends RefCounted

const LUS_T := preload("res://hol2/lus_teken.gd")
const VANAF := 12.0          # vanaf zo ver geschoven zie je de paddenstoelen niet meer (hoed bovenop op y ±4)
const H := 9.0

# Plaatjes in spelpixels van het scherm: [{r (Rect2), n (rijpe hoeden), soort (hoed van de eerste rijpe)}].
static func plaatjes(s) -> Array:
	var uit: Array = []
	if roundf(s.scroll) < VANAF:
		return uit
	# niet onder het doel en de stuurknop rechtsboven
	var grens: float = s.breed - 93.0 - LUS_T.breedte(s.lus.doel()) - 6.0
	for b in s.kaart.bedplekken:
		var n := 0
		var soort := -1
		for h in b.hoeden:
			if s.lus.rijp(h):
				n += 1
				if soort < 0:
					soort = h.soort
		if n == 0:
			continue
		var w: float = 16.0 + LUS_T.breedte(str(n))   # pijl 7, hoed 6, ruimte 1, cijfers, rand 2
		var x: float = clampf(b.x + s.kaart.BED_B / 2.0 - w / 2.0, 2.0, grens - w)
		uit.append({"r": Rect2(x, 2.0, w, H), "n": n, "soort": soort})
	return uit

static func teken(s, laag: CanvasItem) -> void:
	var aan := int(s.t * 2.0) % 2 == 0   # de rand knippert zacht, zodat je hem ziet zonder dat hij schreeuwt
	var hi: Dictionary = s.info.hoeden
	for p in plaatjes(s):
		var r: Rect2 = p.r
		laag.draw_rect(r, LUS_T.DONKER)
		laag.draw_rect(Rect2(r.position + Vector2(0.5, 0.5), r.size - Vector2.ONE), LUS_T.GOUD if aan else Color(LUS_T.GOUD, 0.55), false, 1.0)
		# pijl omhoog: punt van 1, 3 en 5 breed met een steel van 3 breed en 2 hoog
		var a: Vector2 = r.position + Vector2(2, 2)
		for i in 3:
			laag.draw_rect(Rect2(a.x + 2 - i, a.y + i, 1 + 2 * i, 1), LUS_T.GOUD)
		laag.draw_rect(Rect2(a.x + 1, a.y + 3, 3, 2), LUS_T.GOUD)
		# de hoed zelf (6 x 5 uit hoeden.png)
		laag.draw_texture_rect_region(s.tex_fig.hoeden, Rect2(r.position.x + 7, r.position.y + 2, hi.w, hi.h),
			Rect2(p.soort * hi.w, 0, hi.w, hi.h))
		LUS_T.tekst(laag, str(p.n), Vector2(r.position.x + 7 + hi.w + 1, r.position.y + 2), LUS_T.LICHT)

# Een klik op een plaatje (p in spelpixels van het scherm) schuift naar de tuin. True als de klik op een plaatje was.
static func klik(s, p: Vector2) -> bool:
	for q in plaatjes(s):
		if q.r.grow(1).has_point(p):
			s.scroll_doel = 0.0
			s.log_regel("HOL2 klik op de tuinwijzer (%d rijpe hoeden): schuif naar de tuin" % q.n)
			return true
	return false
