from PIL import Image
from pathlib import Path
root=Path(r'C:\Users\hp\.codex\generated_images\01a2183e-3709-7a60-9a3c-30464e60ffe4')
for name,prefix in [('apres-nettoyage','307a5567'),('cleaning-equipment','0fba6f2e')]:
 im=Image.open(next(root.glob('exec-'+prefix+'*.png'))).convert('RGB');im.thumbnail((1200,800));im.save('assets/images/'+name+'.webp',quality=85)
from html.parser import HTMLParser
class Check(HTMLParser):
 def __init__(self):super().__init__();self.refs=[];self.ids=set();self.anchors=[];self.images=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  for key in ['src','href']:
   v=a.get(key,'')
   if v.startswith('#'):self.anchors.append(v[1:])
   elif v and not v.startswith(('http','mailto:','tel:','data:')):self.refs.append(v)
  if tag=='img':
   self.images+=1
   assert a.get('alt'),'Missing alt'
c=Check();c.feed(Path('index.html').read_text(encoding='utf-8'))
assert all(Path(x).is_file() for x in c.refs),[x for x in c.refs if not Path(x).is_file()]
assert all(x in c.ids for x in c.anchors)
assert Image.open('assets/images/og-image.webp').size==(1200,630)
print(f'PASS: {c.images} images, all local references and section anchors valid; OG 1200x630.')
