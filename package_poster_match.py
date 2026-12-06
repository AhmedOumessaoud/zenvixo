from pathlib import Path
import re,zipfile
s=Path('index.html').read_text(encoding='utf-8')
ids=re.findall(r'\bid="([^"]+)"',s);assert len(ids)==len(set(ids))
for a in re.findall(r'href="#([^"]+)"',s):assert a in ids,a
for a in re.findall(r'(?:src|href)="([^"#]+)"',s):
 if not a.startswith(('https:','tel:','mailto:')):assert Path(a).is_file(),a
assert s.count('class="service-card"')==6
assert '<form' not in s
p=Path('ASSETS.md');p.write_text(p.read_text(encoding='utf-8')+'\n## Visuels rapprochés du poster\nOutil : ImageGen intégré, référence : affiche fournie.\n- assets/images/hero-cleaning-poster.webp. Prompt : photorealistic wide commercial cleaning photograph closely following the poster main hero scene, male technician from behind navy cap and polo with ZENVIXO logo, blue gloves, steam wand toward steel hood, full upper body center-right, dark navy negative space left, no headings or poster graphics.\n- assets/images/cleaning-equipment-poster.webp. Prompt : photorealistic navy bucket/caddy bearing ZENVIXO logo, blue microfiber, red white and yellow spray bottles, stainless restaurant counter and blurred kitchen, no surrounding poster text or graphics.\n',encoding='utf-8')
p=Path('README.md');p.write_text(p.read_text(encoding='utf-8')+'\n## Ajustement après comparaison avec la capture fournie\nHero mobile raccourci et nouvelle photographie ; cartes de services compactes, entièrement cliquables vers WhatsApp ; comparateur avec flèche dorée SVG ; équipements marqués ZENVIXO ; étapes compactes et FAQ conservée sur desktop uniquement. Rendu basé sur la comparaison des images fournies ; aucune nouvelle capture navigateur validée.\n',encoding='utf-8')
with zipfile.ZipFile('zenvixo-ready-to-host.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in ['index.html','README.md','ASSETS.md','robots.txt','sitemap.xml']:z.write(f)
 for folder in ['css','js','assets']:
  for f in Path(folder).rglob('*'):
   if f.is_file():z.write(f)
print('PASS: unique IDs, section links, local assets, six cards and no form. ZIP updated.')
