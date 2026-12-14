# Gera o PDF 16:9 da apresentação (Playwright + Chrome). Requer servidor em http://localhost:5173
from playwright.sync_api import sync_playwright
import os
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'LENTZ-Gestao-de-Transporte-Apresentacao-Comercial.pdf')
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    pg.goto('http://localhost:5173/index.html', wait_until='networkidle')
    pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
    pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
    pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(2500)
    pg.evaluate("Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=i.onerror=r})))")
    pg.emulate_media(media='print')
    pg.pdf(path=OUT, width='1920px', height='1080px', print_background=True, prefer_css_page_size=True, margin={'top':'0','right':'0','bottom':'0','left':'0'})
    b.close()
print(OUT)
