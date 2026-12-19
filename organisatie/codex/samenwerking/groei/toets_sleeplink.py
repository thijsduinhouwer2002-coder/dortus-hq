"""Controleer Click Joints Free lokaal met Python 3.11+.
Bron https://extensions.blender.org/api/v1/extensions/
Optioneel argument: een al gedownloade officiële Blender-ZIP voor de inhoudscontrole.
Geen installatie, uitvoering van de ZIP of wijziging aan de site.
"""
import hashlib
from html import escape
from html.parser import HTMLParser
from io import BytesIO
import json
from pathlib import Path
import sys
import tomllib
from urllib.parse import parse_qs, urlsplit
from zipfile import ZipFile

from toets_proknoppen import lees

API = "https://extensions.blender.org/api/v1/extensions/"
SITE = "https://dortus.com/click-joints/"


class Pagina(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.links = []
        self.feed(html)
        self.close()
        self.sleep, = [a for a in self.links if a.get("data-umami-event") == "gratis-sleeplink"]

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.links.append(dict(attrs))


def manifest(data):
    with ZipFile(BytesIO(data)) as archief:
        naam, = [n for n in archief.namelist() if n.split("/")[-1] == "blender_manifest.toml"]
        m = tomllib.loads(archief.read(naam).decode())
        return m["id"], m["version"], m["blender_version_min"]


def proef():
    pakket, = [e for e in json.loads(lees(API))["data"] if e["id"] == "click_joints"]
    verwacht = ("click_joints", pakket["version"], pakket["blender_version_min"])
    doel = pakket["archive_url"]
    assert doel == ("https://extensions.blender.org/download/" + pakket["archive_hash"] +
                    "/add-on-click-joints-v" + pakket["version"] + ".zip")
    html = lees(SITE).decode()
    voor = Pagina(html)
    ziplink, = [a for a in voor.links if a.get("data-umami-event") == "gratis-zip"
                and a.get("data-umami-event-plek") == "install"]
    assert ziplink["href"] == "/click-joints/click-joints-free.zip"
    assert ziplink["data-umami-event-versie"] == verwacht[1]
    assert manifest(lees(SITE + "click-joints-free.zip")) == verwacht
    oud = urlsplit(voor.sleep["href"])
    assert parse_qs(oud.query, keep_blank_values=True) == {
        "repository": ["/api/v1/extensions/"], "blender_version_min": [verwacht[2]]}
    nieuw = doel + "?" + oud.query
    bron = escape(voor.sleep["href"])
    assert html.count(bron) == 1
    na = Pagina(html.replace(bron, escape(nieuw)))
    voor.sleep["href"] = nieuw
    assert na.links == voor.links
    print("Gepubliceerd", oud.path.split("/")[-1], "gelijk aan catalogus:", oud.geturl() == nieuw)
    print("Lokale kandidaat", na.sleep["href"])
    if len(sys.argv) == 2:
        data = Path(sys.argv[1]).read_bytes()
        assert len(data) == pakket["archive_size"]
        assert "sha256:" + hashlib.sha256(data).hexdigest() == pakket["archive_hash"]
        assert manifest(data) == verwacht
        print("Officiële ZIP gecontroleerd")
    else:
        print("Officiële ZIP niet getoetst")


if __name__ == "__main__":
    proef()
