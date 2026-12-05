"""Warning at Export when a piece is red in the check (#440, like MoldForge part_is_valid: never write a
broken part without saying which one and why). Export keeps working; orange pieces give no warning.
Pure logic without bpy, so test_logica.py can test it: a piece is anything with .get (an object or a dict)."""

from .vertaal import t  # #901: bpy only inside t, so this stays pure logic

ROOD_WAND_MM = 0.8  # same as controle.ROOD_WAND_MM


def redenen(stuk):
    """Why a red piece is red, in the words of the panel line (controle.tekst)."""
    uit = []
    if not stuk.get("sj_past", True):
        uit.append(t("too big"))
    if not stuk.get("sj_gesloten", True):
        uit.append(t("not watertight"))
    w = stuk.get("sj_wand_mm", -1.0)
    if w is not None and 0 <= w < ROOD_WAND_MM:
        uit.append(t("wall {:.1f} mm at a hole", w))
    return t(" and ").join(uit) or t("red in the check")


def opsomming(woorden):
    woorden = [str(w) for w in woorden]
    return woorden[0] if len(woorden) == 1 else t(", ").join(woorden[:-1]) + t(" and ") + woorden[-1]


def tekst(stukken):
    """'' when no piece is red, else for example "Pieces 3 and 7 need attention: not watertight. Fix them
    or print at your own risk"."""
    rood = sorted((s for s in stukken if s.get("sj_stuk") and s.get("sj_status") == "rood"),
                  key=lambda s: int(s["sj_stuk"]))
    if not rood:
        return ""
    nrs = [int(s["sj_stuk"]) for s in rood]
    waarom = [redenen(s) for s in rood]
    if len(rood) == 1:
        return t("Piece {} needs attention: {}. Fix it or print at your own risk", nrs[0], waarom[0])
    if len(set(waarom)) == 1:
        reden = waarom[0]
    else:
        reden = t(", ").join(f"{n} {w}" for n, w in zip(nrs, waarom))
    return t("Pieces {} need attention: {}. Fix them or print at your own risk", opsomming(nrs), reden)
