# Hol 2.0 proef (Olaf, #596): muis en toetsen, uit hol2.gd gehaald zodat dat bestand onder de 400 regels blijft.
# Wiel en pijltje schuiven via schuif.gd (nooit een vloer half op de onderrand, Daan #590 kan 1); links klikt op de
# stuurknop, een pijltje, de tuinwijzer of het hol; rechts stopt de proef; WASD alleen in de besturen-stand.
# Statische functie met hol2.gd als `s`.
extends RefCounted

const BORD := preload("res://hol2/bord.gd")
const MUIS := preload("res://hol2/muis.gd")
const TUINW := preload("res://hol2/tuinwijzer.gd")
const SCHUIF := preload("res://hol2/schuif.gd")

static func invoer(s, event: InputEvent) -> void:
	if event is InputEventMouseButton and event.pressed:
		var p: Vector2 = event.position + Vector2(0, roundf(s.scroll))
		match event.button_index:
			MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN:
				s.muis_t = s.t
				SCHUIF.schuif_stap(s, -12.0 if event.button_index == MOUSE_BUTTON_WHEEL_UP else 12.0)
				s.log_regel("HOL2 schuif naar %d" % int(s.scroll_doel))
			MOUSE_BUTTON_LEFT:
				s.muis_t = s.t
				if BORD.knop_rect(s).grow(1).has_point(event.position):
					s._zet_besturen(not s.besturen, "stuurknop")
				elif MUIS.klik_pijl(s, event.position):
					pass
				elif TUINW.klik(s, event.position):   # Daan #552: schermcoordinaten, vóór de klik in het hol
					pass
				else:
					s._klik(p)
			MOUSE_BUTTON_RIGHT:
				# proef: geen menu of systeemvak, rechtsklik stopt (staat in LEES-MIJ-EERST.txt)
				s.log_regel("HOL2 stop met rechtsklik")
				s.get_tree().quit()
	elif event is InputEventMouseMotion:
		s.muis_t = s.t
		MUIS.beweging(s)
	elif event is InputEventKey and s.besturen:
		# plek op het toetsenbord (WASD ook op azerty); zonder scancode (sommige hulpprogramma's) de letter zelf
		var k: int = event.physical_keycode if event.physical_keycode != KEY_NONE else event.keycode
		if event.pressed:
			s.toets_t = 0.0
		match k:
			KEY_A, KEY_LEFT: s.links = event.pressed
			KEY_D, KEY_RIGHT: s.rechts = event.pressed
			KEY_W, KEY_UP:
				if event.pressed and not event.echo:
					s.gloop.klim_toets(true)
			KEY_S, KEY_DOWN:
				if event.pressed and not event.echo:
					s.gloop.klim_toets(false)
			KEY_ESCAPE:
				if event.pressed:
					s._zet_besturen(false, "Esc")
