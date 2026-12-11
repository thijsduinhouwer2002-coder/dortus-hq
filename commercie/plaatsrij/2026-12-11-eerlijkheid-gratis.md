# Eerlijkheid gratis items (vr 11 dec 10:35, Vindbaar) P1, P2 en P4 GEPLAATST door hoofdchat 11 dec (curl GEZIEN). P3 ligt bij Thijs (Blender ID).

STATUS: GEKEURD (keurder ja, geen moeten; K1 tot K4 en K6 verwerkt, zie onderaan)

Gelezen met gewone curl op 11 dec ±10:20 (GEZIEN): BOOTH 9296940 (json, 1604 tekens), itch gratis (thijs-dortus.itch.io/click-joints), Gumroad gratis (/l/kcniiu, stuurt door naar /l/click-joints-free), extensions.blender.org/add-ons/click-joints/. Getoetst aan rig.py (heup: eerst kogel, terugval scharnier; bij VRoid altijd een scharnier, KAART r. 27), de zips in `producten/blender-gewrichten/uitgave/` en de Terms of Service van extensions.blender.org (curl, "Last updated: 10 August 2026").

## Wat goed is (niet aanraken)
- itch gratis: "puts the joints in at the shoulders, elbows, hips, knees and neck. Knees and elbows become hinges that stop where your rig stops, or at a preset per body part." Klopt, ook voor VRoid (noemt geen soort gewricht bij de heup).
- itch en BOOTH gratis: slotjes-zin (klopt voor `click_joints_direct-0.1.9.zip`, direct.py met drie LOCKED-knoppen), Fit test-link naar de gratis STL op dortus.com/click-joints/#fit-test, "about 200 mm tall or more". Gumroad gratis heeft de Fit test-link en de 200 mm-zin niet: zie P4.
- "whole rigged figure in one click": in ronde 1 (rij 24) goedgekeurd voor de knop; niet opnieuw.
- Geen "standard Mixamo", geen VRChat-bewering en geen meshhoogte-zin op de vier gratis items (gezocht op Mixamo, VRChat, cm, mm, hip, 股関節).
- UI van de extensions-versie: `click_joints-0.1.9.zip` heeft geen direct.py, geen Pro-tekst, geen winkellinks; alleen de knop naar het GitHub-loket (meld.py, wm.url_open). Klopt met regel 6.1 en 6.3.

## Wat niet klopt

| # | Waar | Staat er nu | Waarom fout | Plakregel |
|---|---|---|---|---|
| 1 | Gumroad gratis | "puts a hinge with an end stop at every elbow and knee, and a ball joint at shoulders, hips and neck" | Op een VRoid-avatar is de heup een scharnier dat naar voren zwaait, geen kogel (rig.py, KAART r. 27). Zelfde fout als ronde 2 op BOOTH Pro | P1 |
| 2 | BOOTH gratis 9296940 | "ひじとひざにはストッパー付きのヒンジ、肩・股関節・首にはボールジョイントを配置します。" | Zelfde als 1 | P2 |
| 3 | extensions.blender.org, beschrijving | Kop "Click Joints Pro" met twee alinea's: wat Pro doet (hele figuur, scharnieren met eindstop, Fit test strip) en "Get Click Joints Pro on Superhive or Gumroad." | Terms of Service 6.2: "The description and images on the platform should only showcase features that are available in the version that is available on the platform. Showcasing features from commercial versions will be considered an advertisement and is not allowed." De beschrijving toont Pro-functies. Risico: de listing wordt afgekeurd of weggehaald | P3 (voor Thijs) |

## Plakregels

### P1 Gumroad gratis (Click Joints (free) for Blender), beschrijving
Vervang de zin
> Want a whole figure that moves? Click Joints Pro reads your rig and puts a hinge with an end stop at every elbow and knee, and a ball joint at shoulders, hips and neck: Click Joints Pro

door
> Want a whole figure that moves? Click Joints Pro reads your rig and puts a hinge with an end stop at every elbow and knee, ball joints at the shoulders and neck, and at the hips ball joints (or hinges that swing forward where no ball fits, as on VRoid avatars): Click Joints Pro

(De link op "Click Joints Pro" aan het eind blijft zoals hij is.)

### P2 BOOTH gratis 9296940, onder "■ 体全体を動かせるフィギュアにしたいなら"
Vervang
> Click Joints Pro（有料）はリグを読み取り、ひじとひざにはストッパー付きのヒンジ、肩・股関節・首にはボールジョイントを配置します。

door
> Click Joints Pro（有料）はリグを読み取り、ひじとひざにはストッパー付きのヒンジ、肩と首にはボールジョイント、股関節にはボールジョイント（入らないとき、たとえばVRoidでは脚を前に振るヒンジ）を配置します。

Lengte na de wissel: 1643 tekens (Python len, GEZIEN), ver onder 6000. Zelfde woorden als BOOTH Pro (ronde 2, regel 39 en 83).

### P3 extensions.blender.org (voorstel, Thijs plaatst met zijn Blender ID)
Haal het hele blok weg, van de kop "Click Joints Pro" tot en met "This free add-on stays free and keeps working on its own." Laat "Support: thijs@dortus.com" en alles daarboven staan. Er komt niets voor in de plaats: 6.2 staat ook geen kortere Pro-zin toe, en dortus.com staat al in het websiteveld.

Mag in dezelfde keer (K6): "Tested on Blender 4.2 LTS and 5.2 LTS" wordt "Tested on Blender 4.2 LTS, 5.2 LTS and 5.3", gelijk aan itch en BOOTH (de e2e draait op 4.2.23, 5.2.3 en 5.3.0).

Wat er dan onderaan staat:
> Honest limits: a spot too thin for a ball joint, or too close to another joint, is refused with a clear message instead of a broken part
> Tested on Blender 4.2 LTS and 5.2 LTS
>
> Support: thijs@dortus.com

Gevolg: geen Pro-link meer vanaf extensions.blender.org. Wie daar installeert, ziet Pro alleen nog via dortus.com (websiteveld) en het GitHub-loket. Zo staat het in de regels; het masterplan (regel 6.1 en 6.3) zegt al: geen Pro op extensions.blender.org.

### P4 Gumroad gratis, onder de alinea "Free, also on Blender Extensions ..." (K2)
Voeg toe, zelfde zinnen als op itch gratis:
> Print the Fit test strip first, every printer is different: https://dortus.com/click-joints/#fit-test
> Works best on figures with separate arms and legs, at about 200 mm tall or more.

Waarom: een koper op itch kreeg bij elke plek "Too thin here for a ball joint"; die maatzin voorkomt dat.

## Controle na plaatsen (hoofdchat)
- Gumroad: `curl -s https://duinhouwer8.gumroad.com/l/click-joints-free | grep -c "as on VRoid avatars"` geeft 1 of meer; `... | grep -c "200 mm tall or more"` ook.
- BOOTH: `curl -s https://booth.pm/ja/items/9296940.json | grep -c "たとえばVRoidでは脚を前に振るヒンジ"` geeft 1.
- extensions (na Thijs): `curl -s https://extensions.blender.org/add-ons/click-joints/ | grep -c "Get Click Joints Pro"` geeft 0.

Keuring: `commercie/plaatsrij/keuring-2026-12-11-eerlijkheid-gratis.md` (ja, geen moeten). Verwerkt: K1 (kaart), K2 (P4), K3 en K4 (P1, P2 preciezer zoals BOOTH Pro), K6 (P3). Niet gedaan: K5 (dubbele Pro-alinea op itch) en C3 (one-click-zin, ronde 1 goedgekeurd).
