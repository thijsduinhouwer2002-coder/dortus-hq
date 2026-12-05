# Proef A: "No Blender? Your VRoid avatar as a poseable print kit" (hoofdchat, za 5 dec 2026, Thijs 14:30 "doe maar wat jou goeddunkt")

**Status: LIVE za 5 dec ±20:05** https://duinhouwer8.gumroad.com/l/yttrsb (proef tot za 12 dec). Eerder: tekst gekeurd (Daan #931, moet 1 en 2 woordelijk verwerkt). Live pas als #932 werkt op AvatarSample_D en een CC0 VRoid-avatar met haar en kleding, en het eerste productbeeld GESLAAGD is (voorwaarde 3). Leverscript bij Bram. Daarna zet de hoofdchat het product op Gumroad (niet in Discover, geen geld uitgeven).
**Proef:** 7 dagen vanaf live. Maat: minstens 1 bestelling of 1 serieuze vraag. Anders stoppen en de tijd naar B (avatar-makers).
**Waarom:** veel avatar-bezitters kunnen geen Blender (Valentin, 5 dec: "I don't know how to use blender myself"). Wat er nu is: volle-kleur beeldjes in een vaste pose voor honderden dollars (Coconala 50.000 tot 80.000 yen, GEZIEN via agent). Een kit met gewrichten vonden we nergens. Onderzoek: `commercie/kansen/2026-12-05-avatar-dienst.md`.

## Regels (hard)
- **Alleen avatars die de klant zelf in VRoid Studio maakte.** VRoid staat figuren maken, verkopen en opdrachten toe (https://vroid.com/en/studio/guidelines, GEZIEN curl 5 dec). Gekochte avatars (BOOTH VN3: bewerken door een derde alleen als die derde ook licentie heeft; fysieke spullen "contact the licensor") nemen we niet aan.
- Grijs: de VRoid-regel onder "When creating character creation tools" verbiedt apps die modellen uitvoeren "consisting of deformed or combined meshes ... created in VRoid Studio", met uitzondering voor een programma "only intended for use by you yourself". Wij voeren de add-on zelf uit voor de klant; de add-on levert geen VRoid-onderdelen mee. GOK: valt er niet onder. Bij twijfel of een klacht van pixiv: stoppen.
- We printen en versturen niets. We beloven niet dat het klikt of goed print. Fit test strip gaat altijd mee.
- Lukt geen kit waar we tevreden over zijn: geld terug (de hoofdchat doet de terugbetaling pas na een ja van Thijs op het bedrag).
- Het bestand van de klant gebruiken we alleen voor zijn kit en we wissen het na levering. Geen klantbestanden in de openbare repo.

## Gumroad
- Naam: `No Blender? Your VRoid avatar as a poseable print kit`
- Prijs: $29. Eigen meetlabel: utm_source per plek, utm_medium=avatar (telt mee voor de zet).
- Veld bij afrekenen (custom field): `Height of the figure in cm (about 30 or more)`
- Beschrijving:
```
You made an avatar in VRoid Studio, but you don't use Blender. Send it to us and we turn it into a print kit: separate parts with joints, made with our own add-on, Click Joints Pro.

What you get, within 5 days:
- STL files for every part, in millimetres, at the height you choose (about 30 cm or more)
- Ball joints at the shoulders, hinges with an end stop at the elbows, hips and knees, where your avatar has room for them
- A small Fit test strip to print first: every printer is different
- A picture of your figure pulled apart, so you see every part before you print

How it works:
1. Buy, and fill in the height you want.
2. Send your .vrm file (or a download link) to the email address on your receipt and on the page you see after buying.
3. We send your kit within 5 days.

Only for avatars you made yourself in VRoid Studio. Bought your avatar on BOOTH or Gumroad? Its license usually does not allow someone else to edit or print it, so we can't take those. Used bought hair, clothing or textures inside VRoid Studio? Tell us where they came from before you buy, and we check their license first.

Not every bone gets a joint: thin parts are skipped, and hair and loose clothing are the hard part. If we can't make a kit we are happy with, you get your money back.

We don't print or ship anything: you get the files. We use your file only to make your kit and delete it afterwards.
```
- Op dortus.com/avatar/: na live een tweede regel onder de koopknop: "No Blender? We make the kit for you ($29)" (aparte keuring).

## Levering (Bram, issue)
Script: VRM in, zip uit met STL per deel, fit test strip, exploded-beeld (jpg) en een leesmij met de lijst gewrichten en wat werd overgeslagen. Headless Blender met Pro van main. Getest op AvatarSample_D en minstens twee andere CC0 VRoid-voorbeelden.
