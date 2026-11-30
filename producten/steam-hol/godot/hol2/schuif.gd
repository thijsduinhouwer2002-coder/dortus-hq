# Hol 2.0 proef (Olaf, #588): het schuiven van de strook, uit hol2.gd gehaald zodat dat bestand onder de 400 regels blijft.
# Rustplek (tuin, of troon na verdieping 3), de camera in de besturen-stand, en het klikvlak van de muis (de lucht
# boven de tuin laat klikken door). Nieuw in #588 (Iris #565 nieuw b): nooit zo hoog dat de vloer met de luiken van de
# onderste open verdieping half onder de onderrand staat (kaart.gd heel_scroll). Statische functies met hol2.gd als `s`.
extends RefCounted

const KAART := preload("res://hol2/kaart.gd")
const LUS_T := preload("res://hol2/lus_teken.gd")

static func werk(s, delta: float) -> void:
	if s.besturen:
		# de camera volgt Gloop als hij onder de strook loopt
		s.scroll_doel = clampf(s.gloop.y - s.spel_h + 10.0, 0.0, s.max_scroll) if s.gloop.y > s.spel_h - 6 + s.scroll_doel else s.scroll_doel
		if s.gloop.y - 30.0 < s.scroll_doel:
			s.scroll_doel = clampf(s.gloop.y - 30.0, 0.0, s.max_scroll)
	elif s.t - s.muis_t > 10.0 and s.scroll_doel != rust(s) and not LUS_T.houdt_strook(s, rust(s)):
		s.scroll_doel = rust(s)   # 10 s zonder muis: terug naar de rustplek (tuin, of troon na verdieping 3); niet als les of bordje staat (#545)
		s.log_regel("HOL2 schuift terug naar %d" % int(s.scroll_doel))
	s.scroll_doel = maxf(s.scroll_doel, min_scroll(s))   # #588: ook na wiel, pijltje, tuinwijzer of film
	if not s.besturen:
		s.scroll_doel = stap(s.kaart, s.spel_h, s.max_scroll, s.scroll_doel, 0.0)   # #596: ook na de besturen-stand
	var oud := roundf(s.scroll)
	s.scroll = move_toward(s.scroll, s.scroll_doel, maxf(24.0, absf(s.scroll_doel - s.scroll) * 3.0) * delta)
	s.wereld.position.y = -roundf(s.scroll)
	if roundf(s.scroll) != oud and minf(oud, roundf(s.scroll)) < 8.0:
		muisvlak(s)

# Iris #516 (Sanne, #497): na verdieping 3 staat de troon met Gloop en zijn plusje onder de rand van 120 spelpx.
# Dan is de rustplek zo ver omlaag dat de troonvloer in beeld is (de balk met goud en doel blijft bovenin staan,
# bord.gd balk_y); daarvoor de tuin (0).
static func rust(s) -> float:
	return rust_voor(s.kaart, s.spel_h, s.max_scroll)

static func rust_voor(k, h: float, max_s: float) -> float:
	var v: float = KAART.voet_y(k.troon_niveau) + 2.0
	return k.heel_scroll(clampf(v - h, 0.0, max_s) if v > h else 0.0, h, max_s)

# Iris #565 nieuw b: nooit hoger dan dit, anders staat de vloer met de luiken van de onderste open verdieping half
# onder de onderrand (op hoogte 120 is dat 2 spelpx; boven in de lucht gaan klikken toch door naar het venster erachter)
static func min_scroll(s) -> float:
	return s.kaart.heel_scroll(0.0, s.spel_h, s.max_scroll)

# #596 (Daan #590 kan 1): een wielstap of pijltje (d spelpx, min omhoog) vanaf schuifdoel oud. Nooit een rustplek met de
# vloerbalk van een open verdieping half onder de onderrand: omlaag door tot hij heel te zien is, omhoog tot hij net weg is.
# d = 0 (na de besturen-stand, waar de camera Gloop op elke hele spelpx volgt) telt als omlaag.
static func stap(k, h: float, max_s: float, oud: float, d: float) -> float:
	var v := clampf(oud + d, 0.0, max_s)
	for n in range(1, k.open_tot + 1):
		var f := float(KAART.voet_y(n))
		if f < v + h and f + KAART.BALK > v + h:
			return clampf(f - h, 0.0, max_s) if d < 0.0 else clampf(f + KAART.BALK - h, 0.0, max_s)
	return v

# wielstap of pijltje in het spel (hol2.gd, muis.gd)
static func schuif_stap(s, d: float) -> void:
	s.scroll_doel = maxf(stap(s.kaart, s.spel_h, s.max_scroll, s.scroll_doel, d), min_scroll(s))

# Klikken gaan door de lucht boven de tuin heen naar het venster erachter.
static func muisvlak(s) -> void:
	var top: int = maxi(0, 8 - int(roundf(s.scroll))) * int(s.schaal)
	var w := DisplayServer.window_get_size()
	DisplayServer.window_set_mouse_passthrough(PackedVector2Array([Vector2(0, top), Vector2(w.x, top), Vector2(w.x, w.y), Vector2(0, w.y)]))
