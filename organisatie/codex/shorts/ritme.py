"""python ritme.py feed.xml shorts.html YYYY-MM-DD [shorts2.html ...]"""
from datetime import datetime, date, timedelta
from pathlib import Path
import re,sys,xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo
zone=ZoneInfo('Europe/Amsterdam')
feed=ET.parse(sys.argv[1])
today=date.fromisoformat(sys.argv[3])
ids=set()
for path in [sys.argv[2],*sys.argv[4:]]:
    ids.update(re.findall(r'/shorts/([\w-]{11})(?![\w-])',Path(path).read_text(encoding='utf8')))
if not ids: raise SystemExit('Geen Shorts herkend, geen conclusie')
items={}
for e in feed.findall('{*}entry'):
    key=e.findtext('{*}videoId')
    t=datetime.fromisoformat(e.findtext('{*}published').replace('Z','+00:00')).astimezone(zone)
    items[key]=t
if not items.keys() & ids: raise SystemExit('Geen overlap met RSS, controleer kanaal en HTML')
print('Kanaal',feed.findtext('{*}title'))
for i in range(7,-1,-1):
    day=today-timedelta(days=i)
    shorts=sorted((t.strftime('%H:%M'),k) for k,t in items.items() if k in ids and t.date()==day)
    print(day,'vandaag' if i==0 else '',len(shorts) if shorts else 'onbekend',*shorts)
print('Alleen bevestigde minima. De oudste RSS-dag kan onvolledig zijn.')
