"""Maakt van de README.txt van levering/maak_kit.py de README van de GRATIS kit (Printables, Gumroad gratis, BOOTH).

#986, Verspreider, zo 6 dec 2026. De klantkit zegt "reply to our email"; wie de gratis kit downloadt, kreeg geen mail.
Daarom: bron en licentie bovenaan, Daan-kan #982 (losse rokpanelen zonder dikte gaan weg), en vragen via /avatar/.
    python3 gratis_readme.py <README.txt van maak_kit> <uit README.txt>
Stopt met een fout als een te vervangen regel niet (meer) in de README staat, zodat er nooit een halve README uitgaat.
"""
import sys

KOP = """Free print kit: AvatarSample_D as a poseable figure
====================================================

Source: free VRoid sample avatar from opengameart (CC0, early VRoid Studio alpha):
  https://opengameart.org/content/vroid-studio-cc0-models
  Note: this AvatarSample_D comes from an early alpha of VRoid Studio and is not the same as the
  sample with that name in VRoid Studio today.
License: CC0, like the original avatar. Use it however you like.
"""

VERVANG = [
    # 22 dec 2026: op deze avatar stoppen de ellebogen rond 130 graden (de arm raakt zichzelf), zelfde tekst als de winkelpagina.
    ("- Left elbow · Hinge · 0–135°", "- Left elbow · Hinge · 0 to about 130°"),
    ("- Right elbow · Hinge · 0–135°", "- Right elbow · Hinge · 0 to about 130°"),
    ("Your poseable print kit\n=======================\n", KOP),
    ("Some very thin loose bits of hair and clothing were left out because they are too thin to print. ",
     "Some very thin loose bits of hair and clothing were left out because they are too thin to print.\n"
     "The skirt is part of the torso. Small pieces of its hem are missing around the hip joints.\n"),
    # 15 dec 2026 (kogelsteel 0.1.13/1.2.28): maak_kit noemt nu ook de opening (98%) en de schuif Opening.
    ("Too tight to push in? Use the opening that fits on your strip: in Click Joints Pro that is the\n"
     "Opening slider under Joint (or reply to our email and we'll make the kit again with that opening).\n"
     "If 0.20 is too tight or too loose on your printer, reply to our email and we'll make the kit again\n"
     "with the clearance that works for you.",
     "This free kit comes in 0.20 mm and 98% only. If another clearance or opening fits your printer\n"
     "better, Click Joints Pro lets you set both yourself (see the link at the bottom)."),
    ("Too tight? Don't force it: a part can break. Print the fit test (see above) and compare. If a\n"
     "  looser clearance fits better on your printer, reply to our email and we'll make the kit again\n"
     "  with more clearance.",
     "Too tight? Don't force it: a part can break. Print the fit test (see above) and compare."),
    ("Questions: reply to the email this kit came with.",
     "The joints were made with Click Joints Pro, a Blender add-on by Dortus. Want a kit like this of your\n"
     "own VRoid avatar? See how it works: https://dortus.com/avatar/?utm_source=kit-readme&utm_medium=kit\n"
     "\n"
     "Printed it, or got stuck? Tell us in one click (no account, no name needed):\n"
     "  https://dortus.com/click-joints/feedback/?utm_source=kit-readme-feedback&utm_medium=kit"),
]


def main():
    bron, uit = sys.argv[1], sys.argv[2]
    tekst = open(bron, encoding="utf-8").read()
    tekst = tekst.replace("Made with Click Joints Pro (Dortus). Files", "Joints by Click Joints Pro (Dortus). Files")
    for oud, nieuw in VERVANG:
        if oud not in tekst:
            sys.exit(f"FOUT: regel niet gevonden in README: {oud[:60]!r}")
        tekst = tekst.replace(oud, nieuw, 1)
    if "email" in tekst:
        sys.exit("FOUT: er staat nog 'email' in de gratis README")
    open(uit, "w", encoding="utf-8").write(tekst)


if __name__ == "__main__":
    main()
