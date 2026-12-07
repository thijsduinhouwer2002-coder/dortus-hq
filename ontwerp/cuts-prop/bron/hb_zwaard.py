"""Het zelfgemaakte zwaard (zwaard.py) met de functies van hoofdbeeld.py, voor ../../cuts-galerij/bron/snijvlak.py.

ZW_BRON=<deze map> blender -b --python ../../cuts-galerij/bron/snijvlak.py -- bron/hb_zwaard.py <zip> - <uit.png> <json> ...
snijvlak.py leest dit bestand zonder de laatste regel main() en gebruikt laad() van het zwaard.
"""
import os

_d = os.environ["ZW_BRON"]
exec(compile(open(os.path.join(_d, "../../cuts-hoofdbeeld/bron/hoofdbeeld.py")).read().rsplit("\nmain()", 1)[0],
             "hoofdbeeld.py", "exec"))  # noqa: S102
_z = open(os.path.join(_d, "zwaard.py")).read()
_z = _z.split("# ------------------------------------------------------------------ het zwaard (zelf gemaakt)")[1]
exec(compile(_z.split("\ndef main():")[0], "zwaard.py", "exec"))  # noqa: S102  bouw_zwaard(), laad()

main()
