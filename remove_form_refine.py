from pathlib import Path
import re,ast
p=Path('index.html');s=p.read_text(encoding='utf-8')
s=re.sub(r'<section class="quote section" id="devis">.*?</section>','',s,flags=re.S)
s=s.replace('href="#devis"','href="https://wa.me/212608031794" data-whatsapp')
s=s.replace('Contactez-nous sur WhatsApp ou remplissez le formulaire. Précisez vos équipements et votre besoin pour recevoir votre devis gratuit.','Contactez-nous directement sur WhatsApp. Précisez vos équipements et votre besoin pour recevoir votre devis gratuit.')
# Keep each service functional even when JavaScript is disabled.
from urllib.parse import quote
s=re.sub(r'<a class="service-link" href="[^"]*"[^>]*data-service="([^"]*)"',lambda m:'<a class="service-link" href="https://wa.me/212608031794?text='+quote('Bonjour ZENVIXO, je souhaite obtenir un devis gratuit pour : '+m[1]+'. Merci de me contacter.')+'" data-service="'+m[1]+'"',s)
# Draw coherent, locally hosted SVG pictograms matching the supplied poster.
solid={
'hood':'M9 2h6v7l7 6v2H2v-2l7-6V2Zm-6 17h2v3H3v-3Zm5 0h2v3H8v-3Zm6 0h2v3h-2v-3Zm5 0h2v3h-2v-3Z',
'oven':'M3 2h18v20H3V2Zm2 2v3h14V4H5Zm1 6v9h12v-9H6Zm1-5h2v1H7V5Zm5 0h2v1h-2V5Zm-4 7h8v1H8v-1Z',
'grill':'M2 13h20l-3 6H5l-3-6Zm4 7h2v3H6v-3Zm10 0h2v3h-2v-3ZM7 1c-5 4 3 5-1 10h3c4-5-4-6 1-10H7Zm6 0c-5 4 3 5-1 10h3c4-5-4-6 1-10h-3Zm6 0c-5 4 3 5-1 10h3c4-5-4-6 1-10h-3Z',
'layers':'m12 2 11 5-11 5L1 7l11-5ZM2 11l10 4 10-4v3l-10 4-10-4v-3Zm0 6 10 4 10-4v3l-10 4-10-4v-3Z',
'spark':'m12 0 2.5 7.5L22 10l-7.5 2.5L12 20l-2.5-7.5L2 10l7.5-2.5L12 0ZM3 0l1 3 3 1-3 1-1 3-1-3-2-1 2-1 1-3Zm17 15 1 3 3 1-3 1-1 4-1-4-3-1 3-1 1-3ZM4 16l1 3 3 1-3 1-1 3-1-3-3-1 3-1 1-3Z',
'spray':'M8 1h10l4 4-2 2-4-3h-4v4h3v3l4 4v8H4v-8l4-4V8h2V4H8V1Zm1 14v2H7v3h2v2h3v-2h2v-3h-2v-2H9ZM1 2h5v2H1V2Zm0 5 5-2 1 2-5 2-1-2Z',
'hotel':'M3 3h5v6H3V3Zm7 0h5v6h-5V3Zm7 0h4v6h-4V3ZM2 11h20v11h-3v-5H5v5H2V11Z',
'users':'M12 1a4 4 0 1 1 0 8 4 4 0 0 1 0-8ZM4 4a3 3 0 1 1 0 6 3 3 0 0 1 0-6Zm16 0a3 3 0 1 1 0 6 3 3 0 0 1 0-6ZM8 11h8l2 12H6l2-12ZM1 12h5L4 22H0l1-10Zm17 0h5l1 10h-4l-2-10Z',
'factory':'M1 22V10l8-5v6l7-4v7h3V2h4v20H1Zm3-8v3h3v-3H4Zm6 0v3h3v-3h-3Zm7 3v3h3v-3h-3ZM4 19v2h3v-2H4Zm6 0v2h3v-2h-3Z',
'leaf':'M21 1C7 1 2 5 3 13c1 4 4 7 8 7 8 0 10-10 10-19ZM5 22l-2-2L17 6l1 1L5 22Z',
'bolt':'M14 0 3 14h8L9 24 22 9h-9l1-9Z'
}
# Original glyph definitions are read without executing the old page generator.
tree=ast.parse(Path('build_site.py').read_text(encoding='utf-8-sig'))
old={}
for n in tree.body:
 if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='paths' for t in n.targets):old=ast.literal_eval(n.value)
for name,d in solid.items():
 glyph=f'<svg class="icon pictogram" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{d}"/></svg>'
 if name in old:
  s=re.sub(r'<svg class="icon"[^>]*><path d="'+re.escape(old[name])+r'"/></svg>',lambda _:glyph,s)
 Path('assets/icons/'+name+'.svg').write_text(glyph.replace('class="icon pictogram"','xmlns="http://www.w3.org/2000/svg"'),encoding='utf-8')
# Chef hat replaces the extraction-hood icon in the professional kitchen sector.
chef='<svg class="icon pictogram" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M6 14C0 14 0 5 6 5c1-5 10-5 12 0 6 0 6 9 0 9v8H6v-8Z M6 18h12 M9 8l1 6m5-6-1 6"/></svg>'
s=re.sub(r'(<div class="sectors">.*?)(<svg[^>]*>.*?</svg>)(<h3>Cuisines professionnelles</h3>)',lambda m:m[1]+chef+m[3],s,flags=re.S) if False else s
s=re.sub(r'<div>(<svg[^>]*>.*?</svg>)(<h3>Cuisines professionnelles</h3>)',lambda m:'<div>'+chef+m[2],s)
p.write_text(s,encoding='utf-8')
p=Path('js/main.js');j=p.read_text(encoding='utf-8');start=j.index("document.querySelectorAll('[data-service]')");end=j.index('const comparisonRange')
j=j[:start]+'''document.querySelectorAll('[data-service]').forEach(link => {
  link.href = whatsappUrl(`Bonjour ZENVIXO, je souhaite obtenir un devis gratuit pour : ${link.dataset.service}. Merci de me contacter.`);
});
document.getElementById('year').textContent = new Date().getFullYear();
'''+j[end:];p.write_text(j,encoding='utf-8')
