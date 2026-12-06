from PIL import Image
from pathlib import Path
im=Image.open(r'C:\Users\hp\.codex\generated_images\01a2183e-3709-7a60-9a3c-30464e60ffe4\exec-c69868d1-ab30-46b7-9983-05a1b7f0a5f3.png').convert('RGB');im.thumbnail((1600,1100));im.save('assets/images/hero-reference-v3.webp',quality=90)
p=Path('index.html');s=p.read_text(encoding='utf-8').replace('assets/images/hero-cleaning-poster.webp','assets/images/hero-reference-v3.webp');p.write_text(s,encoding='utf-8')
