from pathlib import Path
import re
p=Path('index.html');s=p.read_text(encoding='utf-8')
section='''<section class="results section" id="resultats" aria-labelledby="results-title"><div class="container"><h2 id="results-title" class="sr-only">Avant / Après</h2><figure class="comparison-banner"><img src="assets/images/avant-apres-banner.webp" alt="Avant / Après : hotte encrassée à gauche et hotte propre à droite, séparées par une diagonale blanche et reliées par une flèche dorée." width="1536" height="512" loading="lazy"><figcaption class="illustration-note">Visuel généré à titre d’illustration, et non photographie d’une intervention ZENVIXO.</figcaption></figure></div></section>'''
s=re.sub(r'<section class="results section".*?</section>',lambda _:section,s,flags=re.S);p.write_text(s,encoding='utf-8')
p=Path('js/main.js');s=p.read_text(encoding='utf-8');s=re.sub(r"const comparisonRange = .*?\ncomparisonRange.addEventListener\(.*?\n",'',s);p.write_text(s,encoding='utf-8')
p=Path('verify_interactions.cjs');s=p.read_text(encoding='utf-8').replace(';onRange();',';').replace('general CTA, comparison,','general CTA,');p.write_text(s,encoding='utf-8')
