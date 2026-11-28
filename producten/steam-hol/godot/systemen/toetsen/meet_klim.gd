extends SceneTree
# Meting #333 (Olaf, 28 nov): hoeveel hele spelpixels zet een held per beeld bij afdalen en klimmen, op 12 en 24
# beelden per s met een kleine wiebel in de beeldtijd (±3 ms, zoals een echt venster). Gelijk = elk beeld evenveel.
# Draaien: godot --headless --path <godot-map> -s systemen/toetsen/meet_klim.gd
func _meet(fps: float, staat: String, soort: String) -> String:
	var hol := Node2D.new()
	hol.set_script(load("res://systemen/toetsen/nep_hol.gd"))
	var wezens := Node2D.new()
	hol.add_child(wezens)
	var held := Node2D.new()
	held.set_script(load("res://systemen/held.gd"))
	wezens.add_child(held)
	held.start(hol, {"soort_held": soort, "naam": "Meet"})
	held.soort_held = soort
	held.staat = staat
	var rng := RandomNumberGenerator.new()
	rng.seed = 7
	var tel := {}
	var lijst := []
	for i in 240:
		held.position.y = 40.0 if staat == "klimmen" else -400.0
		held.vloer = 1000.0
		var y0: float = held.position.y
		held.stap(1.0 / fps + rng.randf_range(-0.003, 0.003))
		var d := int(absf(held.position.y - y0))
		held.staat = staat
		tel[d] = tel.get(d, 0) + 1
		if i < 24:
			lijst.append(str(d))
	hol.free()
	var gelijk := 0
	for k in tel:
		gelijk = maxi(gelijk, tel[k])
	return "%s %s %d fps: px per beeld %s, gelijk %d van 240 (%d%%), eerste 24: %s" % [staat, soort if soort != "" else "gewoon", int(fps), str(tel), gelijk, roundi(100.0 * gelijk / 240.0), " ".join(lijst)]

func _init() -> void:
	for fps in [12.0, 24.0]:
		for st in ["klimmen", "afdalen"]:
			for so in ["", "ridder", "dief"]:
				print("[meet-klim] ", _meet(fps, st, so))
	quit()
