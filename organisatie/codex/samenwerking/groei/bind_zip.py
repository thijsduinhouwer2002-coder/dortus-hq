"""Controleer lokaal een losse Click Bind-klantdownload zonder uitpakken.
Python 3.11+. Geef de ZIP als argument. Print geen bestandsnaam of klantgegevens.
"""
import hashlib
import io
import re
import sys
import tomllib
import zipfile
from pathlib import Path

SHA = "3292d7e4a3a309629aa9470f74f9c0e1ddfcc9874c1869b497e554e55db8dc52"


def controle(data):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        if sum(f.file_size for f in z.infolist()) > 10_000_000:
            raise ValueError
        if len(set(z.namelist())) != len(z.namelist()) or z.testzip():
            raise ValueError
        doc = tomllib.loads(z.read("blender_manifest.toml").decode("utf-8-sig"))
    versie = doc["version"]
    if doc["id"] != "click_bind" or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", versie):
        raise ValueError
    return versie, versie == "0.2.3" and hashlib.sha256(data).hexdigest() == SHA


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Gebruik: python3 bind_zip.py CLICK_BIND.zip")
    try:
        with Path(sys.argv[1]).open("rb") as bestand:
            data = bestand.read(10_000_001)
        if len(data) > 10_000_000:
            raise ValueError
        versie, gelijk = controle(data)
    except Exception:
        sys.exit("Onleesbare of afwijkende ZIP. Controleer het losse extensiebestand.")
    print("Click Bind", versie, "exact gelijk aan release 0.2.3" if gelijk else "afwijkend bestand")
    sys.exit(0 if gelijk else 2)
