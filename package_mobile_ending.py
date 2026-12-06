from pathlib import Path
import zipfile,re
s=Path('index.html').read_text(encoding='utf-8')
ids=set(re.findall(r'\bid="([^"]+)"',s))
for a in re.findall(r'href="#([^"]+)"',s):assert a in ids,a
for a in re.findall(r'(?:src|href)="([^"#]+)"',s):
 if not a.startswith(('https:','tel:','mailto:')):assert Path(a).is_file(),a
assert s.count('class="poster-mobile-ending"')==1
p=Path('README.md');p.write_text(p.read_text(encoding='utf-8')+'\n## Header et footer mobile\nHeader avec logo transparent, titre incliné et ruban SVG bleu/or. Footer mobile avec grand bouton WhatsApp, numéro et bande de coordonnées cliquables comme sur le poster. Éléments construits en HTML/CSS/SVG, sans utiliser le poster comme fond. La barre fixe mobile a été remplacée par ce CTA de fin de page. Version desktop conservée. Contrôle visuel navigateur toujours non réalisé.\n',encoding='utf-8')
with zipfile.ZipFile('zenvixo-ready-to-host.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in ['index.html','README.md','ASSETS.md','robots.txt','sitemap.xml']:z.write(f)
 for folder in ['css','js','assets']:
  for f in Path(folder).rglob('*'):
   if f.is_file():z.write(f)
print('PASS: links, local assets, mobile markup and hosting ZIP.')
