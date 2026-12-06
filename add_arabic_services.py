from pathlib import Path
from urllib.parse import quote
p=Path('index.html');s=p.read_text(encoding='utf-8')
items=[('service-frigo-ar','تنظيف الثلاجات','كنحيدو الدهون المتصلبة والوسخ المتراكم من الثلاجات المهنية.','الثلاجات المهنية والدهون المتصلبة'),('service-hottes','تنظيف لاهوط والفلاتر','تنظيف عميق لشفاط المطبخ والفلاتر من الدهون المتراكمة.','لاهُوط والفلاتر'),('service-duct-ar','تنظيف قنوات التهوية','كننظفو مسالك خروج الدخان والدهون المرتبطة بلاهُوط ديال الكوزينة.','قنوات تهوية المطبخ'),('service-fan-ar','تنظيف مروحة شفط لاهوط','كنحيدو الدهون والوسخ من المروحة ومجموعة الموتور ديال الشفط.','مروحة وموتور شفط لاهوط')]
cards=''
for image,title,desc,service in items:
 message='السلام عليكم ZENVIXO، بغيت نطلب ديفي لتنظيف '+service+'. شكراً.'
 cards+=f'<article class="ar-service-card"><img src="assets/images/{image}.webp" alt="{title}" width="720" height="480" loading="lazy"><div class="ar-service-body"><h3>{title}</h3><p>{desc}</p><a href="https://wa.me/212608031794?text={quote(message)}" class="ar-service-cta">طلب ديفي فواتساب <span aria-hidden="true">◉</span></a></div></article>'
section=f'''<section class="ar-services section" id="services-ar" lang="ar" dir="rtl" aria-labelledby="ar-services-title"><div class="container"><div class="section-heading"><p class="ar-kicker">ZENVIXO · نظافة المطابخ المهنية فطنجة</p><h2 id="ar-services-title" class="poster-title gold-title">شنو كننظفو ليكم؟</h2><p class="ar-intro">من الثلاجة حتى لمروحة الشفط، كنحيدو الدهون والوسخ المتراكم من تجهيزات الكوزينة.</p></div><div class="ar-services-grid">{cards}</div><p class="ar-services-note">الصور توضيحية مولّدة، وماشي صور تدخلات فعلية ديال ZENVIXO.</p></div></section>'''
assert 'id="services-ar"' not in s
s=s.replace('<section class="results section"',section+'\n<section class="results section"',1)
p.write_text(s,encoding='utf-8')
