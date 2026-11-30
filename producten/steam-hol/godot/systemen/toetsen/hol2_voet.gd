extends RefCounted
# Sanne 29 nov 2026 (#497, Iris #533 tweede punt): voetstapjes op lege plekken waar helden langskomen, vaag waar
# niemand komt (30 nov, was donker). Toetsregels, apart zodat toets_hol2.gd niet verder groeit.

static func toets(t, k, lus) -> void:
	var gelijk := true
	var met := 0
	var zonder := 0
	for p in k.plekken:
		if p.niveau > k.open_tot:
			continue
		var a: Array = lus.kant_cached(p)
		if a != lus.route_kant(p):
			gelijk = false
		if a[0] or a[1]:
			met += 1
		else:
			zonder += 1
	t.ok(gelijk, "voetstapjes: kant_cached zegt per plek hetzelfde als route_kant")
	t.ok(met > 0 and zonder > 0, "voetstapjes: er zijn plekken met (%d) en zonder (%d) helden erlangs" % [met, zonder])
	# Sanne 30 nov (Iris #623 en #655): een plek zonder helden is geen donker vak meer maar een vage stippellijn op de kaart;
	# kaart.dood moet dan precies de plekken zonder voetstapjes aanwijzen (hol2.gd zet hem zo)
	var oud_dood: Callable = k.dood
	k.dood = func(p: Dictionary) -> bool:
		var kk: Array = lus.kant_cached(p)
		return not kk[0] and not kk[1]
	var klopt := true
	var vaag := 0
	for p in k.plekken:
		if p.niveau > k.open_tot:
			continue
		var a: Array = lus.kant_cached(p)
		var d: bool = k.dood.call(p)
		if d != (not a[0] and not a[1]):
			klopt = false
		vaag += int(d)
	t.ok(klopt and vaag == zonder, "voetstapjes: kaart.dood wijst precies de %d plekken zonder helden aan (vaag, geen donker vak)" % zonder)
	k.dood = oud_dood
	# zakt de schat, dan rekent de voorraad opnieuw (anders blijven oude voetstapjes staan)
	var oud: int = k.troon_niveau
	var p0: Dictionary = k.plekken[0]
	lus.kant_cached(p0)
	k.troon_niveau = 1
	var nieuw: Array = lus.kant_cached(p0)
	t.ok(nieuw == lus.route_kant(p0) and lus._kant_troon == 1, "voetstapjes: na het zakken van de schat opnieuw berekend")
	k.troon_niveau = oud
	lus.kant_cached(p0)
