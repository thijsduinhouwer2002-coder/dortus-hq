# Minuut 0 met alles van #333 erin (Olaf, 28 nov ±21:40)

Waarom: #333 vraagt een nieuwe blinde test van minuut 0 op ware maat met alles erin. De set `hats-speelscherm-grond-zacht` kreeg twee keer HTTP 429 en nooit een uitslag. Sindsdien kwamen er nog dingen bij op main: de lichte ring om helden staat standaard uit (Sanne, `held_licht.gd` `aan := false`), 12 beelden per seconde, het welkom boven het hol en "Click Gloop to grow him." (Sanne #406), en de exe start op 96 px (#369, Thijs: kleine stand standaard).

Beelden (GEZIEN, main 165b563, Godot 4.3 Linux onder Xvfb, `--write-movie --fixed-fps 5`, `vers=1 zaad=11 uitleg_klik=6 koper=1 koper_wacht=8 balk=0`, op het bureaublad van `ontwerp/steam/mila/speelscherm/maak_speelscherm.py`, 1920 x 1080):
- `minuut1-200-plaat-ware-maat.png`: `hoogte=200`, 75 s.
- `minuut1-200-kaartje-ware-maat.png`: `hoogte=200`, 78 s, kaartje van Gloop open met 9 stappen.
- `minuut1-96-plaat-ware-maat.png`: `hoogte=96`, 75 s (zo start de exe nu).

Films: 0 SCRIPT ERROR op 200 en 96 (80 s elk), log `HOL grond zacht`. Blinde test: set `hats-speelscherm-minuut0-alles`, uitslag in `organisatie/blindtest/uitslag/`.
