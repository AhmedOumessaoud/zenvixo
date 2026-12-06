from pathlib import Path
from PIL import Image
import re,zipfile
im=Image.open(r'C:\Users\hp\.codex\generated_images\01a2183e-3709-7a60-9a3c-30464e60ffe4\exec-c9e3df2f-6efa-4e85-b104-e0f66e431d7d.png').convert('RGBA')
assert im.getchannel('A').getextrema()[0]==0,'Logo transparency missing'
box=im.getchannel('A').getbbox();im=im.crop(box);im.thumbnail((1000,600));im.save('assets/images/logo-zenvixo-transparent.webp',quality=95)
s=Path('index.html').read_text(encoding='utf-8').replace('assets/images/logo-zenvixo-v2.webp','assets/images/logo-zenvixo-transparent.webp')
restaurant='<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M7 6v6m3-6v6M7 10h3m-1 2v6m7 0V6c-4 2-4 7 0 7"/></svg>'
hotel=Path('assets/icons/hotel.svg').read_text(encoding='utf-8').replace('xmlns="http://www.w3.org/2000/svg"','class="icon pictogram"')
s=s.replace('<div class="sectors">','<div class="sectors"><div>'+restaurant+'<h3>Restaurants</h3></div><div>'+hotel+'<h3>Hôtels</h3></div>')
Path('index.html').write_text(s,encoding='utf-8')
assert '<form' not in s and '#devis' not in s
assert all(x in s for x in ['Restaurants','Hôtels','Cuisines professionnelles','Collectivités','Industries'])
for x in re.findall(r'(?:src|href)="([^"#]+)"',s):
 if not x.startswith(('http','tel:','mailto:')):assert Path(x).exists(),x
print('PASS: alpha transparency, no form or dead devis anchors, all local assets present.')
readme='''# ZENVIXO — Site autonome

Ouvrir index.html directement. Pour héberger, copier index.html, css/, js/, assets/, robots.txt et sitemap.xml à la racine de l’hébergement.

Le formulaire a été supprimé. Tous les boutons de devis ouvrent directement WhatsApp au 212608031794, avec un message adapté au service sélectionné. Le visiteur confirme l’envoi dans WhatsApp.

Logo sans fond : assets/images/logo-zenvixo-transparent.webp (alpha vérifié), édité avec ImageGen intégré. Les pictogrammes sont des SVG locaux ; les photographies sont locales et optimisées en WebP. Aucun asset référencé manquant. Les images de comparaison sont des illustrations générées.

Domaine prévu : https://www.zenvixo.ma. Modifier les métadonnées, robots.txt et sitemap.xml si le domaine final change.

Contrôles : syntaxe JavaScript, liens internes, fichiers référencés, absence de formulaire et transparence du logo vérifiés. Le rendu mobile/desktop et l’ouverture réelle de WhatsApp restent à vérifier, le navigateur de contrôle étant indisponible lors des précédentes vérifications. Aucun déploiement ni message envoyé.
'''
Path('README.md').write_text(readme,encoding='utf-8')
p=Path('ASSETS.md');p.write_text(p.read_text(encoding='utf-8')+'\n## Logo transparent\nassets/images/logo-zenvixo-transparent.webp — édition ImageGen intégrée du logo v2. Prompt : Remove only the dark navy background from this ZENVIXO logo. Output genuine transparent alpha background. Preserve exactly the logo roof, blue droplet, white swoosh, metallic white ZEN and gold VIXO, CLEANING SOLUTIONS and French tagline, all spelling and fine edges. No redesign, no added content, no shadow backdrop. Tight crop around the complete logo.\n',encoding='utf-8')
with zipfile.ZipFile('zenvixo-ready-to-host.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in ['index.html','README.md','ASSETS.md','robots.txt','sitemap.xml']:z.write(f)
 for folder in ['css','js','assets']:
  for f in Path(folder).rglob('*'):
   if f.is_file():z.write(f)
