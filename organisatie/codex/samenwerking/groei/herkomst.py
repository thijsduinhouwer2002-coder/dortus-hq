"""Herhaal de telling op de twee verkoopregisters, alleen geaggregeerde uitvoer."""
import csv
from collections import Counter
from datetime import date
from decimal import Decimal
from pathlib import Path
import sys


def lees(pad, eind):
    with Path(pad).open(encoding='utf-8-sig', newline='') as f:
        gezien = set()
        for r in csv.DictReader(f):
            if date.fromisoformat(r['datum']) > eind:
                continue
            sleutel = tuple(r.values())
            if sleutel in gezien:
                raise ValueError('Identieke regels. Controleer orders in de bron.')
            gezien.add(sleutel)
            if r['product'].startswith('Click Joints Pro'):
                yield r


def tel(gumroad, superhive, eind):
    aantal = Counter()
    bruto = Counter()
    uitbetaling = Decimal(0)
    for r in lees(gumroad, eind):
        if r['terug'] not in ('ja', 'nee'):
            raise ValueError('Onbekende retourstatus')
        bedrag = Decimal(r['bedrag'])
        if r['terug'] == 'ja' or bedrag <= 0:
            continue
        bruto[r['munt']] += bedrag
        bron = r['bron'].lower()
        groep = 'direct' if bron == 'direct' else 'profiel' if bron == 'duinhouwer8.gumroad.com' else 'andere'
        aantal['Gumroad', groep, 'met broncode' if r['utm_source'].strip() else 'zonder broncode'] += 1
    for r in lees(superhive, eind):
        bedrag = Decimal(r['opbrengst_usd'])
        if bedrag <= 0:
            raise ValueError('Controleer correcties in Superhive')
        uitbetaling += bedrag
        aantal['Superhive', 'partner' if 'affiliate' in r['bron'].lower() else 'andere', 'retour onbekend'] += 1
    return dict(aantal), dict(bruto), uitbetaling


if __name__ == '__main__':
    a, b, u = tel(sys.argv[1], sys.argv[2], date.fromisoformat(sys.argv[3]))
    print('Pro per route', a)
    print('Gumroad bruto excl. volledig geretourneerd', b)
    print('Superhive opbrengst USD, apart', u)
