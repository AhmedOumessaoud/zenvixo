from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
root=Path(r'C:\Users\hp\.codex\generated_images\01a2183e-3709-7a60-9a3c-30464e60ffe4')
mapping={'service-sols':'05ab247f','service-hottes':'1e9b4c6c','service-inox':'2bcf5e4c','service-fours':'38014d7a','service-grills':'748a9bdf','hero-cleaning':'9cd6863e','service-desinfection':'a47de2ae','avant-nettoyage':'befeba78'}
for name,prefix in mapping.items():
 im=Image.open(next(root.glob('exec-'+prefix+'*.png'))).convert('RGB');im.thumbnail((1600,1100) if name=='hero-cleaning' else (1200,800));im.save('assets/images/'+name+'.webp',quality=85)
im=ImageOps.fit(Image.open('assets/images/hero-cleaning.webp'),(1200,630))
shade=Image.new('RGBA',im.size,(5,35,68,125));im=Image.alpha_composite(im.convert('RGBA'),shade)
d=ImageDraw.Draw(im);font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',78);small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',33)
d.text((70,100),'ZENVIXO',font=font,fill='#f5c542');d.text((70,250),'Une cuisine impeccable,',font=small,fill='white');d.text((70,300),'une hygiène garantie !',font=small,fill='white');d.text((70,465),'Nettoyage professionnel · Tanger',font=small,fill='white');im.convert('RGB').save('assets/images/og-image.webp',quality=90)
