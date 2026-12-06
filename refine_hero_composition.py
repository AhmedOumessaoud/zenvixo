from pathlib import Path
p=Path('index.html');s=p.read_text(encoding='utf-8')
s=s.replace('<h1>Une cuisine <br>impeccable,<br><em>une hygiène<br>garantie !</em></h1>','<h1>Une cuisine<br>impeccable,<br><em>une hygiène<br>garantie !</em></h1>')
s=s.replace('<div class="hero-shade"></div>','''<div class="hero-shade"></div><svg class="hero-bottom-ribbon" viewBox="0 0 724 90" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="heroRibbonGold"><stop stop-color="#bf8300"/><stop offset=".25" stop-color="#fff4ad"/><stop offset=".5" stop-color="#e4ab00"/><stop offset=".8" stop-color="#ffde53"/><stop offset="1" stop-color="#d99c00"/></linearGradient></defs><path d="M-10 8C130 109 560 112 734 3v29C550 139 130 124-10 35Z" fill="url(#heroRibbonGold)"/><path d="M-10 7C130 108 560 111 734 2" fill="none" stroke="white" stroke-width="3"/><path d="M-10 29C130 123 560 133 734 24" fill="none" stroke="#fff2b1" stroke-width="2"/></svg>''')
p.write_text(s,encoding='utf-8')
