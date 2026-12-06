from PIL import Image,ImageOps,ImageDraw
from pathlib import Path
files=list(Path(r'C:\Users\hp\.codex\generated_images\01a2183e-3709-7a60-9a3c-30464e60ffe4').glob('*.png'))
out=Image.new('RGB',(900,230*((len(files)+2)//3)), 'white')
for i,f in enumerate(files):
 im=ImageOps.fit(Image.open(f),(290,190));x=(i%3)*300;y=(i//3)*230;out.paste(im,(x,y));ImageDraw.Draw(out).text((x,y+193),f.name[:18],fill='black')
out.save('asset-contact-sheet.jpg')
