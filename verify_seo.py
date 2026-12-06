from pathlib import Path
import re,json,xml.etree.ElementTree as ET,zipfile
s=Path('index.html').read_text(encoding='utf-8');g=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',s,re.S)[1]);assert len(g['@graph'])==3
assert s.count('<h1>')==1 and s.count('rel="canonical"')==1
assert 'noindex' not in s and s.count('name="robots"')==1
ET.parse('sitemap.xml')
Path('SEO-NOTES.txt').write_text('''SEO — www.zenvixo.ma

Implemented: local title and description; canonical www HTTPS; matching social metadata; LocalBusiness, WebSite and WebPage JSON-LD; service catalog without invented prices, hours, reviews or street address; visible Tanger service copy; robots and single canonical sitemap URL.

Live HTTP check: homepage, robots.txt and sitemap.xml return 200; non-www redirects to www. The public homepage still has the old title and does not contain the new Arabic section. These changes are local and must be deployed before requesting another crawl.

After deployment: Google Search Console > URL Inspection > https://www.zenvixo.ma/ > Test live URL > Request indexing. Submit sitemap.xml in Sitemaps. Check Google-selected canonical and indexing report. No Search Console account was accessed and no indexing request was submitted by the assistant.

No guarantee of ranking, indexing, or enhanced search appearance. Do not invent business address, reviews, or certificates for structured data.
''',encoding='utf-8')
with zipfile.ZipFile('zenvixo-ready-to-host.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in ['index.html','README.md','ASSETS.md','robots.txt','sitemap.xml','SEO-NOTES.txt']:z.write(f)
 for folder in ['css','js','assets']:
  for f in Path(folder).rglob('*'):
   if f.is_file():z.write(f)
print('PASS: JSON-LD, one H1, canonical, indexability, sitemap XML. Hosting ZIP updated.')
