"""Generate internal copy only. No network calls or scheduling."""
from pathlib import Path
from subprocess import check_output
from urllib.parse import urlsplit, parse_qs
from hashlib import sha256
import re

out = Path(__file__).resolve().parent
root = out.parents[3]
def read(path):
    return check_output(['git','show','HEAD:'+path],cwd=root)
card = read('commercie/plaatsrij/2026-12-17-shorts-codex-vroid.md').decode().replace('\r','')
assert 'STATUS: GEKEURD' in card
seen = set()
for section in card.split('## Short ')[1:]:
    media = re.search(r'mp4:\*\* `([^`]+)`',section)[1]
    digest = sha256(read(media)).hexdigest()
    assert digest.startswith(re.search(r'sha256 ([a-f0-9]+)',section)[1])
    title = re.search(r'Titel \(.*?\):\*\* (.+)',section)[1].strip()
    copy = section.split('**Beschrijving:**')[1].split('- **Netwerken')[0].strip().replace('\n  ','\n')
    assert 'ElevenLabs' in copy and 'CC0' in copy
    clip = Path(media).stem.removesuffix('-1080')
    for source in ('yt-short','tiktok-short'):
        text = copy.replace('utm_source=yt-short&',f'utm_source={source}&utm_medium=short&')
        url, = re.findall(r'https://\S+',text)
        u = urlsplit(url)
        assert u.netloc=='duinhouwer8.gumroad.com' and u.path=='/l/click-joints-pro'
        assert parse_qs(u.query)=={'utm_source':[source],'utm_medium':['short'],'utm_campaign':[clip]}
        assert url not in seen
        seen.add(url)
        (out/f'{clip}-{source}.txt').write_text((title+'\n\n' if source=='yt-short' else '')+text+'\n',encoding='utf8')
        print(clip,source,digest[:12],len(text))
assert len(seen)==4
