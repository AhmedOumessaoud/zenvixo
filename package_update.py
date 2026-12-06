from pathlib import Path
import zipfile
p=Path('README.md');s=p.read_text(encoding='utf-8');s += '\n## Mise à jour mobile\nComposition rapprochée de l’affiche : quatre avantages alignés, grille de trois services, titres en capsules dorées/bleues, cinq secteurs et trois étapes alignés. Les descriptions restent disponibles sur desktop. Les boutons de service ouvrent la section devis et présélectionnent le service ; le formulaire ouvre WhatsApp dans le même onglet avec toutes les informations. Logo généré v2 et pictogramme WhatsApp en SVG. Le rendu navigateur reste à contrôler.\n';p.write_text(s,encoding='utf-8')
p=Path('ASSETS.md');s=p.read_text(encoding='utf-8');s += '\n## Logo v2\nFichier : assets/images/logo-zenvixo-v2.webp. Généré avec ImageGen intégré. Prompt : Create a polished standalone logo for ZENVIXO CLEANING SOLUTIONS faithful to this identity: italic bold uppercase ZENVIXO wordmark, ZEN in metallic white silver, VIXO in rich gold; above it a stylized gold and white house roof with four small windows, a glossy blue water droplet and a white navy swoosh. Small widely spaced uppercase CLEANING SOLUTIONS underneath, and elegant italic French tagline Propreté · Performance · Confiance. Deep navy #052344 solid background, no surrounding scene or mockup, wide horizontal logo composition, crisp clean professional brand identity. Exact spelling ZENVIXO.\n';p.write_text(s,encoding='utf-8')
with zipfile.ZipFile('zenvixo-ready-to-host.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in ['index.html','README.md','ASSETS.md','robots.txt','sitemap.xml']:z.write(f)
 for folder in ['css','js','assets']:
  for f in Path(folder).rglob('*'):
   if f.is_file():z.write(f)
print('Archive updated')
