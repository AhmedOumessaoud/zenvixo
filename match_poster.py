from pathlib import Path
import re
p=Path('index.html');s=p.read_text(encoding='utf-8')
# Short editorial titles are shaped explicitly on mobile, like the source poster.
names={
'Dégraissage des hottes & filtres':'Dégraissage intensif des hottes & filtres',
'Nettoyage des fours professionnels':'Nettoyage des fours professionnels',
'Nettoyage des grills et plaques':'Nettoyage des grills et plaques',
'Nettoyage des équipements inox':'Nettoyage des équipements inox',
'Nettoyage des sols et zones difficiles':'Nettoyage des sols et zones difficiles',
'Désinfection des surfaces et murs':'Désinfection des surfaces et murs'}
for a,b in names.items():s=s.replace('<h3>'+a+'</h3>','<h3>'+b+'</h3>')
s=s.replace('<h3>Recevez votre devis gratuit</h3>','<h3>Recevez un devis rapide<br><mark>et gratuit</mark></h3>')
s=s.replace('<h3>On planifie l’intervention</h3>','<h3>On planifie l’intervention<small class="mobile-step-detail">selon vos disponibilités</small></h3>')
s=s.replace('<div class="comparison"','<div class="comparison"')
s=s.replace('<div class="divider"><span>‹ ›</span></div>','<div class="divider"><span>‹ ›</span></div><svg class="comparison-arc" viewBox="0 0 140 90" aria-hidden="true"><defs><linearGradient id="arcGold" x2="0" y2="1"><stop stop-color="#fff58c"/><stop offset="1" stop-color="#e4a900"/></linearGradient></defs><path d="M7 77C18 8 80 0 115 34l11-17 12 45-45-3 12-13C68 23 30 38 7 77Z" fill="url(#arcGold)" stroke="#ffe58a" stroke-width="2"/></svg>')
p.write_text(s,encoding='utf-8')
