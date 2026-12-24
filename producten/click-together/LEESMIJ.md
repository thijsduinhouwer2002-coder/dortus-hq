# Click Together (gratis proefversie)
Blender-add-on: twee figuren kiezen, houding kiezen, en ze raken elkaar echt. Pagina: https://dortus.com/touch/
- `click_together/bones.py` herkent de botten, `figure.py` leest het figuur en meet afstanden, `poses.py` bevat de houdingen en het zoeken, `__init__.py` is het paneel.
- Test: `e2e/test_windows.py` draait via `.github/workflows/windows-click-together.yml` in echte Blender 4.2 en 5.3 op Windows.
- Werkt nog niet: besturingsrigs (Rigify met knoppen, IK). Omhelzing en arm om schouder gaan ongeveer de helft van de keren mis.
- Een betaalde versie komt er pas als mensen laten zien dat ze het willen.
- `python3 maak_zips.py <blender> <map>` maakt twee zips uit dezelfde bron. `extensions` is voor extensions.blender.org: alleen de vier houdingen die goed gaan en nergens iets over een betaalde versie (voorwaarden 6.1 tot 6.3). `direct` is voor dortus.com.
