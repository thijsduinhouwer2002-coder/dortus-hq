from playwright.sync_api import sync_playwright
from pathlib import Path
from urllib.parse import urlparse,parse_qs
import html,re
links=[html.unescape(x) for x in re.findall('href="(https://duinhouwer8.gumroad.com/l/click-joints-pro[^"]+)"',Path('route17').read_text())]
assert len(links)==3
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True)
 for q in ('','?utm_source=kit-readme&utm_medium=kit','?utm_source=kit-readme&utm_medium=kit&utm_campaign=avatar-d'):
  page=b.new_page()
  page.route('**/*',lambda route: route.fulfill(status=200,content_type='text/html',body='<body></body>'))
  page.goto('https://offline.test/'+q)
  page.evaluate('links => links.forEach(h=>{const a=document.createElement("a"); a.href=h; document.body.appendChild(a)})',links)
  page.add_script_tag(content=Path('door17').read_text())
  for a,u in zip(links,page.locator('a').evaluate_all('els=>els.map(e=>e.href)')):
   before=parse_qs(urlparse(a).query);after=parse_qs(urlparse(u).query)
   assert before['option']==after['option']
   print([after.get(k,[''])[0] for k in ('utm_source','utm_medium','utm_campaign','utm_content')])
  page.close()
 b.close()
