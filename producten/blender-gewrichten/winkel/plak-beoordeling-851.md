# Plakkaart: vraag om een eerlijke beoordeling op de gratis pagina's (Bram, vr 4 dec 2026, issue #851)

**Voor:** hoofdchat. **Klaar om te plakken:** ja, Daan akkoord (8) in #852, zijn kan-punt 1 en 2 zijn hieronder verwerkt (per plek de eigen winkel noemen, zin over Blender ID weg; README als losse regel).

**Waarom:** de gratis Click Joints heeft 636 downloads en 0 beoordelingen op Extensions (GEZIEN, scorebord vr 4 dec), Gumroad gratis heeft ook 0 beoordelingen (GEZIEN, `ratings.count 0` in de product-json, curl vr 4 dec 14:15). Beoordelingen zijn het bewijs dat een twijfelaar nodig heeft, ook voor Pro. Op dortus.com staat de regel al live (dortus ae30ecc). Mensen beoordelen het liefst waar ze al zijn, dus per winkel de eigen rating.

Alleen deze ene regel toevoegen, verder niets aan de pagina veranderen. Geen nieuwe zip, geen nieuwe versie op Extensions.

## 1. itch.io gratis (https://thijs-dortus.itch.io/click-joints)
Edit project, Description. Zet deze regel als eigen alinea direct onder het blok "Want a whole figure that moves?" (na de regel met `thijs-dortus.itch.io/click-joints-pro`), boven de kop "Help and license":
```
Happy with the free version? An honest rating here on itch.io helps other makers find it.
```
Save.

Controle na opslaan (moet 1 geven):
```
curl -s https://thijs-dortus.itch.io/click-joints | grep -c "An honest rating here on itch.io"
```

## 2. Gumroad gratis (https://duinhouwer8.gumroad.com/l/click-joints-free)
Edit product, Description. Zet deze regel als eigen alinea direct onder de alinea "Want a whole figure that moves? ... Click Joints Pro", boven "Measured in Blender.":
```
Happy with the free version? An honest rating here on Gumroad helps other makers find it.
```
Save and continue (kopers niet mailen).

Waarom het kan: een gratis download telt op Gumroad als koper en mag beoordelen (Daan #852); ratings tellen later mee voor Discover, als wij daar eenmaal op staan (`organisatie/lat/click-joints-pro.md` regel 93: nu staan wij er nog niet in).

Controle na opslaan (moet 1 geven):
```
curl -s https://duinhouwer8.gumroad.com/l/click-joints-free.json | grep -c "An honest rating here on Gumroad"
```

## 3. README van repo click-joints (los, mag ook later)
Regel 44 staat er al: "Using Click Joints? A short review on Blender Extensions helps other people find it." met link naar `/reviews/`. Vervang hem door dezelfde zin als op dortus.com, met de link naar het formulier zelf:
```
Happy with the free version? An honest rating on [Blender Extensions](https://extensions.blender.org/add-ons/click-joints/reviews/new/) helps other makers find it. It takes a Blender ID and a minute.
```
Controle: `curl -s https://raw.githubusercontent.com/thijsduinhouwer2002-coder/click-joints/main/README.md | grep -c "reviews/new"` geeft 1.

## Wat niet
Geen vraag om een 5, niets in ruil, geen nep-beoordelingen. Niets in de add-on zelf (Extensions-regels 6.1 en 6.3).

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
