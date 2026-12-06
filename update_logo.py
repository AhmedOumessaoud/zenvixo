from PIL import Image
from pathlib import Path
im=Image.open(r'C:\Users\hp\.codex\generated_images\01a2183e-3709-7a60-9a3c-30464e60ffe4\exec-261c8319-86f8-4902-8f67-6689321aa376.png').convert('RGB')
im.thumbnail((900,600));im.save('assets/images/logo-zenvixo-v2.webp',quality=95)
p=Path('index.html');s=p.read_text(encoding='utf-8').replace('assets/images/logo-zenvixo.webp','assets/images/logo-zenvixo-v2.webp');p.write_text(s,encoding='utf-8')
