from pathlib import Path
import re
from urllib.parse import quote
p=Path('index.html');s=p.read_text(encoding='utf-8')
m=re.search(r'<section class="ar-services section".*?</section>',s,re.S);assert m
part=m.group().replace('lang="ar" dir="rtl"','lang="fr" dir="ltr"')
translations={
'ZENVIXO · نظافة المطابخ المهنية فطنجة':'ZENVIXO · Nettoyage des cuisines professionnelles à Tanger',
'شنو كننظفو ليكم؟':'Nos nettoyages spécialisés',
'من الثلاجة حتى لمروحة الشفط، كنحيدو الدهون والوسخ المتراكم من تجهيزات الكوزينة.':'Des réfrigérateurs aux ventilateurs d’extraction, nous éliminons les graisses et les salissures accumulées sur vos équipements de cuisine.',
'تنظيف الثلاجات':'Nettoyage des réfrigérateurs',
'كنحيدو الدهون المتصلبة والوسخ المتراكم من الثلاجات المهنية.':'Élimination des graisses durcies et des salissures accumulées sur les réfrigérateurs professionnels.',
'تنظيف لاهوط والفلاتر':'Nettoyage des hottes et filtres',
'تنظيف عميق لشفاط المطبخ والفلاتر من الدهون المتراكمة.':'Dégraissage en profondeur des hottes de cuisine et des filtres encrassés.',
'تنظيف قنوات التهوية':'Nettoyage des conduits de ventilation',
'كننظفو مسالك خروج الدخان والدهون المرتبطة بلاهُوط ديال الكوزينة.':'Nettoyage des conduits d’extraction des fumées et des dépôts de graisse reliés à la hotte.',
'تنظيف مروحة شفط لاهوط':'Nettoyage des ventilateurs d’extraction',
'كنحيدو الدهون والوسخ من المروحة ومجموعة الموتور ديال الشفط.':'Élimination des graisses et salissures sur le ventilateur et le groupe moteur d’extraction.',
'طلب ديفي فواتساب':'Demander un devis',
'الصور توضيحية مولّدة، وماشي صور تدخلات فعلية ديال ZENVIXO.':'Images générées à titre d’illustration, et non photographies d’interventions ZENVIXO.'}
for a,b in translations.items():part=part.replace(a,b)
services=['le nettoyage des réfrigérateurs professionnels','le nettoyage des hottes et filtres','le nettoyage des conduits de ventilation','le nettoyage des ventilateurs d’extraction']
i=iter(services)
part=re.sub(r'href="https://wa.me/212608031794\?text=[^"]*" class="ar-service-cta"',lambda _: 'href="https://wa.me/212608031794?text='+quote('Bonjour ZENVIXO, je souhaite obtenir un devis gratuit pour '+next(i)+'. Merci de me contacter.')+'" class="ar-service-cta"',part)
s=s[:m.start()]+part+s[m.end():]
s=s.replace('<a href="#services-ar" lang="ar" dir="rtl">خدمات تنظيف المطابخ ولاهُوط فطنجة</a>','<a href="#services-ar">Nos nettoyages spécialisés</a>')
p.write_text(s,encoding='utf-8')
