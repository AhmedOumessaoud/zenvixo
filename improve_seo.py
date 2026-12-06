from pathlib import Path
import re,json,urllib.request
p=Path('index.html');s=p.read_text(encoding='utf-8')
title='Nettoyage de hottes et cuisines à Tanger | ZENVIXO'
desc='Nettoyage de hottes, filtres, conduits de ventilation et cuisines professionnelles à Tanger. ZENVIXO : dégraissage pour restaurants et hôtels, devis gratuit.'
s=re.sub(r'<title>.*?</title>','<title>'+title+'</title>',s)
s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+desc+'">',s)
for key,val in [('og:title',title),('og:description',desc),('twitter:title',title),('twitter:description',desc)]:
 s=re.sub(r'<meta (property|name)="'+re.escape(key)+r'" content="[^"]*">',lambda m:'<meta '+m[1]+'="'+key+'" content="'+val+'">',s)
s=s.replace('<meta name="theme-color"','<meta name="robots" content="index,follow,max-image-preview:large"><meta property="og:site_name" content="ZENVIXO Cleaning Solutions"><meta property="og:image:alt" content="ZENVIXO — Nettoyage de cuisines professionnelles à Tanger"><meta name="theme-color"',1)
base='https://www.zenvixo.ma/'
services=['Dégraissage des hottes et filtres','Nettoyage des fours professionnels','Nettoyage des grills et plaques','Nettoyage des équipements inox','Nettoyage des sols de cuisine','Désinfection des surfaces et murs','Nettoyage des réfrigérateurs professionnels','Nettoyage des conduits de ventilation','Nettoyage des ventilateurs d’extraction']
org={'@type':'LocalBusiness','@id':base+'#entreprise','name':'ZENVIXO Cleaning Solutions','url':base,'description':desc,'telephone':'+212608031794','email':'contact@zenvixo.ma','logo':base+'assets/images/logo-zenvixo-transparent.webp','image':base+'assets/images/og-image.webp','address':{'@type':'PostalAddress','addressLocality':'Tanger','addressCountry':'MA'},'areaServed':{'@type':'City','name':'Tanger'},'hasOfferCatalog':{'@type':'OfferCatalog','name':'Nettoyage de cuisines professionnelles à Tanger','itemListElement':[{'@type':'Offer','itemOffered':{'@type':'Service','name':n,'provider':{'@id':base+'#entreprise'},'areaServed':{'@type':'City','name':'Tanger'}}} for n in services]},'contactPoint':{'@type':'ContactPoint','telephone':'+212608031794','contactType':'devis et renseignements','availableLanguage':['fr','ar']}}
graph={'@context':'https://schema.org','@graph':[org,{'@type':'WebSite','@id':base+'#site','url':base,'name':'ZENVIXO','publisher':{'@id':base+'#entreprise'},'inLanguage':'fr-MA'},{'@type':'WebPage','@id':base+'#page','url':base,'name':title,'description':desc,'isPartOf':{'@id':base+'#site'},'about':{'@id':base+'#entreprise'},'inLanguage':['fr-MA','ar-MA']}]}
s=re.sub(r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">'+json.dumps(graph,ensure_ascii=False)+'</script>',s,flags=re.S)
# Relevant, visible local content complements the poster headline.
intro='''<section class="local-seo section"><div class="container"><h2>Nettoyage de hottes et de cuisines professionnelles à Tanger</h2><p>ZENVIXO accompagne les restaurants, hôtels, cafés et cuisines professionnelles de Tanger pour le nettoyage et le dégraissage des équipements. Hottes et filtres, conduits de ventilation, ventilateurs d’extraction, fours, grills, inox et réfrigérateurs : découvrez nos services et demandez un devis adapté à votre établissement.</p><a href="#services">Découvrir nos prestations de nettoyage</a> · <a href="#services-ar" lang="ar" dir="rtl">خدمات تنظيف المطابخ ولاهُوط فطنجة</a></div></section>'''
s=s.replace('<section class="section services container"',intro+'<section class="section services container"',1)
p.write_text(s,encoding='utf-8')
Path('robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+base+'sitemap.xml\n',encoding='utf-8')
Path('sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>'+base+'</loc><lastmod>2026-12-06</lastmod></url></urlset>\n',encoding='utf-8')
live=urllib.request.urlopen(base,timeout=20).read().decode('utf-8')
print('Live title:',re.search(r'<title>(.*?)</title>',live).group(1).encode('ascii','xmlcharrefreplace').decode())
print('Live Arabic services:', 'services-ar' in live)
print('Local SEO graph nodes:',len(graph['@graph']))
