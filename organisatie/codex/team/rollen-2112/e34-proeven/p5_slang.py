"""E34 proef 5: een slang die op de vloer ligt, 20 botten achter elkaar, met een geschilderde groep op het eerste bot.
OK: alle 20 botten dragen gewicht, OF de knop weigert. FOUT: een deel van de ruggengraat is als hulpbot overgeslagen en beweegt niets."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import basis as b  # noqa: E402


def proef():
    b.leeg()
    n = 20
    o = b.mesh("Slang", [((0, 0, .1), (4, 0, .1), .1, 12, 60)])
    namen = [f"Rug.{i:02d}" for i in range(n)]
    arm = b.rig("Slangrig", [(namen[i], namen[i - 1] if i else None, (4 * i / n, 0, .1), (4 * (i + 1) / n, 0, .1)) for i in range(n)])
    o.vertex_groups.new(name=namen[0]).add(list(range(36)), 1.0, "REPLACE")
    b.kies(arm, o)
    gelukt, tekst = b.knop()
    if not gelukt:
        return len(b.groep(o, namen[0]) or {}) == 36, f"geweigerd: {tekst[:200]}"
    zonder = [x for x in namen if not b.groep(o, x)]
    return not zonder, f"{len(zonder)} van {n} botten zonder gewicht: {', '.join(zonder)}; {tekst[:250]}"


b.draai("p5 slang", proef)
