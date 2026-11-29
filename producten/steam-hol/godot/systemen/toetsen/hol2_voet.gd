extends RefCounted
# Sanne 29 nov 2026 (#497, Iris #533 tweede punt): voetstapjes op lege plekken waar helden langskomen, donker waar
# niemand komt. Toetsregels, apart zodat toets_hol2.gd niet verder groeit.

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
	# zakt de schat, dan rekent de voorraad opnieuw (anders blijven oude voetstapjes staan)
	var oud: int = k.troon_niveau
	var p0: Dictionary = k.plekken[0]
	lus.kant_cached(p0)
	k.troon_niveau = 1
	var nieuw: Array = lus.kant_cached(p0)
	t.ok(nieuw == lus.route_kant(p0) and lus._kant_troon == 1, "voetstapjes: na het zakken van de schat opnieuw berekend")
	k.troon_niveau = oud
	lus.kant_cached(p0)
