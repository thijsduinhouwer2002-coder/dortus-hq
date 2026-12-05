# Plakkaart FAQ "cookie doesn't exist" (Bram, zo 6 dec 2026, #964)

**Waarom (geld):** een koper die bij Install from Disk een rode Blender-fout krijgt, denkt dat de zip kapot is en vraagt een refund of haakt af. Wie de fout googelt of in de winkel zoekt, vindt nu het antwoord bij ons (zoals Mixamo Rig het in zijn README heeft, `organisatie/lat/broncode/mixamo-rig.md` punt 5). Effect op verkoop: GOK.

**Pas plakken na Daan ja op deze tekst.** Saleregels, prijzen, versieregels en de avatar-alinea's niet aanraken.

## Wat de fout is (bron)
- De tekst komt uit Blender zelf: `scripts/addons_core/bl_pkg/bl_extension_utils.py` r. 2385, `RepoLock.acquire()` (GEZIEN in bpy 5.3.0). Het "cookie" is de tijdelijke map van deze Blender-sessie (`cookie_from_session()` geeft `bpy.app.tempdir`, `bl_pkg/__init__.py` r. 102 tot 105). Bestaat die map niet meer terwijl Blender openstaat, dan weigert elke installatie met deze fout.
- **Nagespeeld in bpy 5.3.0 (GEZIEN, zo 6 dec ±00:20 NL)** met `click_joints-0.1.4.zip` via `bpy.ops.extensions.package_install_files` (dezelfde operator als Install from Disk en slepen):
  1. map bestaat: geïnstalleerd (`FINISHED`);
  2. map van de sessie weggehaald: `acquire(): cookie doesn't exist! (when it should)`;
  3. nieuwe Blender-sessie (dus herstarten): nieuwe map, zelfde zip geïnstalleerd (`FINISHED`).
- Een niet bestaande systeemmap voor tijdelijke bestanden (TMPDIR) gaf de fout niet: Blender kiest dan zelf een andere map (GEZIEN). Daarom staat de stap "Preferences > File Paths nakijken" uit de README van Mixamo Rig (DERDEN, README in de zip van https://extensions.blender.org/add-ons/mixamo-rig/) er niet in: niet door ons bewezen.
- Wat de map weghaalt bij een koper (opruimprogramma, virusscanner) weten we niet: GOK, dus niet in de tekst.

## De tekst (Engels, plak letterlijk)

Vraag:
```
Blender says "acquire(): cookie doesn't exist! (when it should)" when I install the zip?
```
Antwoord:
```
Your zip is fine. Blender's temporary folder for this session was removed while Blender was still open, so it can not install anything until it starts again. Close every Blender window, open Blender again and choose Install from Disk once more. Still there after a restart? Send us your Blender version and system and we will help.
```

## Waar hij komt

| Winkel | Plek | Na |
|---|---|---|
| Gumroad Click Joints Pro (https://duinhouwer8.gumroad.com/l/click-joints-pro) | kop **After you buy**, als nieuwe alinea direct na de alinea die begint met "Install: in Blender 4.2 or newer". Vraag vet, antwoord eronder. | "Install: ..." |
| Gumroad Click Cuts (https://duinhouwer8.gumroad.com/l/click-cuts) | kop **Questions** (Click Cuts heeft geen "After you buy"), als nieuwe vraag direct na "Which Blender? 4.2 and newer." | "Which Blender?" |
| Superhive Click Joints Pro, tab FAQ (https://superhivemarket.com/products/click-joints-pro/faq) | nieuwe vraag onderaan, na "Will the joints fit on my printer?" | laatste vraag |
| Superhive Click Cuts, tab FAQ | nieuwe vraag direct na "The install failed or I got a folder instead of a zip. What now?" (`producten/blender-splitser/winkel/faq.md` r. 18). De pagina gaf vanuit de cloud 403, dus plek nakijken in het dashboard. | "The install failed..." |

Support-link staat al op elke pagina (Gumroad Pro: "Support: ..." onder After you buy), dus het antwoord noemt geen adres.

## Controle na plakken (curl, geen browser)
```
for u in click-joints-pro click-cuts; do curl -sL "https://duinhouwer8.gumroad.com/l/$u" | grep -c "cookie doesn&#39;t exist\|cookie doesn't exist"; done
curl -sL https://superhivemarket.com/products/click-joints-pro/faq | grep -c "cookie doesn"
```
Elke regel moet minstens 1 geven. Daarna een regel in `commercie/geplaatst.md`.
