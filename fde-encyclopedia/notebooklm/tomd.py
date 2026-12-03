import sys, re, html2text
from bs4 import BeautifulSoup
src, out = sys.argv[1], sys.argv[2]
soup = BeautifulSoup(open(src, encoding='utf-8').read(), 'html.parser')
for t in soup.select('nav, style, script, title, meta, .toc, .hero-meta, .hero .eyebrow, .hero h1'): t.decompose()
for fig in soup.select('figure.fig'):
    svg = fig.find('svg'); label = svg.get('aria-label','') if svg else ''
    cap = fig.find('figcaption'); captxt = cap.get_text(' ', strip=True) if cap else ''
    p = soup.new_tag('p'); p.string = f"[그림 설명] {label} {captxt}".strip(); fig.replace_with(p)
for lab in soup.select('.callout .label'):
    b = soup.new_tag('strong'); b.string = '▶ ' + lab.get_text(strip=True) + ':'; lab.replace_with(b)
for c in soup.select('.ch-no'):
    c.insert_after(' '); 
for s in soup.select('summary'):
    h = soup.new_tag('h4'); h.string = 'Q. ' + s.get_text(strip=True); s.replace_with(h)
for ico in soup.select('.ico'): ico.decompose()
h = html2text.HTML2Text(); h.body_width = 0; h.ignore_images = True; h.ignore_emphasis = False
md = h.handle(str(soup))
md = re.sub(r'\n{3,}', '\n\n', md).strip()
head = "# FDE 백과사전 — 현장으로 간 엔지니어\n\nAI 트랜스포메이션 시대의 직업 백과사전. FDE(Forward Deployed Engineer)의 개념, 역할, 커리어 패스를 중학교 3학년도 이해할 수 있게 설명한 문서예요. (2026년 12월 기준)\n\n"
open(out, 'w', encoding='utf-8').write(head + md + '\n')
print(len(md), 'chars')
