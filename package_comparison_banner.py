from pathlib import Path
from PIL import Image
import re,zipfile
im=Image.open(r'C:\Users\hp\.codex\generated_images\01a2183e-3709-7a60-9a3c-30464e60ffe4\exec-89d3ecbe-9fb2-4b62-976a-887eadf22332.png').convert('RGB');im.save('assets/images/avant-apres-banner.webp',quality=94)
p=Path('index.html');s=p.read_text(encoding='utf-8').replace('width="1536" height="512"',f'width="{im.width}" height="{im.height}"');p.write_text(s,encoding='utf-8')
for a in re.findall(r'(?:src|href)="([^"#]+)"',s):
 if not a.startswith(('https:','tel:','mailto:')):assert Path(a).is_file(),a
p=Path('ASSETS.md');p.write_text(p.read_text(encoding='utf-8')+'\n## Bannière Avant / Après complète\nFichier : assets/images/avant-apres-banner.webp. Outil : ImageGen intégré. Prompt : Recreate attached before/after commercial extractor hood graphic as a single polished high-resolution wide web banner, pale icy blue background, navy gold-bordered Avant / Après title capsule and horizontal rules, rounded gold-edged photo panel, greasy hood on left and matching polished hood on right, thick white diagonal divider, glossy curved gold arrow toward clean side, red Avant label and green Après label, no watermark. Image utilisée comme illustration générée, avec légende explicite.\n',encoding='utf-8')
p=Path('README.md');p.write_text(p.read_text(encoding='utf-8')+'\n## Bannière de comparaison\nLe comparateur interactif est remplacé par une image complète générée en haute résolution, incluant la diagonale blanche, la flèche jaune et les libellés. Fichier : assets/images/avant-apres-banner.webp. Affichage responsive sans superposition HTML ; légende d’illustration conservée.\n',encoding='utf-8')
with zipfile.ZipFile('zenvixo-ready-to-host.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in ['index.html','README.md','ASSETS.md','robots.txt','sitemap.xml']:z.write(f)
 for folder in ['css','js','assets']:
  for f in Path(folder).rglob('*'):
   if f.is_file():z.write(f)
print('Image:',im.size,'; local asset references verified; ZIP updated.')
