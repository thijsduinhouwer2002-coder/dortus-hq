# Hol 2.0 proef (Olaf, #716, Daan #712 kan 1): figuren springen eruit op 240 schermpx.
# Bij het laden krijgt elk beeld van een held en van Gloop een donkere rand van 1 kunstpixel en iets meer kleur, zodat
# ze in één blik te zien zijn tegen de crème kamers en de oranje aarde (Gemini: "muted and hard to read at a glance").
# Elk beeld krijgt links, rechts en boven 1 px ruimte voor de rand; anker_x en h gaan 1 omhoog, dus elke kunstpixel
# blijft precies op zijn plek (de voeten op de vloer). Eén keer bij de start, daarna kost het niets per beeld.
extends RefCounted

const RAND := Color8(30, 20, 28)
const VERZADIG := 1.3     # verzadiging x 1,3 (heks en bard zijn bijna crème op crème)
const LICHTER := 1.06     # helderheid x 1,06 voor wat niet al donker is

# Geeft een nieuw plaatje terug en past `inf` (w, h, anker_x) aan.
static func maak(tex: Texture2D, inf: Dictionary) -> Texture2D:
	var bron: Image = tex.get_image()
	if bron.is_compressed():
		bron.decompress()
	bron.convert(Image.FORMAT_RGBA8)
	var w: int = inf.w
	var h: int = inf.h
	var n: int = bron.get_width() / w
	var nw := w + 2
	var nh := h + 1
	var uit := Image.create(n * nw, nh, false, Image.FORMAT_RGBA8)
	for f in n:
		for y in h:
			for x in w:
				var c := bron.get_pixel(f * w + x, y)
				if c.a < 0.5:
					continue
				uit.set_pixel(f * nw + x + 1, y + 1, _feller(c))
		# rand: elke lege pixel die links, rechts, boven of onder een gevulde buur heeft (binnen hetzelfde beeld)
		for y in nh:
			for x in nw:
				var px := f * nw + x
				if uit.get_pixel(px, y).a >= 0.5:
					continue
				if _vol(uit, f, nw, nh, x - 1, y) or _vol(uit, f, nw, nh, x + 1, y) \
						or _vol(uit, f, nw, nh, x, y - 1) or _vol(uit, f, nw, nh, x, y + 1):
					uit.set_pixel(px, y, Color(RAND, 0.99))   # 0,99: rand, geen figuur (zodat hij niet doorgroeit)
	inf.w = nw
	inf.h = nh
	inf.anker_x = int(inf.anker_x) + 1
	return ImageTexture.create_from_image(uit)

static func _vol(img: Image, f: int, nw: int, nh: int, x: int, y: int) -> bool:
	if x < 0 or y < 0 or x >= nw or y >= nh:
		return false
	var c := img.get_pixel(f * nw + x, y)
	return c.a >= 0.5 and not (c.a < 1.0 and c.a > 0.98)

static func _feller(c: Color) -> Color:
	var v := c.v
	if v < 0.25:
		return c   # donkere lijntjes (ogen, laarzen) blijven zoals ze zijn
	return Color.from_hsv(c.h, minf(1.0, c.s * VERZADIG), minf(1.0, v * LICHTER), c.a)
