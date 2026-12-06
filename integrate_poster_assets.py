from PIL import Image,ImageOps
from pathlib import Path
root=Path(r'C:\Users\hp\.codex\generated_images\01a2183e-3709-7a60-9a3c-30464e60ffe4')
for name,prefix in [('hero-cleaning-poster','382fb255'),('cleaning-equipment-poster','b53c1430')]:
 im=Image.open(next(root.glob('exec-'+prefix+'*.png'))).convert('RGB');im.thumbnail((1500,1000));im.save('assets/images/'+name+'.webp',quality=88)
thumb=Image.new('RGB',(900,300))
for i,name in enumerate(['hero-cleaning-poster','cleaning-equipment-poster']):thumb.paste(ImageOps.fit(Image.open('assets/images/'+name+'.webp'),(450,300)),(i*450,0))
thumb.save('poster-assets-review.jpg')
p=Path('index.html');s=p.read_text(encoding='utf-8').replace('assets/images/hero-cleaning.webp','assets/images/hero-cleaning-poster.webp').replace('assets/images/cleaning-equipment.webp','assets/images/cleaning-equipment-poster.webp').replace('Une cuisine<br>','Une cuisine <br>');p.write_text(s,encoding='utf-8')
