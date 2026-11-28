"""Warning at Export when a piece is red in the check (#440, like MoldForge part_is_valid: never write a
broken part without saying which one and why). Export keeps working; orange pieces give no warning.
Pure logic without bpy, so test_logica.py can test it: a piece is anything with .get (an object or a dict)."""

ROOD_WAND_MM = 0.8  # same as controle.ROOD_WAND_MM


def redenen(stuk):
    """Why a red piece is red, in the words of the panel line (controle.tekst)."""
    uit = []
    if not stuk.get("sj_past", True):
        uit.append("too big")
    if not stuk.get("sj_gesloten", True):
        uit.append("not watertight")
    w = stuk.get("sj_wand_mm", -1.0)
    if w is not None and 0 <= w < ROOD_WAND_MM:
        uit.append(f"wall {w:.1f} mm at a hole")
    return " and ".join(uit) or "red in the check"


def opsomming(woorden):
    woorden = [str(w) for w in woorden]
    return woorden[0] if len(woorden) == 1 else ", ".join(woorden[:-1]) + " and " + woorden[-1]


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
        return f"Piece {nrs[0]} needs attention: {waarom[0]}. Fix it or print at your own risk"
    if len(set(waarom)) == 1:
        reden = waarom[0]
    else:
        reden = ", ".join(f"{n} {w}" for n, w in zip(nrs, waarom))
    return f"Pieces {opsomming(nrs)} need attention: {reden}. Fix them or print at your own risk"
