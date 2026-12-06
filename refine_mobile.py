from pathlib import Path
p=Path('index.html');s=p.read_text(encoding='utf-8')
s=s.replace('<h2>À chaque équipement,<br><span>un nettoyage en profondeur.</span></h2>','<h2 class="poster-title gold-title">Nos Services</h2>')
s=s.replace('<h2>Avant / <span>Après</span></h2>','<h2 class="poster-title blue-title">Avant / Après</h2>')
s=s.replace('<h2>Votre activité. <span>Notre expertise.</span></h2>','<h2 class="poster-title gold-title">Ils nous font confiance</h2>')
s=s.replace('<h2>Le souci du détail.<br><span>La confiance en plus.</span></h2>','<h2 class="poster-title blue-title">Pourquoi choisir <span>ZENVIXO</span> ?</h2>')
s=s.replace('<h2>Comment <span>ça marche ?</span></h2>','<h2 class="poster-title blue-title">Comment ça marche ?</h2>')
s=s.replace('<h3>Parlons de votre cuisine</h3>','<h3>Contactez-nous sur WhatsApp</h3>').replace('<h3>Planifiez votre intervention</h3>','<h3>On planifie l’intervention</h3>')
s=s.replace('<div class="container header-inner">','<div class="container header-inner"><p class="mobile-header-tagline">Nettoyage Professionnel & Profond<br><strong>pour Hôtels & Restaurants</strong></p>')
s=s.replace('<h2>Prêt à retrouver<br><span>une cuisine impeccable ?</span></h2>','<h2>Demandez votre devis<br><span>gratuit sur WhatsApp</span></h2>')
# Official WhatsApp glyph used consistently instead of a generic chat bubble.
import re
wa='<svg class="icon whatsapp-icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.52 3.48A11.85 11.85 0 0 0 12.04 0C5.47 0 .12 5.35.12 11.92c0 2.1.55 4.16 1.6 5.98L.02 24l6.25-1.64a11.9 11.9 0 0 0 5.76 1.47h.01c6.57 0 11.92-5.35 11.92-11.92 0-3.18-1.24-6.17-3.48-8.43ZM12.04 21.82a9.88 9.88 0 0 1-5.04-1.38l-.36-.22-3.71.97.99-3.62-.24-.37a9.86 9.86 0 0 1-1.51-5.28c0-5.46 4.44-9.9 9.91-9.9 2.64 0 5.13 1.03 7 2.9a9.83 9.83 0 0 1 2.9 7c0 5.46-4.44 9.9-9.94 9.9Zm5.43-7.41c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15s-.77.97-.94 1.17c-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.39-1.47-.88-.79-1.47-1.77-1.64-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.18.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.48-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.49s1.07 2.89 1.22 3.09c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.22 1.35.19 1.85.12.57-.09 1.76-.72 2.01-1.42.25-.7.25-1.3.17-1.42-.07-.13-.27-.2-.57-.35Z"/></svg>'
s=re.sub(r'<svg class="icon"[^>]*><path d="M21 11a9 9.*?</svg>',wa,s)
s=s.replace('data-service=', 'data-service=')
p.write_text(s,encoding='utf-8')
p=Path('js/main.js');s=p.read_text(encoding='utf-8')
old="document.querySelectorAll('[data-service]').forEach(link => { link.href = whatsappUrl(`Bonjour ZENVIXO, je souhaite obtenir un devis gratuit pour le service suivant : ${link.dataset.service}. Merci de me contacter.`); });"
new="""document.querySelectorAll('[data-service]').forEach(link => {
  link.href = '#devis';
  link.removeAttribute('target');
  link.addEventListener('click', () => {
    const select = document.querySelector('#quote-form select[name="service"]');
    select.value = link.dataset.service;
    document.getElementById('selected-service').textContent = `Votre demande : ${link.dataset.service}`;
  });
});"""
s=s.replace(old,new).replace("window.open(whatsappUrl(message), '_blank', 'noopener,noreferrer');","window.location.assign(whatsappUrl(message));")
p.write_text(s,encoding='utf-8')
p=Path('index.html');s=p.read_text(encoding='utf-8').replace('<form id="quote-form">','<form id="quote-form"><p id="selected-service" class="selected-service" aria-live="polite">Votre demande de devis gratuit</p>');p.write_text(s,encoding='utf-8')
