from pathlib import Path
from PIL import Image
from urllib.parse import urlparse,parse_qs
from html.parser import HTMLParser
import zipfile
im=Image.open(r'C:\Users\hp\.codex\generated_images\01a2183e-3709-7a60-9a3c-30464e60ffe4\exec-04df804e-3eff-494d-b890-b3bf36104105.png').convert('RGB');im.thumbnail((1000,750));im.save('assets/images/service-fan-ar.webp',quality=87)
class Check(HTMLParser):
 def __init__(self):super().__init__();self.ar=False;self.cards=0;self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if a.get('id')=='services-ar':self.ar=True;assert a.get('dir')=='rtl' and a.get('lang')=='ar'
  if a.get('class')=='ar-service-card':self.cards+=1
  if a.get('class')=='ar-service-cta':self.links.append(a['href'])
  if tag=='img':assert Path(a['src']).is_file(),a['src']
c=Check();c.feed(Path('index.html').read_text(encoding='utf-8'));assert c.ar and c.cards==4 and len(c.links)==4
for u in c.links:
 assert urlparse(u).path=='/212608031794'
 msg=parse_qs(urlparse(u).query)['text'][0];assert any('\u0600'<=x<='\u06ff' for x in msg)
with zipfile.ZipFile('zenvixo-ready-to-host.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in ['index.html','README.md','ASSETS.md','robots.txt','sitemap.xml']:z.write(f)
 for folder in ['css','js','assets']:
  for f in Path(folder).rglob('*'):
   if f.is_file():z.write(f)
print('PASS: four RTL Arabic cards, four Arabic WhatsApp messages, all image assets present. Hosting ZIP updated.')
